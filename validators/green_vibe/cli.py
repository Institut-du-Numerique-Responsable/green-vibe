"""Green Vibe CLI: select, rules, audit, report, index, stats, score."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from . import audit as audit_mod
from . import context, decisions as decisions_mod, report, rules as rules_mod


def _load(root: Path | None = None):
    rule_list = rules_mod.load_rules(root)
    by_id = {r["id"]: r for r in rule_list}
    return rule_list, by_id


def cmd_select(args):
    rule_list, _ = _load(args.root)
    ctx = context.analyze(args.paths)
    selected = context.select_rule_ids(ctx, rule_list, getattr(args, "family", None))
    out = {
        "context": ctx,
        "families": context.relevant_families(ctx, getattr(args, "family", None)),
        "selected_rules": selected,
        "count": len(selected),
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if not selected:
        print(
            "Aucune règle sélectionnée : le contexte n'expose aucun langage connu. "
            "Les règles de service et de mesure (NR-SERVICE-*, NR-MEASURE-*) restent applicables.",
            file=sys.stderr,
        )


def cmd_rules(args):
    rule_list, _ = _load(args.root)
    wanted = [w.lower() for w in args.what]
    for r in rule_list:
        fam = r["_family"].lower()
        rid = r["id"].lower()
        if wanted and not any(w in fam or w in rid for w in wanted):
            continue
        detect = r.get("detect") or {}
        automation = detect.get("automation", "none")
        rgesn = r.get("rgesn")
        level = f", {r['level']}" if r.get("level") else ""
        print(f"{r['id']} [{r['priority']}{level}] {r['title']}")
        print(f"  WHAT : {r['what']}")
        print(f"  WHY  : {r['why']}")
        print(f"  HOW  : {r['how']}")
        print(f"  VERIFY: {r['verify']['method']} — {r['verify']['how']}")
        print(f"  AUTO : {automation} | RGESN: {rgesn or '—'} | ORIGIN: {', '.join(r['origin'])}")


def cmd_audit(args):
    rule_list, by_id = _load(args.root)
    # Load ignore patterns: files matching are excluded from the scan.
    ignore_path = Path(args.ignore) if args.ignore else decisions_mod.default_ignore_path()
    ignore_patterns = decisions_mod.load_ignore_patterns(ignore_path)
    # Filter at argument level AND after directory expansion inside audit_files.
    paths = [
        p for p in args.paths
        if not decisions_mod.is_ignored(str(p), ignore_patterns)
    ]
    findings = audit_mod.audit_files(paths, rule_list, ignore_patterns=ignore_patterns)
    # Apply the decision register: ACCEPTED findings are hidden.
    decisions_path = Path(args.decisions) if args.decisions else decisions_mod.default_decisions_path()
    dec = decisions_mod.load_decisions(decisions_path)
    findings, hidden = decisions_mod.filter_findings(findings, dec)
    payload = {"findings": findings, "count": len(findings)}
    if hidden:
        payload["hidden_by_decisions"] = hidden
        payload["decisions_file"] = str(decisions_path)
    print(json.dumps(payload, indent=1, ensure_ascii=False))
    for f in findings:
        print(
            f"{f['status']:<7} {f['rule']:<18} {f['path']}:{f['line']}  {f['note']}",
            file=sys.stderr,
        )
    if hidden:
        print(
            f"({hidden} finding(s) hidden by ACCEPTED decisions in {decisions_path})",
            file=sys.stderr,
        )


def cmd_report(args):
    rule_list, by_id = _load(args.root)
    payload = json.loads(Path(args.audit).read_text(encoding="utf-8"))
    findings = payload.get("findings", [])
    selected = args.selected or sorted({f["rule"] for f in findings})
    if not selected:
        selected = args.selected or []
    results = report.results_from_audit(findings, selected, by_id)
    verified = {}
    if args.verified:
        for item in args.verified:
            rid, _, ev = item.partition("=")
            verified[rid.strip()] = ev.strip()
    results = report.mark_verified(results, verified)
    out = report.render_report(
        results, args.intervention, args.mode, findings=findings
    )
    if args.json:
        print(json.dumps(out, indent=1, ensure_ascii=False))
    else:
        print(out["bilan"])


def cmd_index(args):
    rule_list, _ = _load(args.root)
    scopes = {}
    for r in rule_list:
        scopes[r["_family"]] = scopes.get(r["_family"], 0) + 1
    out = rules_mod.write_index(args.out, args.root)
    print(f"index written: {out} ({len(rule_list)} rules: {scopes})")


def cmd_stats(_args):
    rule_list, _ = _load(None)
    fam = {}
    auto = {"full": 0, "partial": 0, "special": 0, "none": 0}
    for r in rule_list:
        fam[r["_family"]] = fam.get(r["_family"], 0) + 1
        auto[(r.get("detect") or {}).get("automation", "none")] += 1
    print(json.dumps({"total": len(rule_list), "families": fam, "automation": auto}, indent=1))


# Impact weights for the score, mirroring green-claude eco-score.sh.
_IMPACT_WEIGHTS = {"high": 3, "medium": 2, "low": 1}


def cmd_score(args):
    """Density of findings weighted by rule priority, per volume of code.

    A score counts known patterns, not joules. A density that drops says the
    code contains fewer detectable patterns, not that it consumes less.
    Compare it to last month's, not to zero, and confront it with a real
    runtime measurement (request count, bytes transferred, CPU time).
    """
    rule_list, by_id = _load(args.root)
    ignore_path = Path(args.ignore) if args.ignore else decisions_mod.default_ignore_path()
    ignore_patterns = decisions_mod.load_ignore_patterns(ignore_path)
    paths = [
        p for p in args.paths
        if not decisions_mod.is_ignored(str(p), ignore_patterns)
    ]
    if not paths:
        paths = ["."]
    findings = audit_mod.audit_files(paths, rule_list, ignore_patterns=ignore_patterns)
    decisions_path = Path(args.decisions) if args.decisions else decisions_mod.default_decisions_path()
    dec = decisions_mod.load_decisions(decisions_path)
    findings, hidden = decisions_mod.filter_findings(findings, dec)

    # Volume: count lines of auditable files scanned.
    total_lines = 0
    files = audit_mod.iter_files(paths)
    if ignore_patterns:
        files = [f for f in files if not any(p.search(str(f)) for p in ignore_patterns)]
    for f in files:
        try:
            total_lines += len(f.read_text(encoding="utf-8", errors="replace").splitlines())
        except OSError:
            pass

    weighted = 0
    by_rule: dict[str, int] = {}
    by_status: dict[str, int] = {"FAIL": 0, "REVIEW": 0}
    for f in findings:
        rule = by_id.get(f["rule"], {})
        w = _IMPACT_WEIGHTS.get(rule.get("priority", "low"), 1)
        weighted += w
        by_rule[f["rule"]] = by_rule.get(f["rule"], 0) + 1
        by_status[f["status"]] = by_status.get(f["status"], 0) + 1

    density = round(weighted / max(total_lines, 1) * 1000, 2)  # per 1000 lines
    out = {
        "files_scanned": len(files),
        "lines_scanned": total_lines,
        "findings": len(findings),
        "hidden_by_decisions": hidden,
        "weighted_score": weighted,
        "density_per_1000_lines": density,
        "by_status": by_status,
        "top_rules": sorted(by_rule.items(), key=lambda x: -x[1])[:10],
    }
    if args.json:
        print(json.dumps(out, indent=1, ensure_ascii=False))
    else:
        print(f"Files scanned   : {out['files_scanned']}")
        print(f"Lines scanned   : {out['lines_scanned']}")
        print(f"Findings        : {out['findings']} (FAIL: {by_status.get('FAIL', 0)}, REVIEW: {by_status.get('REVIEW', 0)})")
        if hidden:
            print(f"Hidden (ACCEPTED decisions) : {hidden}")
        print(f"Weighted score  : {weighted}")
        print(f"Density         : {density} per 1000 lines")
        if by_rule:
            print("Top rules:")
            for rid, cnt in out["top_rules"]:
                title = by_id.get(rid, {}).get("title", "")
                print(f"  {rid}  x{cnt}  {title}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="green-vibe", description="Green Vibe NR validators")
    ap.add_argument("--root", type=Path, default=None, help="Green Vibe root (default: autodetect)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("select", help="Context analysis + rule selection")
    p.add_argument("paths", nargs="+")
    p.add_argument("--family", action="append", help="force a family on (e.g. --family ai)")
    p.set_defaults(func=cmd_select)

    p = sub.add_parser("rules", help="Compact rule view (filter by family/id)")
    p.add_argument("what", nargs="*", default=[])
    p.set_defaults(func=cmd_rules)

    p = sub.add_parser("audit", help="Static audit of paths (deterministic findings)")
    p.add_argument("paths", nargs="+")
    p.add_argument("--decisions", default=None,
                   help="Path to .green-vibe/decisions.md (default: .green-vibe/decisions.md or $GREEN_VIBE_DECISIONS)")
    p.add_argument("--ignore", default=None,
                   help="Path to .green-vibe/ignore (default: .green-vibe/ignore or $GREEN_VIBE_IGNORE)")
    p.set_defaults(func=cmd_audit)

    p = sub.add_parser("score", help="Weighted finding density per 1000 lines of code")
    p.add_argument("paths", nargs="*", default=[])
    p.add_argument("--json", action="store_true", help="JSON output for historisation")
    p.add_argument("--decisions", default=None)
    p.add_argument("--ignore", default=None)
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("report", help="Normalized results + pedagogical bilan")
    p.add_argument("--audit", required=True, help="audit JSON file (or '-' for stdin)")
    p.add_argument("--selected", nargs="*", help="selected rule ids (default: rules with findings)")
    p.add_argument("--verified", nargs="*", metavar="RULE=EVIDENCE",
                   help="rules actually verified: NR-XXX=tests/foo.py::test_bar")
    p.add_argument("--intervention", default="")
    p.add_argument("--mode", choices=["discret", "pedagogique", "audit"], default="pedagogique")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("index", help="Regenerate rules/index.json")
    p.add_argument("--out", type=Path, default=None)
    p.set_defaults(func=cmd_index)

    p = sub.add_parser("stats", help="Catalog statistics")
    p.set_defaults(func=cmd_stats)

    args = ap.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
