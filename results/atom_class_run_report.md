# Phase 3 run report — atom classification (A/B/C) and Table 3

Complexes: 72, classified: 72, failed: 0.
Radii, preparation and per-atom areas are those of Phase 2; nothing is tuned.
Float guard: lost surface > 1e-06 A^2; buried = alone > 1e-06 and complex < 1e-06; contact d <= r1+r2+0.5.


## Table 3 (ours vs paper; headline = mean of per-complex values, pooled beside it)

| section | category | quantity | group | n | ours (mean) | ours (pooled) | paper | diff (mean) | rel diff (mean) |
|---|---|---|---|---|---|---|---|---|---|
| average_number | atoms_per_interface | interface | all_interfaces | 72 | 215.6111 | 215.6111 | 211 | 4.6111 | 0.0219 |
| average_number | atoms_per_interface | interface | protease_inhibitor | 24 | 209.875 | 209.875 | 207 | 2.875 | 0.0139 |
| average_number | atoms_per_interface | interface | antibody_antigen | 17 | 192.8824 | 192.8824 | 185 | 7.8824 | 0.0426 |
| average_number | atoms_per_interface | interface | other_interfaces | 31 | 232.5161 | 232.5161 | 229 | 3.5161 | 0.0154 |
| A_number_fraction | contact | interface | all_interfaces | 72 | 0.5163 | 0.5129 | 0.51 | 0.0063 | 0.0124 |
| A_number_fraction | buried | interface | all_interfaces | 72 | 0.2263 | 0.2216 | 0.35 | -0.1237 | -0.3533 |
| A_number_fraction | buried_with_water | interface | all_interfaces | 72 |  |  | 0.59 |  |  |
| B_area_fraction | contact | interface | all_interfaces | 72 | 0.7666 | 0.7647 | 0.76 | 0.0066 | 0.0087 |
| B_area_fraction | buried | interface | all_interfaces | 72 | 0.2284 | 0.225 | 0.26 | -0.0316 | -0.1214 |
| B_area_fraction | buried_with_water | interface | all_interfaces | 72 |  |  | 0.59 |  |  |
| B_area_fraction | main_chain | interface | all_interfaces | 72 | 0.1997 | 0.1947 | 0.19 | 0.0097 | 0.0513 |
| B_area_fraction | main_chain | accessible_free | all_interfaces | 72 | 0.2313 | 0.2262 | 0.22 | 0.0113 | 0.0512 |
| B_area_fraction | main_chain | accessible_complex | all_interfaces | 72 | 0.2347 | 0.2292 | 0.22 | 0.0147 | 0.0666 |
| B_area_fraction | side_chain | interface | all_interfaces | 72 | 0.7952 | 0.7997 | 0.80 | -0.0048 | -0.006 |
| B_area_fraction | side_chain | accessible_free | all_interfaces | 72 | 0.7613 | 0.7657 | 0.77 | -0.0087 | -0.0113 |
| B_area_fraction | side_chain | accessible_complex | all_interfaces | 72 | 0.7577 | 0.7624 | 0.77 | -0.0123 | -0.016 |
| B_area_fraction | non_protein | interface | all_interfaces | 72 | 0.0051 | 0.0056 | 0.004 | 0.0011 | 0.2647 |
| B_area_fraction | non_protein | accessible_free | all_interfaces | 72 | 0.0074 | 0.0081 | 0.006 | 0.0014 | 0.2352 |
| B_area_fraction | non_protein | accessible_complex | all_interfaces | 72 | 0.0077 | 0.0084 | 0.006 | 0.0017 | 0.2792 |
| A_number_fraction | C_only | interface | all_interfaces | 72 | 0.29 | 0.2914 |  |  |  |
| B_area_fraction | C_only | interface | all_interfaces | 72 | 0.5382 | 0.5398 |  |  |  |
| A_number_fraction | peripheral_A | interface | all_interfaces | 72 | 0.4837 | 0.4871 |  |  |  |
| B_area_fraction | peripheral_A | interface | all_interfaces | 72 | 0.2334 | 0.2353 |  |  |  |
| reference_text | area_per_interface_atom | interface | all_interfaces | 72 | 8.811 | 8.8268 | 9.2 | -0.389 | -0.0423 |
| reference_text | residues_per_interface | interface | all_interfaces | 72 | 56.8194 | 56.8194 | 52 | 4.8194 | 0.0927 |
| reference_text | atoms_per_side_B | interface | all_interfaces | 72 | 23.8889 | 23.8889 | 29 | -5.1111 | -0.1762 |
| reference_text | atoms_per_side_C | interface | all_interfaces | 72 | 31.4097 | 31.4097 | 22 | 9.4097 | 0.4277 |
| reference_text | atoms_per_side_A | interface | all_interfaces | 72 | 52.5069 | 52.5069 | 28 | 24.5069 | 0.8752 |

Subgroup columns, the pooled differences, and the 'buried with water' rows (deferred to the water phase, left blank) are in `atom_class_table3.csv`.
'contact' = types B+C, 'buried' = type B; C-only and peripheral A rows are extra reference. Accessible-surface headline is `accessible_free`; `accessible_complex` is listed beside it.

## Anomalies (listed in `logs/atom_class_anomalies.csv`, never forced into a class)

- buried_fails_contact_0.5: 1487
- contact atoms without ASA loss (not interface atoms, not classed): 342

72 of 72 complexes have at least one consistency-check violation (per-complex counts in `atom_class_per_complex.csv`, atoms in the anomaly log).
