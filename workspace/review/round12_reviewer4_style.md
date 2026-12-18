# Round 12, Reviewer 4: Style and Readability Review

Manuscript: /home/claude/rvftm/paper/anon/main_anon.pdf (CONFIDENTIAL, local review only)

## Findings (logged incrementally)

### F1 (major) Introduction, para 1 to 3: the problem statement and the motivation for a fixed front end are split and implicit
- Snippet: "Some platforms also place a fixed optical front end before the digital classifier [4, 5]. Such a front end cannot be retrained after fabrication."
- Issue: The first page lists facts (edge, BNNs, optical front ends, TMs, reservoirs) without stating the gap. The reader reaches para 3 before learning why a logic readout on a fixed reservoir matters. BNNs appear once and vanish. There is no sentence of the form "No prior TM uses a fixed random feature extractor" or "TMs on raw pixel bits lose accuracy on natural images".
- Rewrite: Add a gap sentence at the end of para 2 of the Introduction: "TMs trained on pixel bits reach high accuracy on simple images. On natural color images their accuracy drops. Learned feature extractors close this gap, but they must be trained for every task and cannot reside in a fixed front end." Then para 3 opens: "This paper closes the gap with a fixed random reservoir and a logic readout."

### F2 (major) Headline claim "17 datasets and ties on 2" is not traceable where the reader first meets the results
- Location: Abstract, Section 6.1 first para, end of Section 6.4, Section 6.6, Conclusion
- Snippet (Abstract): "RvFTM is the most accurate on 17 datasets and ties on 2."  Snippet (6.1): "the most accurate of the seven TMs on 19 datasets"
- Issue: The abstract claim counts RvFTM alone against five TMs, with the 15 epoch CoTM_R substituted on 10 datasets. Section 6.1 reports a different count (19, RvFTM or RvFTM-H, seven TMs, with the 5 epoch CoTM_R). The reader can only reconcile the two at the last sentence of Section 6.4. A reviewer who checks the abstract against Table 3 will find Malaria cells (CoTM_R wins) and suspect an error.
- Rewrite: State the headline once in Section 6.1 with its exact basis: "Against the five baseline TMs, RvFTM is the most accurate on 17 datasets and ties on 2 (Table 3, with the 15 epoch CoTM_R of Section 6.4)." In the abstract add the basis in a short clause, or use the Table 3 count directly. Use one count everywhere.

### F3 (major) Section 6.3 "Model memory" mixes memory, training time and inference latency in one long paragraph
- Location: Section 6.3, first paragraph (page 17)
- Snippet: "The reservoir also shortens training. As a geometric mean, an RvFTM training epoch takes 0.77x the time of an FPTM epoch."
- Issue: The paragraph opens on memory, then switches to epoch time, total training time, reservoir pass time and per image latency, with ten numbers in eight sentences. The heading promises memory only. A reader looking for timing will not find it, and a reader following memory loses the thread.
- Rewrite: Split into two paragraphs. Keep memory under 6.3. Start a run-in paragraph "Training and inference time." with the timing sentences. Keep only epoch ratio, median training time and median latency in the text; move ranges (16 s to 898 s, 0.9 us to 595 us, 0.19 to 0.39 ms) to Supplementary Table S6.

### F4 (major) Table 3, Table 6 and Table 7 typeset in a font too small to read in print
- Location: Tables 3, 6, 7 (pages 14, 18, 21); Table 5 similar
- Issue: The nine column tables use a font of about 6 pt. Bold winners are hard to distinguish from regular digits at this size, and the subscript R in TM_R and CoTM_R is barely legible. Reviewers read these tables more than the text.
- Rewrite: Set Tables 3, 6 and 7 at \footnotesize (or \small) and rotate to landscape or span the full text width if needed. In Table 6 drop the K column (it is in Table 2). In Table 7 drop the "Dense" columns (dense values are already in Table 6) and drop the n/a rows or move the 15 epoch CoTM_R to a separate 10 row block.

### F5 (major) The same pipeline sentence is repeated four times on pages 1 to 7
- Location: Abstract; Introduction para 3; first contribution bullet; Section 3 opening; Conclusion
- Snippets: Intro para 3 "This paper trains a logic based readout on the booleanized states of a fixed random convolutional reservoir." Bullet 1: "We present RvFTM, a classifier that trains a logic based readout on the booleanized states of a fixed random convolutional reservoir."
- Issue: The bullet repeats the preceding paragraph word for word, ten lines later. "One reservoir configuration serves all/every task(s)/20 datasets" appears about six times (Abstract, Intro twice, 3.1, 6.5, 6.6, Conclusion). "fixed" appears 28 times. A close reader notices the echo and reads it as padding.
- Rewrite: Keep the full pipeline description in the Abstract and Section 3 only. Shorten Intro para 3 to the idea and its benefit: "This paper replaces learned features with a fixed random convolutional reservoir and reads its booleanized states with an FPTM." Rewrite bullet 1 to name the novelty only: "RvFTM, the first TM readout of a fixed random convolutional reservoir, and its hybrid variant RvFTM-H." Say "one reservoir configuration serves all 20 datasets" once in the Introduction and once in the Conclusion.

### F6 (major) Section 2 reads as a citation catalogue
- Location: Section 2.1 paras 2 to 4, Section 2.2 para 1 (pages 3 to 6); 136 references occupy about 16 pages against about 21 pages of main text
- Snippet: "TM variants exist for regression [35] and with integer clause weights [36]. Further variants process relational data [37] and graph structured input [19]."
- Issue: Each sentence summarizes one paper in the same pattern (subject + verb + object + citation). Runs such as "TM variants exist... Further variants... A parallel... Clause indexing... Absorbing... Stochastic searching... Further variants..." give the reader no thread and no reason why each work matters to RvFTM. Only the last two sentences of 2.1 and 2.2 position the paper. A reviewer skims or suspects citation padding.
- Rewrite: Cut 2.1 para 2 and the TM hardware para to two or three grouped sentences each, e.g., "TM variants address regression, weighted clauses, relational and graph data, and sparse inputs [35 to 42]. TM hardware spans microcontrollers, in memory computing, FPGAs and ASICs [11 to 14, 55 to 72]." Keep detail only for the image classification TMs (CTM, CoTM, Drop Clause, Composites, FPTM), which Table 8 uses. Do the same for the reservoir applications in 2.2. Target about 2 pages for Section 2.

### F7 (major) Model naming: "FPTM" denotes both the pixel baseline and the readout of RvFTM; ten model labels with mixed subscripts
- Location: Sections 5.2, 6.1 to 6.6, Tables 3 to 7
- Snippets: "The FPTM readout thus matches the accuracy of a trained real valued readout" (means RvFTM) vs "RvFTM exceeds the FPTM on all 20 datasets" (means the pixel baseline).
- Issue: The reader must decide from context which FPTM is meant. Subscripts are inconsistent in meaning: R marks reservoir bits (TM_R, CoTM_R, LogReg_R), S marks reservoir states (Ridge_S, while S is also the FPTM specificity), and V marks a selection rule (RvFTM_V). RvFTM_V is used in only two sentences.
- Rewrite: Rename the pixel baseline FPTM_P (or "FPTM (pixels)") in all tables and text, and say "the RvFTM readout" for the readout. Drop RvFTM_V, or report it as one extra line under Table 3. Consider "Ridge_R(states)" or keep Ridge_S but rename the specificity symbol to avoid the S clash (see F12).

### F8 (major) Statistics clauses overload sentences in Section 6.1
- Location: Section 6.1, "RvFTM versus reservoir readouts" and "Macro-F1" paragraphs
- Snippet: "with a 95% confidence interval from -1.2% to 1.7% (paired t interval, Wilcoxon p = 0.35 without correction, Holm corrected p = 0.70)."
- Issue: Four statistics in one parenthesis. The reader loses the conclusion. Mixed test types (t interval, Wilcoxon, Holm) also invite a statistics reviewer to probe. Elsewhere the paper reports only Holm corrected p.
- Rewrite: "The mean difference is 0.24% in favor of RvFTM and is not significant (Holm corrected p = 0.70)." Move the confidence interval and uncorrected p to the supplementary material.

### F9 (major) Contradictory pairs of facts joined by "and" confuse the reader
- Location: Section 6.1 Macro-F1; Section 6.2 last sentences
- Snippets: "LogReg_R has a 0.6% higher mean macro-F1 than RvFTM, and RvFTM has the higher macro-F1 on 12 of the 20 datasets (p = 0.76)." and "RvFTM has a higher mean accuracy than LogReg_R on 7 of the 10 datasets. The mean difference is 0.4% in favor of LogReg_R"
- Issue: The two facts point in opposite directions. Presented with "and" or back to back, they read as an error until the reader works out mean versus count.
- Rewrite: Lead with the conclusion, then give the facts with a contrast word: "RvFTM and LogReg_R reach the same macro-F1 (p = 0.76). RvFTM leads on 12 of the 20 datasets, while LogReg_R has a 0.6% higher mean." Same pattern for 6.2.

### F10 (major) Section 6.4 closes with three near identical count sentences and dense ratio ranges
- Location: Section 6.4, second paragraph (page 19)
- Snippet: "RvFTM or RvFTM-H remains the most accurate TM on 8 of these 10 datasets and ties on 2. Over all 20 datasets, RvFTM or RvFTM-H is then the most accurate TM on 17 and ties on 2. RvFTM alone, without RvFTM-H, also exceeds the five baseline TMs on 17 datasets and ties on 2."
- Issue: The reader must track three nearly identical counts with different scopes. The ranges "0.10x to 9.5x" and "0.27x to 2.5x" show the baselines smaller than RvFTM on some datasets, which weakens the geometric mean claim without comment. "smallest geometric mean memory among the TMs of Table 7" refers to a table that has no geometric mean row.
- Rewrite: Keep one count sentence: "With the 15 epoch CoTM_R, RvFTM alone is the most accurate of the six TMs on 17 datasets and ties on 2." Drop the per dataset ratio ranges from the text (they are in Table 7). Add a geometric mean row to Table 7.

### F11 (major) Section 5.3 Settings is a dense block of hyperparameters
- Location: Section 5.3, para 1 (page 13)
- Snippet: "The CoTM uses 2000 shared clauses, T = 2000 and s = 10, and trains for 5 epochs. On Fashion-MNIST, the FPTM uses n = 200, and the vanilla TM uses 200 clauses per class and T = 50."
- Issue: About 25 numbers in 12 sentences, including per dataset exceptions. The author's own house style asks to move setup detail to supplementary material. A reader cannot hold these values and does not need them to follow the results.
- Rewrite: Replace with a compact table (model x {clauses, T, s or S, L, L_F, epochs}), or keep two sentences ("All TMs use fixed hyperparameters across datasets. Supplementary Section S2 lists them.") and move the rest, including the grid extension rule for C, to S2. Similarly move the GTSRB track and Fruits-360 sequence details of 5.1 to S1.

### F12 (major) Choppy runs with identical openings in the Introduction and Section 2.1
- Location: Introduction para 2 (page 2); Section 2.1 para 1 (page 3)
- Snippet: "It learns with teams of Tsetlin automata. It represents each class by conjunctive clauses over input bits. Its inference evaluates the clauses... Its clauses are human readable"
- Issue: Five consecutive sentences start with "The TM / It / It / Its / Its". In 2.1: "Each class owns... Each clause is... Half of the clauses... Each clause holds..." The short sentence style is crisp in Section 3, but here it reads as a list of fragments. Mean sentence length in the paper is about 13 words; these runs drop to 8 to 10 words and lose connectives.
- Rewrite (Intro): "The Tsetlin machine (TM) [6] learns with teams of Tsetlin automata [7, 8] and represents each class by conjunctive clauses over input bits. Inference evaluates the clauses and counts their votes. It needs no multiplications and no real valued weights. The clauses are human readable [9, 10], and the logic suits low energy hardware [11 to 14]."

### F13 (major) The system and optics motivation is introduced on page 1, then disappears until page 21
- Location: Abstract sentence 1; Introduction para 1; Section 6.6 "System perspective"
- Snippet (Abstract): "Edge platforms with fixed front ends and small digital memories need classifiers whose trained part is compact and simple."
- Issue: The abstract opens on fixed front ends but never returns to them. The strongest framing numbers (588 bytes of reservoir bits versus 3072 bytes of pixels, 9.5 KB of filter weights leaving digital memory) appear only in the last results page. A reader skimming the first page does not see why the fixed reservoir matters beyond accuracy.
- Rewrite: Close the abstract with one sentence: "Because the reservoir is fixed and shared across tasks, it can be realized as a physical front end, and each task changes only the digital readout." In the Introduction, add one sentence to para 3 with the 588 byte versus 3072 byte interface figure.

### F14 (minor) Figure 3 needs direct labels; legend markers too small
- Location: Figure 3 (page 19)
- Issue: Nine models are distinguished only by small marker shapes (circle, square, diamond, three triangle orientations, plus sign, crossed square). The reader has to match shapes to a two row legend in about 6 pt type. The RvFTM and RvFTM-H markers nearly touch LogReg_R.
- Rewrite: Label each point directly with its model name next to the marker (in clear space), enlarge markers, and drop or shrink the legend. Increase axis and tick label font to the caption font size.

### F15 (minor) Table 8 column formatting
- Location: Table 8 (page 22)
- Snippet: "CTM      with      Drop Clause [73]"
- Issue: Justified p{} columns stretch inter word spaces ("CTM with Drop" and "20 clauses per class, convolutional"). Also, the text of 6.5 reports the 20 clause RvFTM (89.70%, 87 KB) but the table omits it.
- Rewrite: Use >{\raggedright\arraybackslash}p{...} for both text columns. Add the 20 clause RvFTM row, or remove the sentence from the text.

### F16 (minor) Notation clashes in Sections 2.1, 3.3 and 5.3
- Location: Section 2.1 ("specificity s"), Section 3.3 ("2 round(d/S)", "set L", "literal budget L", "L_F"), Section 5.3, Table 1
- Snippet: "A clause includes a set \mathcal{L} of literals." ... "The literal budget L thus limits the growth of a clause"
- Issue: Specificity is s for the TM and S for the FPTM, with different scales (10 vs 200). L (budget), \mathcal{L} (set) and L_F (tolerance) look alike in print. "(T - v)/2T" can be misread as ((T - v)/2)T. Table 1 introduces eight symbols (K, n, n_v, N_c, d, N_s, l, M_R, M_theta) used nowhere else.
- Rewrite: Use one symbol for specificity and state the scale difference once. Rename the literal budget to B (or L_max). Write (T - v)/(2T). In Table 1, keep n, K, d and l; replace n_v and N_c by "clauses per class" and "shared clauses" in words.

### F17 (minor) Jargon used before definition
- Location: Introduction para 3 and bullet 1 ("booleanized states"); Section 5.2 and onward ("vanilla TM")
- Issue: "booleanize" is first defined in Section 2.4, but it appears three times in the Introduction. "Vanilla" is colloquial and does not fit the plain, literal style of the rest of the paper.
- Rewrite: At first use write "booleanized (converted to bits)". Replace "vanilla TM" with "standard TM" throughout, or define "vanilla TM [6]" once.

### F18 (minor) Duplicate section titles and a stray sentence in Section 3
- Location: Sections 2.4 and 3.2 both "Booleanization"; Sections 4 and 6.3 both "Model memory"; Section 3 para 1
- Snippet: "The training and evaluation code is publicly available. Its link is given on the title page."
- Issue: Duplicate titles make cross references ambiguous. The code availability sentence interrupts the method overview and is repeated under Data availability.
- Rewrite: Rename 2.4 "Thermometer coding" and 6.3 "Model memory results" (or "Memory and runtime"). Delete the code sentence from Section 3.

### F19 (minor) "1152 states" appears without derivation
- Location: Section 6.5 and Table 8
- Issue: The reader has only seen 1568 states for 32x32x3 inputs and must work out 6 x 6 x 32 for 28 x 28 Fashion-MNIST.
- Rewrite: "with a reservoir of 1152 states (6 x 6 x 32 for 28 x 28 images)".

### F20 (minor) Contribution bullet 4 is not a contribution
- Location: Introduction, fourth bullet
- Snippet: "We analyze the results with nonparametric tests across datasets and with repeated runs"
- Issue: Reviewers treat statistical testing as expected practice. Listing it as a contribution dilutes the other three.
- Rewrite: Merge into bullet 2: "...We support the comparison with nonparametric tests and repeated runs under different reservoir draws."

### F21 (minor) Discussion repeats results numbers
- Location: Section 6.6, first paragraph
- Snippet: "In that format, TM_R and CoTM_R need 1.3x and 1.5x the memory of RvFTM as a geometric mean. RvFTM is more accurate than the five baseline TMs on 17 datasets and ties on 2."
- Issue: The three observations restate 6.1 to 6.4 with the same numbers. The Conclusion repeats them a third time.
- Rewrite: State the three observations without numbers in 6.6 and keep numbers in the Conclusion only.

## Summary

The manuscript is clean at sentence level. It has no semicolons in the prose, no mid sentence dashes, and no figurative or apologetic language. The short sentence style works well in the method (Section 3) and in the run-in paragraphs of Section 6.1, where each paragraph has one claim. It reads as choppy where several sentences share an opening ("It / Its", "Each", "Further variants") and in the related work, which is a catalogue of one sentence paper summaries. The first page states what RvFTM is, but not what gap it closes, and the fixed front end motivation that opens the abstract only returns on page 21. The largest readability costs are in the results: the headline "17 datasets and ties on 2" is only reconcilable with Section 6.1 at the end of Section 6.4, statistics are stacked in parentheses, opposite facts are joined by "and", and "FPTM" names two different models. Tables 3, 5, 6 and 7 are set in a very small font, and Figure 3 relies on a tiny legend of similar marker shapes. Section balance is reasonable for the method and results, but Section 2 and the 136 entry reference list are long relative to the contribution, and Section 5.3 carries hyperparameter detail that belongs in the supplement. Reading effort: moderate to high. An expert reader needs about 60 to 75 minutes for a close read, mostly spent cross checking counts across Sections 6.1, 6.4 and the tables.

**Readability score: 6.5 / 10** (would reach about 8 with F1, F2, F4, F5, F6, F7 and F11 addressed).
