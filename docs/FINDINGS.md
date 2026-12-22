# Findings

All numbers come from the executed notebooks and from [`results/findings.json`](../results/findings.json). "Unexplained" means that no logged operation and no instrument effect was found. It does not mean natural.

## 1. The public data cover most of the event list, but not all of it

ISRO's list has 236 different events. Only 200 fall inside the 157.1 hours of public data. Another 15 lie more than 30 minutes from any recording, so they must have been found in data that was not released.

![Data coverage](../figures/catalog_data_coverage_and_gain.png)

## 2. The instrument produces many false signals

A detector that does not use the list finds 127 strong signals that look new. Most are not seismic:

- The seven strongest (63 to 86 dB) lie within 4 seconds of a logged offset or gain command.
- 104 of the 127 show a sudden step in the sensor level, against 4 of 150 random moments.
- The recordings contain 1,498 such steps. Only 11 lie within two minutes of a logged command.

![Raw data around a level step](../figures/audit_raw_step_example_4.png)

## 3. The detector recovers the list better than chance

Within 5 seconds of the listed time, the detector finds 90.5% of ChaSTE, 72.7% of APXS, 66.0% of rover and 69.5% of uncorrelated events. A random moment matches 3.1% of the time.

![Chance matches](../figures/check_chance_matches.png)

## 4. The uncorrelated events do not follow the other payloads

| Events | Clock | Matched | Expected by chance | p |
|---|---|---|---|---|
| ChaSTE | Probe stroke, 30 s | 21 of 21 | 0.9% | 0.0002 |
| APXS | Arm time, 2 min | 30 of 33 | 1.5% | 0.0002 |
| Uncorrelated | APXS arm time, 2 min | 3 of 95 | 1.5% | 0.19 |
| Uncorrelated | ChaSTE stroke, 30 s | 2 of 95 | 1.0% | 0.25 |
| Uncorrelated | LIBS operation, 15 min | 7 of 95 | 7.4% | 0.52 |

The APXS arm times were learned from the APXS events themselves, so ChaSTE is the cleaner control.

![Payload clocks](../figures/clock_association.png)

## 5. Some uncorrelated events repeat

- **Family F1** has eight events from 25 to 27 August. Their similarity is 0.81 between 1.5 and 20 Hz and 0.76 between 10 and 40 Hz. They very likely share one source.
- **Family F2** has six events from 26 to 28 August. Their similarity falls from 0.80 to 0.30 in the higher band, so they may share only the resonance of a structure.
- No uncorrelated event resembles a known source: the highest similarity is 0.46.

Repeating waveforms rule out meteoroid impacts for F1. They do not separate a joint in the lander from a thermal crack in the soil. Studies of the Apollo 17 site suggest that the lunar module caused many repeating events with a sharp onset, which favours the lander ([sources](SOURCES.md)). Six of the eight F1 events fall in the period when ILSA's thermal control was operating, but the first two came before it, so thermal control alone cannot explain the family.

![Waveform similarity](../figures/similarity_pairs.png)

## 6. The link with temperature is unclear

The event rate does not depend significantly on how fast the temperature changes (p = 0.17). Few events occur above 45 °C (5 in 57 hours, p = 0.015), but that limit was chosen after looking at the data, and the rover was very active during the same period.

![Event rate and temperature](../figures/temperature_event_rate.png)

## 7. Grouping the events by their properties is not reliable

The mixture model with five groups has 274 free parameters for 76 events. The preferred number of groups changes with small changes to the model, and groups from resampled data agree only moderately. No conclusion here depends on these groups.

## Result files

| File | Contents |
|---|---|
| [`ilsa_event_catalog.csv`](../results/ilsa_event_catalog.csv) | All 236 listed events with measured properties and a verdict |
| [`unexplained_events.csv`](../results/unexplained_events.csv) | The 61 unexplained events |
| [`ilsa_level_steps.csv`](../results/ilsa_level_steps.csv) | The 1,498 level steps |
| [`findings.json`](../results/findings.json) | The numbers used in the report |
