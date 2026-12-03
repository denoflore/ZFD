# Physical references and textual inheritance: historical comparison controls

3 December 2026. Base revision `44730e61a7649a237a8d38b7108869508d899eed`. Comparative research only; no new MS 408 reading, genre, script, language, translation, geographical provenance or training admission. Supplements `docs/CROATIAN_MEDICAL_COMPARANDA.md`, `validation/evidence_audit/REPORT.md` and the existing `validation/ragusan_context/EVIDENCE.json` (49 claims). The fixed character map and `data/image_native/claim_ledger.json` remain authoritative and unchanged. Prior unpublished addenda remain pending; this delta does not imply that they were published.

## STRUCT-05–06: physical addresses and their limits

[Cambridge University Library, MS Dd.5.76](https://medieval.lib.cam.ac.uk/catalogue/University%20Library/MS-DD-00005-00076), Part 1, items 4 and 13, f. 25r: the catalogue transcribes a red rubric explicitly referring to the seventh leaf of the first quire for a fever charm. The surviving collation lists Quire 1 as ff. 1–10, Quire 2 as ff. 11–22 and Quire 3 as five remaining leaves, ff. 23–27. Missing leaves are documented in Quire 3, not Quire 1. The volume was rebound in 1956; the modern leaf and quire numbering is not the original address authority. Catchwords are reported at the end of each quire in Part 1. The detailed catalogue item 4 identifies a fever charm at ff. 5v–6r, also discussed by Lea T. Olsan, *Incantatio* 7 (2018), pp. 19–20 ([DOI](https://doi.org/10.7592/Incantatio_2018_7_Olsan), [PDF](https://ojs.folklore.ee/incantatio/article/download/68/106/)). The catalogue summary has a different collective location description. Under the current leaf count the literal address is f. 7, not ff. 5v–6r. Olsan's identification is a scholarly interpretation, not an independently proven target. Her approximate twenty-page distance is not an exact recto-verso surface count. From f. 25r the current surface transitions to f. 5v, f. 6r, f. 7r and f. 7v are respectively 39, 38, 36 and 35. Original images and pre-rebinding collation notes remain outstanding. Outdated address copied from an exemplar, original numbering, an incorrect reference, alternative target, or physical changes remain competing explanations. The Cambridge witness is English, on paper, and is a non-Adriatic control for explicit physical reference, not evidence for MS 408 provenance.

Validation enumerated a *hypothetical* conventional nested ten-leaf gathering with five intact conjugate pairs (1,10), (2,9), (3,8), (4,7), (5,6). All 5! × 2^5 = 3840 order/orientation states were counted. Of these, 768 place either charm-bearing leaf seventh, 384 place its starting leaf seventh, and zero also place its continuation eighth. Conjugate positions sum to eleven; seven and eight sum to fifteen. This is a conditional obstruction, not a physical determination of the Cambridge bifolia, proof of historical rearrangement, or enumeration of all possible binding structures. Sequential, damaged, singleton or otherwise differently constituted gatherings are outside the model. The address may target another passage, and the desired seventh-leaf location need not be a start. A reconstruction should preserve unresolved/erroneous address states. Known-order reconstruction against similarity-only and constrained random baselines has not yet been done.

## TEXT-09–11: related medical texts and adverse retrieval control

Derossi, Dugački and Rukavina, *Karlobaška ljekaruša iz godine 1603*, Senjski zbornik 10–11 (1984), 123–150 ([PDF](https://hrcak.srce.hr/en/file/135982)), pp. 130, 141, 148 nn. 21–23 (PDF indices 7, 18, 25). Rendered pages inspected. The two eye-treatment correspondences between the 1603 Latin-script collection and the earlier Strohal tradition are distinct from the urinary-stone comparator already in the repository. The later second passage adds a swallow-derived ingredient absent in the published earlier parallel; the origin of the addition is undetermined. P. 130 describes eleven close correspondences and argues related exemplars rather than direct copying of the surviving Strohal witness. This supersedes any shorthand description that the later writer directly copied eleven recipes from that witness. Original historical manuscript pages and Strohal's edition have not been obtained.

The discovery's coarse feature fixture and validation's separately annotated fixture were both retrospective, not blinded. Combined Jaccard scores from the independently annotated fixture (earlier A/B vs later A/B/same-condition control) are [0.866667, 0.150000, 0.066667] and [0.117647, 0.555556, 0.166667]. Ingredient-only and combined features rank both known correspondences first (2/2); operations-only ranks one (1/2). The second earlier recipe has operations-only scores 0.4 for the corresponding passage and 0.5 for the short unrelated control. Therefore procedural feature superiority is not established. Generic feature overlap and control length can bias the score. Set features omit order, frequency, textual differences and semantic uncertainties. Validation also reports that excluding generic eye application or changing the ambiguous substrate annotation preserves 2/2; the exact alternate annotation is not supplied, so do not claim the latter sensitivity test independently reproduced. No benchmark accuracy estimate follows. Expand to all eleven correspondences plus length-, condition-, and lineage-matched negative controls, freeze the annotation protocol and evaluate ordered operations separately.

On p. 148 n. 23 the editors compare a later fever charm with its earlier parallel, using a category-identifying phrase (rivers) absent from the later text to explain distorted river names. This is an editorial interpretation grounded in related texts, not independent decipherment of otherwise unknown written signs. Retain alternative explanations: copying corruption, foreign terms, deliberate encoding, ritual signs, lost context. Neither the restoration nor an analogous Voynich interpretation may be counted as independent proof of the proposed sign mapping.

## TEXT-12: chronology and multilingual controls

Olsan, pp. 20–21 and notes 85–90 (p. 33), compares Cambridge Dd.5.76 ff. 24r–v, British Library Harley 2558 f. 195rb, and Oxford Bodleian Digby 86 f. 28v. Rendered pages checked. Comparing only the three groups of three named formula components (excluding the separate opening acclamations), with spelling and semantic normalization, Harley agrees in 9/9 ordered positions and 3/3 unordered groups; Digby agrees in 7/9 positions and 3/3 groups (two terms exchanged in group 2). The surrounding acts and wording differ. These are selected related historical formulae, not independent random samples or evidence of identical therapeutic procedures. The formulae themselves are Latin even when surrounding instructions are vernacular. Manuscript images not acquired. Olsan p. 21 assigns the Anglo-Norman manuscript to the later fourteenth century, but note 90 identifies Digby 86. [Bodleian-sourced catalogue metadata](https://iiif.biblissima.fr/collections/manifest/b9616436b51abf1a3757377e9612471751d02360) dates the codex 1272–1282; [Boulton 2019](https://www.cambridge.org/core/books/abs/interpreting-ms-digby-86/anglonorman-religious-instruction-in-ms-digby-86-echoes-of-lateran-iv/3138D456F46A64B97FCD0AF3C1081033) dates production to the late thirteenth century. The discrepancy is real at codex level; dating the specific hand/inscription still requires folio examination. Do not automatically assign the charm's inscription date to the codex date. These traditions are non-Croatian controls, not a new geographical ranking.

## Executable checks (Python standard library)

```python
from itertools import permutations, product
import re, unicodedata
pairs=[(1,10),(2,9),(3,8),(4,7),(5,6)]
c=[0]*4
for order in permutations(pairs):
    for flips in product([0,1],repeat=5):
        p=[pair[::-1] if flip else pair for pair,flip in zip(order,flips)]
        l=[a for a,b in p]+[b for a,b in reversed(p)]
        c[0]+=1; c[1]+=l[6] in (5,6); c[2]+=l[6]==5
        c[3]+=l[6]==5 and l[7]==6
assert c==[3840,768,384,0]
assert [49-x for x in (10,11,13,14)]==[39,38,36,35]
I=list(map(lambda x:set(x.split()),['swallow honey','wormwood rosewater human_milk','swallow honey','swallow_powder wormwood rosewater human_milk','donkey_milk']))
O=list(map(lambda x:set(x.split()),['pot cover stone clay_seal heat heat_endpoint recover_powder store_powder mix thicken apply_eye bedtime','mix apply_eye','pot cover stone clay_seal heat recover_powder store_powder mix thicken cloth apply_eye bedtime','pound mix cloth apply_eye bedtime','apply_eye']))
def j(a,b): return len(a&b)/len(a|b)
for F,expected in [(I,2),(O,1),([i|o for i,o in zip(I,O)],2)]:
    scores=[[j(F[a],F[b]) for b in (2,3,4)] for a in (0,1)]
    assert sum(row[i]>max(v for k,v in enumerate(row) if k!=i) for i,row in enumerate(scores))==expected
assert j(O[1],O[3])==0.4 and j(O[1],O[4])==0.5
A=set('swallow honey sealed_vessel furnace powder storage application eye bedtime'.split())
B=set('wormwood rosewater human_milk mixing application eye'.split())
Y=set('swallow powder wormwood rosewater human_milk mixing application eye bedtime'.split())
D=set('donkey_milk application eye'.split())
assert [[round(j(a,b),6) for b in (A,Y,D)] for a in (A,B)]==[[1,0.384615,0.2],[0.153846,0.666667,0.285714]]
# Abstract identities, not diplomatic transcriptions.
C=((1,2,3),(4,5,6),(7,8,9)); H=C; G=((1,2,3),(5,4,6),(7,8,9))
for witness,expected in [(H,9),(G,7)]:
    assert sum(a==b for x,y in zip(C,witness) for a,b in zip(x,y))==expected
    assert sum(set(x)==set(y) for x,y in zip(C,witness))==3
# Cross-genre detector adverse control from A48.
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
assert re.search(r'\bvise\s+(?:pisano|skazano|recenim)\b',norm('i na to više pisano'))
```

## A46–48 and cumulative obligations

A46: Ljutić 2023 [thesis](https://repository.ffri.uniri.hr/theses/ffri%3A3669/show-file/0), p. 30 notes 117–120: audit confirmed the Ibid. chain is defective (the cited 2000 article occupies pp. 189–190, not 68–69). Four traceable references plus one provisional occurrence; do not assert original attribution until Milčetić 1913 pp. 65–69 are obtained. Check note 119 as well. Carried from audit, not newly inspected here. A47: the seven Karlobag directional references do not establish cross-leaf movement; modern edition pages are not medieval leaf boundaries. The Cambridge control above establishes a cross-quire address in a different witness. Related exemplars prevent treating Karlobag and Strohal material as independent train/test populations. A48: Džanić 2015, *Glagolski oblici u bosaničnim pravnim tekstovima*, p. 141, P22:108,20 ([repository indexed page](https://repository.ffri.uniri.hr/islandora/object/ffri%3A396/datastream/PDF/view#page=142), [URN](https://urn.nsk.hr/urn:nbn:hr:186:771282)), supplies a legal-domain occurrence of the frozen detector's phrase. Indexed text confirmed; original legal witness unavailable. This is a reference-construction hit, not evidence for medical genre, Glagolitic script, or geography. Five selected medical occurrences contain three distinct normalized constructions; exact original negative strings still missing. Separate tasks and hold out entire lineages. A38–45 remain as previously qualified; do not silently promote unpublished corrections or remove open obligations. No independent source-fixed MS 408 reading or new canonical gate closure.

## Independent audit addendum (3 December 2026): A49–A52

The earlier findings and adverse controls above remain visible. The following qualifications are required before using them in a larger experiment.

- **A49, address convention.** The Cambridge catalogue also describes two preliminary leaves, modern foliation/quire signatures and H. L. Pink's 1956 pre-rebinding collation notes. If the original counting convention included two preceding leaves, address seven maps to current f. 5 and its continuation remains at f. 6 without any physical rearrangement. This is a mathematical alternative, not established historical fact: the preliminary leaves are not established as original members of the first quire. The reference expressly names that quire. Inspect the notes and original leaf construction before choosing between the offset, other address conventions, mistaken references, and rearrangement. The 3,840-state obstruction remains valid only for the declared model.
- **A50, feature sensitivity.** Removing the generic operation `apply_eye` from the operations-only representation changes the second recipe's scores against later A/B/control from 0.166667/0.400000/0.500000 to 0.090909/0.250000/0.000000, restoring both correct first-ranked pairs. This is a post-hoc sensitivity, not a validated new scoring protocol. Keep the original 1/2 adverse result and the reduced 2/2 result; freeze generic-feature inclusion and use length-matched negatives.
- **A51, source-level terminology.** The word annotated as `wormwood` is historical `pelina`; species identity is unresolved. The canonical materials dossier documents geographically variable use of `pelin`. Replacing the label with `pelin` and grouping `swallow_powder` under its biological source preserves 2/2 ingredient-only retrieval but changes earlier A versus later B from 0 to 0.2. Keep the historical form, biological source, preparation, proposed taxon and uncertainty as separate fields. Do not count inferred modern taxonomy as independent evidence.
- **A52, fourth formula witness.** Olsan, pp. 20–22 and p. 33 nn. 88–93, also describes British Library Royal MS 12 B XXV. The selected Latin formula components substitute Jesus for the Holy Spirit, giving 8/9 ordered and 2/3 unordered-group agreement with Cambridge; Harley remains 9/9 and 3/3, Digby 7/9 and 3/3. Exact folio and inscription dating are outstanding. [Harrington 2019](https://doi.org/10.1017/9781787445598.008) independently identifies the Digby main charm collection, ff. 28r–33v, and distinguishes later additions. The codex-date discrepancy remains distinct from inscription dating.

These are controls on historical reasoning, not new MS 408 matches. No physical examination, script/language identification or provenance admission results.

```python
# Reuse I, O, C and j from the executable fixture above.
assert 5 + 2 == 7 and 6 + 2 == 8
R = [a - {"apply_eye"} for a in O]
assert [round(j(R[1], R[b]),6) for b in (2,3,4)] == [0.090909,0.25,0.0]
def first_rank(F):
    scores = [[j(F[a], F[b]) for b in (2,3,4)] for a in (0,1)]
    return sum(row[i] > max(v for k,v in enumerate(row) if k != i)
               for i,row in enumerate(scores))
assert first_rank(R) == 2
J = [{("pelin" if w == "wormwood" else "swallow" if w == "swallow_powder" else w)
      for w in a} for a in I]
assert first_rank(J) == 2 and j(J[0],J[3]) == 0.2
royal = ((1,2,10),(4,5,6),(7,8,9))  # abstract one-component substitution
assert sum(a == b for x,y in zip(C,royal) for a,b in zip(x,y)) == 8
assert sum(set(x) == set(y) for x,y in zip(C,royal)) == 2
```

Original local consolidation artifact SHA-256: `1e7ed056379f9b03ed3b75f360c71195884ae041489ac3b425760812c78506f8`. The current document adds the audit corrections rather than replacing or suppressing the historical adverse results. The original executable fixture and the reduced-operation and source-term sensitivities were replayed before publication.
