# AI vocabulary, tiered by measured excess (tiers reviewed 2026-09-29; contrast update 2026-12-24)

**r** is the 2024 excess ratio in PubMed abstracts: observed frequency divided by the frequency projected from 2021–2022 (Kobak et al. 2025). It is recomputed from the authors' released counts (`berenslab/llm-excess-vocab`, `results/yearly-counts.csv.gz`) with their formula. Read the tiers with four caveats:
- **Era.** These are ChatGPT-era (2024), biomedical abstracts. Computer science has the highest measured LLM use of any field (Liang et al. 2025), and its excess words may differ.
- **Turnover.** Marker words turn over with each model generation, whoever the provider (Lee 2026). "delve" peaked in early 2024 and has fallen since (Geng & Trotta 2025; Thelwall & Kousha 2026).
- **Word forms.** Each form counts separately: "leveraging" 3.08, "leverage" 1.22. An overused word does not make its synonyms overused.
- **Use in context.** A listed word is a candidate, not a verdict. Replace it only when it is vague or inflated where it stands.
- **Generation vs editing.** The 2026 measurements below come from text a model wrote from a paper's Results section, not from a model polishing an author's draft. Editing leaves a different trace (more function-word filler; Shan et al. 2026), so a direction measured on generation may not hold for polishing.

## Tier 1: r ≥ 2 (replace when vague or inflated)

| Word | r | Plain alternative |
|---|---|---|
| delves / delve | 28.0 / 7.9 | examines, investigates |
| underscores / underscore | 13.8 / 6.7 | shows, confirms |
| showcasing / showcases | 10.7 / 3.8 | showing, shows |
| meticulously | 10.4 | carefully, or cut |
| intricate | 7.4 | complex, or name the structure |
| garnered | 5.3 | received, drew |
| realm | 5.0 | field, area |
| emphasizing | 4.7 | stating, or cut the tail |
| fostering | 3.1 | encouraging, supporting |
| leveraging | 3.1 | using |
| pivotal | 3.1 | central, or state what depends on it |
| aligns | 2.9 | matches, agrees with |
| nuanced | 2.7 | name the distinction |
| notably | 2.6 | cut, or say why it stands out |
| highlighting | 2.6 | showing, or cut the tail |
| bolstered | 2.4 | strengthened, supported |
| seamless | 2.2 | say what needs no manual step |
| unveil | 2.2 | present, report |
| interplay | 2.1 | interaction |
| enduring | 2.1 | lasting |
| valuable | 2.0 | useful, or name the use |

Later practitioner lists for the GPT-4o and GPT-5 eras (Wikipedia "Signs of AI writing") name "emphasizing", "highlighting", "showcasing", "enhance" and "align with". The last two are only Tier 2 in the 2024 counts; the lists report them as current. A 2026 working paper (Lee 2026) reports rising markers from current models: "reconfigured", "foundational", "mere", "predominantly". Treat those as provisional.

## Tier 2: 1.25 ≤ r < 2 (flag only together with another hit in the same sentence)

additionally 1.91 (sentence-initial "Additionally" is the case that matters), align 1.89, **leverage** 1.22 in 2024 but 5.8 in 2026 generation, **foster** 1.23 in 2024 but 6.8 in 2026 generation, sentence-initial **"Importantly,"** (see the 2026 update), comprehensive 1.76, enhance 1.76, elucidate 1.65, substantiate 1.59, showcase 1.59, landscape 1.47 (figurative use only), profound 1.35, vibrant 1.35, robust 1.28 (never as a statistical or technical term).

## Not tells in the counts (r < 1.25): leave them unless the author's baseline says otherwise

significant 1.23, utilize 1.22, demonstrate 1.16, furthermore 1.13, importantly 1.05 (mid-sentence), significantly 1.04, amplify 1.04, regarding 1.03, harmonize 1.02, accentuate 0.97, moreover 0.88, thus 0.83, commence 0.82, therefore 0.79.

"significant" does rise in simulated GPT-3.5 revisions of arXiv abstracts (Geng & Trotta 2024). Treat it as a claim-strength question, not a style question: a non-statistical "significantly" belongs to paper-polish's inflated-claim list.

## 2026 update: current-model measurements

deai-mark (github.com/elK-liang/deai-mark, v2.2, September 2026; a third-party benchmark in a GitHub repository, not peer reviewed) compared 879 human biomedical papers (2018 to mid-2022, 17 journals) with abstracts, introductions and discussions that MiniMax M2.7, MiniMax M3 and a GLM-5.3 agent wrote from the same papers' title, keywords and Results. A rule needs a bootstrap 95% CI lower bound of at least 2.0; thresholds were frozen before the AI side was measured. It is generation, biomedical only, and has no GPT, Claude or Gemini data. OpenAI's prompting guide for GPT-6 Astra independently lists "leverage", "foster", "importantly", "it's worth noting" and "genuinely" as slop words for that release (vendor statement, unmeasured).

- **Confirmed:** underscore as a verb (17× in discussions), sentence-initial "Notably," (6.5×), "pave the way" (29×), "open avenues".
- **Raised to Tier 2:** leverage (5.8×), foster (6.8×), sentence-initial "Importantly," (grouped with "Notably," in the 6.5× rule; its own ratio is not reported).
- **Lowered out of Tier 1: crucial.** Human papers use it 3.3–6.7× as often as these models, and "play a (crucial) role" 2–4×. The 2024 excess (2.1) came from real abstracts, where polishing is mixed in, so the two results do not settle the polishing case. Judge "crucial" against the author's baseline and flag it only inside a cluster.
- **Unchanged:** sentence-initial However and Moreover (humans 3–4× more), semicolons (humans 3× more in introductions and discussions), hedges (no difference), "in this study" (humans 2× more).
- **Word lists age:** delve, showcase, meticulous and pivotal are near zero in these 2026 models. Wikipedia's list for the GPT-5 era (mid-2025 on) is only emphasizing, enhance, highlighting and showcasing; on 207,111 astro-ph papers, delve has fallen since mid-2024 while underscore and notably kept rising (Saad & Ting 2026, read via sepia's ledger).
- **Sentence length (evidence for the "Missing short sentences" candidate in SKILL.md):** 2025 aligned models write almost no short sentences in English news leads (1–4% of sentences of 1–15 tokens against 32–33% for humans; Gude et al. 2026, prompt asked for two or three sentences, models incl. GPT-4o); within-text length spread is lower in model text in four studies across two model generations (sepia's ledger); uniformity is the strongest category in avoid-ai-writing's 2022–2024 human-control corpus (lift 11.7×); human ICLR reviewers score papers with more varied sentence length higher, a frozen LLM rater does not (Zheng 2026, reader preference, not a detector feature). No study covers academic prose written or polished by frontier models, and lieflat finds no difference in Chinese on 2026 models.

## December 2026 update: contrasts and the rewriter's own habits

**Contrasts in NLP papers** (arXiv:2610.10092, October 2026; 4,744 ACL 2019 papers against 1,821 ACL-style arXiv papers from January to September 2026). Rates per 1,000 words, raw; the precision is a model's judgment of 50 matches per cell.

| Pattern | 2019 | 2026 | precision 2019 / 2026 |
|---|---|---|---|
| rather than | 0.134 | 0.993 | 100% / 100% |
| X, not Y | 0.049 | 0.201 | 38% / 94% |
| not X but Y | 0.097 | 0.126 | 58% / 84% |
| not only/just/merely X but Y | 0.079 | 0.119 | 100% / 98% |
| instead of | 0.165 | 0.105 | 100% / 98% |

- **Which uses to cut.** Two annotators found 11.5% and 8.3% of the 2026 uses of "rather than" annoying, against 1.6% and 0% in 2019, and seldom agreed on which (κ = 0.18). So most uses stay, and a rate proves nothing about one sentence. Disavowals, where the authors decline a stronger or a weaker claim about their own work, annoyed the first annotator far more often than other uses in all three sets (62% against 8%, 69% against 26%, 52% against 9%) and the second significantly in one of two. None were found in the 2019 samples.
- **Revision adds them.** Papers written from 2019 titles and abstracts, from first draft to the model's revision after a critical review, for ", not Y": Opus 5.5 0.07 to 0.32, Sonnet 5.5 0.10 to 0.31, GPT-6-sol 1.23 to 1.77, Haiku 4.5 0.02 to 0.04. "Rather than" went up for Opus 5.5 and down for GPT-6-sol. This holds for rates: a sentence that swaps one form for the other is the exception. The authors note that disavowals fit a model answering a charge of overclaiming. The setting is a model writing and revising its own paper, not polishing an author's draft.
- **Why no rate gate.** In quiron's blog-post tests a check that removed short denials made rewrites read more like AI to blind model judges (43.6 to 46.4 on a 0–100 scale, 20 titles, p = 0.036), because it also took out ordinary negative sentences of the author's.

**What a model rewriter does** (quiron, November 2026; blog posts and video scripts, model judges, no academic prose). These are directions to check in step 6, not rates for papers.
- Ten human-written English captions came back shorter and more even (18.9 to 15.3 words a sentence, coefficient of variation 0.61 to 0.54) and read more like AI (7.8 to 14.2). This is why text the author wrote comes back unchanged.
- The author's notes did more than any style rule: with them, blog rewrites went from 67.0 to 15.0 for one judge and from 81.7 to 50.0 for the other. The notes were extracted from the finished human posts, so this is an upper bound. They also bring in facts the draft lacks, which step 5 forbids here, so this skill does not use notes; new content comes from the author.
- Lexical diversity is higher in model text than in human text in blog posts, stories, commit messages, READMEs, emails and scripts. Repeating the plain word is human: in a 2026-11 test on student essays, a low-diversity rule fired on 15 of 301 English learners' essays and 2 of 301 matched ones (avoid-ai-writing). A synonym brought in for variety goes the wrong way.
- Lists of three run at about three times the human rate in scripts (6.2 against 2.1 per 1,000 words in English, 5.6 against 2.2 in Spanish). Papers list three real things all the time, so only the repeated or generalizing third item is a finding.
- Participial clauses show no clear direction in the November 2026 blog and script data. The 2–5× figure in SKILL.md is from 2024 models.

**Sentence length, counter-evidence** to the short-sentence candidate: in the same data current models write shorter sentences than people (blog posts, held-out AUC 0.84; scripts 0.88–0.94), and three sets of rules on the shape of a script, two of them lengthening its sentences, did not make rewrites read more human.

**Watch list** (named by practitioners or vendors, not measured on papers; never a finding on its own):
- a method section written as a work log, with checks that changed nothing ("a sanity check confirmed …"); keep a check the reader needs to trust or reproduce a result;
- a coined label used once and never defined (also in OpenAI's GPT-6 Astra guidance);
- a mannered metaphor where a literal phrase exists (Anthropic's note on Fable 5.1);
- "real" and "actual" as emphasis ("the real bottleneck"): in 15% of held-out human blog posts and 43–50% of posts by three current Claude models (quiron).

## Practitioner-only: too rare in abstracts to measure

tapestry, testament, boasts, garner, quietly, "stands as a testament", "in the heart of", "rich tapestry". These appear in practitioner lists from 2023–mid-2024, the GPT-4 era (Wikipedia "Signs of AI writing"). Replace them when they appear, but do not expect them in current model output.

Figurative gating ("gates access to", "gated behind") is a practitioner flag too. Gating mechanisms, gated units, MoE gates, and quantum gate operations are technical terms; keep them.

## Sources

- Kobak, González-Márquez, Horvát, Lause, "Delving into LLM-assisted writing in biomedical publications through excess vocabulary," Science Advances, 2025.
- Geng, Trotta, "Is ChatGPT transforming academics' writing style?" arXiv:2404.08627, 2024; "Human-LLM coevolution: evidence from academic writing," Findings of ACL, 2025.
- Liang et al., "Quantifying large language model usage in scientific papers," Nature Human Behaviour, 2025.
- Thelwall, Kousha, "Have LLM-associated terms increased in article full texts in all fields?" arXiv:2604.07565, 2026.
- Lee, "An LLM-associated register shift in Korean journal abstracts," arXiv:2609.07447, 2026 (working paper).
- Wikipedia, "Wikipedia:Signs of AI writing," revision of September 2026 (practitioner source; era lists and Historical indicators).
- elK-liang/deai-mark v2.2 (2026-09), third-party benchmark, not peer reviewed: SKILL.md, PROTOCOL.md, results/VALIDATION.md; paired biomedical corpus, generation by MiniMax M2.7/M3 and GLM-5.3.
- OpenAI, "Prompting guidance for GPT-6 Astra" (vendor guidance), quoted verbatim in Nanako0129/sepia `skills/sepia/references/model-fingerprints.md`.
- Shan, Lee, Hao, "AI Writers Have a Consistent Stylometric Footprint, but AI Editors Do Not," arXiv:2608.27855, 2026; Saad & Ting 2026 (astro-ph); both read through sepia's `research/sources.md`, not in the original.
- Evidence for the grammar and punctuation entries in SKILL.md:
  - Reinhart et al., "Do LLMs write like humans? Variation in grammatical and rhetorical styles," arXiv:2410.16107 (PNAS 2025). Participial clauses 2–5×, nominalizations 1.5–2×; agentless passive in GPT-4o about half the human rate. Its human corpus spans several genres, academic among them.
  - Czuma, "Em-ergence of the em-dash," arXiv:2606.29540, 2026. Freeburg, "The Last Fingerprint," arXiv:2603.27006, 2026.
  - Miletić, Falk, "What are LLMs doing to scientific communication?" arXiv:2605.19936, 2026. Humans use more brackets and conjunctions.
  - Peters, Chin-Yee, "Generalization bias in large language model summarization of scientific research," Royal Society Open Science, 2025.
  - Russell, Karpinska, Iyyer, "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text," ACL, 2025.
  - Liang et al., "GPT detectors are biased against non-native English writers," Patterns, 2023. Saha, Feizi, "Almost AI, almost human: the challenge of detecting AI-polished writing," Findings of ACL, 2025.
- Evidence for the scope lines in SKILL.md (added 2026-09-29):
  - Russell et al., StoryScope, arXiv:2604.03136, 2026: discourse features separate AI from human fiction (61,608 stories); the theme-explicitness excess behind "paragraph-closing interpretations" is measured on fiction only.
  - Daguilar0123/ai-writing-skill-field-guide, `docs/BLIND-TEST.md` (2026-07): blader/humanizer v2.9.1 on 16 genuine paragraphs changed a median 8–9% of tokens; Claude judges (sonnet and opus seats) picked the humanized version 83.3% cold and 76.7% with a writing sample (n=30 each; pooled with the haiku seat, 62.2% and 51.1%), keying on removed author habits.
  - MohamedAbdallah-14/unslop README (2026-09): deterministic surface rewriting moved the TMR detector score by 0.0–0.2 percentage points.
- Evidence for the December 2026 update (read 2026-12-24):
  - Zamaraeva, Gude, Santos-Ríos, Gómez-Rodríguez, "I would rather quit NLP than read another paper like this: The rise of antithesis in NLP papers," arXiv:2610.10092, 2026; patterns and data in github.com/olzama/rather-than-public. The script's `contrast` count follows its four pattern definitions.
  - github.com/illien-dev/quiron, `references/numbers.md` (2026-12), third-party benchmark, not peer reviewed: blog posts, stories, work texts and video scripts, no academic prose; judges are Claude and GPT models.
  - github.com/conorbronsdon/avoid-ai-writing, `evals/l2-persuade/2026-11-29` and `evals/fp-by-rule/2026-11-29` (third-party): in the second, em dashes were commoner in the human texts and transitions did not separate the classes, on an older mixed corpus.
- The full evidence table and the revision rationale are in `~/huicheng/deai-research-2026-09/`: `proposal.md`, `corpus.md`, and the 2026-09-29 GitHub survey `github-survey.md`.
