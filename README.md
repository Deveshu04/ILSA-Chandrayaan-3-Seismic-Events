# ILSA: Chandrayaan-3 Seismic Events

An independent analysis of the signals recorded by the seismometer of Chandrayaan-3, using public data only.

ILSA (Instrument for Lunar Seismic Activity) recorded ground motion at 69.37° S on the Moon in August and September 2023. ISRO's event list marks 114 signals as *uncorrelated*, which means they could not be linked to a known mission activity. This project tests those signals against the ILSA recordings, ILSA's own command log, and the operation times of the APXS, ChaSTE and LIBS payloads.

**Result:** 61 of the 114 signals remain unexplained, and none of them can be called a natural moonquake on this evidence.

[Report (PDF)](report/ILSA_report.pdf) | [Findings](docs/FINDINGS.md) | [Complete notebook](notebooks/ilsa_chandrayaan3_complete.ipynb) | [Sources](docs/SOURCES.md)

## Main results

![Verdicts for the uncorrelated events](figures/verdict_uncorrelated.png)

| Verdict for the 114 uncorrelated events | Events |
|---|---|
| Unexplained signal | 61 |
| Outside the public data | 19 |
| No signal found | 17 |
| Instrument effect | 12 |
| At the time of a logged operation | 3 |
| Same signal as another entry | 2 |

- **Many strong signals come from the instrument.** The seven strongest signals missing from ISRO's list coincide with commanded offset or gain changes. The recordings contain 1,498 sudden level steps.
- **The uncorrelated events do not follow the other payloads.** All 21 ChaSTE events fall within 30 seconds of a logged probe stroke. Only 3 of 95 uncorrelated events fall at an APXS arm time, where 1.5% are expected by chance.
- **Some of them repeat.** Eight events between 25 and 27 August have very similar waveforms on all three axes, so they very likely share one source. At the Apollo 17 site, many repeating signals of this kind were probably caused by the lunar module, which favours a creaking joint in the lander over a natural source.

![Repeating family F1](figures/similarity_family_f1.png)

## Notebooks

The analysis is a chain of eight notebooks. Each one saves its results for the next. The complete notebook holds the same cells in one file.

| Notebook | Sections | Question |
|---|---|---|
| [01_data_and_event_list](notebooks/01_data_and_event_list.ipynb) | 1 to 3 | Which data are public, and which signals does ISRO list? |
| [02_data_quality_and_loading](notebooks/02_data_quality_and_loading.ipynb) | 4 to 5 | Which files can be trusted, and how are they loaded correctly? |
| [03_event_properties](notebooks/03_event_properties.ipynb) | 6 to 8 | What does each listed event look like? |
| [04_detector_and_new_candidates](notebooks/04_detector_and_new_candidates.ipynb) | 9 to 10 | What does a detector find without using the list? |
| [05_instrument_effects](notebooks/05_instrument_effects.ipynb) | 11 to 12 | How many signals come from the instrument itself? |
| [06_checks_and_payload_clocks](notebooks/06_checks_and_payload_clocks.ipynb) | 13 to 14 | Do the results beat chance, and do the events follow the other payloads? |
| [07_repeating_events_and_temperature](notebooks/07_repeating_events_and_temperature.ipynb) | 15 to 16 | Do the events repeat, and do they follow temperature? |
| [08_verdicts_and_conclusions](notebooks/08_verdicts_and_conclusions.ipynb) | 17 to 18 | What is the verdict for every event? |
| [ilsa_chandrayaan3_complete](notebooks/ilsa_chandrayaan3_complete.ipynb) | 1 to 18 | Everything in one notebook |

If GitHub does not preview a large notebook, download it and open it in Jupyter.

## Repository contents

| Folder | Contents |
|---|---|
| [`notebooks/`](notebooks) | The eight chained notebooks and the complete notebook, all with their outputs |
| [`report/`](report) | The report as PDF and its LaTeX source |
| [`docs/`](docs) | Findings, sources and instructions for running the analysis |
| [`results/`](results) | Event catalog with verdicts, unexplained events, level steps and summary numbers |
| [`figures/`](figures) | Every figure produced by the notebooks |

To run the analysis yourself, see [docs/REPRODUCE.md](docs/REPRODUCE.md).

## Limits

- ILSA is a single station beside the lander, so events cannot be located.
- No log of rover drives or lander mechanisms is public. Some unexplained events may be undocumented mission activity.
- The analysis limits were chosen while exploring the same data, so the p-values are guides and not formal confirmations.
- The data cover less than one lunar day.

## Citation

Use **Cite this repository** in the sidebar of the GitHub page, or cite it as:

> Pathak, D. (2026). *ILSA: Chandrayaan-3 Seismic Events*. https://github.com/Deveshu04/ILSA-Chandrayaan-3-Seismic-Events

Please also cite the ILSA archive and the instrument papers listed in [docs/SOURCES.md](docs/SOURCES.md).

## Data

The data come from ISRO's Chandrayaan-3 archive, distributed by the [Indian Space Science Data Centre (PRADAN)](https://pradan.issdc.gov.in/ch3/). They are not included here. This is an independent analysis and is not affiliated with ISRO.

## License

The code, text and figures in this repository are released under the [MIT License](LICENSE). The Chandrayaan-3 data belong to ISRO and are subject to the terms of the PRADAN archive.

## Author

Deveshu Pathak, [deveshupathak@gmail.com](mailto:deveshupathak@gmail.com)
