# LandWise

**AI-Powered Land Investment Assistant** — a Streamlit final project prepared for
the AICTE IBM Edunet Foundation program.

LandWise presents the land records in the bundled Tamil Nadu dataset, historical
price-per-square-foot values, an estimate from the supplied machine-learning
model, and a contextual IBM Granite chat assistant.

## Features

- Navigate a data-backed dashboard, land explorer, price analysis, IBM Granite assistant, and project overview from the persistent left sidebar.
- Filter the bundled records by district, search term, selected Land ID, and maximum 2026 total land value.
- Review land size, recorded 2026 price per sqft, total land value, risk category, and property details.
- Compare recorded prices from 2022 through 2026 with an interactive chart and a distinct 2026 model estimate.
- Switch between Light and Dark appearance from the top-right control; the choice is retained for the session and applied to charts and page components.
- Estimate price per sqft with the existing serialized model and its four configured input features.
- Ask IBM Granite questions about the selected record; recent chat turns are
  retained per land record for the current browser session.
- Show clear loading and API error states without displaying credentials.
- Clearly distinguish learning-dataset records from verified land or sale listings.

## Technology

- Python 3.13 (the versions in `requirements.txt` were used for validation)
- Streamlit, pandas, joblib, and scikit-learn
- Plotly for interactive price charts with matching Light and Dark templates
- IBM watsonx.ai text chat API with `ibm/granite-4-h-small`
- python-dotenv and requests

## Project layout

```text
Edunet-Land/
├── app.py
├── app_pages/
│   ├── about.py
│   ├── ai_assistant.py
│   ├── dashboard.py
│   ├── explore.py
│   └── price_analysis.py
├── config.py
├── requirements.txt
├── README.md
├── test_granite.py       # Optional live IBM API smoke test
├── .env                  # Local only; ignored by Git
├── .env.example          # Safe configuration template
├── .gitignore
├── .streamlit/
│   └── config.toml
├── assets/
│   └── logo.png
├── data/
│   └── land_dataset_with_predictions.csv
├── models/
│   └── land_price_model_final.pkl
├── services/
│   ├── __init__.py
│   ├── granite_service.py
│   └── prediction_service.py
├── tests/
│   ├── test_land_filters.py
│   └── test_navigation.py
├── ui/
│   ├── __init__.py
│   ├── charts.py
│   └── components.py
└── utils/
    ├── __init__.py
    ├── data_loader.py
    ├── helpers.py
    └── land_filters.py
```

The existing dataset and model are used in place; LandWise does not generate records or retrain the model.

## Setup

Use Python 3.11 or newer. From the project directory, create and activate a
virtual environment in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `.env` does not already exist, copy the example:

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Edit `.env` locally and set the IBM Cloud API key, watsonx.ai project ID, and
service URL. The example contains placeholders only. Do not commit `.env` or
paste credentials into source code, screenshots, or the UI. The Granite model
ID is `ibm/granite-4-h-small`.

## Run

From the project directory and with the virtual environment active:

```powershell
python -m streamlit run app.py
```

Streamlit prints the local URL, normally `http://localhost:8501`.

Run the filter and sidebar navigation tests from the project directory:

```powershell
python -m unittest discover -s tests -v
```

## Project modules

- `app.py` owns the persistent left sidebar navigation, shared search and district/budget filters, and the selected-record context.
- `app_pages/` contains the dashboard, land explorer, price analysis, Granite assistant, and about pages.
- `config.py` loads local environment settings and defines stable project paths
  and model feature names.
- `utils/data_loader.py` validates and caches the existing CSV and model.
- `utils/helpers.py` contains dataset validation and display-formatting helpers; `utils/land_filters.py` applies the shared record filters.
- `services/prediction_service.py` validates the model feature contract and predicts price per sqft.
- `services/granite_service.py` obtains an IBM IAM token and calls the existing watsonx.ai chat endpoint.
- `ui/` contains reusable page components, theme styling, and Plotly visualizations.

For an optional live Granite smoke test, run `python test_granite.py` after
configuring `.env`. This makes a real IBM inference request and may consume
service quota.

## Data and prediction notes

The CSV is the sole source of displayed land records and recorded prices. It is
labelled `SYNTHETIC - FOR LEARNING ONLY`; its entries are not verified
land-registry records or sale listings. Sale availability is not present in the
dataset and is therefore shown as unconfirmed.

The model expects exactly `Price_Per_Sqft_2022`, `Price_Per_Sqft_2023`,
`Price_Per_Sqft_2024`, and `Price_Per_Sqft_2025`. Its result is presented only
as a model estimate; it is not a verified asking price, appraisal, investment
return, or guarantee.
