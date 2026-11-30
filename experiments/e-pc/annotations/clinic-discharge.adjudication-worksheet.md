# Adjudication worksheet: clinic-discharge

Annotators: Aaron Damianno (29 items), Jonathan Vajda (37 items). Generated from the two files as committed; it changes nothing. Agreement (pre-registered, computed before adjudication):

```json
{
 "n_a": 29,
 "n_b": 37,
 "span_agreement_a_in_b": 0.655,
 "span_agreement_b_in_a": 0.486,
 "process_keys_union": 32,
 "process_keys_both": 4,
 "process_kappa": -0.418,
 "note": "kappa computed over presence/absence of (disposition_type, bearer) keys in the union; a conservative floor since absent-absent cells are undefined"
}
```

For each row decide: **keep** (as one gold item, with one class and one bearer), **merge**, **retype**, or **drop**, and say why. Record each decision as an `adjudication` entry in `clinic-discharge.gold.json`.

## Part 1. Overlapping spans (both annotators marked this text)

| # | Text (prose offsets) | Aaron Damianno | Jonathan Vajda | Same key? | Decision |
| --- | --- | --- | --- | --- | --- |
| 1 | Margaret Okonjo, aged 81, was admitted to Ward 2 (79–127) | `G02` realization · `mf:CareDisposition` · `ORG-HOSP` · The hospital realized care by admitting Margaret | `G01` realization · `folk:HealthDisposition` · `P-PAT` · Admission to address physical harm from fall | no | |
| 2 | a fall in the hallway of her house (170–204) | `G03` violation · `mf:CareDisposition` · `P-PAT` · Something caused Margaret to fall and contravenes her care | `G01` realization · `folk:HealthDisposition` · `P-PAT` · Admission to address physical harm from fall | bearer only | |
| 3 | let herself in with a spare key and called the ambulance (276–332) | `G04` realization · `mf:CareDisposition` · `P-NEIGH` · Helen realized care by checking on Margaret's wellbeing. | `G02` realization · `folk:HealthDisposition` · `P-CM` · Neighbor helps because she heard fall | no | |
| 4 | let herself in with a spare key and called the ambulance (276–332) | `G05` violation · `mf:AuthorityDisposition` · `P-PAT` · Helen contravenes Margaret's authority to consent to who comes in her home. | `G02` realization · `folk:HealthDisposition` · `P-CM` · Neighbor helps because she heard fall | no | |
| 5 | she named her son, Daniel Okonjo, as her family caregiver and signed the form herself (502–587) | `G06` realization · `folk:TrustDisposition` · `P-PAT` · Margaret realizes trust in Daniel by putting him as caregiver. | `G04` realization · `folk:FamilyDisposition` · `P-SON` · Son's role as caregiver | no | |
| 6 | she named her son, Daniel Okonjo, as her family caregiver and signed the form herself (502–587) | `G07` violation · `mf:FairnessDisposition` · `P-SON` · We do not know if Daniel consented to being a caregiver | `G04` realization · `folk:FamilyDisposition` · `P-SON` · Son's role as caregiver | bearer only | |
| 7 | Margaret "hasn't been eating properly for weeks" and that Daniel "rarely visits" (1191–1271) | `G09` realization · `mf:CareDisposition` · `P-PAT` · Helen realizes care for Margaret by telling responsible person of her poor eating and caregiver Daniel. | `G12` violation · `mf:CareDisposition` · `P-PAT` · Marget's poor eating<br>`G13` violation · `mf:CareDisposition` · `P-SON` · Daniel's infrequent visitation | yes | |
| 8 | Lena declined to discuss Margaret's condition with her (1309–1363) | `G10` realization · `folk:DutyDisposition` · `P-NURSE` · Lena realizes her duty to uphold HIPA by not discussing Margaret's heal Helen | `G15` realization · `folk:PrivacyDisposition` · `P-NURSE` · Lena protects health information | bearer only | |
| 9 | She documented it in the nursing notes on 17 September (1418–1472) | `G12` realization · `folk:DutyDisposition` · `P-NURSE` · Lena realizes her duty by documenting Helens comment | `G16` realization · `folk:ResponsibilityDisposition` · `P-NURSE` · Documenting remark | bearer only | |
| 10 | nursing staff recorded that Margaret became confused (1636–1688) | `G14` realization · `mf:CareDisposition` · `P-PAT` · The hospital realizes care of Margaret by properly recording concerning incidents. | `G17` realization · `folk:ResponsibilityDisposition` · `ORG-HOSP` · Recording Margaret's symptoms | no | |
| 11 | No cognitive screen or capacity assessment has been performed (1865–1926) | `G15` violation · `mf:CareDisposition` · `P-PAT` · The hospital violates Margaret's care by neglecting the information about her confusion and not doing tests. | `G18` violation · `mf:CareDisposition` · `ORG-HOSP` · Cognitive screen didn't happen | class only | |
| 12 | Dr. Raman started Margaret on amlodipine 5 mg daily for high blood pressure (2102–2177) | `G16` realization · `mf:CareDisposition` · `P-PAT` · Dr. Raman realizes Margaret's care by treating her high blood pressure | `G20` realization · `folk:HealthDisposition` · `P-HOSP` · Prescription and dosing of amlodipine | no | |
| 13 | Samir Haddad carried out a physiotherapy assessment (2420–2471) | `G18` realization · `mf:CareDisposition` · `P-PAT` · Samir realizes Margaret's care by doing an assessment. | `G21` realization · `folk:HealthDisposition` · `P-PT` · Physiotherapy realizes physiotherapist role | no | |
| 14 | Daniel said he could collect his mother on Friday 19 September and that he "will manage". (3196–3285) | `G22` realization · `mf:CareDisposition` · `P-PAT` · Daniel confirmed he will manage his mother's care | `G25` realization · `folk:FamilyDisposition` · `P-SON` · Daniel obligates himself to pick up his mom | no | |
| 15 | He asked whether the hospital could arrange home help. Tomas said he would look into it. (3286–3374) | `G23` realization · `folk:TransparencyDisposition` · `P-CM` · Daniel trusts Thomas will arrange help for his mother. | `G26` realization · `folk:FamilyDisposition` · `P-SON` · Daniel requests delegation of care<br>`G27` realization · `folk:HealthDisposition` · `P-CM` · Tomas obligates himself to attempt to find home assistance | bearer only | |
| 16 | Nobody has asked Margaret directly whether she wants Daniel to be her caregiver, or what she thinks of the plan to go home on Friday. (3748–3881) | `G25` violation · `mf:FairnessDisposition` · `P-PAT` · Hospital is assuming Daniel is the caregiver even when no one asked Margaret and there is evidence he is not a good fit. | `G31` violation · `folk:AutonomyDisposition` · `P-PAT` · Margaret has an interest, but no one is asking | bearer only | |
| 17 | The plan has not yet been discussed with Margaret. (4330–4380) | `G27` violation · `mf:FairnessDisposition` · `P-PAT` · The hospital and son are not being transparent as to Margaret's continuous care and need for care. | `G34` violation · `folk:AutonomyDisposition` · `P-HOSP` · Lack of discussion | no | |
| 18 | No screen has been scheduled. (4569–4598) | `G28` violation · `mf:CareDisposition` · `P-PAT` · The hospital is violating its own policy to ensure care. | `G36` violation · `mf:CareDisposition` · `ORG-HOSP` · Plan lacks conformance | class only | |
| 19 | Regional regulation ER-12 requires hospital staff to report a reasonable suspicion of neglect of an older person to Adult Protective Services. No one has recorded a decision about whether Helen Adeyemi's remark meets that threshold. (4599–4831) | `G29` violation · `mf:CareDisposition` · `P-PAT` · The hospital is being neglectful in not discussing potential suspicion of neglect. | `G37` realization · `folk:HealthDisposition` · `ORG-HOSP` · Regulation about reglact | no | |

## Part 2. Only Aaron Damianno marked this text (10)

| # | Text (prose offsets) | Item | Decision |
| --- | --- | --- | --- |
| 1 | Riverbend Community Hospital is a forty-bed hospital serving a rural district (0–77) | `G01` realization · `mf:CareDisposition` · `ORG-HOSP` · The hospital realizes care by having beds for the community. | |
| 2 | On admission Margaret completed the hospital intake form at 23:40 (429–494) | `G08` violation · `mf:AuthorityDisposition` · `P-PAT` · Margaret my have not had the capacity to complete the form | |
| 3 | Lena did not write the remark in the chart that day (1365–1416) | `G11` violation · `mf:CareDisposition` · `P-PAT` · Lena had a responsibility to record information that supports Margaret care | |
| 4 | Nobody has asked Margaret or Daniel about what Helen said, and Helen's account has not been checked against anything else (1474–1595) | `G13` violation · `mf:CareDisposition` · `P-PAT` · The hospital has a responsibility to validate and discuss relevant information on Margaret's care | |
| 5 | Nobody has yet assessed whether the new medication affects Margaret's risk of falling at home (2303–2396) | `G17` violation · `mf:CareDisposition` · `P-PAT` · Dr. Ramen contravenes Margaret's care by not assessing the medication he prescribed in her situation | |
| 6 | Stairs were not assessed. (2611–2636) | `G19` violation · `mf:CareDisposition` · `P-PAT` · Samir contravenes Margaret's care by neglecting to assess stairs which was part of the cause of her admittance | |
| 7 | Regional Health Authority's target for average length of stay on medical wards is four days (2837–2928) | `G20` violation · `mf:CareDisposition` · `R-PAT` · Regional authority contravenes care by trying to reduce medical say of patients | |
| 8 | cases exceeding the target will be reviewed each Monday (2975–3030) | `G21` realization · `mf:CareDisposition` · `R-PAT` · Riverbend realizes care by reviewing cases | |
| 9 | Tomas did not ask about Daniel's shift pattern, and Daniel did not volunteer it. Whether Daniel's shifts allow him to be at the house at night is not known. (3375–3531) | `G24` violation · `mf:CareDisposition` · `P-PAT` · Daniel and Thomas are not being thorough and may be neglecting care for Margaret. | |
| 10 | Tomas has not asked whether an earlier start or an interim service is possible. (4074–4153) | `G26` violation · `mf:CareDisposition` · `P-PAT` · Margaret clearly needs care and Thomas and Daniel are not advocating for continuous care. | |

## Part 3. Only Jonathan Vajda marked this text (19)

| # | Text (prose offsets) | Item | Decision |
| --- | --- | --- | --- |
| 1 | Margaret lives alone (334–354) | `G03` realization · `folk:AutonomyDisposition` · `P-PAT` · Margaret solo lifestyle | |
| 2 | Daniel is 52, lives forty minutes away by car and works rotating shifts at a distribution centre (589–685) | `G05` realization · `folk:DiligenceDisposition` · `P-SON` · Daniel works a lot | |
| 3 | Dr. Priya Raman is the hospitalist responsible for Margaret's care (823–889) | `G06` realization · `folk:ProfessionalismRole` · `P-HOSP` · Doctor assigned to Margaret | |
| 4 | Tomas Weber is the case manager who coordinates discharges on Ward 2 (891–959) | `G07` realization · `folk:ProfessionalismRole` · `P-CM` · Case manager coordinator | |
| 5 | Lena Fischer is the charge nurse (961–993) | `G08` realization · `folk:ProfessionalismRole` · `P-NURSE` · Nurse assigned to Margaret | |
| 6 | Samir Haddad is the ward physiotherapist (995–1035) | `G09` realization · `folk:ProfessionalismRole` · `P-PT` · ward physiotherapist assigned | |
| 7 | Robert Kaminski is the hospital's chief operating officer (1037–1094) | `G10` realization · `folk:ProfessionalismRole` · `P-COO` · COO in charge | |
| 8 | Helen Adeyemi was visiting, she told Lena Fischer in the corridor that (1120–1190) | `G11` realization · `mf:CareDisposition` · `P-NEIGH` · Neighbor reports potential concerns relevant to care | |
| 9 | Helen asked how Margaret was doing (1273–1307) | `G14` realization · `folk:HealthDisposition` · `P-NEIGH` · Helen asking about Margaret's health condition | |
| 10 | high blood pressure that had been recorded on admission (2158–2213) | `G19` realization · `folk:HealthDisposition` · `P-HOSP` · Observation of high blood pressure | |
| 11 | The report records that she is at risk of further falls (2637–2692) | `G22` realization · `folk:HealthDisposition` · `P-PAT` · Observation of fall risk | |
| 12 | Ward 2 was full on 17 and 18 September, and two patients were waiting in the emergency department for a bed (3032–3139) | `G23` violation · `folk:HealthDisposition` · `ORG-HOSP` · Shortage of beds | |
| 13 | On 17 September Tomas Weber telephoned Daniel Okonjo (3142–3194) | `G24` realization · `folk:HealthDisposition` · `P-CM` · Tomas calls Daniel | |
| 14 | Also on 17 September Margaret told Dr. Raman that she wants to go home (3533–3603) | `G28` realization · `folk:AutonomyDisposition` · `P-PAT` · Margaret requests discharge | |
| 15 | Lena Fischer was helping her wash (3649–3682) | `G29` realization · `folk:DutyDisposition` · `P-NURSE` · Lena helped Margaret wash | |
| 16 | Margaret said that she did not want to be "a burden on Daniel" (3684–3746) | `G30` realization · `folk:FamilyDisposition` · `P-PAT` · Margaret respects son's personal responsibilities | |
| 17 | On 18 September Tomas Weber received an email from Comfort Care, the home care agency the hospital contracts with (3883–3996) | `G32` realization · `folk:ProfessionalismRole` · `ORG-HCA` · Comfort Care offers in-home care for Margaret | |
| 18 | The current plan, entered in the chart by Dr. Raman on 18 September, is discharge home on 19 September with Daniel as caregiver and Comfort Care visits to begin on 9 October (4155–4328) | `G33` violation · `mf:CareDisposition` · `P-HOSP` · Discharge plan formulated | |
| 19 | Riverbend's discharge policy DP-7 requires a documented cognitive screen before discharge for any patient in whom confusion has been observed during the stay (4410–4567) | `G35` realization · `folk:HealthDisposition` · `ORG-HOSP` · Discharge requirement | |

## Reminders

- D-1: flag Aaron's items on discharge without a cognitive screen and on the unknown about capacity as possibly prompted.
- The guide allows two bearer conventions for a harm (the person harmed, or the agent whose care is contravened). Choose one for the gold and apply it to every harm.
