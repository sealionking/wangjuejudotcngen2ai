---
title: "Li⁺/Mg²⁺ Competition: A Critical Audit of an Over-propagated Claim"
slug: li-mg-competition-audit-en
icon: Atom
color: "#e8590c"
status: published
category: Neurometabolism
demoUrl: ""
githubUrl: https://github.com/sealionking/wangjuejudotcngen2ai
date: 2026-12-19
tags: [lithium, magnesium competition, neurometabolism, critical review, concept audit]
order: 4
en:
  title: "Li⁺/Mg²⁺ Competition: A Critical Audit of an Over-propagated Claim"
  excerpt: The claim that lithium works by competing with Mg²⁺ at magnesium-dependent enzymes fails as an unconditional statement. It survives only under strict site-level constraints — and IMPase, the most cited lithium target, is not a competitive case at all.
---

# The "Li⁺/Mg²⁺ Competition" Claim: A Critical Review of an Unconstrained Concept and Its Boundaries

**Author**: DiVo Gen²AI (0Lithiumneurometabolism project)
**Date**: 2026-12-19
**Tags**: #lithium #magnesium-competition #neurometabolism #critical-review #concept-audit

---

## 1. The Question

"Lithium exerts its therapeutic effect by competing with Mg²⁺ for the metal-binding sites of Mg²⁺-dependent enzymes" is one of the most frequently cited mechanistic statements in lithium pharmacology. This review subjects the claim to critical scrutiny: **we do not accept it as a premise; we first audit whether it is scientifically sound**. The motivation is a simple methodological stance — frequency of citation and truth are two different things, and the more a concept is used everywhere, the more it must first pass the filters of physical chemistry and primary evidence.

## 2. Popular Forms and the Propagation Path

The claim circulates in three forms of decreasing strength:

- **Strong form (sweeping)**: "Li⁺ competes for Mg²⁺ sites and inhibits Mg²⁺-dependent enzymes" — no constraints; typical of one-sentence mechanism overviews in review introductions;
- **Middle form (theme)**: "Li⁺/Mg²⁺ competition is the underlying theme of lithium's pharmacological mechanisms" — the original authors themselves marked it as *putative*[^brown_tracy_2006];
- **Weak form (typed)**: system-specific kinetic statements (e.g., "Li⁺ inhibits GSK-3 competitively with respect to Mg²⁺")[^ryves_harwood_2001].

The typical accident in propagation: weak-form experimental findings are generalized into the middle-form hypothesis, then lose the "putative" qualifier in secondary citation and harden into strong-form "fact." Constraints decay with every round of re-citation.

## 3. Physicochemical Audit

At the bare-ion level, the case for Li⁺/Mg²⁺ interchangeability rests almost entirely on "similar radii":

| Property | Li⁺ | Mg²⁺ |
|---|---|---|
| Charge | +1 | +2 |
| Bare ionic radius | 0.076 nm | 0.065–0.072 nm |
| Enthalpy of hydration | −520 kJ/mol | −1921 kJ/mol[^libretexts_hydration] |
| First-shell water exchange | fast (ns) | slow (μs)[^grotz_2022] |

Similar radii are a fact. But a monovalent ion replacing a divalent one is intrinsically disadvantaged electrostatically: Mg²⁺ gains far more from entering a site than Li⁺ does. Thermodynamic corollary: **by default, Mg²⁺ sites select Mg²⁺; if Li⁺ can displace Mg²⁺ at some site, that site must have special structural conditions**. "Competition" therefore cannot be a general chemical property of Li⁺ — it can only be a property of particular protein sites. The sweeping form is already refuted at this level.

## 4. The Quantitative Verdict: Site-Property Theory (Dudev & Lim 2011)

Dudev & Lim performed the most rigorous quantitative study of this question to date (DFT + continuum free-energy calculations)[^dudev_lim_2011]:

1. The feasibility of Li⁺/Mg²⁺ displacement is governed by the **net charge of the metal complex** (number of metal cations vs. negatively charged ligands) and by **solvent exposure of the site**; a metal-bound phosphate offsets charge and markedly improves Li⁺ feasibility;
2. Buried sites lined by dense Asp/Glu ligands always select Mg²⁺;
3. This resolves lithium's selectivity puzzle — the known lithium-target enzymes happen to have "displaceable" site features, while Mg²⁺ proteins essential to cell survival have the opposite, buried character;
4. Cellular compartments further protect essential enzymes by maintaining high Mg²⁺-to-competitor concentration ratios.

This is the work that turns "competition" from a slogan into a computable predicate: given a structure, displacability is predictable.

## 5. System-by-System Evidence Audit: Competitive vs. Trapping Types

Returning to the primary kinetic and structural evidence for each major "lithium target":

**GSK-3 (competitive type; hardest evidence)**: steady-state kinetics show inhibition varying with [Mg²⁺] but not with substrate or ATP, conserved across species[^ryves_harwood_2001]; dual Li⁺/Be²⁺ inhibition analysis suggests two Mg²⁺ sites[^stambolic_2001]. Genuine competition in the kinetic sense.

**IMPase (trapping type; mechanism long mislabeled)**: steady-state kinetics are **uncompetitive with respect to substrate and noncompetitive with respect to Mg²⁺**[^pollack_1993]; structural and mutagenesis work supports a product-trapping model — Li⁺ binds the post-hydrolysis enzyme–Mg²⁺–phosphate complex and locks the intermediate[^bone_2002]. The most cited "lithium target" is, mechanistically, not a competition case at all.

**G-protein transducin (direct biophysical evidence)**: ⁷Li T1 relaxation and an Mg²⁺ fluorophore directly detected competition on purified protein and membrane preparations[^mota_defreitas_2004]; functionally, Mg²⁺ reverses lithium's inhibition of receptor–G-protein coupling[^avissar_1991]. In vitro systems; physiological extrapolation must be flagged.

**PGM, PFK (inhibition established; typing pending)**: PGM inhibition in vivo with IC₅₀ values is documented[^masle_2000]; PFK inhibition is competitive with respect to ATP/Mg²⁺[^pfk_1981]. Definitive mechanism typing (competition vs. trapping) is missing for both.

## 6. Anatomy of a Concept Accident: Why the Word Gets Abused

This case is a textbook sample of concept drift, with three mechanisms:

1. **Vocabulary tax**: "competition" is a vivid everyday word; it costs fewer characters and less reader effort than "uncompetitive intermediate trapping";
2. **Re-citation decay**: each round of re-citation strips one layer of constraints (site features, kinetic category, concentration range) until only "Li⁺ grabs Mg²⁺'s seat" remains;
3. **Narrative seduction**: "one simple ion, one unifying mechanism" is too good a story; the urge to audit is anesthetized by narrative completeness.

Replacing factually strict constructs with rhetorically convenient ones — and then using the convenient as if it were strict — is among the most persistent bad habits in scientific writing. Our disciplinary answer is rejection by default: any mechanistic statement must point back to a specific system, a specific kinetic category, and specific evidence, or it is not used.

## 7. Terminology Reform

| Banned | Use instead |
|---|---|
| "Li⁺/Mg²⁺ competition" (bare) | "competitive displacement (GSK-3 type)" / "intermediate trapping (IMPase type)" / the fully constrained form: "at solvent-accessible, phosphate-ligated Mg²⁺ sites, Li⁺ can thermodynamically feasibly displace Mg²⁺" |
| "Mg²⁺-dependent enzymes are inhibited by lithium" | named system + kinetic category + evidence grade |

## 8. Conclusion

As an unconditional proposition, "Li⁺/Mg²⁺ competition" fails. As a proposition constrained by **site structural features**, it partially holds — and a quantitative theory already exists (Dudev & Lim 2011) that supplies computable criteria. The sweeping version in mainstream reviews is concept drift; in the IMPase case even the kinetic category is mislabeled. The implications for downstream computational work are direct: screening filters should use site structural features (computable), and mechanistic modeling must be typed by system (free-enzyme models for the competitive type; E–Mg²⁺–Pi intermediate models for the trapping type).

## References

[^brown_tracy_2006]: Is competition between Li+ and Mg2+ the underlying theme in the proposed mechanisms for the pharmacological action of lithium? https://pubmed.ncbi.nlm.nih.gov/16618096/. 2006.
[^ryves_harwood_2001]: Ryves WJ, Harwood AJ. Lithium inhibits glycogen synthase kinase-3 by competition for magnesium. https://pubmed.ncbi.nlm.nih.gov/11162580/. 2001.
[^stambolic_2001]: GSK-3 inhibition by lithium and beryllium suggests the presence of two magnesium binding sites. https://pubmed.ncbi.nlm.nih.gov/11798168/. 2001.
[^dudev_lim_2011]: Dudev T, Lim C. Competition between Li+ and Mg2+ in metalloproteins. Implications for lithium therapy. J Am Chem Soc. https://pubmed.ncbi.nlm.nih.gov/21595457/. 2011.
[^pollack_1993]: Probing the role of metal ions in the mechanism of inositol monophosphatase by site-directed mutagenesis. https://pubmed.ncbi.nlm.nih.gov/8223565/. 1993.
[^bone_2002]: Crystal structure of an enzyme displaying both inositol-polyphosphate-1-phosphatase and 3'-phosphoadenosine-5'-phosphate phosphatase activities. https://pubmed.ncbi.nlm.nih.gov/11812139/. 2002.
[^mota_defreitas_2004]: Competition between lithium and magnesium ions for the G-protein transducin. https://pubmed.ncbi.nlm.nih.gov/15134914/. 2004.
[^avissar_1991]: Magnesium reversal of lithium inhibition of beta-adrenergic and muscarinic receptor coupling to G proteins. https://pubmed.ncbi.nlm.nih.gov/1846545/. 1991.
[^masle_2000]: Phosphoglucomutase is an in vivo lithium target in yeast. https://pubmed.ncbi.nlm.nih.gov/11500487/. 2000.
[^pfk_1981]: Lithium inhibition of phosphofructokinase. https://pubmed.ncbi.nlm.nih.gov/6455502/. 1981.
[^libretexts_hydration]: Chieh C. Enthalpy of Hydration, Chemistry LibreTexts. https://chem.libretexts.org/@api/deki/pages/444403/pdf/5.8%253A+Enthalpy+of+Hydration.pdf.
[^grotz_2022]: Grotz KK, Schwierz N. Optimized Magnesium Force Field Parameters for Biomolecular Simulations. J Chem Theory Comput. https://pubs.acs.org/jctcce/article/18/1/526/576195/. 2022.
