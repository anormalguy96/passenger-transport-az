## Passenger Transport in Azerbaijan – Exploratory Analysis

This repository contains a small exploratory analysis of passenger transport data for Azerbaijan.
The data comes from the official open data portal of Azerbaijan (opendata.az) and reports passenger transportation by type of connection, in percentage terms compared with the previous year.

The goal of the project is simple: fetch the dataset via the portal’s API, load it into Python with pandas, do a bit of cleaning, and produce a few basic summaries and plots that are easy to understand.

---

## Data source

* Portal: [opendata.az](https://opendata.az)
* Publisher: State Statistical Committee of the Republic of Azerbaijan
* Dataset: “Passenger transportation by type of connection, in % compared to the previous year”
* Link is [there](https://opendata.az/@dsk/passenger-transportation-by-type-of-connection--in---compared-to-the-previous-year/r/307d26a9-fd7c-48e1-bb80-f3f19b809555).

---

## Project structure

```text
passenger-transport-az/
├── .gitignore
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   └── analysis.py
├── data/
│   ├── README.md
│   └── raw/
│       └── .gitkeep
└── reports/
    ├── README.md
    └── figures/
        └── .gitkeep
```

A quick description of the main parts:

* `src/config.py` – central place for paths and the dataset id.
* `src/data_loader.py` – calls the API, locates the CSV resource, and returns a pandas DataFrame. It can also save a local copy under `data/raw/`.
* `src/analysis.py` – does light cleaning, prints a few summaries to the terminal, and saves some basic plots into `reports/figures/`.
* `data/raw/` – for raw CSV files downloaded from the portal.
* `reports/figures/` – for generated charts.

The `.gitignore` is set up so that only small placeholder files are tracked in `data/raw/` and `reports/figures/`; actual CSV and PNG files are ignored.

---

## What the analysis does

The analysis is deliberately modest in scope. The idea is to have a small but complete example rather than a large, complicated project.

The script:

* treats the first text-like column as the “connection type” (for example, different modes or types of transport),
* treats the remaining numeric columns as indicators, usually percentages compared with the previous year,
* creates:

  * a bar chart showing one of the main indicators by connection type,
  * a heatmap that compares several indicators across connection types (if there is more than one numeric column).

This is enough to get a feeling for which connection types are growing or shrinking and how they compare with one another.

---

## License
This project is under MIT License.
