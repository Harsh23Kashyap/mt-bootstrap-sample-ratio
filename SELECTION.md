# Paper selection

Quick depth (speed first). Shortlist of 2; the first candidate passed the gate, so the second was not gated.

<!-- slopscan-ignore: ai-vocab (verbatim paper title) -->
## Candidate 1: compare-mt: A Tool for Holistic Comparison of Language Generation Systems
- Venue and year: NAACL 2019 System Demonstrations; arXiv 1903.07926v2 (19 Sep 2019) is the "Updated and longer version of NAACL 2019 Demo Paper".
- Authors: Graham Neubig (first author), Zi-Yi Dou, Junjie Hu, Paul Michel, Danish Pruthi, Xinyi Wang, John Wieting. Affiliation on the paper: Language Technologies Institute, Carnegie Mellon University, for all seven.
- Open access: https://arxiv.org/abs/1903.07926v2
- Code: https://github.com/neulab/compare-mt at commit fad7ea764f78833d847fe520339ac9605a959ae4; LICENSE read: BSD 3-Clause style, "Copyright 2019 Graham Neubig". PyPI package compare-mt 0.2.10, license field "BSD 3-Clause".
- Data: the paper's example (PBMT vs NMT Slovak-English, from Neubig and Hu 2018) ships in the repository under example/: ted.ref.eng, ted.sys1.eng, ted.sys2.eng (2,445 lines each), ted.train.eng (61,470 lines), POS tag files. The repository has no separate data license; it is TED talk text, and TED's own terms were not checked at this stage. Use is local evaluation only; no data is redistributed in public files.

### Feasibility gate (candidate 1)
- Authorship: pass (first author, CMU LTI).
- Access: pass (arXiv PDF, 11 pages).
- Artifact: pass (pure Python, pip install compare-mt; dependencies nltk, numpy, matplotlib, absl-py, sacrebleu).
- Data: pass (released system outputs and references in the repository, 16 MB).
- Compute fit: pass. The primary experiment re-scores released outputs: corpus BLEU, RIBES and length ratio with 1,000 paired bootstrap samples over 2,445 sentences, plus word F-measure by training frequency. No model training or LLM generation. Estimate, not measured: under 5 minutes per run on a CPU laptop, so the run plus its clean rerun fits well inside 30 minutes.
- Scale: full scale. The whole released test set runs; no downscaling needed.
- Not a compile-from-source toolchain and not a wall-clock timing study.

### Substance scores (candidate 1, judgment)
- Scientific value: 17 of 30 (a tool paper; the reproducible result is Table 1 and Fig. 2 on one language pair)
- Centrality: 23 of 25 (first-author paper in his MT evaluation line of work)
- Headroom: 15 of 20 (the bootstrap code has no default seed, a fixed sample ratio of 0.5, and a tie counter that, as read at the commit above, also increments when system 1 wins; all checkable on CPU)
- Scale invariance: 15 of 15 (runs at the paper's own scale)
- Application and fit: 9 of 10 (pip tool, released outputs, matches the field hint of re-scoring released system outputs)
- Total: 79 of 100

## Candidate 2: ExplainaBoard: An Explainable Leaderboard for NLP (ACL 2021 System Demonstrations)
- Not gated. Candidate 1 passed first, and the card says to take the first that passes. No authorship, license or feasibility claim is made for it here.

## Chosen paper
<!-- slopscan-ignore: ai-vocab (verbatim paper title) -->
Chosen paper: compare-mt: A Tool for Holistic Comparison of Language Generation Systems (arXiv 1903.07926v2).
Why: it passed every gate item at full scale with pip code and released outputs, its primary result (Table 1 aggregate scores with bootstrap intervals and Fig. 2 frequency-bucketed word F-measure) is a pure re-scoring task with no generation, and it is a first-author paper by the professor.
