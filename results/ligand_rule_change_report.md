# Ligand-assignment rule change: before / after

Before = results/logs committed at `HEAD`; after = working tree. No paper values are used here. The rule: a LINK to one component decides; otherwise the component with more contacts (polymer atoms within 4.5 A); the chain ID is only a tiebreak; every disagreement is flagged. Ligands on unlisted polymer chains are still dropped (audit only).

Ligand log rows: 145 before, 130 after (LINK-bonded residues are now one cluster per row). Compared at the level of atoms assigned per component per complex.

## 1. Ligand groups whose assignment changed

### 1got

Before:

| chain | resid | residue | assignment | n_atoms |
|---|---|---|---|---|
| G | 355 | GDP | component 2 | 28 |

After:

| chain | resid | residue | chain_id_component | contacts_comp1 | contacts_comp2 | evidence | assignment | n_atoms | flag |
|---|---|---|---|---|---|---|---|---|---|
| G | 355 | GDP | 2 | 269 | 0 | contacts | component 1 | 28 | chain ID component 2 disagrees |

### 4cpa

Before:

| chain | resid | residue | assignment | n_atoms |
|---|---|---|---|---|
| A | 308 | GLY | component 1 | 5 |
| I | 308 | ZN | component 2 | 1 |
| B | 308 | GLY | dropped | 5 |
| J | 309 | ZN | dropped | 1 |

After:

| chain | resid | residue | chain_id_component | contacts_comp1 | contacts_comp2 | evidence | assignment | n_atoms | flag |
|---|---|---|---|---|---|---|---|---|---|
| A | 308 | GLY | 1 | 31 | 11 | contacts | component 1 | 5 | contacts both components |
| B | 308 | GLY |  | 0 | 0 | unlisted polymer chain (dropped, audit only) | dropped | 5 |  |
| I | 308 | ZN | 2 | 16 | 4 | LINK to both, larger contacts | component 1 | 1 | contacts both components; linked to both components; chain ID component 2 disagrees |
| J | 309 | ZN |  | 0 | 0 | unlisted polymer chain (dropped, audit only) | dropped | 1 |  |

Complexes whose per-component ligand atom totals changed: 1got, 4cpa.

## 2. Changes in interface area B and non-protein fraction

Complexes with any change in B (> 1e-4 A^2): 4cpa, 1got

| pdb_code | B before | B after | comp1 atoms b/a | comp2 atoms b/a | non-protein area frac before | non-protein area frac after | interface atoms b/a | A/B/C before | A/B/C after |
|---|---|---|---|---|---|---|---|---|---|
| 1got | 3283.647 | 2489.793 | 2722/2750 | 3110/3082 | 0.1658 | 0.0 | 366/274 | 146/111/109 | 124/69/81 |
| 4cpa | 1193.028 | 1160.794 | 2442/2443 | 286/285 | 0.0552 | 0.0083 | 135/130 | 61/49/25 | 62/44/24 |

Other complexes whose Phase 3 counts/areas changed: none

## 3. Phase 3 Table 3 cells that changed

(The paper column and differences are shown for information only; nothing was adjusted.)

| section | category | quantity | group | column | before | after | paper | diff vs paper before | diff vs paper after |
|---|---|---|---|---|---|---|---|---|---|
| average_number | atoms_per_interface | interface | all_interfaces | ours_mean_of_complexes | 216.9583 | 215.6111 | 211 | 5.9583 | 4.6111 |
| average_number | atoms_per_interface | interface | all_interfaces | ours_pooled | 216.9583 | 215.6111 | 211 | 5.9583 | 4.6111 |
| average_number | atoms_per_interface | interface | protease_inhibitor | ours_mean_of_complexes | 210.0833 | 209.875 | 207 | 3.0833 | 2.875 |
| average_number | atoms_per_interface | interface | protease_inhibitor | ours_pooled | 210.0833 | 209.875 | 207 | 3.0833 | 2.875 |
| average_number | atoms_per_interface | interface | other_interfaces | ours_mean_of_complexes | 235.4839 | 232.5161 | 229 | 6.4839 | 3.5161 |
| average_number | atoms_per_interface | interface | other_interfaces | ours_pooled | 235.4839 | 232.5161 | 229 | 6.4839 | 3.5161 |
| A_number_fraction | contact | interface | all_interfaces | ours_mean_of_complexes | 0.5174 | 0.5163 | 0.51 | 0.0074 | 0.0063 |
| A_number_fraction | contact | interface | all_interfaces | ours_pooled | 0.5146 | 0.5129 | 0.51 | 0.0046 | 0.0029 |
| A_number_fraction | contact | interface | protease_inhibitor | ours_mean_of_complexes | 0.5575 | 0.5565 | 0.56 | -0.0025 | -0.0035 |
| A_number_fraction | contact | interface | protease_inhibitor | ours_pooled | 0.5514 | 0.5507 | 0.56 | -0.0086 | -0.0093 |
| A_number_fraction | contact | interface | other_interfaces | ours_mean_of_complexes | 0.4982 | 0.4965 | 0.49 | 0.0082 | 0.0065 |
| A_number_fraction | contact | interface | other_interfaces | ours_pooled | 0.499 | 0.4957 | 0.49 | 0.009 | 0.0057 |
| A_number_fraction | buried | interface | all_interfaces | ours_mean_of_complexes | 0.2274 | 0.2263 | 0.35 | -0.1226 | -0.1237 |
| A_number_fraction | buried | interface | all_interfaces | ours_pooled | 0.2232 | 0.2216 | 0.35 | -0.1268 | -0.1284 |
| A_number_fraction | buried | interface | protease_inhibitor | ours_mean_of_complexes | 0.2931 | 0.2921 | 0.40 | -0.1069 | -0.1079 |
| A_number_fraction | buried | interface | protease_inhibitor | ours_pooled | 0.2759 | 0.2752 | 0.40 | -0.1241 | -0.1248 |
| A_number_fraction | buried | interface | other_interfaces | ours_mean_of_complexes | 0.1997 | 0.198 | 0.32 | -0.1203 | -0.122 |
| A_number_fraction | buried | interface | other_interfaces | ours_pooled | 0.2041 | 0.2009 | 0.32 | -0.1159 | -0.1191 |
| B_area_fraction | contact | interface | all_interfaces | ours_mean_of_complexes | 0.7672 | 0.7666 | 0.76 | 0.0072 | 0.0066 |
| B_area_fraction | contact | interface | all_interfaces | ours_pooled | 0.7659 | 0.7647 | 0.76 | 0.0059 | 0.0047 |
| B_area_fraction | contact | interface | protease_inhibitor | ours_mean_of_complexes | 0.7876 | 0.7873 | 0.79 | -0.0024 | -0.0027 |
| B_area_fraction | contact | interface | other_interfaces | ours_mean_of_complexes | 0.7645 | 0.7633 | 0.75 | 0.0145 | 0.0133 |
| B_area_fraction | contact | interface | other_interfaces | ours_pooled | 0.7664 | 0.764 | 0.75 | 0.0164 | 0.014 |
| B_area_fraction | buried | interface | all_interfaces | ours_mean_of_complexes | 0.2297 | 0.2284 | 0.26 | -0.0303 | -0.0316 |
| B_area_fraction | buried | interface | all_interfaces | ours_pooled | 0.227 | 0.225 | 0.26 | -0.033 | -0.035 |
| B_area_fraction | buried | interface | protease_inhibitor | ours_mean_of_complexes | 0.2883 | 0.2877 | 0.32 | -0.0317 | -0.0323 |
| B_area_fraction | buried | interface | protease_inhibitor | ours_pooled | 0.2709 | 0.2704 | 0.32 | -0.0491 | -0.0496 |
| B_area_fraction | buried | interface | other_interfaces | ours_mean_of_complexes | 0.2075 | 0.205 | 0.24 | -0.0325 | -0.035 |
| B_area_fraction | buried | interface | other_interfaces | ours_pooled | 0.2144 | 0.2102 | 0.24 | -0.0256 | -0.0298 |
| B_area_fraction | main_chain | interface | all_interfaces | ours_mean_of_complexes | 0.199 | 0.1997 | 0.19 | 0.009 | 0.0097 |
| B_area_fraction | main_chain | interface | all_interfaces | ours_pooled | 0.1937 | 0.1947 | 0.19 | 0.0037 | 0.0047 |
| B_area_fraction | main_chain | interface | protease_inhibitor | ours_mean_of_complexes | 0.2405 | 0.2419 | 0.23 | 0.0105 | 0.0119 |
| B_area_fraction | main_chain | interface | protease_inhibitor | ours_pooled | 0.2297 | 0.2305 | 0.23 | -0.0003 | 0.0005 |
| B_area_fraction | main_chain | interface | other_interfaces | ours_mean_of_complexes | 0.1731 | 0.1737 | 0.17 | 0.0031 | 0.0037 |
| B_area_fraction | main_chain | interface | other_interfaces | ours_pooled | 0.1727 | 0.174 | 0.17 | 0.0027 | 0.004 |
| B_area_fraction | main_chain | accessible_free | all_interfaces | ours_mean_of_complexes | 0.2312 | 0.2313 | 0.22 | 0.0112 | 0.0113 |
| B_area_fraction | main_chain | accessible_free | all_interfaces | ours_pooled | 0.2261 | 0.2262 | 0.22 | 0.0061 | 0.0062 |
| B_area_fraction | side_chain | interface | all_interfaces | ours_mean_of_complexes | 0.7929 | 0.7952 | 0.80 | -0.0071 | -0.0048 |
| B_area_fraction | side_chain | interface | all_interfaces | ours_pooled | 0.7964 | 0.7997 | 0.80 | -0.0036 | -0.0003 |
| B_area_fraction | side_chain | interface | protease_inhibitor | ours_mean_of_complexes | 0.7568 | 0.7574 | 0.76 | -0.0032 | -0.0026 |
| B_area_fraction | side_chain | interface | protease_inhibitor | ours_pooled | 0.7681 | 0.7686 | 0.76 | 0.0081 | 0.0086 |
| B_area_fraction | side_chain | interface | other_interfaces | ours_mean_of_complexes | 0.8133 | 0.8181 | 0.82 | -0.0067 | -0.0019 |
| B_area_fraction | side_chain | interface | other_interfaces | ours_pooled | 0.8099 | 0.8169 | 0.82 | -0.0101 | -0.0031 |
| B_area_fraction | side_chain | accessible_free | all_interfaces | ours_mean_of_complexes | 0.7611 | 0.7613 | 0.77 | -0.0089 | -0.0087 |
| B_area_fraction | side_chain | accessible_free | all_interfaces | ours_pooled | 0.7654 | 0.7657 | 0.77 | -0.0046 | -0.0043 |
| B_area_fraction | non_protein | interface | all_interfaces | ours_mean_of_complexes | 0.008 | 0.0051 | 0.004 | 0.004 | 0.0011 |
| B_area_fraction | non_protein | interface | all_interfaces | ours_pooled | 0.0099 | 0.0056 | 0.004 | 0.0059 | 0.0016 |
| B_area_fraction | non_protein | interface | protease_inhibitor | ours_mean_of_complexes | 0.0027 | 0.0007 | 0 | 0.0027 | 0.0007 |
| B_area_fraction | non_protein | interface | protease_inhibitor | ours_pooled | 0.0022 | 0.0009 | 0 | 0.0022 | 0.0009 |
| B_area_fraction | non_protein | interface | other_interfaces | ours_mean_of_complexes | 0.0135 | 0.0082 | 0.01 | 0.0035 | -0.0018 |
| B_area_fraction | non_protein | interface | other_interfaces | ours_pooled | 0.0174 | 0.0091 | 0.01 | 0.0074 | -0.0009 |
| B_area_fraction | non_protein | accessible_free | all_interfaces | ours_mean_of_complexes | 0.0077 | 0.0074 | 0.006 | 0.0017 | 0.0014 |
| B_area_fraction | non_protein | accessible_free | all_interfaces | ours_pooled | 0.0085 | 0.0081 | 0.006 | 0.0025 | 0.0021 |
| B_area_fraction | C_only | interface | all_interfaces | ours_mean_of_complexes | 0.5375 | 0.5382 |  |  |  |
| B_area_fraction | C_only | interface | all_interfaces | ours_pooled | 0.5389 | 0.5398 |  |  |  |
| B_area_fraction | C_only | interface | protease_inhibitor | ours_mean_of_complexes | 0.4993 | 0.4996 |  |  |  |
| B_area_fraction | C_only | interface | protease_inhibitor | ours_pooled | 0.5108 | 0.5112 |  |  |  |
| B_area_fraction | C_only | interface | other_interfaces | ours_mean_of_complexes | 0.557 | 0.5583 |  |  |  |
| B_area_fraction | C_only | interface | other_interfaces | ours_pooled | 0.5519 | 0.5537 |  |  |  |
| A_number_fraction | peripheral_A | interface | all_interfaces | ours_mean_of_complexes | 0.4826 | 0.4837 |  |  |  |
| A_number_fraction | peripheral_A | interface | all_interfaces | ours_pooled | 0.4854 | 0.4871 |  |  |  |
| A_number_fraction | peripheral_A | interface | protease_inhibitor | ours_mean_of_complexes | 0.4425 | 0.4435 |  |  |  |
| A_number_fraction | peripheral_A | interface | protease_inhibitor | ours_pooled | 0.4486 | 0.4493 |  |  |  |
| A_number_fraction | peripheral_A | interface | other_interfaces | ours_mean_of_complexes | 0.5018 | 0.5035 |  |  |  |
| A_number_fraction | peripheral_A | interface | other_interfaces | ours_pooled | 0.501 | 0.5043 |  |  |  |
| B_area_fraction | peripheral_A | interface | all_interfaces | ours_mean_of_complexes | 0.2328 | 0.2334 |  |  |  |
| B_area_fraction | peripheral_A | interface | all_interfaces | ours_pooled | 0.2341 | 0.2353 |  |  |  |
| B_area_fraction | peripheral_A | interface | protease_inhibitor | ours_mean_of_complexes | 0.2124 | 0.2127 |  |  |  |
| B_area_fraction | peripheral_A | interface | protease_inhibitor | ours_pooled | 0.2183 | 0.2184 |  |  |  |
| B_area_fraction | peripheral_A | interface | other_interfaces | ours_mean_of_complexes | 0.2355 | 0.2367 |  |  |  |
| B_area_fraction | peripheral_A | interface | other_interfaces | ours_pooled | 0.2336 | 0.236 |  |  |  |
| reference_text | area_per_interface_atom | interface | all_interfaces | ours_mean_of_complexes | 8.8081 | 8.811 | 9.2 | -0.3919 | -0.389 |
| reference_text | area_per_interface_atom | interface | all_interfaces | ours_pooled | 8.8249 | 8.8268 | 9.2 | -0.3751 | -0.3732 |
| reference_text | residues_per_interface | interface | all_interfaces | ours_mean_of_complexes | 57.1528 | 56.8194 | 52 | 5.1528 | 4.8194 |
| reference_text | residues_per_interface | interface | all_interfaces | ours_pooled | 57.1528 | 56.8194 | 52 | 5.1528 | 4.8194 |
| reference_text | atoms_per_side_B | interface | all_interfaces | ours_mean_of_complexes | 24.2153 | 23.8889 | 29 | -4.7847 | -5.1111 |
| reference_text | atoms_per_side_B | interface | all_interfaces | ours_pooled | 24.2153 | 23.8889 | 29 | -4.7847 | -5.1111 |
| reference_text | atoms_per_side_C | interface | all_interfaces | ours_mean_of_complexes | 31.6111 | 31.4097 | 22 | 9.6111 | 9.4097 |
| reference_text | atoms_per_side_C | interface | all_interfaces | ours_pooled | 31.6111 | 31.4097 | 22 | 9.6111 | 9.4097 |
| reference_text | atoms_per_side_A | interface | all_interfaces | ours_mean_of_complexes | 52.6528 | 52.5069 | 28 | 24.6528 | 24.5069 |
| reference_text | atoms_per_side_A | interface | all_interfaces | ours_pooled | 52.6528 | 52.5069 | 28 | 24.6528 | 24.5069 |

## 4. Every ligand flagged for chain-ID disagreement, LINK override or rule-2 audit hit

| pdb_code | chain | resid | residue | chain_id_component | contacts_comp1 | contacts_comp2 | evidence | assignment | flag |
|---|---|---|---|---|---|---|---|---|---|
| 4cpa | I | 308 | ZN | 2 | 16 | 4 | LINK to both, larger contacts | component 1 | contacts both components; linked to both components; chain ID component 2 disagrees |
| 1got | G | 355 | GDP | 2 | 269 | 0 | contacts | component 1 | chain ID component 2 disagrees |
| 1agr | D | 358 | CIT |  | 55 | 0 | unlisted polymer chain (dropped, audit only) | dropped | dropped ligand contacts component 1 (55 atoms) |

Rule 2 (ligand on an unlisted polymer chain) was not changed. Rows above containing 'dropped ligand contacts component N' are dropped ligands that touch a kept component; this is reported for your decision.

## 5. Phase 5a (HBPLUS)

`hbplus_io.write_clean_pdb` keeps a HETATM atom only if its residue is a modified residue treated as protein (MODRES / peptide bond); every other HETATM group is skipped. Ligand assignment therefore does not reach HBPLUS and the Phase 5a results are unaffected; HBPLUS was not re-run.
