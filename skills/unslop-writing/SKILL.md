---
name: unslop-writing
description: >-
  Use when editing human-facing prose, technical docs, READMEs, PR descriptions,
  or drafts to remove AI tells, buzzwords, and robotic cadence in English or
  Chinese (文档去 AI 味、删黑话废话). For restating a chat reply simply (/bro) use
  i-have-adhd-actionable-output; for EN/ZH term consistency use
  consistent-term-translation-polish-guard; for prompt rewriting use
  prompt-polish; for SKILL.md/AGENTS.md use mattpocock-writing-for-agents.
---

# unslop-writing

Edit human-facing prose to remove AI patterns while preserving every fact, number, code identifier, and the intended tone. Match the source language (English, Chinese, or bilingual).

## 0. Fast Path

If the draft is already concrete, direct, and free of AI tells, report that no rewrite is needed instead of making cosmetic swaps.

## 1. Scan & Rewrite Rules

Scan the text against all five categories, then rewrite cleanly in one pass:

### 1. Vocabulary & Abstract Buzzwords

- **English AI vocabulary:** Replace or cut `additionally`, `crucial`, `delve`, `enhance`, `foster`, `landscape`, `pivotal`, `showcase`, `testament`, `underscore`, `vibrant`. Use plain verbs (`use`, not `utilize` or `leverage`; `is` or `has`, not `serves as`, `stands as`, `boasts`, `features`).
- **Abstract metaphor nouns:** Cut `substrate`, `wedge`, `vector`, `nexus`, `primitive`, `surface`, `scaffolding`, `paradigm`, `ratchet`, `north star`, `flywheel` unless naming an actual technical term from the codebase or specification. Use the concrete noun.
- **Chinese AI / corporate buzzwords:** Replace `赋能`, `抓手`, `底座`, `飞轮`, `闭环`, `沉淀`, `拉齐`, `深度剖析`, `值得一提的是`, `毫无疑问`, `综上所述`, `总而言之` with plain verbs and exact technical terms.
- **No figurative filler:** Avoid aphorisms, personified code, and decorative metaphors where a literal phrase is clearer.

### 2. Sentence Rhythm & Structure

- **No trailing `-ing` commentary** that adds no fact (`"highlighting the importance..."`, `"ensuring seamless..."`).
- **No `"not just X, but Y"` / `"不仅 X，而且 Y"`** framing. State the actual point directly.
- **Do not force ideas into threes** when two or four points fit the facts.
- **No fake `"from X to Y"` scales** unless X and Y sit on a real spectrum.
- **One name per concept:** Repeat the same exact noun instead of rotating synonyms for style.
- **One idea per sentence:** Split any sentence the reader must re-read. Write complete sentences with articles and verbs; spell out shorthand arrows in prose.
- **Active voice:** Name the actor unless unknown or irrelevant.

### 3. Formatting & Punctuation Hygiene

- **No dash crutches:** Replace em dashes, en dashes, or hyphens used as mid-sentence dashes (and parentheses stuffed in as dash substitutes) with periods or commas.
- **Colons:** Place a colon only before a list or example, never as a mid-sentence connector.
- **Restrained emphasis:** Do not bold every proper noun or acronym. Delete bold labels that merely restate their sentence (`"**Performance:** Performance improved..."`); keep a bold lead-in only when it adds distinct signal.
- **Clean typography:** Use sentence-case headings, straight quotes, and zero decorative emojis (unless explicitly requested).

### 4. Substance, Attribution & Precision

- **Mechanism or number over vibe:** Say what something does, not how it feels. Delete any sentence that could appear unchanged in another project's docs.
- **Concrete attribution:** Delete vague sources (`"experts believe"`, `"业内普遍认为"`) or name the actual source.
- **Cut verbal padding:** `"in order to"` -> `"to"`; delete `"it is important to note that"`. Cut weak adverbs or replace verb + adverb with a stronger verb and a number.
- **Single hedge maximum:** Use at most one qualifier (`"may"` / `"可能"`) when genuinely uncertain; never stack hedges.

### 5. Zero Chatbot Framing

- Delete praise or agreement openers (`"Great question!"`, `"Certainly!"`).
- Delete generic wrap-up conclusions and sign-off filler (`"I hope this helps!"`, `"Let me know if you need anything else!"`). End on specific facts or next steps.

## Guardrails

- Never alter factual claims, numbers, URLs, quotes, or code snippets.
- Never invent citations, benchmarks, or concrete numbers the source did not supply.
- Preserve required document templates, Markdown tables, or platform contracts.

## Output Contract

- When asked to rewrite or polish text, output the cleaned text directly without preamble.
- Include a brief 2–4 bullet summary of patterns removed **only** when the user asks for an audit, diff explanation, or review.
