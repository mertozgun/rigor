---
name: refine-writing
description: The user's taste in prose, for replies, docs, PR descriptions, commit messages, and comments. Use it while drafting or to edit existing text.
disable-model-invocation: true
---

# Refine writing

Write plain, specific prose that a tired engineer can read once and act on. When editing, keep the meaning, the tone, and how certain it is. Remove the usual signs of AI writing, which you already know. The rules below are the user's own preferences and the habits that are easy to miss. If following one makes a sentence worse, fix the sentence another way or leave it alone.

- **Literal words.** Don't use figurative language where a literal phrase exists. That covers metaphor nouns (substrate, surface, harness, scaffolding, vector, north star), slogans ("green is not safe"), personified code ("the plan holds it"), and framing labels ("the key insight"). Write "a passing CI run doesn't prove the change is correct".
- **No coined terms.** Use a plain phrase ("several parallel attempts", not "a gauntlet"). If a new term is worth keeping, define it the first time.
- **One name per thing.** Repeat the name instead of varying it, and use the real symbol, file, flag, or command name when there is one.
- **Say what it does, not how it feels.** Give the mechanism, the fact, or the number: "a column rename fails the build", not "types that follow your schema". Cut any sentence that could appear unchanged in another project's docs.
- **Whole sentences.** Be brief by making fewer points, not by dropping articles and verbs or using arrows and private abbreviations. Write "The parser rejects a bad date, exits with code 2, and writes nothing", not "Parser rejects bad date → exit 2, no write". Split a sentence the reader would have to reread.
- **Punctuation.** Em dashes, colons, semicolons, and parentheses are all fine, but don't lean on any of them, and don't use a colon as a dramatic pause ("The fix: delete it").
- **Emphasis.** Bold only what a skimming reader must not miss. A bold lead-in is fine when new detail follows it, not when the line restates it. Don't use all caps or stacked "never" and "always". State the rule once, with its reason when that isn't obvious.
- **Shape.** Don't write "not just X, but Y" or force items into threes. Use sentence case headings, straight quotes, and no decorative emojis.
