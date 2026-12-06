# 🌱 Land-AI — Intelligent Land Analysis & Price Prediction

<p align="center">
  <strong>AI-Powered Land Analysis, Price Prediction & Intelligent Assistance</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn" alt="Machine Learning">
  <img src="https://img.shields.io/badge/IBM-Granite%204.0-052FAD?logo=ibm" alt="IBM Granite">
  <img src="https://img.shields.io/badge/Database-CSV-lightgrey" alt="CSV Dataset">
  <img src="https://img.shields.io/badge/Status-Development-success" alt="Project Status">
</p>

---

## 📌 Overview

**Land-AI** is an AI-powered land analysis and price prediction application designed to help users explore land records, understand historical price information, and obtain estimated land prices.

The application combines Machine Learning with Generative AI to provide an interactive land analysis experience.

It uses a trained **Scikit-learn Linear Regression model** to estimate land prices based on historical price-per-square-foot features from 2022 to 2025.

Additionally, the application integrates **IBM Granite 4.0 H Small** through IBM watsonx.ai to provide contextual responses to user questions about selected land records.

### 🎯 Project Objectives

- Provide an interactive platform for exploring land records.
- Analyse historical land price information.
- Estimate land prices using a trained Machine Learning model.
- Provide AI-powered assistance using IBM Granite.
- Present land-related insights through dashboards and visualisations.

---

## ✨ Key Features

### 📊 Interactive Dashboard
- Overview of available land records.
- District-wise land information.
- Average recorded price information.
- Visual representation of land-related data.

### 🗺️ Explore Lands
- Explore available land records from the dataset.
- Filter records using supported search criteria.
- View individual land record information.
- Examine land-related details.

### 📈 Price Analysis
- Analyse historical price-per-square-foot information.
- Compare selected land prices with district-level averages.
- View Machine Learning-based price estimates.
- Visualise historical price trends.

### 🤖 AI Land Assistant
- Powered by IBM Granite 4.0 H Small.
- Answers questions using selected land record context.
- Provides contextual explanations.
- Uses IBM watsonx.ai for Generative AI capabilities.

### 🧠 Machine Learning Prediction
- Uses a trained Scikit-learn Linear Regression model.
- Uses historical price features from 2022–2025.
- Loads the trained model using Joblib.
- Generates estimated land prices based on model input.

### 🎨 User Interface
- Streamlit-based application.
- Dashboard-oriented navigation.
- Interactive charts and components.
- Theme customisation.

---

## 🏗️ System Architecture

### Architecture Overview

Land-AI follows a Python-based application architecture that combines a Streamlit user interface, application logic, a Machine Learning prediction engine, and an IBM Granite-powered AI assistant.

The application is organised into five major layers:

1. **Presentation Layer:** Streamlit provides the user interface and application pages.
2. **Application Layer:** Python manages user interactions, data processing, and application workflows.
3. **Machine Learning Layer:** Scikit-learn performs land price estimation using historical price features.
4. **Generative AI Layer:** IBM Granite generates contextual responses through IBM watsonx.ai.
5. **Data and Model Layer:** CSV files store land records, and Joblib stores the trained Machine Learning model.

### Architecture Diagram

```mermaid
flowchart TB
    USER["👤 User"]

    subgraph APP["LAND-AI APPLICATION"]
        UI["Streamlit User Interface"]

        subgraph PAGES["Application Modules"]
            DASH["Dashboard"]
            EXPLORE["Explore Lands"]
            ANALYSIS["Price Analysis"]
            ASSIST["AI Assistant"]
        end

        LOGIC["Python Application Logic"]
        LOADER["Data Loader & Processing"]

        subgraph ML["MACHINE LEARNING ENGINE"]
            FEATURES["Historical Price Features<br/>2022–2025"]
            MODEL["Scikit-learn<br/>Linear Regression"]
            PRED["Land Price Estimate"]
        end

        subgraph AI["GENERATIVE AI ENGINE"]
            SERVICE["Granite Service"]
            IAM["IBM IAM Authentication"]
            GRANITE["IBM Granite 4.0 H Small"]
        end

        UI --> PAGES
        PAGES --> LOGIC
        LOGIC --> LOADER
        LOADER --> FEATURES
        FEATURES --> MODEL
        MODEL --> PRED

        LOGIC --> SERVICE
        SERVICE --> IAM
        IAM --> GRANITE
    end

    subgraph STORAGE["PROJECT STORAGE"]
        CSV[("Land Dataset<br/>CSV")]
        PKL[("Trained Model<br/>Joblib / PKL")]
    end

    WATSONX["IBM watsonx.ai<br/>Cloud AI Platform"]

    LOADER <-->|"Load Records"| CSV
    MODEL <-->|"Load Trained Model"| PKL

    IAM <-->|"Authentication"| WATSONX
    GRANITE <-->|"Chat API Request"| WATSONX

    PRED --> UI
    GRANITE --> SERVICE
    SERVICE --> UI
    UI --> USER

    classDef frontend fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef process fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef ml fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef ai fill:#f3e8ff,stroke:#9333ea,color:#581c87
    classDef storage fill:#e0f2fe,stroke:#0284c7,color:#075985

    class USER,UI,DASH,EXPLORE,ANALYSIS,ASSIST frontend
    class LOGIC,LOADER process
    class FEATURES,MODEL,PRED ml
    class SERVICE,IAM,GRANITE,WATSONX ai
    class CSV,PKL storage
```

### Components Description

| Component | Technology | Responsibility |
|---|---|---|
| User Interface | Streamlit | Displays the application interface and interactive pages. |
| Application Logic | Python | Handles application workflows and user requests. |
| Data Processing | Pandas | Loads, processes, and filters land records. |
| Dataset | CSV | Stores land records and historical price information. |
| ML Algorithm | Scikit-learn Linear Regression | Estimates land prices using historical price features. |
| Model Storage | Joblib | Saves and loads the trained ML model. |
| AI Assistant | IBM Granite 4.0 H Small | Generates contextual responses about selected land records. |
| AI Integration | IBM watsonx.ai | Provides access to the Granite model through its API. |
| Authentication | IBM IAM | Provides authentication for watsonx.ai API requests. |
| Configuration | Environment Variables | Manages IBM credentials and application configuration. |

---

## 🔄 Application Workflow

The application follows this workflow when users interact with its features:

1. The user opens the Land-AI application.
2. Streamlit loads the application interface.
3. Python loads the land dataset and trained ML model.
4. The user explores land records or opens the price analysis section.
5. The application processes the selected land information.
6. The Machine Learning model estimates the land price using historical price features.
7. The estimated price and related insights are displayed.
8. When the user asks a question, the AI Assistant prepares the selected land record context.
9. IBM IAM authenticates the request.
10. IBM Granite processes the question through IBM watsonx.ai.
11. The generated response is displayed in the Streamlit application.

### Machine Learning Workflow

```mermaid
flowchart LR
    A["Land Dataset<br/>CSV"] --> B["Data Loading"]
    B --> C["Feature Selection"]
    C --> D["Historical Price Features<br/>2022–2025"]
    D --> E["Linear Regression Model"]
    E --> F["Estimated Land Price"]
    F --> G["Streamlit Results"]

    classDef data fill:#e0f2fe,stroke:#0284c7,color:#075985
    classDef model fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef result fill:#dcfce7,stroke:#16a34a,color:#14532d

    class A,B,C,D data
    class E,F model
    class G result
```

### IBM Granite Integration Workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit UI
    participant Service as Granite Service
    participant IAM as IBM IAM
    participant AI as IBM watsonx.ai

    User->>UI: Ask a question about selected land
    UI->>Service: Send question and land context
    Service->>IAM: Request access token
    IAM-->>Service: Return authentication token
    Service->>AI: Send authenticated chat request
    AI-->>Service: Generate contextual response
    Service-->>UI: Return AI response
    UI-->>User: Display response
```

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Application Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| ML Model Storage | Joblib |
| Data Visualisation | Plotly |
| Generative AI | IBM Granite 4.0 H Small |
| AI Platform | IBM watsonx.ai |
| Authentication | IBM IAM |
| Configuration Management | Python-dotenv |
| Version Control | Git and GitHub |

---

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
│   └── Application assets
│
├── data/
│   └── land_dataset_with_predictions.csv
│
├── models/
│   └── land_price_model_final.pkl
│
├── services/
│   └── granite_service.py
│
├── tests/
│   └── Test files
│
├── ui/
│   ├── charts.py
│   ├── components.py
│   └── theme.py
│
├── utils/
│   └── data_loader.py
│
├── app.py
├── config.py
├── test_granite.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run Land-AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Nikhil-R2007/Land-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd Land-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Use `.env.example` as a reference:

```env
IBM_API_KEY=your_ibm_api_key
IBM_PROJECT_ID=your_ibm_project_id
IBM_URL=https://your-region.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-4-h-small
```

Replace the placeholder values with your IBM watsonx.ai project credentials.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, normally at:

```text
http://localhost:8501
```

---

## 🤖 IBM Granite Configuration

Land-AI integrates IBM Granite 4.0 H Small through IBM watsonx.ai.

The integration uses:

- **IBM API Key:** Authenticates with IBM IAM.
- **IBM Project ID:** Identifies the watsonx.ai project.
- **IBM Service URL:** Specifies the watsonx.ai service endpoint.
- **Granite Model ID:** Identifies the selected Granite model.

The application obtains an IBM IAM access token and uses it to authenticate chat API requests.

The AI assistant uses the selected land record as context and is instructed not to invent property facts or confirm sale availability without supporting information.

---

## 🔐 Security and Reliability

- Store API credentials in environment variables.
- Keep `.env` excluded from Git tracking.
- Never publish IBM API keys or access tokens.
- Validate and handle missing dataset or model files.
- Use contextual land information when generating AI responses.
- Do not treat estimated land prices as guaranteed market prices.
- Do not treat land records as confirmation that a property is currently available for sale.

---

## 🚀 Deployment

Land-AI is designed as a Streamlit-based Python application.

A deployment environment should provide:

1. Python runtime.
2. Project dependencies from `requirements.txt`.
3. Access to the land dataset.
4. Access to the trained ML model.
5. IBM watsonx.ai environment variables.
6. A command to launch the Streamlit application.

The production hosting provider can be configured according to deployment requirements.

---

## 🔮 Future Enhancements

Potential improvements
