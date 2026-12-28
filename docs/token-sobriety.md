# Reduce the tokens Mistral Vibe uses

**English** · [Français](fr/sobriete-des-tokens.md)

Vibe processes tokens on each exchange: your request, the files it reads, tool output, its answer. Fewer tokens mean less computation. Green Vibe holds 30 rules on this topic, named NR-TOK, and 25 usage practices.

## Your habits

| Situation | Do this |
|---|---|
| You switch to another task | Type `/clear` |
| You finish a step of a long task | Type `/compact` followed by what to keep |
| Vibe goes in the wrong direction | Go back with `/rewind`, then rephrase |
| You try a risky lead | Type `/branch` to keep the main session clean |
| You repeat the same instruction | Write it in `AGENTS.md` |
| You know which file matters | Name it in the request |

## The rules the agent follows

| Family | Rules | Example |
|---|---|---|
| Answers | NR-TOK-001 to 006 | Answer first |
| Context | NR-TOK-007 to 014 | Search before reading |
| Operations | NR-TOK-015 to 022 | Find the cause before editing |
| Models | NR-TOK-023 to 026 | Size the model to the task |
| Quality and measurement | NR-TOK-027 to 030 | Quality comes before savings |

The agent always applies seven of them: NR-TOK-007, 011, 015, 016, 022, 027 and 030.

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules tokens
python3 "$GV/validators/green-vibe" rules usage
```

## The report block

After a task that runs tools or changes files, the agent adds a token sobriety block to the report. It writes "unavailable" when Vibe does not provide the measurement.

## Tokens and carbon

Green Vibe does not convert tokens into grams of CO₂. A token saving stays a technical gain until someone measures its effect on the environment.
