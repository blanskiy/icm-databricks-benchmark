# Addendum A: context scale (added after lock)

Question: when the reference is large, does ICM's routing pay off against putting everything
in one prompt, and against RAG? The locked reference is about 1k tokens, so the locked test
could not show this. Setup and protocol entry: `addendum/scale/` and docs/protocol.md,
"Addendum A". The locked arms and results are unchanged.

## Setup

**Reference** (`addendum/scale/reference/`, built by `build_reference.py`):
- metrics.md, rules.md and schema.md, copied verbatim from the locked reference;
- 16 non-conflicting topic files: KPI catalogs by domain, column dictionary, glossary, data
  quality, access policy, reporting calendar, report catalog, geography, lineage, ownership, FAQ;
- an index.md.

The full system prompt measures **about 57k tokens** with the Claude tokenizer. My chars/4
estimate said 36k, so the reference ended up larger than the 40k asked for.

**Arms** (all on `dev_blanskiy_icm-claude-sonnet-5-5`, same tool, limits and grading as the
locked arms):

| Arm | Context per question |
| --- | --- |
| mono_scale | All 20 files in the system prompt, with Anthropic prompt caching (`cache_control` on the system block). The endpoint passes caching through: verified with the cache-read usage fields. |
| rag_scale | The locked hybrid retrieval: top 8 by embedding, plus chunks named in the question, plus one metric hop. Runs over 179 chunks of all files. |
| icm_scale | Routing. 01_plan reads AGENTS.md + index.md and names at most 3 files. 02_build loads those files plus rules.md and schema.md. 03_review loads rules.md plus the named files. Contracts: `addendum/scale/icm/`. |

Runs:
- Dev, 15 questions × 1 (a crash check only, no changes needed): mono 15/15, rag 10/15, icm 15/15.
- Test, 40 questions × 2 repeats per arm.

## Results (test, 80 answers per arm)

| Arm | Accuracy | Consistency | Avg prompt tokens | of which cached | Avg completion | Calls | $/correct, cached as run | $/correct, no caching | Avg s | p95 s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mono_scale | **100%** (80/80) | 100% | 115,062 | 113,617 | 752 | 2.0 | **$0.0221** | $0.2376 | 5.8 | 8.7 |
| rag_scale | 76.2% (61/80) | 97% | 6,457 | 0 | 770 | 2.1 | $0.0270 | $0.0270 | 6.4 | 10.0 |
| icm_scale | **100%** (80/80) | 100% | 15,284 | 0 | 1,787 | 4.0 | $0.0484 | **$0.0484** | 17.9 | 20.3 |

Notes on the columns:
- Prices are Claude Sonnet 5.5 list prices per million tokens: input $2, output $10, cache
  read $0.10, cache write $2.50.
- "No caching" prices every prompt token at the input rate.
- Prompt tokens are summed over all calls of a question. mono makes 2 calls of about 57k each.

Locked test, for comparison (1k-token reference): mono $0.0171, icm $0.0381 per correct
answer, both at 100%.

Claude spend for Addendum A was about $7.50 (dev, test and smoke tests), under the $20 cap.
Raw rows: `results/raw/scale-*-test-*.jsonl`.

## What it shows

1. **Routing works, and it keeps quality.**
   - icm_scale stayed at 100% with a 57k reference, while loading only about 15k prompt
     tokens per question across its 4 calls.
   - 01_plan chose 1 file 55 times and 2 files 25 times. It chose metrics.md in 76 of 80 cases,
     plus a KPI or dictionary file when the question touched one.
   - Without caching, routing is **4.9 times cheaper than mono** ($0.048 against $0.238 per
     correct answer). This is the effect Jake describes: the model reads only the files the
     task needs.

2. **With prompt caching, mono is cheaper still.**
   - mono's 57k prefix is identical on every call, so about 99% of its prompt tokens were
     cache reads at 1/20 of the input price. That brought it to $0.022 per correct answer:
     2.2 times cheaper than icm, and the fastest arm (5.8 s).
   - Caching needs steady traffic: the cache expires after 5 minutes idle. Its first call
     costs $0.15 for the cache write.
   - Very large references hit context limits that caching does not solve. This one fits
     easily.
   - icm's stage prompts change per question, so caching does little for them. The stable
     contract text is too small to cache.

3. **RAG breaks at scale.**
   - rag dropped from 95% on the locked 1k reference to 76%.
   - 14 of its 19 misses used a calendar year instead of the fiscal year: the fiscal-year rule
     lost out in retrieval to the many other chunks that also talk about years, periods and
     calendars.
   - It was cheapest per question, but not per correct answer.

4. **Speed:** icm stays about 3 times slower than mono (4 sequential calls against 2), the
   same as in the locked test.

## Answer to "is ICM cheaper because of routing?"

Yes, against the common uncached pattern. Routing cut cost by 4.9 times at 57k tokens
without losing accuracy, while RAG, the usual way to shrink context, lost about a quarter of
its answers.

No, against a well-cached single prompt. At this size, caching gives mono 100% accuracy at
less than half icm's cost.

ICM's lasting advantages here are quality that holds as the reference grows, and context that
stays bounded (about 15k tokens no matter how large the reference gets). Mono's context grows
with the reference. Its cost advantage depends on caching staying warm and on the reference
fitting in the context window.

## Caveats

- One model (Claude Sonnet 5.5), one reference, 40 questions × 2.
- The extra files do not conflict with the rules. A reference with stale or contradictory
  documents would likely hurt mono more than icm, but this test does not measure that.
- mono ran with caching; its uncached figure is computed from the same token counts.
