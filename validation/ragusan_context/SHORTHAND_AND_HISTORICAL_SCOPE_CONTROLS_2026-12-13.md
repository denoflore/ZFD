# Historical shorthand, textual scope and parchment comparison controls

13 December 2026. Independently reviewed historical and conditional numerical controls; not a decipherment. This companion extends [the earlier research record](GLAGOLITIC_SOURCE_AND_RECOGNITION_CONTROLS_2026-12-10.md), especially sections 772 and 776. It leaves the existing decoder, map and datasets unchanged.

## 1. The same expanded word can retain different endings; one fixed contraction rule fails

Marinka Šimić, [Livanjski glagoljski fragment brevijara](https://hrcak.srce.hr/file/50095), Slovo 58 (2008), 137–190, especially pp.137, 167, 173–174, f.1c lines 14–34. The attribution is to the late fourteenth century, not a colophon date. The text is from Job, a nonmedical comparator. In the selected editorial window, 135 positions were examined, 25 damaged or supplied positions excluded, and 25 of the remaining 110 have explicit abbreviation expansions. The other 85 are not established as uncontracted physical forms. The same verb at lines 31 and 33–34 is printed with two distinct degrees of abbreviation (progn(ê)v(a), progn(ê)va). They have the same expanded spelling. This is a documentary observation, not independently registered glyph boundaries.

The following independently reproduced forward control conditions on the correct expanded spelling and retained length. Strip editorial punctuation for the string comparison only. Enumerate distinct ordered subsequences of that length; compare all subsequences, those retaining both endpoints, the prefix, and the prefix followed by the final character. Count the supplied retained form as reachable only if it is in the candidate set.

| Mechanism | Reachable (of 25) | Sum of distinct candidate counts | Mean one uniform attempt |
|---|---:|---:|---:|
| All ordered deletions | 25 | 345 | 15.58% |
| Retain both endpoints | 22 | 180 | 24.98% |
| Prefix | 1 | 25 | 4.00% |
| Prefix plus final letter | 0 | 25 | 0.00% |

The probability is the mean over all 25 positions of hit indicator divided by candidate count, not the ratio of the summed counts. The 47.83% reduction in candidates is accompanied by three missed targets. Removing the known retained length in an independent sensitivity test reduces one-attempt recovery further (6.97% endpoints, 4.45% unrestricted under its stated uniform-length sampling). The prefix-plus-final mechanism is refuted as a universal rule for these selected examples, not as a possible convention elsewhere. Neither forward reachability nor a known-answer-conditioned probability establishes reverse-reading accuracy, language identity, or a Voynich interpretation. These are exposed positions on one witness, not 25 independent manuscript families. Original signs, hands and independent source-family validation are still required.

## 2. Editorial restoration must not be counted as surviving abbreviation

In the same Šimić edition, p.167 distinguishes abbreviation expansions in round brackets, reconstruction of damaged text from the Dabarski breviary in square brackets, and editorial supplies of omitted letters in angle brackets. In the independently checked f.1d lines 1–10 (p.175), there are 51 editorial positions under the recorded line-window convention, 46 excluded for damage/reconstruction, and five remaining positions. Twelve contain apparent parenthetical expansions, but eleven are inside supplied material. Only one is eligible as a surviving-text abbreviation observation under this convention, and that example repeats a pair already exposed on this leaf.

Maintain bracket state across line breaks, preserve printed hyphen joins and distinguish original text from restorations; do not reset square-bracket state for each token. The independently replayed source-specific parser controls include three positive and seven adverse fixtures. This narrows the eligibility rule; it is not evidence of an existing error in the preceding f.1c analysis or a universal abbreviation frequency. No new physical sign label follows.

## 3. The adjacent Vatican rubric includes the fortieth day

Correction of scope, not deletion of the earlier passage comparison in section 772. Petar Bašić, [Votivne mise u hrvatskoglagoljskim misalima](https://hrcak.srce.hr/file/244111#page=5), Filologija 32 (1999), 1–11, p.5 rows 89–90, compares the Vatican manuscript Borg. ill. 4 with the 1483 printed missal. Row 89 (f.273r) lists days 3, 7 and 30; row 90 (f.273v) includes 3, 7, 30 and 40, as does the corresponding printed row 90. The earlier Krakow displayed passage contains 30 and 40 (Kuhar, [2017 dissertation](https://darhiv.ffzg.unizg.hr/id/eprint/9310/1/disertacija_KUHAR_KRISTIJAN.pdf#page=199), p.185, table 7). Coverage of its two surviving day values by the selected Vatican comparison rises from 1/2 to 2/2. The earlier individual-passage distinction remains, but manuscript-level exclusivity is unsupported. Missing Krakow text remains missing, not reconstructed by these comparisons. The printed witness is not another Vatican folio. These are scholarly transcriptions and rubric comparisons, not original glyph alignment.

## 4. The calfskin comparison cannot separate species from procurement location

Extension of section 776. Doherty et al., [Measuring the impact of parchment production on skin collagen stable isotope values](https://doi.org/10.1080/20548923.2020.1868132) (2021), [article](https://eprints.gla.ac.uk/229095/1/229095.pdf), printed pp.2 and 5, Table 2. Both calves were procured in Vienna; all 49 other skins were procured elsewhere. For the design with columns (intercept, calf, Vienna procurement), the only distinct rows are (1,0,0) and (1,1,1). Rank is two rather than three; (0,1,-1) is a null vector. Thus these indicators cannot have separately identifiable coefficients in that design. Procurement is not established birthplace, feeding history or rearing origin. Printed nitrogen isotope differences between CF01 and CF02 are 0.8 per mille before and 1.2 per mille after production. This does not identify a universal manufacturing or geographical correction. The original sample limitations, distinct laboratory treatment and missing covariance remain. No revised dating or provenance follows.

All four scopes were checked against the source editions and independently reproduced within their stated documentary or numerical limits. Retain negative controls and uncertainty. Prospective reverse reading requires independent families, original marks and boundaries, full and compressed words, matched candidate budgets, contextual and nonlanguage controls, and explicit refusals. No new semantic, provenance, writer-count or language identification claim is made.

## 5. Context does not rescue a permissive contraction rule in the four-folio historical comparison

The source is Marija-Ana Dürrigl and Stella Fatović-Ferenčić, [Hrvatskoglagoljske ljekaruše – zapisi između retorike i empirije](https://doi.org/10.31745/s.74.5), Slovo 74 (2024), pp.17–43, [edition](https://hrcak.srce.hr/file/470862), printed pp.28–29 and 37 (PDF pages 12–13 and 21). The four selected quotations are from fifteenth-century HAZU IV d 55: f4r headache (3 explicit expansions/47 eligible editorial positions), f6r lactation (1/75), f7v tremor (0/11), and f10r ritual instructions (14/43). Of 200 original editorial positions, exclude 15 marks, five numerals and four uncertain positions; 176 eligible, including 18 explicit expansions. Absence of an editorial expansion is not proof of physically uncontracted writing. The page 28 remedy also includes ritual timing; do not infer a clean medical-versus-ritual distinction. Page 29 note 34 identifies a heading in Latin script except for one letter. The selected quotations are not independent manuscript families or hands.

Retrospective leave-one-folio-out comparison: remove that entire folio from the expanded editorial vocabulary and training counts. NFC-normalize, casefold and retain alphabetic characters for the string comparator only. Test full equality, ordered subsequences of arbitrary retained length (including full form), ordered subsequences retaining both ends (single-letter forms require full equality), and the same endpoint predicate on reversed inputs. Rank candidates by the count of their expanded string in the remaining three folios; alternatively multiply this count by 1 plus the training count of (preceding eligible retained form, candidate expansion). Do not cross excluded positions; a missing predecessor adds no context bonus. Context-only uses the same vocabulary and scoring without a spelling constraint. A unique maximum is one accepted prediction; ties and empty pools abstain. No true expansion length or role label supplied. These are equally limited to one accepted prediction, not equal dictionary-search costs or a calibrated language model.

| Comparison | Correct | Wrong | Abstained (of 176) |
|---|---:|---:|---:|
| Exact full equality | 40 | 0 | 136 |
| Both endpoints | 40 | 10 | 126 |
| Unrestricted ordered deletion | 26 | 22 | 128 |
| Both endpoints + context | 40 | 10 | 126 |
| Unrestricted deletion + context | 26 | 24 | 126 |
| Context alone | 16 | 160 | 0 |
| Reversed endpoints | 24 | 7 | 145 |

Three separate implementations reproduce all seven decision counts, including the adverse result. Only 42/176 intended expansions are in the available other-folio vocabulary; two of the 18 explicitly contracted targets are covered, both the same expansion type. The endpoints method recovers those two but loses two ordinary exact matches; it also introduces ten wrong decisions. Context adds no correct unique decisions and increases the unrestricted branch's wrong decisions by two. The reverse-input null is weak for single-letter and palindromic forms. Reported counts are editorial-position outcomes on exposed material, not independent word-family discoveries, reading accuracy on a new manuscript, or evidence identifying Voynich text. A prospective comparison needs independent families, original mark and span registration, vocabulary coverage, equivalent search costs, matched alternatives and independently adjudicated context. The negative result does not refute all forms of context-sensitive abbreviation.

## 6. Display rounding alone allows the f68 preparation contrast to be smaller or larger than the between-leaf isotope spread

An independently checked outstanding sensitivity calculation extending the earlier [material controls](GLAGOLITIC_SOURCE_AND_RECOGNITION_CONTROLS_2026-12-10.md), especially sections 770 and 776. Greg Hodgins, [University of Arizona AMS report, 17 February 2009](https://voynich.nu/papers/Carbon_GH_2009.pdf), Table 2, printed p.9: the carbon stable-isotope values in per mille for f68 solvent plus ABA, f68 ABA without solvent, f47, f26 and f8 are respectively −22.4, −21.4, −23.0, −23.3 and −22.6. The latter three received solvent treatment. The nominal paired difference is +1.0 and the range of the four solvent-treated values is 0.9, giving a difference of +0.1 per mille.

For a display-rounding-only sensitivity, allow each printed value a closed interval of ±0.05 per mille (closure of nearest-tenth rounding; not the laboratory measurement error). With the shared f68 solvent-treated value used only once, evaluate (f68 without solvent − f68 with solvent) − (max of the four solvent-treated values − min of those four). The ordering of the four treated values cannot change over these intervals. Exact enumeration of the 32 joint interval corners gives [−0.1,+0.3] per mille. Both signs are possible even before accounting for analytical error. This is a deterministic sensitivity bound, not a confidence interval, a revised radiocarbon calibration, or a demonstrated chemical or geographical cause. The unrounded measurements, analytical covariance, and comparable physical treatment controls remain needed. The nominal observations are not withdrawn.

## 7. Rotating the preceding words does not degrade the tested contraction score

Extension of section 5, using the same 176 eligible editorial positions in the four selected HAZU IV d 55 quotations (Dürrigl and Fatović-Ferenčić, [2024, pp.28–29 and 37](https://hrcak.srce.hr/file/470862)). Retain the same leave-one-folio-out vocabulary, spelling predicates, frequency and predecessor-count scoring, and unique-maximum decision rule. Within each held-out folio, cyclically rotate only the nonmissing preceding retained words among the positions with such context; keep missing predecessors fixed. This gives 23, 46, 73 and 10 choices respectively, with no changes to targets or candidate pools. Combine the four folds over all 772,340 joint rotation choices, counting every choice once. A result weakly dominates the original if it has at least as many correct decisions and no more wrong decisions.

| Comparison | Original correct/wrong | Joint rotations weakly dominating original | Correct-decision range |
|---|---:|---:|---:|
| Unrestricted ordered deletion + context | 26/24 | 744,640/772,340 (96.41%) | 26–27 |
| Both endpoints + context | 40/10 | 695,106/772,340 (90.00%) | 40–40 |
| Context alone | 16/160 | 772,340/772,340 (100%) | 16–16 |

Independent histogram convolution and direct enumeration give identical joint distributions. The unrestricted branch has 21–28 wrong decisions across rotations; the original 26-correct/24-wrong outcome occurs in 93,746 choices. Every rotation retains at least the original 26 correct decisions. The score therefore supplies no demonstrated incremental predictive reading advantage on these selected quotations. This is a finite retrospective descriptive null, not independent trials, a significance test, or a demonstration that historical context is useless. The null preserves the available predecessor multiset and missing positions per fold, not all local adjacency relationships. One accepted answer per position is permitted, not equal computational cost across spelling models. No new vocabulary, held-out manuscript family, physical mark registration, or Voynich interpretation follows.

## 8. Marked alphabetic suspension supports conventional word recovery, but repeated symbols and inflections limit the inference

Catherine Mary MacRobert, [Alphabetic Suspension in Glagolitic and Cyrillic Manuscripts](https://hrcak.srce.hr/en/file/35190), Slovo 56–57 (2006–07, published 2008), pp.319–320, distinguishes ordinary contraction, suspension, superscription and the distinctive marked abbreviation of meaningful alphabetic letter names. The Fraščićev Psalter is dated 1463 in the article; the author describes variable abbreviation of the same word and discusses the uncertain boundary between contraction and alphabetic suspension when endings are retained. The practice is reported mainly in fifteenth-century Glagolitic witnesses. This is a documented comparison convention, not evidence that MS 408 uses those marks or letter names.

As a selected, retrospective editorial transfer control, use only the Psalter's reported single-letter mappings; refuse ambiguous keys and unsupported full inflections. Apply them once to each of the four sequence types reported for Oxford Missal MS Canon liturg. 373 on p.320, notes 10–13. The four sequences contain 2, 2, 2 and 3 positions; the supported counts are 2, 2, 2 and 2 respectively (8/9 correct, no wrong, one refused; three complete sequences). The eight matches are repetitions of five mapped symbol types, not eight learned words. Weighting the illustrative loci in notes 10–13 (2, 4, 2 and 2 locations) gives 20/22 positions and 8/10 complete sequences, not new independent evidence or a frequency census. The unsupported inflected verbal form is refused rather than inferred from a stem. The two witnesses belong to a shared liturgical tradition and the test uses one published study; it is not independent-family or blind historical reading. The paper's numeral-like letter transliteration must be preserved as printed until its precise character convention and physical mark are independently registered. No canonical symbol assignment is made.

## 9. Correct expanded spelling can conceal an incorrect omission pattern

Achim Rabus, [Handwritten Text Recognition for Croatian Glagolitic](https://doi.org/10.31745/s.72.5), Slovo 72 (2022), p.186, Fig.2 and its discussion ([article](https://hrcak.srce.hr/en/file/391285#page=6)), reports an abbreviation discrepancy in First Beram Breviary f.9r, line 1-21. The displayed and corrected editorial expansions have the same expanded alphabetic string; the author identifies an additional omitted letter in the correction. In zero-based expanded-character indexing, the displayed omission positions are 4 and 6, the corrected positions 4, 6 and 9. Expanded-string character error is zero for this pair while omission-position recall is 2/3. These are calculations on the author's displayed example, not a new recognition run or estimated overall performance. Expanded text, diplomatic marks, omission masks and original pixel registration must remain distinguishable. No new manuscript transcription or historical label is asserted.

## 10. Familiar recipe formulae account for nearly half of the unanimous abbreviation observations

Alpo Honkapohja and Jukka Suomela, [Lexical and function words or language and text type? Abbreviation consistency in an aligned corpus of Latin and Middle English plague tracts](https://doi.org/10.1093/llc/fqab007), Digital Scholarship in the Humanities 37(3), 765–787 (2022), [section 5.2 and Table 4](https://academic.oup.com/dsh/article/37/3/765/6401180). The authors compare aligned positions across five closely related witnesses of the John of Burgundy plague treatise. They report unanimous abbreviation at 62/287 recipe positions (21.60%) versus 213/3441 other positions (6.19%), a ratio of 3.49. Five frequent formulae (dram, equal amounts, take, half, ounce) contribute 10+7+6+4+3=30 of the 62 recipe successes (48.39%). The five highest-count nonrecipe entries contribute 16+9+6+4+4=39 of 213.

A descriptive sensitivity calculation removes those observed positive positions from both the numerator and denominator: (62−30)/(287−30)=32/257=12.45%, compared with 213/3441=6.19% (ratio 2.01). If the 39 leading nonrecipe successes are also removed, the comparator becomes 174/3402=5.11% (ratio 2.43). This is a subtraction of selected unanimous events, not exclusion of every occurrence of those words, a matched lexical adjustment, or an independent-family sample. Related copies, language mixture, alignment uncertainty and other occurrences of these words remain relevant. The result motivates separately testing familiar professional formulae, ordinary lexical words and function words; neither the original ratio nor the sensitivity establishes a language, medical function, or decipherment for MS 408. Complete aligned word frequencies, original marks and independent families are needed to test a general predictive reading mechanism.

## 11. Generic shortening loses accuracy across two related Venetian witnesses despite equal candidate examinations

Veronica Gobbato and Ilaria Zamuner, [Consigli per un matrimonio felice da un ricettario veneziano del XIV secolo](https://ricerca.sns.it/retrieve/25be251b-c365-4707-804c-d834dfda0663/Ubi%20tu%2C%20ibi%20ego.pdf), in E. Castro and G. Verzi (eds.), *Ubi tu, ibi ego* (2024), pp.33–58, especially pp.35–40, numbered blocks 5–6 (C ff.57v,58v; N ff.100rb,103va,103vb). The original recipe collection is localized to Venice and dated before 1332 by the editors; that is not a date for both physical copies. The witnesses descend from a common antecedent, N adapts the linguistic form, and the edition modernizes word spacing (p.36). Italic recipes are those exclusive to N in this edition. These are not aligned independent manuscript families.

In a retrospective comparison of 535 editorial positions, exclude 26 complex, supplied or nonalphabetic positions; retain 509 (53 explicit expansions, 456 without explicit expansions). Remove parenthesized expansions for the retained string, preserve the expanded string as the editorial target, and normalize NFC and casefold for comparison. For each held-out witness, use only the other witness's distinct eligible expanded words and their frequencies. Each branch examines all 153 candidates for each of 238 C positions and 149 candidates for each of 271 N positions (76,793 examinations per branch). Full equality is permitted in every branch, even for short words. Otherwise require at least three retained characters and a proper shortening, testing ordered deletion, ordered deletion retaining first and last characters, prefix, or the union of endpoint and prefix predicates. Rank by other-witness expanded-word frequency; accept only a unique maximum; empty or tied pools abstain. No target expansion, length, omission status or context is supplied.

| Comparison | Correct | Wrong | Abstained (of 509) |
|---|---:|---:|---:|
| Exact full spelling | 171 | 0 | 338 |
| Both endpoints | 170 | 18 | 321 |
| Any ordered deletion | 166 | 27 | 316 |
| Prefix | 170 | 6 | 333 |
| Endpoint or prefix | 169 | 24 | 316 |

Independent reimplementation matched all 2,545 decision outcomes, statuses, reachability flags and candidate-pool sizes. Only five of 53 explicitly expanded targets are reachable under the endpoint, ordered-deletion and union predicates; two correct positions represent the same expanded lexical type, and three are wrong. The exact and prefix branches reach none of the explicit targets. Equal vocabulary examinations do not imply equal predicate runtime or equal numbers of matching candidates. Limited vocabulary, modern editorial boundaries, uncertain original marks and shared textual ancestry restrict the inference. Generic shortening under this frequency scorer does not improve aggregate correct reading and introduces false readings; this is not a rejection of historically attested shorthand. Neither language identity, medical function, geographical origin nor a new MS 408 reading follows. Original mark registration, independent textual-family holdout and matched candidate and context controls remain necessary.


## 12. Historically learned literal omissions outperform a position-and-length matched null in the selected Venetian cohort

14 December 2026. This retrospective forward-generation control uses the editorial comparators in sections 5 and 11, not new physical readings. The Venetian source is Gobbato and Zamuner (2024), pp.35–40, recipe blocks 5–6 (C ff.57v,58v; N ff.100rb,103va–b); the Croatian source is Dürrigl and Fatović-Ferenčić (2024), pp.28–29,37, the selected HAZU IV d 55 quotations. Use the original eligible alphabetic editorial strings, preserving case in this particular comparison. Restrict to explicit single-parenthesis omissions with exact retained and expanded string reconstruction when learning rules. Hold out both witness and numbered recipe block for the Venetian folds, and folio for the Croatian folds. A learned rule specifies the exact omitted letter sequence and whether it occurs at the prefix, interior or suffix, and must have support from a different expanded word. The forward test supplies the expanded word and retains only target positions absent from the fold's expanded-word vocabulary (42 Venetian, 16 Croatian).

Enumerate all distinct outputs U from deleting one contiguous nonempty span while retaining at least two characters. The learned branch yields n distinct outputs; at most K=5 uniformly drawn outputs without replacement are allowed. Count-only null selects n distinct outputs uniformly from U; a tighter null matches the learned output-length histogram, and the strict null also matches each output's set of possible deletion-position classes, including all alignments for repeated characters. If a target belongs to stratum s with U_s possible and m_s learned outputs, expected null recovery is min(K,n)/n × m_s/U_s, with zero for unreachable targets or n=0. Learned recovery is min(K,n)/n if the target is reachable, otherwise zero. Average over all target positions, including failures. This accounts for candidate exhaustion and avoids counting multiple alignments as distinct outputs.

| Cohort and mechanism | Learned expectation | Strict matched null |
|---|---:|---:|
| Venetian, local literal omissions | 61.9048% | 17.0947% |
| Venetian, local structural constraints | 49.5771% | 49.5771% |
| Venetian, external structural constraints | 38.5031% | 38.5031% |
| Croatian, local literal omissions | 12.5000% | 4.9107% |
| Croatian, local structural constraints | 58.9286% | 58.9286% |
| Croatian, external structural constraints | 29.7619% | 29.7619% |

The Venetian literal count-only and length-matched nulls are 4.4008% and 11.2084% respectively. The stricter control narrows the contrast; the residual 44.8101 percentage points is conditional on this null, not a language likelihood. Independent implementations reproduced the underlying branch comparisons; a further independent reconstruction matched all 58 novel-target literal branch counts and strict-null probabilities exactly. Structural branches coincide with their strict null by construction, so no residual lexical selection is demonstrated beyond the matched constraints. The positions are exposed editorial examples, not independent hands, sheets or families, and different language cohorts confound source, genre, chronology and editorial practice. The supplied expansion cannot be counted as a reverse reading. Further matched controls and genuinely prospective independent-family testing are required; no identification, semantic credit, or language exclusion for MS 408 follows.

## 13. At least one f68 portion retained more mass than the other reported samples under comparable mass accounting

Greg Hodgins, [University of Arizona AMS report, 17 February 2009](https://voynich.nu/papers/Carbon_GH_2009.pdf), Table 1 and Table 2, printed p.9. Extend the previous material comparisons in sections 755–756 of the companion research record. The initial reported dry mass of AA84047 is 10.82 mg; the two final treated masses are 3.23 and 2.18 mg (solvent plus ABA and ABA without solvent, respectively). The other initial/final pairs are f47 5.60/2.38 mg, f26 5.88/2.05 mg, f8 7.84/3.08 mg.

If the two f68 treatments refer to distinct initial aliquots with comparable mass bases and their initial masses sum to at most 10.82 mg, at least one retention ratio must be at least (3.23+2.18)/10.82 = 50%. Otherwise their combined recovered mass would be smaller than 5.41 mg. The highest of the three other nominal ratios is 2.38/5.60 = 42.5%. Independently enumerate all 2^9 = 512 joint corners of the nine printed masses with illustrative nearest-hundredth rounding intervals ±0.005 mg. The lower bound for f68 is 49.8845266%, the highest other upper bound is 42.6273458%, and the minimum separation is 7.2571807 percentage points. This is deterministic conditional accounting, not measurement uncertainty or a statistical interval. Neither the aliquot responsible nor a causal preparation effect is identified. The initial split, reserve, actual sampling geometry, balance records and comparable dry-mass basis remain necessary. This finding does not alter the radiocarbon dating, establish contamination or indicate geographic origin.


## 14. The earlier Venetian advantage is attributable to one particular omitted letter, not general compression skill

14 December 2026. Extend section 12 without changing its original null or results. On the same 42 Venetian and 16 Croatian novel-word positions, refine each distinct output's length/position signature to include the number of omitted characters in the operational vowel set aeiou (case-insensitive). Keep all possible alignments of repeated letters, the same candidate-set cardinalities, per-position exhaustion and at most five uniform draws. An accent-folded vowel proxy gives the same results here; neither proxy is a historical phonological annotation. A still stricter diagnostic matches the complete set of (position class, sorted omitted-character multiset) pairs, not merely vowel count.

| Cohort | Learned | Vowel-count matched null | Omitted-character multiset matched null |
|---|---:|---:|---:|
| Venetian | 61.9048% | 24.7222% | 61.9048% |
| Croatian | 12.5000% | 12.5000% | 12.5000% |

Post-result ablation: all 26 successful Venetian positions have a learned single-letter n omission (25 interior, one suffix); retaining only that convention preserves the expected recovery, and removing it yields zero. Both successful Croatian positions depend on interior e omission, with the same ablation pattern. Distinct expanded-type weighting preserves the conclusion. The two cohorts are editorial examples from the sources and folds specified in section 12; the original probabilities and all 232 prior probability comparisons were independently reproduced. The stricter null conditions on the omitted characters as an analytical control, not information available to a blind reader. The residual advantage therefore reflects specific letter-selection conventions on these samples, not evidence for a broadly generalising compression rule. No cross-family prospective result, language exclusion, or Voynich reading follows.

## 15. Actual historical omission rules can misread ordinary full words in a different manuscript

Claudia Lemme, [Il ricettario veneziano del ms MA 400 della Biblioteca Civica «A. Mai» di Bergamo (cc. 66r–98v)](https://doi.org/10.30687/QV/1724-188X/2024/01/003), Quaderni Veneti 13 (2024), pp.31–70, [original edition](https://usiena-air.unisi.it/retrieve/56555f37-7060-42f6-badf-f57453f1f4d0/D_Onghia_Parole%20in%20corso_QV_13_2024.pdf), pp.42,44, recipes 3–4 (ff.67r–68r). The edition regularizes case and some letter conventions; round brackets indicate expansions, square brackets editorial reconstruction. The selected 201 editorial groups include 18 exclusions, leaving 183 alphabetic groups, of which 23 have explicit expansions. The training vocabulary and single-contiguous omission rules come solely from the C/N examples of section 11; rule support must include a different expanded word in the cross-type branch. Each distinct expanded candidate is examined once per position; accept a reading only for a singleton candidate pool. The minimum length of three applies to shortening, not exact full spelling.

Exact spelling recovers 66/183 with zero wrong and 117 refusals; adding cross-type literal omissions recovers 67 with two wrong and 114 refusals. The extra correct expansion is qsto to questo; both false expansions are occurrences of ordinary vie to vien. Sixteen of 23 explicit expansion targets are absent from the training vocabulary. A separate context gate on the two immediate neighbours rejects all three expansion-only decisions, leaving 66 correct, zero wrong. Rotating the neighbour pairs within each of the two recipe groups gives 5,510 joint choices; 5,434 (98.62%) have at least as many correct and no more wrong decisions as the actual context. Independent implementations matched 4,392 candidate-pool and outcome comparisons across two normalization and two contraction-floor settings, six branches and 183 positions. This is a distinct physical witness, not an established independent textual family or a physically registered transcription.

Lemme p.44 n.51 also identifies a redundant abbreviation: the semidiplomatic form q(ue)uesta is edited as questa. Mechanical insertion would produce queuesta. Thus an abbreviation sign need not imply an additional lexical letter. The marked original, editorial expansion and corrected lexical reading must be kept separate. No general context failure, canonical decoder change or MS 408 reading is asserted.

## 16. A three-letter contraction floor improves a bounded comparison without removing short words from evaluation

Extend section 5 on the same 176 actual single editorial positions and 152 mechanically concatenated adjacent pairs, excluding joins across missing or excluded positions. The latter are synthetic boundary-removal controls, not attested multiword abbreviations. Hold out the full folio. Examine all individual words and all ordered pairs of the other-folio vocabulary in a common traversal (2,809,608 candidate examinations per branch). A genuine shortened candidate must be an endpoint-preserving ordered subsequence of its expanded word; full equality is always allowed. For pairs enumerate every possible internal cut. Normalize NFC/casefold/alphabetic-only for comparison, retain the original units separately. Unique scoring accepts only a singleton candidate pool; frequency ranks by one plus the observed training unit count, context multiplies by one plus the respective observed left and right neighbour counts. Accept a unique maximum, otherwise refuse. Frequency and contextual predictions coincide in this test.

| Cohort / scoring | Minimum 2: correct/wrong/refused | Minimum 3: correct/wrong/refused |
|---|---:|---:|
| Singles, contraction only, unique | 40/8/128 | 42/4/130 |
| Singles, contraction only, frequency | 40/10/126 | 42/5/129 |
| Singles, contraction or pair, unique | 34/13/129 | 38/5/133 |
| Singles, contraction or pair, frequency | 40/18/118 | 42/10/124 |
| Synthetic joins, contraction or pair, unique | 3/7/142 | 3/3/146 |
| Synthetic joins, contraction or pair, frequency | 3/8/141 | 3/4/145 |

Exact full-form pair comparison on the synthetic joins remains 4 correct, zero wrong, 148 refused under unique scoring. All 7,872 decision rows across both floors were independently reproduced. No short full words were excluded; the improvement is in contraction eligibility alone. Some former refusals become wrong unique alternatives despite the improved aggregate. The comparison cannot establish a universal three-character rule or recover actual historical boundaries; marked short abbreviations must remain possible. The underlying source, four folios and exclusions are those in section 5. This is retrospective, not a new family-disjoint test, and does not establish semantic or language identification for MS 408.


## 17. Remembering previously encountered abbreviation pairs explains the apparent reading gain

14 December 2026. Marinka Šimić, [Novi glagoljski fragment brevijara iz Samobora](https://doi.org/10.31745/s.72.6), Slovo 72 (2022), printed pp.230,232 ([edition](https://hrcak.srce.hr/file/391290)). In the fourteenth-century Second Samobor Breviary Fragment, use editorial column A for the vocabulary and rules and column B for the retrospective test. Join printed line-end hyphenations, exclude reconstructed or nonalphabetic groups, lowercase, and retain the literal written and editorially expanded strings separately. The 133 distinct expanded training forms and 153 eligible test positions yield 20,349 possible word-position comparisons per branch. Exact spelling is always eligible. For shortening, compare direct observed written/expanded pairs, single contiguous literal omissions with their prefix/interior/suffix positions, those supported by another expanded type, and the latter excluding familiar pairs. Accept only a singleton candidate pool, otherwise abstain; no supplied expansion, target length or editorial abbreviation status is used as a predictor. Minimum retained length one in this table.

| Comparison | Correct | Wrong | Refused |
|---|---:|---:|---:|
| Exact full spelling | 36 | 0 | 117 |
| Learned literal omissions | 46 | 0 | 107 |
| Direct pair memory | 47 | 0 | 106 |
| Other-type-supported omission | 41 | 0 | 112 |
| Other-type rules excluding familiar pairs | 36 | 0 | 117 |
| Memory plus other-type rules | 47 | 0 | 106 |

All ten incremental correct decisions from the learned-rule comparison were familiar pairs; none demonstrates novel-pair reconstruction. Independent source re-entry and replay reproduced the decision comparisons; one discrepancy concerned an excluded restored group. The improvement over exact spelling is real within this panel but does not exceed pair memory. Same-witness columns are dependent; the editorial groups and expansions are not physically registered marks, and the result is not a prospective family holdout or a reading of MS 408.

## 18. Matching omitted vowel counts removes the measured cross-manuscript advantage in the selected Samobor sample

14 December 2026. Transfer literal single-contiguous omission rules, supported by a different expanded type, from the selected HAZU IV d 55 medical quotations (Dürrigl and Fatović-Ferenčić, [2024](https://doi.org/10.31745/s.74.5), pp.28–29,37; ff.4r,6r,7v,10r, including exploratory quotations) to the 61 explicit editorial expansions of Samobor column A (Šimić 2022, p.230). Use NFC/casefold, alphabetic forms and minimum retained length two. Retain the entire denominator, including two invalid cases and other unreachable targets. Given each expanded target, enumerate distinct contiguous-deletion outputs and permit at most five uniform draws without replacement from the learned pool. Use the exhaustion-sensitive matched-null formula in section 12, preserving each output's possible alignment classes; refine the length/position signature by accent-folded vowel count or the exact omitted-character multiset as in section 14.

| Rule set | Learned | Length/position null | Vowel-count null | Omitted-character null |
|---|---:|---:|---:|---:|
| Medical literal omissions | 36.0656% | 18.2377% | 36.5027% | 36.0656% |
| Excluding a, e, n rules | 13.1148% | 9.7222% | 17.3224% | 13.1148% |

Independent replay reproduces the original 366 branch comparisons and stronger conditional nulls. These nulls use the actual target's omission properties for analytical matching, not information available to an unknown-word reader. The previously observed contrast against the weaker null is not additional predictive power over the stronger controls. This is a bounded forward-generation experiment, not reverse reading, a vocabulary-wide or independent-family transfer test, or a language exclusion. No changes to the proposed map or semantic claims follow.

## 19. Combining attested omission intervals changes reachability more than equal-budget recovery

14 December 2026. A retrospective historical forward-generation comparison uses the Samobor column A editorial text (Šimić, [2022, p.230](https://hrcak.srce.hr/file/391290)) and Fojnica column a (Šimić, [2010, pp.707–711](https://hrcak.srce.hr/file/98571)). The editions indicate fourteenth-century attribution, and both discuss textual affinities to BrVat19. Fojnica's damaged and reconstructed passages are excluded; the editor notes that some abbreviation marks are not visible. The original Fojnica fragment had not been located when the edition was prepared. These are editorial forms, not independently registered physical marks or independent textual families.

Learn 17 distinct literal (position, omitted sequence) rules from 46 eligible Samobor single-omission occurrences. Normalize NFC/casefold, preserve diacritics, require support from a different expanded type. Given each of 21 explicitly expanded eligible Fojnica positions (19 distinct expanded types), enumerate one contiguous omission or two separated omissions with at least one retained character between them. Deduplicate outputs. For each policy cap attempts at five per position; allocate one draw per nonexhausted position per round, uniformly allocate the final partial round, and sample without replacement within the specified priority tier. Do not supply the retained length. At 42 total candidate draws, exact rational expectations are:

| Policy | Literal rules | Target-conditioned matched null | Training-only structural rules |
|---|---:|---:|---:|
| Single omission | 66.6667% | 66.6667% | 33.1380% |
| Uniform union | 67.7096% | 67.7096% | 25.6925% |
| Single first | 69.3991% | 69.3991% | 33.1380% |
| Double first | 67.5283% | 67.5283% | 17.1133% |

The matched diagnostic groups possible outputs by retained length and all compatible alignment signatures (number of intervals, position class, omitted vowel count, optionally interval length), and averages inclusion probabilities over each group. All 172 budget-policy comparisons tie their stronger nulls; 17 of 21 groups are singletons, substantially limiting discrimination. The training-only structural comparator instead learns ten position/length/vowel-count signatures without target omission properties. The best observed literal policy gains 2.7324 percentage points over single-only, about 0.574 expected additional recoveries; holding allocation fixed and omitting one expanded type at a time gives contrasts from −2.1310 to +4.5833 points. A different paired per-position allocation at the same total budget gives 66.6667% single-only versus 65.059% union; these are different allocation estimands, not contradictory measurements.

Independent reconstruction and replay checked 441 original fields, 1,288 finite probability controls and 172 curve rows. Exact literal rules narrow candidate search relative to the trained structural comparator, but candidate draws do not equalize rule-description, generation or computational costs. The best policy was selected retrospectively; the matched null is conditioned on target properties unavailable to a blind reader. No independent reading accuracy, physical abbreviation frequency, language identification, or MS 408 semantic interpretation follows.


## 20. The editorial headword and running form are not interchangeable in abbreviation comparisons

14 December 2026. Kristijan Kuhar and Marko Medved, [Novootkriveni glagoljski fragmenti iz 14.-15. st. u arhivu riječkih benediktinki](https://doi.org/10.31820/f.33.2.7462), Fluminensia 33(2) (2021), pp.461–480, [edition](https://hrcak.srce.hr/en/file/390579), pp.466, 468, 472–473. The illustrated rubric table has soft yer (U+044C) at the ends of the first two expanded headwords, not hard yer (U+044A). Keep these editorial headwords separate from running textual forms and alternative occurrences. The authors attribute the fragment to the late fourteenth or fifteenth century.

Use the Samobor training rules and allocation method in section 19 on eight selected Rijeka abbreviation examples, with 19 total candidate attempts per branch and at most five per position. Compare single contiguous literal omissions supported by another expanded type against learned position/length/vowel-count signatures. Supply the expanded target, not its retained length. Expected recovery:

| Target representation | Literal rules | Structural rules |
|---|---:|---:|
| Running forms | 37.5000% | 25.3051% |
| Corrected editorial headwords | 25.0000% | 24.0327% |

An erroneous hard-yer transcription had given 26.7316% for the headword structural branch and an apparent reversal of the contrast; that reversal is withdrawn. Independent source inspection and numerical replay support the corrected values only. The difference is a sensitivity to representation on eight selected examples, not a demonstration that grammar can be inferred or that these witnesses form independent textual families. Original photographic registration remains necessary. The illustrated ligature inventory on p.468 also cannot be equated automatically with specific running-text occurrences: the alternative reading associated with p.472 note 35 makes one such assignment ambiguous. No new physical label or MS 408 interpretation follows.

## 21. Predicting a grammatical length class is not equivalent to predicting a word

Marinka Šimić, [Zamjenice u Akademijinu brevijaru (IIIc 12)](https://hrcak.srce.hr/file/113284), Rasprave 37/1 (2011), pp.161–197, especially pp.164–165. The author distinguishes naturally short and long first- and second-person pronoun forms; these are grammatical alternatives, not established abbreviation expansions. The manuscript is attributed palaeographically to the late fourteenth or early fifteenth century; the lunar table suggests 1384 without proving that date. The selected examples are not a census.

On 62 selected editorial occurrences use a fixed 33/29 folio-number split. Predict one unique training majority or abstain. Global uses all training occurrences; predecessor identity uses only occurrences with the same immediate retained preceding word (unknown predecessors abstain); supplied case and person are editorial-label diagnostics, not independently inferred features. Retain four exact form classes separately from the two length classes. No supplied target length, case or person enters the predecessor-only branch.

| Predictor | Length: correct/wrong/refused (29) | Exact form: correct/wrong/refused (29) |
|---|---:|---:|
| Global | 14/15/0 | 10/19/0 |
| Predecessor identity | 7/0/22 | 6/0/23 |
| Supplied case | 27/2/0 | 16/13/0 |
| Supplied case and person | 27/2/0 | 27/2/0 |

On the six accepted exact-context positions the matched global baseline is 3 correct and 3 wrong. The three incremental correct observations arise from only two predecessor keys. Retrospective leave-folio-number-out exact context gives 22 correct, 3 wrong and 37 refusals, versus binary-length context 27 correct, zero wrong and 35 refusals. The same accepted exact-context positions give 12 correct and 13 wrong for global majority. Independent implementations reproduced the counts. The comparisons use one witness and exposed, author-selected editorial examples; folio numbers are not physical-sheet or independent-family registration. The apparent high performance of supplied grammatical labels cannot be credited as unknown-word reading. Natural short words must remain legitimate candidates without mandatory expansion. No Voynich language, abbreviation assignment or semantic claim follows.


## 22. Selected abbreviation examples and ordinary running text require separate denominators

Milan Mihaljević and Kristian Paskojević, [Novopronađeni Čulin fragment hrvatskoglagoljičnoga brevijara](https://doi.org/10.21857/94kl4ce4qm), Filologija 85 (2025), pp.59–117, particularly [printed p.105](https://hrcak.srce.hr/file/501673#page=47). Re-enter the entire printed running-text body on that page, excluding apparatus, numeral and section signs, lacuna dots and the fragmentary edge token. Join the explicit line-end hyphenation; retain the eleven editorial line locators, Unicode and apostrophes. This yields 51 eligible editorial word positions, 31 without parenthesized supplies and 20 with them. These are editorial categories, not independently registered physical marks.

The nine selected contraction examples from Dürrigl and Fatović-Ferenčić ([2024, pp.26–31](https://hrcak.srce.hr/file/470862)) and Rabus ([2022, p.186](https://hrcak.srce.hr/en/file/391285)) contain contiguous interior supplied spans of lengths one and four. Given an expanded historical word, compare retaining full spelling with allowing one internal deletion of either length. Enumerate the common space of internal deletions of lengths one through four plus full spelling (603 positional candidates across 51 words before deduplication). For each permitted profile deduplicate written strings, retaining full spelling, and draw one uniformly selected string per position. The exact expected number of correct written forms is the sum of reciprocal candidate-set sizes for reachable targets. Neither target retained length nor editorial category enters the unconditional generation branches.

| Profile | Expected correct, all 51 | Expected recovery |
|---|---:|---:|
| Full spelling | 31 | 60.7843% |
| Full or deletion of length 1 or 4 | 11551/720 | 31.4570% |
| Full or deletion of length 3 or 4 | 49727/2730 | 35.7157% |
| Full for unmarked, length 1 or 4 profile for marked | 31 + 127/120 | 62.8595% |

The last row receives the correct editorial classification and is a conditional diagnostic, not an operational classifier. On the twenty supplied-letter positions the length 1 or 4 profile reaches six and yields 127/120 expected successes; on the other 31 it retains all correct strings but dilutes them with competing outputs. Independent re-entry of the source page reproduced all 1,428 derived feature fields and exact rational calculations. The example-driven rules therefore need a selection mechanism that preserves ordinary words. This is a retrospective forward-generation sensitivity on one exposed printed page, not blind reverse reading, evidence of original physical abbreviation prevalence, or a manuscript-family-disjoint test. It does not exclude any language or establish an MS 408 reading.


## 23. A selective expansion policy can fail to transfer even within historical Glagolitic writing

14 December 2026. Compare Marinka Šimić, [Fojnički glagoljski fragment brevijara](https://hrcak.srce.hr/file/98571), Slovo 60 (2010), pp.687–724, especially pp.708–711, with Amir Kapetanović, [Tekstološka obrada i jezična analiza Berčićeva glagoljskoga fragmenta (I/27) iz XV. stoljeća](https://hrcak.srce.hr/file/14522), Rasprave 30 (2004), pp.85–96, especially pp.91 and 93 n.10, column A. The first is attributed to the mid-fourteenth century, the second broadly to the fifteenth century. Both are previously inspected editorial texts, and independent textual lineage is not established. In particular, Kapetanović regularizes word boundaries and does not separately encode superscripts. These are nonmedical historical comparators, not original-image abbreviation labels.

A shared donor is the digital edition of [Zrcalo člověčaskogo spasenja](https://gams.uni-graz.at/o:speculum.01) (Kramarić and Schneider, 2022), whose colophon dates the start of copying to 19 May 1445. The derived 8,093 distinct editorial vocabulary forms are combined with expansions of 50 previously collected historical pairs (8,133 unique forms in the union). Retain exact NFC lowercased spelling; do not harmonize target spellings. Build an exact-form and memorized-pair base. Only when the base is empty, permit a unique candidate from either previously learned literal omissions or contiguous internal deletion lengths one and four. For consensus require that both fallback sets are the same singleton. Otherwise abstain. One accepted candidate maximum per position, no supplied target length or abbreviation status. Fojnica has 127 eligible positions of 183 (106 ordinary, 21 supplied-letter); Berčić has 154 eligible of 175 (143 ordinary, 11 supplied-letter). Damaged or otherwise ineligible groups are excluded before comparison.

| Policy | Fojnica correct/wrong/refused | Berčić correct/wrong/refused |
|---|---:|---:|
| Exact form plus pair memory | 55/0/72 | 83/0/71 |
| Literal omission fallback | 58/3/66 | 83/0/71 |
| Length 1 or 4 fallback | 58/1/68 | 83/5/66 |
| Same-singleton consensus | 58/1/68 | 83/0/71 |

The three additional Fojnica correct positions are not additional successes on Berčić; the latter yields no incremental correct recovery from any fallback. Of the 71 Berčić baseline refusals, 63 have no fallback candidate, five a unique incorrect candidate, one competing candidates without the target and two competing candidates containing the target. Both truth-containing positions repeat the same abbreviation pair. Thus even a truth-aware selector over these frozen pools can recover at most two additional positions, or 1.30 percentage points of the 154 eligible positions. This bound applies only to these candidate pools, not other vocabularies or methods. Agreement between two related fallback mechanisms is not independent corroboration.

Independent regrading supports the paired positive and adverse results. The Fojnica comparison uses archived hash-prefix decisions; Berčić uses full-string candidate sets. The comparisons equalize maximum accepted predictions, not actual generation or description costs; no independent full-source replay is asserted for both targets here. This is a retrospective policy-transfer and candidate-availability diagnostic, not independent manuscript-family validation, original-mark recognition, or evidence for a Voynich language or reading. Preserve both outcomes together.


## 24. A general vowel-omission comparator can outperform literal historical omission memory

14 December 2026. Vesna Badurina-Stipčević, [Hrvatskoglagoljska Muka svetoga Andrije apostola](https://hrcak.srce.hr/file/98526), Slovo 60 (2010), pp.41–71, specifically printed pp.53–54 (f.72c and continuation) of the edited Vatican Illirico 6 witness, dated 1379(?) by the publication. These are editorial transliterations, not a census of photographed marks. On p.53 there are 56 eligible word occurrences, including 22 explicit supplied-letter occurrences. All 22 are reachable by retaining both endpoints. Given the expanded form and target retained length, enumerate distinct ordered subsequences; compare all subsequences with those preserving first and last positions. Allocate the smaller of five and the two candidate-set sizes per occurrence, giving 68 draws without replacement per branch. Mean exact inclusion probabilities are 88.4199% (endpoints) and 37.2178% (unrestricted ordered retention).

On the next printed page, 43 eligible word occurrences include eight explicit supplies. Use only literal contiguous omission strings attested on p.53; also test a generic contiguous vowel gap (vowel set a, e, i, o, u, ê, ě). Given expanded word and retained length, retain endpoints in every branch. Use the unrestricted endpoint pool whenever the more restricted pool is empty. One uniformly drawn distinct string per abbreviated occurrence in each branch. Exact expected recovery:

| Policy | Expected recovery (8 supplied-letter occurrences) |
|---|---:|
| Endpoint retention | 30.8333% |
| Single contiguous gap, then endpoint fallback | 35.4167% |
| Literal contiguous omissions, then endpoint fallback | 55.8333% |
| General contiguous vowel gap, then endpoint fallback | 70.4167% |

The literal single-gap rule reaches only three targets before fallback; one of the eight targets requires two separated omissions, not a single contiguous gap. Independent source inspection and candidate-set replay reproduce the comparisons. The generic comparator was added retrospectively; the two pages belong to the same witness, and the expanded form and retained length are supplied information. The abbreviation-only denominator must not be taken as running-text accuracy, and equal draws do not establish equal generation costs. Neither endpoint retention nor single-gap omission is a universal writing rule. The result is a conditional forward-generation diagnostic, not blind reading, physical mark identification, independent-family transfer, language exclusion, or an MS 408 interpretation.


## 25. Two separated omissions increase reach but reduce one-draw recovery; textual alternatives can also be deletion-compatible

14 December 2026. Badurina-Stipčević, [Hrvatskoglagoljska Muka svetoga Andrije apostola](https://hrcak.srce.hr/file/98526#page=18), Slovo 60 (2010), pp.41–71, printed p.58, Vatican Illirico 6 (1379? in the edition). The running text supplies 59 editorial positions, 13 with explicit parenthesized letter supplies. Join the two printed line-wrap continuations and remove punctuation only for the comparison. These are selected editorial observations, not registered physical marks. Eleven distinct abbreviation pairs occur among the 13 positions.

With the expanded word supplied but not the retained length, enumerate all distinct nonempty retained strings formed by removing at most one contiguous span or at most two separated spans, including unchanged spelling. Draw one candidate uniformly per occurrence in each branch; compute the mean of the hit indicator divided by pool size over the 13 explicitly expanded positions.

| Mechanism | Reachable | Sum of distinct candidates | Expected recovery per draw |
|---|---:|---:|---:|
| At most one omitted span | 8/13 | 402 | 4.4666% |
| At most two separated omitted spans | 13/13 | 2,378 | 2.7985% |

Independent retained-position enumerations reproduce both candidate counts and expectations. Expanding the admissible mechanism improves coverage but dilutes a single candidate attempt. The expanded word is known, generation costs differ, and neither reach nor the conditional expectation estimates reverse-reading accuracy.

As an adverse compatibility control, inspect the replacement apparatus on the same printed page (notes 168–197). Exclude pure additions, omissions, prepend-only and end-of-text notices; group identical replacements at one note while retaining distinct note occurrences. For 39 editorial base/variant groups, test both directions after removing editorial supply parentheses, preserving letters and group boundaries. Five of the 78 directions satisfy single-span deletion compatibility, including the cases at notes 171, 175, 192 (two variants) and 194 (reverse direction). Allowing alternative joins adds no compatible case in this selected sample. The apparatus reports textual alternatives, not independently adjudicated nonabbreviation marks. The selected replacements are not a population control, matched structural coverage is sparse, and the counts must not be interpreted as a false-positive rate. A deletion-compatible pair alone does not establish a shared lexical expansion or scribal intention.

These independently checked results concern a single textual tradition and previously exposed examples. They do not establish generalization to independent families, a physical sign correspondence, language identity or a Voynich reading. Preserve the positive and adverse evidence together.


## 26. Retained graphical alternatives and incomplete vocabulary can create false unique readings

14 December 2026. Isabel De la Cruz-Cabanillas and Irene Diego-Rodríguez, [Abbreviations in Medieval Medical Manuscripts](https://medicalmanuscript.wordpress.com/wp-content/uploads/2018/09/abbreviations_cruz_diego.pdf#page=18), Selim 23 (2018), pp.163–183, table 3, printed p.180. Four selected thorn-initial examples from Hunter MS 513 (three at f.98r, one at f.100r) have different raised components and supplied editorial expansions. The article supplies isolated photographs, not complete word contexts. As an independently sourced nonmedical vocabulary control, use all thorn-initial body word forms in Susan Powell and Alan J. Fletcher, [In die sepulture seu Trigintali: the Late Medieval Funeral and Memorial Sermon](https://digital.library.leeds.ac.uk/162/1/LSE1981_pp195-228_PowellFletcher_article.pdf#page=23), Leeds Studies in English 12 (1981), pp.216–217; exclude editorial additions, apparatus and line/folio labels, lowercase and retain exact spelling. The union has 18 types.

Treat the flattened alternatives (þu/þou, þs/þis, þt, þe) as explicitly uncertain textual hypotheses, not calibrated optical observations; two alternatives include expansion-like letters. For each form, take the union of donor words containing an alternative as an ordered subsequence. The full vocabulary yields compatible pool sizes 2, 2, 1 and 7, all retaining the printed target; accepting only a singleton gives one correct answer and three abstentions. Baseline thorn alone yields four abstentions. Prioritizing an exact alternative produces four correct answers, but restricting exact priority to the more literal alternative gives two correct answers. The former can supply the answer through editorial information; it is not evidence of visual recognition.

Exhaustively evaluate every uniform 9-, 14- and 18-type subset of this fixed vocabulary, retaining the same alternatives and one maximum accepted answer per example. For vocabulary size N=18, compatible pool size m including the target, and subset size k, the count of correct singleton subsets is C(N−m,k−1); the count of incorrect singleton subsets is (m−1)C(N−m,k−1), with out-of-range binomial coefficients zero. These counts are derived from selecting exactly one pool element and k−1 non-pool elements. Sum across the four targets. Independent explicit enumeration and coefficient calculations agree.

| Dictionary size | Correct singleton | Incorrect singleton | All target/subset cases | Cases with target absent | Incorrect singleton given absent |
|---|---:|---:|---:|---:|---:|
| 9 | 50,215 | 26,730 | 194,480 | 97,240 | 27.4887% |
| 14 | 3,500 | 1,120 | 12,240 | 2,720 | 41.1765% |
| 18 | 1 | 0 | 4 | 0 | undefined |

The unconditional incorrect rate falls from 13.7443% to 9.1503% while conditional false uniqueness increases from size 9 to size 14. For an individual pool the precision of accepted singleton matches under uniform subset omission is 1/m wherever acceptance is possible. This is a finite open-vocabulary diagnostic, not an estimate of real-world missing-word frequency or historical reading accuracy. There are only four exposed historical examples, not hundreds of thousands of independent observations. The donor is an editorial transcription, and the alternatives include uncertain graphical interpretations. No physical glyph identification, prospective transfer, language inference or MS 408 reading follows. A unique surviving dictionary candidate is insufficient evidence of its intended meaning; an independently supported unknown option remains necessary.

Source correction to section 25: at printed p.58 note 196, the relevant variant reads `stariišin’skimь` (two i characters before š). Regrading the 39 groups increases the count of strictly shorter directions from 19 to 20; the five single-span-compatible directions and the published 5/78 denominator remain unchanged. This correction does not create a physical negative label.


## 27. A single retained letter has distinct editorial expansions in a historical recipe

14 December 2026. Claudia Lemme, [Ricettari medici: il caso del ms. 215 della Biblioteca Classense di Ravenna](https://www.cnr.it/sites/default/files/public/media/attivita/editoria/collana_plurimi/PLURIMI_3_2021_Lemme.pdf#page=16), in *Migrazioni linguistiche e trasmissioni culturali in Italia (secoli XIII–XV)* (CNR Edizioni, 2021), printed p.131, recipe (c 60), notes 29–30. In the edited recipe, the retained letter `d` has five explicitly parenthesized expansions to `denari` and one to `ducats`. A sixth occurrence of the first expansion is supplied editorially because an ink stain obscures the abbreviation (note 30); exclude it from the six explicitly marked editorial occurrences. Note 29 describes the ingredient and dosage list as arranged in columns; the distinct expansion to ducats occurs in the subsequent prose. The printed edition and its notes have been independently checked.

This is a documented ambiguity in the retained-letter transcription, not proof that the original graphical abbreviation signs are identical. The two expansions and their different reported layout positions constitute a source-specific counterexample to assigning a universal expansion from the retained letter alone. Preserve the distinction between written sign, editorial transcription, editorial expansion and lexical function. The six occurrences are clustered in one selected passage and do not establish a general error rate, independent manuscript-family transfer, or any MS 408 reading. Broader quantitative reconstruction comparisons remain outside this documentary observation.


## 28. Editorially ordinary spellings can conceal manuscript abbreviation marks

14 December 2026. Lemme (2021), [printed p.131](https://www.cnr.it/sites/default/files/public/media/attivita/editoria/collana_plurimi/PLURIMI_3_2021_Lemme.pdf#page=16), recipes (b 11) and (c 60), notes 26 and 31. The running edition prints `crocho` and `dragant` without parenthesized letter supplies. The notes report manuscript forms `cro(n)cho` and `dragan(n)t` with pleonastic abbreviation. Independent inspection of the edition confirms both exceptions. The editorial absence of supplied letters is therefore not equivalent to the physical absence of an abbreviation mark.

This is a qualification of the observation layer, not a new graphical classification or a correction to counts explicitly defined by editorial letter supplies. Keep the printed spelling, the editor's report of the manuscript mark, and any future independently registered mark geometry separate. Neither the original marks' shapes nor their exact coordinates have been verified here. Two selected occurrences cannot estimate the prevalence of this practice, establish a universal marking convention, or identify an MS 408 reading.


## 29. Published abbreviation totals in a comparative Latin corpus require reconciliation

14 December 2026. Thibault Clérice, Malamatenia Vlachou-Efstathiou and Alix Chagué, [CREMMA Medii Aevi: Literary Manuscript Text Recognition in Latin](https://doi.org/10.5334/johd.97), *Journal of Open Humanities Data* 9 (2023), pp.12–13, Tables 7 and 9. Table 7 reports 6,855 abbreviated and 50,557 other Latin word occurrences (57,412 total). Independently summing the 21 manuscript rows in Table 9 gives 6,025 abbreviated occurrences, 57,412 total occurrences and 2,182 non-single-character abbreviations. The abbreviated-count difference is 830, or 1.4457 percentage points of the shared denominator. Independent transcriptions and arithmetic agree.

The cause is not established: the two tabulations may differ in counting conventions, filtering or source revision. Neither figure is designated the correct corpus total here. The article describes a feature-driven corpus construction (pp.3–4), not a representative random sample of historical writing. The discrepancy and sampling design preclude treating these aggregate rates as calibrated manuscript or genre priors without a definition-matched recount of the [version-specific release](https://zenodo.org/records/7510411). This is a source-accounting qualification, not a claim that the published data are erroneous, a language exclusion, or evidence for an MS 408 reading.


## 30. Graphematic mark restoration is sensitive to donor witness and vocabulary composition

14 December 2026. Source: Clérice, Vlachou-Efstathiou and Chagué (2023), [CREMMA Medii Aevi](https://doi.org/10.5334/johd.97), [pinned graphematic transcription release](https://github.com/HTR-United/CREMMA-Medieval-LAT/tree/ed4588810617759d0cf97f4f9954a1f45b085d32), `data/` TXT files. Use five pages each from `Phi_10a135` (6025_0008-0 through 6025_0012-0), `Arras-861` (056V, 056r, 057r, 057v, 058r), `CLM13027` (38r, 38v, 39r, 41r, 41v), and `LaurentianusPluteus39.34` (1r, 1v, 2r, 2v, 3r). The release registry assigns these witnesses respectively to the fourteenth, fourteenth, thirteenth and fifteenth centuries; the panel includes medical and literary texts. Normalize to NFD, split on whitespace, trim edge characters from `.,:;!?()[]'"·¶⁋-`, exclude 94 groups made empty by trimming and remove only Unicode general-category M characters to construct a key. The target remains the original normalized graphematic string. Of 11,188 positions, 4,960 change under mark removal. This artificial operation is not a transcription of missing historical letters or an expansion of abbreviations.

Build donor pools of distinct original strings sharing each erased key; accept only a singleton, abstaining on empty or unavailable keys and ambiguous pools. Hold out all five pages of one witness and use the other three as donors, then repeat for each witness. The marked subset gives 257 correct, 456 incorrect, 4,247 abstained; 1,132 targets are reachable in a nonempty pool. A separate page-held-out control uses the other four pages of the same witness, or other-witness tokens interleaved round-robin in the listed order, preserving source order within each witness. Truncate both donors to the smaller available token count (41,931 donor-token exposures per arm across 20 folds). Independent source retrieval and separate computations reproduce the results. Equal donor-token counts are not equal distinct-type inventories, frequency distributions, candidate-generation costs or runtimes.

| Marked subset (4,960 positions) | Same witness C/W/A | Other witnesses C/W/A |
|---|---:|---:|
| Equal donor-token counts | 765 / 214 / 3,981 | 224 / 437 / 4,299 |
| Matched type multiplicity and mark-change strata, first in source order | 512 / 485 / 3,963 | 249 / 508 / 4,203 |
| Matched type multiplicity and mark-change strata, last in source order | 604 / 525 / 3,831 | 263 / 379 / 4,318 |

For the additional deterministic matching sensitivity, use the full page-held-out donor arms before truncation; partition distinct donor types by exact occurrence count and whether mark erasure changes the type, and retain the smaller number of types per stratum from each arm, selecting first or last in source order. Independent deterministic computations agree. This matches the type-frequency histogram and marked-type prevalence, not identity, domain, collision structure or physical hand. The difference in utility (correct minus twice incorrect) narrows from 987 under token matching to 309 and 49 in the two stratified orderings. Both stratified arms have negative utility under that illustrative penalty; in CLM13027 the cross-witness arm has higher utility in both orderings. These are sensitivity comparisons on exposed data, not prospective validation. Neither token matching nor stratified matching isolates scribal differences from vocabulary composition, source relationship, subject or date. Repeated folds and tokens are dependent; four witnesses do not establish a population effect. No physical mark recognition, lexical expansion, independent-family transfer, language exclusion or MS 408 reading is established.


## 31. Exact adjacent-word context gives little additional evidence under a matched control

14 December 2026. Using the same pinned CREMMA graphematic transcription pages, normalization and whole-witness holdouts as section 30, build distinct-string candidate sets keyed by the erased centre and either its erased preceding or following word within the same transcription line. Do not use original combining marks of the neighbouring words. Accept a singleton only; an absent or ambiguous key yields abstention. For the backoff comparison retain every original global singleton decision, otherwise apply the indicated contextual singleton rule. The task remains restoration after artificial Unicode mark erasure, not historical abbreviation expansion.

| Marked subset (4,960 positions) | Correct | Incorrect | Abstained |
|---|---:|---:|---:|
| Global singleton | 257 | 456 | 4,247 |
| Preceding word alone | 60 | 25 | 4,875 |
| Following word alone | 33 | 36 | 4,891 |
| Global then preceding word | 315 | 476 | 4,169 |
| Global then following word | 287 | 483 | 4,190 |

A matched control restricts evaluation to global abstentions with an available neighbour and at least two marked positions sharing the same held-out witness, exact erased centre and erased neighbour length. For each eligible target, evaluate every other neighbour assignment within its stratum, excluding self and weighting each target equally. The preceding-word comparison has 1,145 eligible positions in 310 strata and 7,482 alternative assignments; actual context gives 53 correct, 18 incorrect and 1,074 abstained, compared with expected 53.451549, 17.548451 and 1,074 under the matched assignments. The following-word comparison has 1,108 positions in 304 strata and 6,520 alternatives; actual gives 25, 24 and 1,059, compared with expected 23.542577, 25.457423 and 1,059. Independent source retrieval and calculations reproduce both controls.

The preceding-word rule alone has higher accepted precision but much lower correct recovery than the global rule. Backoff adds 58 correct and 20 incorrect with preceding context, and 30 correct and 27 incorrect with following context. The preceding context does not outperform the matched alternative expectation on its eligible subset, and the following context gives only a small descriptive difference. The null preserves the centre and neighbour-length stratum, including repeated neighbour strings and genuine repeated collocations; it is not a test against all possible grammatical information. These exposed, dependent transcription occurrences do not support a population significance claim. Equal maximum output count is not equal search cost. No physical mark recognition, lexical expansion, semantic interpretation, independent-family generalization or MS 408 reading is established.


## 32. Shorter contextual keys increase coverage without consistently improving error-weighted recovery

14 December 2026. Use the same pinned public CREMMA transcription release, 20 pages, whole-witness holdout and artificial combining-mark erasure as sections 30–31. Replace each erased neighbour with its first or last two Unicode codepoints (shorter strings remain intact). Keep the centre key, donor vocabulary, within-line restriction, singleton acceptance and global-first backoff unchanged. Independently retrieved source pages and separate calculations reproduce the following counts.

| Contextual backoff (4,960 altered positions) | Correct | Incorrect | Abstained | Correct minus twice incorrect |
|---|---:|---:|---:|---:|
| Global only | 257 | 456 | 4,247 | −655 |
| Preceding last two | 411 | 539 | 4,010 | −667 |
| Preceding first two | 361 | 528 | 4,071 | −695 |
| Following last two | 392 | 569 | 3,999 | −746 |
| Following first two | 351 | 523 | 4,086 | −695 |

On the same matched alternative assignments as section 31 (matching full erased neighbour length, not merely the truncated key), the observed and expected correct counts respectively are 132 and 127.460174 for preceding endings, 88 and 88.994478 for preceding beginnings, 103 and 97.504806 for following endings, and 72 and 69.306755 for following beginnings. All four backoffs add both correct and incorrect decisions and have lower utility than the global baseline at the illustrative two-to-one error penalty. The utility ordering depends on that penalty. The matched comparisons are descriptive, with dependent observations and retained genuine collocations, not an independent population significance test. These short character keys are not established morphological or grammatical categories. The results concern artificial graphematic restoration, not physical abbreviation recognition, lexical expansion, independent-family transfer or an MS 408 reading.


## 33. Two separated omission sites occur in a historical prayer, but broader generation dilutes a matched search budget

14 December 2026. Franjo Šanjek and Josip Tandarić, [Juraj iz Slavonije (oko 1355/60–1416.)](https://hrcak.srce.hr/file/145624#page=14), Croatica Christiana periodica 8(13), 1984, pp.1–23, printed pp.13–14, specifically section 3a, Tours MS 95, f.76r. The edition reports that technical constraints require separating the Glagolitic text from its Latin-script transcription and rearranging the presentation. On the printed second prayer, join the one line-wrap continuation, retain all 38 word occurrences and identify 11 explicit parenthesized supplies, three with two separate supplied spans. The other 27 positions are not independently established as physically unabbreviated.

For this conditional forward-generation comparison only, casefold the expanded and retained strings and retain alphabetic characters. Supply the expanded word but not the retained length. Enumerate distinct nonidentity outputs with both endpoints retained, permitting one internal omission run, up to two runs, or arbitrary internal omissions. At each occurrence allocate the minimum of the cap and all three pool sizes, and compute the exact probability of including the editorial retained string in a uniform sample without replacement. At cap 16 each arm makes 107 total distinct candidate attempts over the 11 explicit supplies.

| Mechanism | Targets reachable | Expected recovery at matched 107 attempts |
|---|---:|---:|
| One omission run | 8/11 | 66.488414% |
| Up to two runs | 11/11 | 65.688487% |
| Arbitrary internal omissions | 11/11 | 64.654096% |

The source page has been independently inspected, and separate position-combination enumerations reproduce all 24 branch/cap comparisons (caps 1, 2, 4, 8, 16, 32, 64, 128). The added expressivity is historically necessary for these editorial examples, but does not improve the expected hit rate at the stated matched budget. The sample is one previously inspected religious witness; equal emitted attempts are not equal computation. This is neither reverse-reading accuracy nor physical mark identification, a claim about the language of MS 408, or independent manuscript-family validation.
