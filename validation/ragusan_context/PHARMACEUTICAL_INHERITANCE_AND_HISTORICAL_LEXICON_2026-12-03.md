# Pharmaceutical inheritance, historical lexicon and ambiguous botanical identities

3 December 2026. Comparative research only. Consolidated from ZFD-DISC-20261203-12 and independent ZFD-VAL-20261203-12, completed at 11:09:14 and 11:13:26 Eastern respectively. Source revision `4577a7fab5b4c7905cd038f7b9556f24fbfcc029`. Supplements [Croatian medical comparanda](../../docs/CROATIAN_MEDICAL_COMPARANDA.md), [Bohemian comparanda](BOHEMIAN_COMPARANDA_VALIDATION_2026-12-03.md), [physical references and textual inheritance](PHYSICAL_REFERENCES_AND_TEXTUAL_INHERITANCE_2026-12-03.md) and [the frozen language comparison](../evidence_audit/FROZEN_LANGUAGE_COMPARISON_2026-12-03.md). No new MS 408 reading, script, language, genre, translation or provenance admission. No change to the fixed key, datasets, or canonical claim ledger.

## LANG-04: dated lexical controls

Masaryk University's Herbaria manuscripta catalogue identifies Moravian Provincial Archive (Cerroni collection), Brno, G 12 II 87, *Herbarius* attributed to Christian of Prachatice, ff. 2v–26v, as copied by Mathias of Zlín and completed in Dolní Kounice on 28 July 1416. The [transcribed colophon](https://herbaria.phil.muni.cz/en/node/352) specifies the Tuesday after St Anne's feast; the [manuscript record](https://herbaria.phil.muni.cz/en/node/259) supplies the date and place. Independently calculated Julian day numbers for July 26 and 28 are 2238459 and 2238461, respectively Sunday and Tuesday. This establishes consistency with the recorded date, not independent dating of every gloss. It falls within the published MS 408 parchment interval (1404–1438, 95.4%; see E01 in [existing evidence](EVIDENCE.json)); that interval dates substrate, not inscription.

| Witness | Date | Locus | Recorded form | Source |
|---|---|---|---|---|
| G 12 II 87, Brno | 1416 | f. 2v | peliniek (Old Czech); wermuthe (German); absintheum (Latin heading) | [Entry 1](https://herbaria.phil.muni.cz/en/node/490) |
| I F 35, National Library, Prague | c. 1426–1431 | f. 61r | pelynek (catalogue also normalizes pelyněk) | [Entry 1](https://herbaria.phil.muni.cz/en/node/339) |
| G XXI, Prague Metropolitan Chapter Library | before 1436 | f. 193r | pelynek | [Entry 17](https://herbaria.phil.muni.cz/en/node/843) |

All three are assigned Artemisia absinthium by the database. The [species index](https://herbaria.phil.muni.cz/index.php/en/taxonomy/term/77) lists six indexed occurrences under two herbal titles (Christian's Herbarius and Galganum, including its Czech version). Six indexed entries are not six independent attestations of one vernacular form or six independent textual families. This supports a counterexample to Croatian exclusivity of the pelin root, not a quantitative estimate of its geographic discriminating power. The historical Croatian use remains compatible; neither an isolated root nor its botanical interpretation distinguishes manuscript production locations. No manuscript pixels were acquired. Date and gloss layers require adjudication against original pages.

## TEXT-13: recipe overlap and adverse operation/order controls

Dürrigl and Fatović-Ferenčić, “Hrvatskoglagoljske ljekaruše – zapisi između retorike i empirije,” Slovo 74 (2024), 17–43, [DOI](https://doi.org/10.31745/s.74.5), [PDF](https://hrcak.srce.hr/file/470862), printed p. 27 n. 29 (PDF index 10), transcribes HAZU IV d 56, f. 10r–v. Consolidation visually inspected the rendered page. The preparation names celandine, rue, fennel and woman's milk. It distinguishes the learned Latin name from Croatian rosopastь. The text includes collecting/pulling herbs, crushing them together, expressing juice, adding milk and applying the preparation. The predecessor's four-operation representation (crush, express, mix, apply_eye) is deliberately coarse; it is not an exhaustive diplomatic annotation and omits collection. The printed page's surrounding plant list refers to the medical collections collectively, not exclusively this recipe.

Thomas of Cantimpré, Liber de natura rerum, ed. 1973, book I, De oculis, printed pp. 18–19 [edition preview](https://api.pageplace.de/preview/DT0400.9783110839036_A19978632/preview-9783110839036_A19978632.pdf#page=32), contains a verse combining fennel, vervain, rose, celandine and rue in an eye preparation. The surrounding text includes the four other comparator preparations below. This is a text-level check of the edition; screenshot retrieval failed and no original codex was inspected. There are further eye preparations in the chapter, so this five-item set is retrospective and not exhaustive. Shared ingredients establish overlap, not ancestry.

Jaccard similarity is intersection size divided by union size; ingredient identities collapse plant parts and preparations, and operation labels have equal weight. No unknown operation is imputed. Source wording and these coarse labels must remain separate.

| Comparator | Ingredient similarity | Operation similarity | Combined similarity |
|---|---:|---:|---:|
| Five-herb verse | 0.500 | 0.000 | 0.272727 |
| Celandine only | 0.250 | 0.400 | 0.333333 |
| Milk and rosewater | 0.200 | 0.250 | 0.222222 |
| Rue and honey | 0.200 | 0.500 | 0.333333 |
| Celandine mixture | 0.142857 | 0.500 | 0.272727 |

The five-herb verse ranks first only in the ingredient representation. Its combined score is tied with the celandine mixture and lower than two other comparators. The zero operation overlap is a property of the explicit coding (make_water), not proof that the historical preparers did not share actions. A more complete annotation and alternative inclusion rules must be declared before any larger evaluation. The later Rostock witness (Göttingen 8° Cod. Ms. hist. nat. 51, f. 297v, 1528) reverses rue and celandine relative to Thomas; see [Wolfinger's provisional catalogue](https://diglib.hab.de/?catalog=Wolfinger&db=mss&id=goe-sub-hist-nat-51&list=ms&mode=print). Restricting to the three shared ingredient identities gives Croatian order celandine/rue/fennel; Thomas fennel/celandine/rue (1/3 ordered pairs agree); Rostock fennel/rue/celandine (0/3). This does not rule out copying with reordering, verse conventions, or practical adaptation. Neither representation has been validated on a lineage-held-out benchmark.

## BOT-01/02 and GEO-01: uncertain taxa and trade inference

The [1416 acacia entry](https://herbaria.phil.muni.cz/en/node/824), G 12 II 87 f. 2v, assigns both Acacia nilotica and Prunus spinosa as alternative modern identifications by Jiří Danihelka. [Prague I F 35, entry 5](https://herbaria.phil.muni.cz/en/node/339), f. 61v, has the vernacular gloss trnky but no modern identification on that record. The gloss is consistent with blackthorn; it is not a specimen identification or proof of which substance the 1416 author used. A historical drug name may encode imported material, substitute, inherited knowledge or functional category; neither trade nor production location follows from a dictionary label alone. The full passages and dated substitution controls remain acquisition targets.

The eleven plant identifications on Slovo p. 27 and the first twenty indexed entries of [Prague G XXI, Czech Galganum, ff. 192r–195r](https://herbaria.phil.muni.cz/en/node/843) form unequal, non-random subsets. In fact, entries 1–20 occupy ff. 192r–193r, not the entire herbal. Consolidation checked their displayed taxa and reconstructed the exact fixture below. The database lists 51 entries; the remaining 31 were not retrieved by validation. The three multi-candidate rows (6 mustard, 10 rose, 18 nettle) have 3, 3 and 2 alternatives. At the catalogue's taxonomic resolution (normalizing obvious spelling errors in the Croatian article and using the displayed current names rather than counting synonyms), all 18 single-candidate assignments preserve the same shared species and genera.

| Representation | Czech species count | Shared species | Species Jaccard | Czech genus count | Shared genera | Genus Jaccard |
|---|---:|---|---:|---:|---|---:|
| Union of all candidates | 25 | 2 | 2/34 | 19 | 3 | 3/27 |
| Each of 18 assignments | 20 | 2 | 2/29 | 18 | 3 | 3/26 |

Shared species: Ruta graveolens, Artemisia absinthium. Shared genera: Ruta, Artemisia, Rosa. The union includes mutually alternative identifications and is not a confirmed biological inventory. The genus denominator depends on taxonomic convention (e.g. treating Rhamphospermum separately from Sinapis as the database does). The Croatian list's uncertain taxonomic identifications were held fixed; the result does not resolve those uncertainties or other classification conventions. Neither overlap is a geographic probability or a measured Voynich correspondence.

## ICON-01: alternative illustration roles

Wolfinger's [provisional Göttingen catalogue](https://diglib.hab.de/?catalog=Wolfinger&db=mss&id=goe-sub-hist-nat-51&list=ms&mode=print), physical description and entries 224r, 235v, 236r, 309v, describes a crayfish associated with a named human disease, pig and sheep associated with their respective veterinary conditions, and a rose associated with Gesichtsrose. The catalogue explicitly interprets the disease-name images as aids to recognition and finding the passage. [Handschriftencensus 3671](https://handschriftencensus.de/3671) independently records the paper miscellany, Rostock and 1528. These are catalogue-level observations/interpretations, not a new visual inspection or a contemporary MS 408 workshop match. The examples establish a useful comparison class in which drawings need not be ingredients. The intentional mnemonic/navigation role remains a hypothesis to assess on original folio images; no Voynich image classification was performed.

## Reproducible checks

The following compact standard-library fixture reconstructs the predecessor's numerical tests from the above source-fixed annotations. It was independently replayed during consolidation using equivalent set and integer operations. The taxon rows are explicit so that the 18-assignment result can be reproduced without relying on the earlier aggregate. These are historical analytical categories, not medical advice or a newly created manuscript transcription.

```python
from itertools import product, combinations
from fractions import Fraction

def S(s): return set(s.split())
def J(a,b): return Fraction(len(a&b),len(a|b))
C=S("celandine rue fennel milk")
O=S("crush express mix apply_eye")
rows=[
 ("fennel vervain rose celandine rue","make_water"),
 ("celandine","collect express apply_eye"),
 ("milk rosewater","apply_eye"),
 ("rue honey","mix apply_eye"),
 ("celandine wine honey pepper","crush apply_eye")
]
scores=[(J(C,S(i)),J(O,S(o)),J(C|O,S(i)|S(o))) for i,o in rows]
assert scores==[
 (Fraction(1,2),0,Fraction(3,11)),
 (Fraction(1,4),Fraction(2,5),Fraction(1,3)),
 (Fraction(1,5),Fraction(1,4),Fraction(2,9)),
 (Fraction(1,5),Fraction(1,2),Fraction(1,3)),
 (Fraction(1,7),Fraction(1,2),Fraction(3,11))]
order=["celandine","rue","fennel"]
def agree(t):
    return sum(t.index(a)<t.index(b) for a,b in combinations(order,2))
assert agree(["fennel","celandine","rue"])==1
assert agree(["fennel","rue","celandine"])==0
def jdn(y,m,d):
    a=(14-m)//12; y=y+4800-a; m=m+12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083
assert [jdn(1416,7,d) for d in (26,28)]==[2238459,2238461]
assert [jdn(1416,7,d)%7 for d in (26,28)]==[6,1]

hr=S("Ruta_graveolens Chelidonium_majus Foeniculum_vulgare Thymus_serpyllum Asparagus_officinalis Verbena_officinalis Rosa_canina Crocus_sativus Artemisia_absinthium Citrus_sinensis Vicia_faba")
cz=S("Allium_cepa Allium_ameloprasum Raphanus_sativus Armoracia_rusticana Brassica_rapa Papaver_somniferum Inula_helenium Cannabis_sativa Viola_odorata Salvia_officinalis Ruta_graveolens Hyssopus_officinalis Petroselinum_crispum Artemisia_vulgaris Artemisia_absinthium Nasturtium_officinale Marrubium_vulgare")
alternatives=[
 S("Sinapis_alba Sinapis_arvensis Rhamphospermum_nigrum"),
 S("Rosa_centifolia Rosa_damascena Rosa_gallica"),
 S("Urtica_urens Urtica_dioica")]
def G(s): return {x.split("_")[0] for x in s}
def check(s,ns,ng,js,jg):
    assert (len(s),len(G(s)))==(ns,ng)
    assert s&hr==S("Ruta_graveolens Artemisia_absinthium")
    assert G(s)&G(hr)==S("Ruta Artemisia Rosa")
    assert (J(s,hr),J(G(s),G(hr)))==(js,jg)
check(cz.union(*alternatives),25,19,Fraction(2,34),Fraction(3,27))
assignments=list(product(*alternatives))
assert len(assignments)==18
for choices in assignments:
    check(cz|set(choices),20,18,Fraction(2,29),Fraction(3,26))
print("All fixture assertions passed")
```

## Dispositions and next dependencies

- LANG-04 supported at catalogue-transcription level; root exclusivity refuted, historical language classification unresolved.
- TEXT-13 overlap supported; invariant first rank across the tested representations refuted; direct inheritance unresolved.
- BOT-01 supported catalogue ambiguity and gloss, actual historical substance unresolved. BOT-02 partial-inventory arithmetic reproduced under the stated assumptions; full comparable inventory outstanding.
- ICON-01 catalogue associations supported; original-image and intentional-use test outstanding.
- GEO-01 do not infer import necessity from an ambiguous drug name. Compare actual plant parts, preparation and indications with dated Italian, Ragusan, Zadar, northern-Adriatic and Central European controls.

Freeze independently annotated, length/condition-matched recipes, retain ingredient/operation/quantity/order separately and hold out entire textual lineages. Obtain the original Moravian and Prague pages and establish the hand/annotation layers. The earlier publication backlog remains pending as separately documented; no original unavailable artifact is represented as recovered. This report preserves the negative results rather than treating contextual matches as a geographical ranking.
