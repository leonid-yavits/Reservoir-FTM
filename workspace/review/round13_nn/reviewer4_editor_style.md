# Reviewer 4: Action editor desk screen and style review (Neural Networks)

## SUMMARY
1. Scope fit: possible, in the Learning Systems section, but only if the paper reads as a reservoir computing readout study. Tsetlin machines are not neural networks, and the current framing (title "Memory Efficient", intro on edge devices, memory metric section) reads as an embedded systems paper.
2. Desk rejection probability as submitted: about 50% (40% to 60%). With the three framing changes: about 25% to 30%.
3. Main triggers: systems framing; near chance accuracy on CUB birds (3.6%) and Oxford-IIIT Pet (11.6%) and low accuracy on several others, with trained CNNs declared "outside the scope"; novelty seen as a combination of existing parts; "interpretable" claimed but never shown; memory advantage over logistic regression disappears at 8 bit (LogRegR smaller on 19 of 20).
4. Top 3 changes: (A) retitle and reframe around one learning question (can a logic learner replace the linear reservoir readout, and what does it gain), memory secondary, Table 1/Table 7 to supplementary; (B) move CUB birds and Oxford-IIIT Pet to the supplementary, add a labeled trained reference row, restate the fixed extractor design positively; (C) add a short learning analysis (clause examples mapped to reservoir filters, accuracy versus F and q, link to random features theory).
5. First 200 words: abstract partially sells a learning contribution (parity result buried at word 160, ends on MCU memory). Introduction does not (first 200 words are about edge hardware; no research question). Contributions: one method bullet plus three evaluation bullets.
6. Style rules: no mid-sentence dashes, no "pp", no positioning phrases. Violations: limiting/self excusing sentences in Sec. 5.2, 6.1, 6.3, 6.5; meta sentence "The abstract and the conclusion use this count"; heavy repetition; 10 model acronyms; citation list paragraphs (TM hardware, deep reservoirs); some noun stacks ("two one sided test").
7. Cover letter: fits NN and names the right section. Move the scope sentence to the top, replace the abstract repeat with gap and question, fix "stores no weights", drop the 128 KB bullet.
8. Ten concrete rewrites are listed at the end of the log.

## Log (incremental)

### Step 1. Files read
- paper.txt (12,775 words incl. tables and figure residue), cover_letter.tex (327 words).
- Read lines 1 to 1189 (abstract through Sec. 6.3, Tables 1 to 7). Rest pending.

### Abstract (first pass)
- First 2 sentences are reservoir computing framing. Good for NN. But sentence 2 ("A logic based readout keeps the trained part of the classifier compact and simple.") is an assertion without a motivation for the learning community (why logic? interpretability, no multiplications).
- The learning contribution (logic readout of random features; matches a trained linear readout) appears only at word ~160 ("Its accuracy matches that of a logistic regression readout"). This is the strongest learning systems message and it is buried.
- "7.6% on average" vs FPTM on pixels: fine, uses %.
- Last sentence ("model memory ... fits within 128 KB on 13 of the 20 datasets") is a hardware/edge message. For NN it frames the paper as an embedded systems paper and invites "7 of 20 do not fit" reading.
- Title: "Memory Efficient Image Classification" positions the work as an efficiency/systems paper. Risky for NN.

### Introduction (first pass)
- Para 1 opens with edge devices, sensors, satellites, memory and energy limits, BNNs, optical front ends. Entirely a systems motivation. The NN editor reads "edge hardware" in the first 3 sentences.
- "Such a front end cannot be retrained after fabrication." Hardware argument; the learning argument (why a fixed random map plus a logic readout is interesting) is never stated as a question.
- No explicit research question / hypothesis (e.g., "Can a propositional logic learner serve as a reservoir readout, and what does it gain or lose against a linear readout?").
- Contributions: 4 bullets. Bullets 2 to 4 are evaluation, memory metric, statistics. Only bullet 1 is a method contribution. An editor sees "one method, three evaluation bullets".
- "588 bytes of reservoir bits enter the readout, against 3072 bytes of 8 bit pixels" is a nice compactness statement but in intro it again reads as systems.

### Step 2. Rest of paper read (Sec. 6.3 to end, references). Supplementary headings checked.

### Journal scope (generic public web check)
- Neural Networks (INNS/ENNS/JNNS journal) states it welcomes submissions across the full range of neural networks research, from brain modeling and learning algorithms to engineering applications. Sections: Cognitive Science, Neuroscience, Learning Systems, Mathematical and Computational Analysis, Engineering and Applications. Source: inns.org/nn-journal.
- Fit: Learning Systems is the right section. Reservoir computing is core NN territory (the paper cites NN papers [23], [80], [84], [96], [129]). Tsetlin machines are NOT neural networks. The paper fits only if it is framed as a learning systems contribution (a new readout for reservoir computing, random features, learning automata). Framed as edge/memory/hardware, it reads as an Engineering and Applications or embedded systems paper and is at risk.

### VERDICT 1: Desk screening
Desk rejection triggers an action editor would see in the first 2 minutes:
1. Framing (HIGH risk). Title "Memory Efficient Image Classification", intro para 1 on edge devices, sensors, satellites, BNNs, optical front ends, contribution 3 on a memory metric, a full section (Sec. 4) and a table (Table 1) on storage formats, MCU memory sizes, optics outlook. The editor reads a systems paper about a non neural classifier.
2. Absolute accuracy (HIGH risk). Oxford-IIIT Pet 11.6%, CUB birds 3.6%, FER-2013 43%, Pavement 51%, Carbon defects 56% (3 classes), Animals 58%. Mean 71%. Any trained CNN exceeds these numbers by a wide margin. Sec. 5.2 states that trained feature extractors are "outside the scope of this comparison". The editor reads this as avoiding the obvious baseline.
3. Novelty (MEDIUM risk). All three parts exist: random conv features (Jarrett 2009, Saxe 2011, ROCKET), thermometer code, FPTM "without modification". The new element is the combination and the quartile booleanization. Without a learning insight (why it works, what the clauses learn), the editor may call it incremental.
4. Central accuracy claim is parity with logistic regression on the same bits (0.24% mean difference, TOST). Positive in a learning sense only if the paper says what the logic readout gains (no multiplications, no real valued weights, sparse clauses, interpretable rules). Interpretability is asserted in the abstract ("sparse and interpretable") but never shown in the paper or the supplementary. A NN reviewer will flag this.
5. Memory claim against the linear readout is weak: at 8 bit parameters LogRegR (55 KB) is smaller than RvFTM on 19 of 20 datasets (Sec. 6.3). The title promises memory efficiency, but the memory advantage holds only against other TMs.
6. Length: about 23 pages main text, 136 references, 9 tables, 4 figures. Acceptable for NN. Related work is too long for a Learning Systems reader (TM hardware paragraph with about 20 hardware references; 19 references from one reservoir computing group in Sec. 2.2, which may look like citation skew).
7. Single author, 20 datasets, fixed hyperparameters, code released, nonparametric statistics: these are strengths.

Probability of desk rejection, as is: about 50% (range 40% to 60%). With the three framing changes below: about 25% to 30%.

Top 3 framing changes:
A. Retitle and reframe as a reservoir computing readout study. Example title: "Tsetlin Machine Readouts for Random Convolutional Reservoirs" or "A Propositional Logic Readout for Random Convolutional Reservoirs in Image Classification". State one research question in the abstract and intro: can a learning automata based logic learner replace the linear readout of a reservoir, and what does it gain? Move memory to a secondary result. Move Table 1, the storage format details and Table 7 to the supplementary.
B. Fix the accuracy picture. Either drop CUB birds and Oxford-IIIT Pet (fine grained at 32 x 32 tells nothing about the readout) or move them to the supplementary as a stress test. Add one reference row, a small trained CNN or a trained BNN of comparable memory, on a few datasets, labeled as a reference with a trained feature extractor. Replace "outside the scope" with a positive statement of the controlled design (all compared models share a fixed feature extractor, which isolates the readout).
C. Add one learning analysis section (2 to 3 pages, taken from the space freed in A). Candidates: (i) show learned clauses mapped back to reservoir filters and image regions (makes the interpretability claim concrete); (ii) accuracy versus reservoir width F and thermometer resolution q (a scaling law the learning community expects for random features); (iii) link to random features theory (Rahimi and Recht, Saxe et al.) to explain why random pooled tanh features suit conjunctive clauses.

### VERDICT 2: Abstract, introduction, contributions (first 200 words)
- Abstract: the learning framing starts well (sentence 1, reservoir readout). Sentence 2 is an unsupported assertion. The gap is never stated as a gap. The method appears at word 70. The key learning result (parity with a trained linear readout) appears at word 160, after the TM baseline counts. The last sentence ends on a hardware/MCU message. Verdict: partially sells a learning systems contribution; the order and the final sentence weaken it.
- Introduction: the first 200 words are about edge devices, memory and energy limits, BNNs, optical front ends, and TM hardware. "Reservoir" first appears at about word 150. No research question. Verdict: does NOT sell a learning systems contribution in the first 200 words. Reorder: reservoir readouts first, TMs as logic learners second, the question third, the edge motivation in one sentence.
- Contributions: one method bullet, then evaluation, memory metric and statistics bullets. Statistics are not a contribution. Rewrite as: (1) method (logic readout, per state quartile thermometer code, one fixed reservoir for all tasks); (2) finding: a fixed random reservoir improves all three TM types; (3) finding: the FPTM readout is statistically equivalent to logistic regression on the same bits, with no multiplications and sparse clauses; (4) sparse format memory comparison of TMs (secondary).

### VERDICT 3: Readability and style rule audit
Note: missing "fi/ffi" ligatures (e.g., "classication", "Ecient") are pdftotext artifacts, not manuscript errors. Not flagged.

Mid-sentence dashes: none found. "pp"/"percentage points": none (only "pp." in references). "%" used throughout, with "Accuracy differences are absolute differences, in %" defined in Sec. 5.4. Compliant.
Positioning phrases ("closest to", "following", "building on"): none. Compliant.
Judgmental comments on prior work: none explicit. One borderline passage, Sec. 6.5 (lines 1301 to 1304): "They evaluate clauses on image patches, combine TMs..., use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs." It reads as discounting the prior results and as self excusing. Rewrite below.

Limiting, apologetic or volunteered drawback language (author rule), with advice:
- Sec. 5.2 line 548: "Classifiers with trained convolutional feature extractors are outside the scope of this comparison." Limiting, and a desk rejection trigger. Replace with the controlled design statement (rewrite 7).
- Sec. 6.1 line 993: "The abstract and the conclusion use this count." Meta, defensive. Delete.
- Sec. 6.1 line 1041 to 1043: "On Oxford-IIIT Pet and CUB birds, ..., all nine models stay below 15% accuracy." Draws attention to failure. Resolved by moving these datasets (framing change B).
- Sec. 6.3 lines 1139 to 1141: "LogRegR then needs 55 KB and is smaller than RvFTM on 19 datasets". This is a result, not a limitation; do not hide it while the title claims memory efficiency. Resolve by moving Table 7 to the supplementary and dropping "Memory Efficient" from the title, so the claim and the data agree.
- Sec. 6.3 lines 1150 to 1152: "The software reservoir pass ... dominates the inference time of an all digital implementation." Rephrase positively: "A front end reservoir removes 0.19 to 0.39 ms per image from the digital processor."
- Sec. 5.1 lines 525 to 527 (GTSRB and Fruits-360 validation from the same tracks/sequences): a protocol disclosure. Keep it, but move it to Supplementary S1. It does not affect test integrity.
- Sec. 6.2 line 1088: "The mean difference is 0.4% in favor of LogRegR". Keep (statistical honesty), but merge into one sentence with the equivalence result.
Integrity note: none of these results should be deleted from the tables. Rephrase or relocate only.

Readability problems:
1. Too many model names: FPTM, RvFTM, RvFTM-H, RvFTMV, TM, TMR, CoTM, CoTMR, RidgeS, LogRegR (10). Drop RvFTMV (it is a validation based selection and adds a fourth FPTM label). Consider reporting RvFTM as the method and RvFTM-H as a variant in one column group.
2. Sec. 6.1 count juggling (lines 989 to 996): "most accurate on 13", "of the seven TMs on 19", "CoTMR exceeds RvFTM by 0.18%", "with 15 epoch results ... 17 and ties on 2". Readers cannot follow which count is final. Give one count, once, with the 15 epoch CoTMR stated in the protocol.
3. Repetition: "only the (logic/FPTM/digital) readout is trained" appears 6 times; "17 datasets and ties on 2" appears 5 times in the body plus abstract; "one reservoir configuration serves all 20 datasets" appears 5 times; "588 bytes ... against 3072 bytes" appears twice (intro and outlook). Keep each once in the body plus abstract and conclusion.
4. Related work as citation lists. Sec. 2.1 has about 30 sentences of the form "X does Y [n]". The TM hardware paragraph (lines 158 to 180, about 20 references) is off topic for Learning Systems. Cut it to two sentences. Sec. 2.2 lines 216 to 225 list deep, graph, tree, federated and hardware reservoirs (19 references, mostly one group). Cut to one sentence with 3 to 4 references.
5. Sec. 4 (Model memory) plus Table 1 (seven storage formulas) is long for this venue. Keep one paragraph and move the formulas to the supplementary.
6. Noun stacks and unhyphenated compound adjectives that cause garden path reading: "two one sided test" (line 1037, reads as "two tests"; write "the two one sided tests (TOST) procedure" or "an equivalence test (TOST)"), "Clause size constrained TMs" (lines 153, 390), "all or nothing clause evaluation" (line 192), "non overlapping" (write "nonoverlapping"), "multiply accumulate operations" (write "MAC operations"), "Hybrid optical electronic networks" (line 259). Most other unhyphenated compounds ("real valued", "logic based", "fine grained") read fine.
7. Figurative or vague wording: "Image classification moves from data centers to edge devices" (line 49); "The reservoir also lifts the other TMs" (line 1005, write "improves"); "The reservoir gives the clauses pooled local features" (line 74).
8. Interpretability claim (abstract line 17, intro line 59) is not demonstrated anywhere. Either add a clause example figure or remove "interpretable" from the abstract and keep it as a cited property of TMs.
9. Self citations ([31], [48], [63], [69] from the author's group) in the TM paragraph are fine in number, but [63] sits in the hardware list that should be cut. Keep [63] only if the hardware sentence remains.

### VERDICT 4: Cover letter
Strengths: names the Learning Systems section; short; states originality, funding, competing interests, code availability; the sentence "connects two learning paradigms within the scope of the journal: reservoir computing and learning automata" is the best scope argument in the whole submission.
Problems:
1. The scope argument sits in paragraph 4. Move it to paragraph 1, right after the submission sentence.
2. Paragraph 2 repeats the abstract almost word for word. Replace it with the gap and the question (linear readouts dominate reservoir computing; can a logic learner replace them, and what does it gain).
3. Bullet 1 ("RvFTM is evaluated on 20 datasets") is a protocol, not a result. Merge it into bullet 2.
4. Bullet 3 "its readout stores no weights" is imprecise. The readout stores literal indices. Write "no real valued weights and no multiplications", and state the equivalence test result.
5. Bullet 4 (128 KB on 13 of 20) invites "7 of 20 do not fit" and is a systems message. Replace with the sparse format comparison against TMs on the same bits (1.3x and 1.5x), or drop it.
6. Add one sentence that ties the work to reservoir computing research in Neural Networks (the manuscript cites NN papers on physical reservoirs, deep echo state networks and hardware friendly reservoirs). State the relation plainly, without "building on".
7. If the title changes, update it in the letter.
Suggested replacement for paragraphs 2 to 4:
"Reservoir computing trains only the readout of a fixed random system, and this readout is almost always a linear model with real valued weights. The manuscript asks whether a learning automata based logic learner can serve as this readout. It presents the Reservoir Fuzzy-Pattern Tsetlin Machine (RvFTM). A fixed random convolutional reservoir maps each image to features, a thermometer code converts them to bits, and a Fuzzy-Pattern Tsetlin Machine learns conjunctive clauses over the bits. One reservoir configuration serves all 20 evaluated datasets.
The main results are as follows.
- On the same reservoir bits, the logic readout is statistically equivalent in accuracy to logistic regression (2% equivalence margin), with no multiplications and no real valued weights.
- Across 20 public image datasets, and compared with five baseline Tsetlin machines on the same pixel and reservoir encodings, RvFTM is the most accurate on 17 datasets and ties on 2.
- A fixed random reservoir improves the accuracy of all three Tsetlin machine types, by 5.2% to 7.6% on average.
The work joins two learning paradigms within the Learning Systems scope of the journal, reservoir computing and learning automata, and relates to reservoir computing research published in Neural Networks."
(Check: the second bullet keeps the abstract wording exactly. The 5.2% to 7.6% range is TMR vs TM 5.2%, CoTMR vs CoTM 6.8%, RvFTM vs FPTM 7.6%, all from Sec. 6.1.)

### Top 10 sentence rewrites
1. Title. Current: "Reservoir Fuzzy-Pattern Tsetlin Machine for Memory Efficient Image Classification". Proposed: "Reservoir Fuzzy-Pattern Tsetlin Machine: A Propositional Logic Readout for Random Convolutional Reservoirs".
2. Abstract, sentence 2 (line 14). Current: "A logic based readout keeps the trained part of the classifier compact and simple." Proposed: "This paper asks whether a propositional logic learner can replace this linear readout. Such a readout needs no multiplications and no real valued weights."
3. Abstract, parity result (line 29), moved directly after the method description. Current: "Its accuracy matches that of a logistic regression readout of the same reservoir bits." Proposed: "On the same reservoir bits, the logic readout is statistically equivalent in accuracy to a trained logistic regression readout, within a 2% margin."
4. Abstract, last sentence (lines 30 to 31). Current: "Its model memory, including the reservoir, fits within 128 KB on 13 of the 20 datasets." Proposed: "On the same reservoir bits and in the same sparse storage format, the vanilla and coalesced Tsetlin machines need 1.3x and 1.5x the model memory of RvFTM." (Values from Sec. 6.4.)
5. Introduction, sentence 1 (line 49). Current: "Image classification moves from data centers to edge devices such as sensors, cameras and satellites." Proposed opening: "Reservoir computing trains only the readout of a fixed random system [20-22]. This readout is almost always a linear model with real valued weights." Move the edge device motivation to one later sentence: "Edge platforms such as sensors and satellites limit the memory and energy of the classifier [1]."
6. Introduction, gap (lines 67 to 69). Current: "TMs for images evaluate clauses on booleanized pixels or on task specific image transforms. Reservoir computers read out real valued states with trained linear weights." Proposed: "Tsetlin machines for images learn clauses over booleanized pixels or over hand designed image transforms [15-18]. Reservoir computers read out their states with trained linear weights. This paper trains a Tsetlin machine as the readout of a fixed random reservoir." (Avoid any "first" claim unless verified.)
7. Sec. 5.2 (lines 547 to 549). Current: "We compare classifiers whose feature extractor is fixed and untrained, or absent. Classifiers with trained convolutional feature extractors are outside the scope of this comparison." Proposed: "All compared classifiers use a fixed, untrained feature extractor or none. This design isolates the effect of the readout."
8. Sec. 6.1 (lines 989 to 993). Current: "...the most accurate of the seven TMs on 19 datasets. On Malaria cells, CoTMR exceeds RvFTM by 0.18%. Section 6.4 trains CoTMR for 15 epochs on 10 of the datasets. With these results in place of the 5 epoch results, RvFTM or RvFTM-H is the most accurate TM on 17 datasets and ties on 2. The abstract and the conclusion use this count." Proposed: "RvFTM or RvFTM-H is the most accurate of all nine models on 13 datasets. Among the seven TMs, with CoTMR trained for 15 epochs where Section 6.4 reports it, RvFTM or RvFTM-H is the most accurate on 17 datasets and ties on 2."
9. Sec. 6.5 (lines 1300 to 1305). Current: "The other published TM results exceed RvFTM by 1.2% to 4.7%. They evaluate clauses on image patches, combine TMs that operate on image transforms, use up to 8000 clauses per class, or booleanize the image with edge detection kernels. The FPTM results train for 1000 epochs." Proposed: "The other published TM results range from 91.18% to 94.68%, with the settings listed in Table 9. RvFTM reaches 90.02% with 15 training epochs, no augmentation and one reservoir shared by all 20 datasets."
10. Sec. 6.6 (lines 1340 to 1341). Current: "Second, among the readouts of the same reservoir, the FPTM matches logistic regression in accuracy with a logic based model that stores no weights." Proposed: "Second, on the same reservoir bits, the FPTM readout reaches the accuracy of logistic regression. It uses sparse conjunctive clauses, with no multiplications and no real valued weights."
Additional (contributions list): replace bullet 4 (statistics) by the finding "A fixed random reservoir improves the accuracy of the vanilla, coalesced and fuzzy pattern TMs by 5.2%, 6.8% and 7.6% on average", and fold the statistics into the evaluation bullet.
