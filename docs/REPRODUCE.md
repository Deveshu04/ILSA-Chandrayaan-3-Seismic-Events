# Running the analysis

## Data

The notebooks read five Chandrayaan-3 archives (ILSA, APXS, ChaSTE, LIBS and RAMBHA-LP), about 54.5 GB in total. They are available from [PRADAN](https://pradan.issdc.gov.in/ch3/) after registration. The notebooks were written for Kaggle and expect:

- the archives as datasets named `ch3-ilsa`, `ch3-apxs`, `ch3-chaste`, `ch3-libs` and `ch3-rambha` under `/kaggle/input`;
- an output folder at `/kaggle/working`.

To run elsewhere, change `INPUT_ROOT` and `OUTPUT_ROOT` in the first code cell of each notebook. The pattern in notebook 01 that reads the dataset name from the file path must match your folders too.

## Option 1: the complete notebook

Run `notebooks/ilsa_chandrayaan3_complete.ipynb` from top to bottom. No GPU is needed.

## Option 2: the chain

Run notebooks 01 to 08 in order.

- **In one session:** each notebook saves its results in `chain_state/` in the output folder, and the next one loads them.
- **As separate Kaggle notebooks:** attach the output of the previous notebook as an input. The setup cell finds the saved file.

Each saved file is a Python pickle. Only load files that you created yourself.

## The report

`report/make_numbers.py` turns the output of the notebooks into `numbers.tex`, `event_table.tex` and the figures used by the report:

```
cd report
python make_numbers.py <notebook output folder>
pdflatex main
bibtex main
pdflatex main
pdflatex main
```
