# 🌍 LandWise — AI-Powered Land Investment Intelligence

<p align="center">
  <strong>Smarter Land Research. Data-Driven Decisions.</strong>
</p>

<p align="center">
  An AI-powered platform that brings land exploration, machine-learning price estimation, interactive market analysis, and intelligent property assistance into one application.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-1.68-red?logo=streamlit" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn" alt="Machine Learning"/>
  <img src="https://img.shields.io/badge/AI-IBM%20Granite-6F42C1" alt="IBM Granite"/>
  <img src="https://img.shields.io/badge/Visualization-Plotly-3F4F75?logo=plotly" alt="Plotly"/>
</p>

---

## 📌 Overview

**LandWise** is an AI-powered land research and investment intelligence platform designed to help users explore land records, understand historical pricing patterns, and obtain machine-learning-based price estimates.

The application combines a structured land dataset, a trained machine-learning model, and IBM Granite through watsonx.ai to provide an interactive and informative experience.

Instead of manually comparing property records and price information, users can explore available dataset records, analyse price trends, and ask questions about a selected land record through an AI assistant.

## ✨ Key Features

### 1. Interactive Dashboard
- Overview of available land records.
- District coverage statistics.
- Average recorded price per square foot.
- Selected property information and risk category.
- Interactive market and district visualizations.

### 2. Land Exploration
- Browse available dataset records.
- Filter records by district.
- Search using land ID, area, or land type.
- Filter records using a maximum budget.
- View detailed information about selected records.

### 3. Machine Learning Price Analysis
- Uses a trained Scikit-learn regression model.
- Analyses historical price features from 2022–2025.
- Generates a 2026 price-per-square-foot estimate.
- Compares estimates with recorded prices and district averages.
- Presents historical price trends visually.

### 4. IBM Granite AI Assistant
- Integrated with IBM Granite 4.0 H Small.
- Connects through the IBM watsonx.ai API.
- Uses selected land-record information as conversational context.
- Answers questions about recorded property details and pricing.
- Communicates when information, including sale availability, is unknown.

### 5. User Interface
- Sidebar-based navigation.
- Responsive dashboard layout.
- Light and dark theme support.
- Interactive Plotly charts.
- Reusable UI components.

## 🏗️ System Architecture

The following architecture illustrates how the application interface, machine-learning engine, AI assistant, and data layer interact.

<p align="center">
  <img src="assets/architecture.svg" alt="Animated LandWise System Architecture" width="100%"/>
</p>

**Architecture flow:**

1. Users interact with the Streamlit application.
2. The application loads and validates the land dataset.
3. Users explore records through dashboard and filtering components.
4. The ML engine loads the trained model and generates price estimates.
5. The AI assistant sends selected record context to IBM Granite through watsonx.ai.
6. Results are presented through the application's interface and visualizations.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Application | Streamlit |
| Data Processing | Pandas |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| AI Integration | IBM Granite 4.0 H Small |
| AI Platform | IBM watsonx.ai |
| Data Visualization | Plotly |
| API Communication | Requests |
| Environment Management | python-dotenv |
| Testing | Pytest |

## 📂 Project Structure

```text
Land-AI/
│
├── .streamlit/
│   └── Streamlit configuration
│
├── app_pages/
│   ├── dashboard.py
│   ├── explore.py
│   ├── price_analysis.py
│   ├── ai_assistant.py
│   └── about.py
│
├── assets/
│   ├── logo.png
│   └── architecture.svg
│
├── data/
│   └── Land dataset
│
├── models/
│   └── Trained ML model
│
├── services/
│   └── granite_service.py
│
├── tests/
│   └── Application tests
│
├── ui/
│   ├── charts.py
│   ├── components.py
│   └── theme.py
│
├── utils/
│   ├── data_loader.py
│   ├── helpers.py
│   └── land_filters.py
│
├── .env.example
├── .gitignore
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- IBM Cloud account with access to watsonx.ai for AI assistant functionality

### Step 1 — Clone the Repository

```bash
git clone https://github.com/Nikhil-R2007/Land-AI.git
cd Land-AI
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 — Configure Environment Variables

Create a `.env` file in the root directory.

Use the following configuration:

```env
IBM_API_KEY=your_ibm_cloud_api_key
IBM_PROJECT_ID=your_watsonx_project_id
IBM_URL=https://your-region.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-4-h-small
```

Keep your actual API credentials private. Never commit your `.env` file to GitHub.

### Step 5 — Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 Machine Learning Workflow

LandWise uses a trained machine-learning model to estimate land prices.

**Workflow:**

1. Load the structured land dataset.
2. Validate the required data columns.
3. Load the trained model using Joblib.
4. Extract the selected record's historical price features.
5. Generate a machine-learning estimate.
6. Display the estimate alongside recorded price information.

The model uses historical price-per-square-foot features from 2022, 2023, 2024, and 2025 to estimate the 2026 price.

## 🤖 IBM Granite Integration

The AI assistant is integrated with IBM Granite through the watsonx.ai API.

**Integration workflow:**

- Authenticate with IBM Cloud IAM using the configured API key.
- Obtain an access token.
- Send a contextual prompt to the Granite chat endpoint.
- Receive the generated response.
- Display the answer in the application's chat interface.

The assistant is instructed to use the selected land record as its source of information and avoid inventing property facts, sale availability, or investment returns.

## 🔐 Security and Reliability

- API credentials are maintained through environment variables.
- `.env` is excluded from version control.
- External API requests use timeouts.
- API authentication and response errors are handled.
- Dataset validation is performed before application use.
- Model loading uses Streamlit resource caching.

## ⚠️ Important Disclaimer

LandWise is an informational and educational land research application.

- Price predictions are machine-learning estimates, not confirmed market prices.
- Dataset records are not independently verified property listings.
- Land ownership, legal approvals, and sale availability must be verified through appropriate official sources.
- The application does not currently establish real-time land availability.
- AI-generated responses should not replace professional legal, financial, or property verification.

## 🚀 Future Enhancements

- Integration with verified and regularly updated land information sources.
- Expanded geographical coverage and district-level analysis.
- Improved machine-learning evaluation and model monitoring.
- Additional property comparison capabilities.
- Enhanced AI-assisted property research.
- More detailed data quality and model transparency reporting.

## 👨‍💻 Developer

**Nikhil R**

Computer Science and Engineering

GitHub: [@Nikhil-R2007](https://github.com/Nikhil-R2007)

Project Repository: [Land-AI](https://github.com/Nikhil-R2007/Land-AI)

---

<p align="center">
  <strong>LandWise — Making Land Research More Intelligent.</strong>
</p>
