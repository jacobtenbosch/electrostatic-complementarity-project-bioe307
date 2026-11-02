# Phase 3 run report — atom classification (A/B/C) and Table 3

Complexes: 72, classified: 72, failed: 0.
Radii, preparation and per-atom areas are those of Phase 2; nothing is tuned.
Float guard: lost surface > 1e-06 A^2; buried = alone > 1e-06 and complex < 1e-06; contact d <= r1+r2+0.5.


## Table 3 (ours vs paper; headline = mean of per-complex values, pooled beside it)

| section | category | quantity | group | n | ours (mean) | ours (pooled) | paper | diff (mean) | rel diff (mean) |
|---|---|---|---|---|---|---|---|---|---|
| average_number | atoms_per_interface | interface | all_interfaces | 72 | 216.9583 | 216.9583 | 211 | 5.9583 | 0.0282 |
| average_number | atoms_per_interface | interface | protease_inhibitor | 24 | 210.0833 | 210.0833 | 207 | 3.0833 | 0.0149 |
| average_number | atoms_per_interface | interface | antibody_antigen | 17 | 192.8824 | 192.8824 | 185 | 7.8824 | 0.0426 |
| average_number | atoms_per_interface | interface | other_interfaces | 31 | 235.4839 | 235.4839 | 229 | 6.4839 | 0.0283 |
| A_number_fraction | contact | interface | all_interfaces | 72 | 0.5174 | 0.5146 | 0.51 | 0.0074 | 0.0145 |
| A_number_fraction | buried | interface | all_interfaces | 72 | 0.2274 | 0.2232 | 0.35 | -0.1226 | -0.3503 |
| A_number_fraction | buried_with_water | interface | all_interfaces | 72 |  |  | 0.59 |  |  |
| B_area_fraction | contact | interface | all_interfaces | 72 | 0.7672 | 0.7659 | 0.76 | 0.0072 | 0.0095 |
| B_area_fraction | buried | interface | all_interfaces | 72 | 0.2297 | 0.227 | 0.26 | -0.0303 | -0.1166 |
| B_area_fraction | buried_with_water | interface | all_interfaces | 72 |  |  | 0.59 |  |  |
| B_area_fraction | main_chain | interface | all_interfaces | 72 | 0.199 | 0.1937 | 0.19 | 0.009 | 0.0476 |
| B_area_fraction | main_chain | accessible_free | all_interfaces | 72 | 0.2312 | 0.2261 | 0.22 | 0.0112 | 0.0509 |
| B_area_fraction | main_chain | accessible_complex | all_interfaces | 72 | 0.2347 | 0.2292 | 0.22 | 0.0147 | 0.0666 |
| B_area_fraction | side_chain | interface | all_interfaces | 72 | 0.7929 | 0.7964 | 0.80 | -0.0071 | -0.0088 |
| B_area_fraction | side_chain | accessible_free | all_interfaces | 72 | 0.7611 | 0.7654 | 0.77 | -0.0089 | -0.0115 |
| B_area_fraction | side_chain | accessible_complex | all_interfaces | 72 | 0.7577 | 0.7624 | 0.77 | -0.0123 | -0.016 |
| B_area_fraction | non_protein | interface | all_interfaces | 72 | 0.008 | 0.0099 | 0.004 | 0.004 | 1.0031 |
| B_area_fraction | non_protein | accessible_free | all_interfaces | 72 | 0.0077 | 0.0085 | 0.006 | 0.0017 | 0.2806 |
| B_area_fraction | non_protein | accessible_complex | all_interfaces | 72 | 0.0077 | 0.0084 | 0.006 | 0.0017 | 0.2792 |
| A_number_fraction | C_only | interface | all_interfaces | 72 | 0.29 | 0.2914 |  |  |  |
| B_area_fraction | C_only | interface | all_interfaces | 72 | 0.5375 | 0.5389 |  |  |  |
| A_number_fraction | peripheral_A | interface | all_interfaces | 72 | 0.4826 | 0.4854 |  |  |  |
| B_area_fraction | peripheral_A | interface | all_interfaces | 72 | 0.2328 | 0.2341 |  |  |  |
| reference_text | area_per_interface_atom | interface | all_interfaces | 72 | 8.8081 | 8.8249 | 9.2 | -0.3919 | -0.0426 |
| reference_text | residues_per_interface | interface | all_interfaces | 72 | 57.1528 | 57.1528 | 52 | 5.1528 | 0.0991 |
| reference_text | atoms_per_side_B | interface | all_interfaces | 72 | 24.2153 | 24.2153 | 29 | -4.7847 | -0.165 |
| reference_text | atoms_per_side_C | interface | all_interfaces | 72 | 31.6111 | 31.6111 | 22 | 9.6111 | 0.4369 |
| reference_text | atoms_per_side_A | interface | all_interfaces | 72 | 52.6528 | 52.6528 | 28 | 24.6528 | 0.8805 |

Subgroup columns, the pooled differences, and the 'buried with water' rows (deferred to the water phase, left blank) are in `atom_class_table3.csv`.
'contact' = types B+C, 'buried' = type B; C-only and peripheral A rows are extra reference. Accessible-surface headline is `accessible_free`; `accessible_complex` is listed beside it.

## Anomalies (listed in `logs/atom_class_anomalies.csv`, never forced into a class)

- buried_fails_contact_0.5: 1492
- contact atoms without ASA loss (not interface atoms, not classed): 353

72 of 72 complexes have at least one consistency-check violation (per-complex counts in `atom_class_per_complex.csv`, atoms in the anomaly log).
