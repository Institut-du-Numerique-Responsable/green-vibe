# Reduce the tokens Mistral Vibe uses

**English** · [Français](fr/sobriete-des-tokens.md)

With every exchange, Mistral Vibe processes tokens: your request, the files it reads, the output of its tools and its own answer. Processing fewer of them means less computation. Green Vibe has 30 rules on the subject, named NR-TOK, which the agent follows, and 25 practices that depend mostly on you.

## What you can do

Context is where you can save the most. Everything in a session is read again with each exchange, even when it is no longer useful. So type `/clear` when you move on to another task. In the middle of a long piece of work, `/compact`, followed by what to keep, condenses the steps you have finished.

When Vibe heads in the wrong direction, correcting it message after message leaves every false start in the conversation. Go back with `/rewind` and rephrase. If you want to try an idea you are unsure about, `/branch` keeps the main session clean.

How you ask matters too. If you know which file is involved, name it, and the agent won't have to look for it. And if you keep repeating the same instruction from one session to the next, write it in `AGENTS.md`.

## The rules the agent follows

| Family | Rules | Example |
|---|---|---|
| Answers | NR-TOK-001 to 006 | Answer first |
| Context | NR-TOK-007 to 014 | Search before reading |
| Operations | NR-TOK-015 to 022 | Find the cause before editing |
| Models | NR-TOK-023 to 026 | Size the model to the task |
| Quality and measurement | NR-TOK-027 to 030 | Quality comes before savings |

Seven of them apply at all times: NR-TOK-007, 011, 015, 016, 022, 027 and 030. You can read the token rules and the usage practices in your terminal:

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules tokens
python3 "$GV/validators/green-vibe" rules usage
```

## Keep track of what was used

After a task that runs tools or changes files, the agent adds a token sobriety block to the report. Vibe does not always provide the figures; when it doesn't, the block says "non disponible" (unavailable).

## Tokens and carbon

Green Vibe does not convert tokens into grams of CO₂. Using fewer tokens is a technical gain, and nobody can infer an environmental effect from it without measuring one.
