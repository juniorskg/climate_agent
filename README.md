# ClimateAgent

AI-Powered Conversational Climate Risk & Drought Intelligence System

---

# Overview

ClimateAgent is a conversational climate analytics platform designed to analyze hydrometeorological time-series data using AI, statistical modeling, and machine learning.

The system enables users to interact with climate datasets using natural language questions such as:

- “Forecast drought conditions for the next 6 months.”
- “Detect abnormal precipitation events.”
- “Has temperature increased over the last decade?”
- “Identify heatwave periods.”
- “Analyze long-term climate trends.”
- “Compare wet and dry periods over time.”

Instead of manually analyzing spreadsheets or writing statistical scripts, users can upload climate datasets and receive automated forecasts, anomaly detection results, trend analysis, and visual explanations through an AI-powered interface.

---

# Project Vision

The goal of ClimateAgent is to combine:

- Climate analytics
- Time-series forecasting
- Drought intelligence
- Machine learning
- Conversational AI
- Data visualization

into a unified intelligent platform capable of transforming raw climate data into understandable insights and climate-risk indicators.

---

# Dataset Features

The project currently uses climate variables from ERA5 climate datasets.

## Temperature Variables

| Variable | Description |
|---|---|
| `tas` | Mean surface air temperature |
| `tasmax` | Maximum surface air temperature |
| `tasmin` | Minimum surface air temperature |

---

## Precipitation & Drought Variables

| Variable | Description |
|---|---|
| `pr` | Total precipitation |
| `cdd` | Consecutive dry days |
| `cwd` | Consecutive wet days |

---

## Heat & Humidity Variables

| Variable | Description |
|---|---|
| `hd40` | Number of days above 40°C |
| `hurs` | Relative humidity |

---

# Main Analytical Goals

## 1. Climate Forecasting

Forecast future climate conditions using time-series models.

### Supported Forecasts

- rainfall forecasting
- temperature forecasting
- drought forecasting
- humidity forecasting
- extreme heat forecasting

### Example Questions

```text
"Forecast rainfall for the next 12 months."
```

```text
"Predict drought severity for next summer."
```

```text
"Forecast future heatwave conditions."
```

---

## 2. Drought Intelligence (Sécheresse Forecasting)

One of the primary goals of ClimateAgent is drought analysis and forecasting.

The system analyzes:

- precipitation deficits
- consecutive dry days (`cdd`)
- temperature increases
- humidity changes

to identify potential drought risks.

### Example Questions

```text
"Will drought conditions worsen next year?"
```

```text
"Forecast future dry periods."
```

```text
"Detect severe drought episodes."
```

---

## 3. Anomaly Detection

Detect unusual or extreme climate events.

### Detectable Events

- abnormal rainfall periods
- heatwaves
- temperature spikes
- unusual dry periods
- climate irregularities

### Example Questions

```text
"Detect unusual precipitation anomalies."
```

```text
"Identify extreme temperature events."
```

---

## 4. Trend Analysis

Analyze long-term climate evolution and climate change indicators.

### Example Questions

```text
"Has temperature increased over time?"
```

```text
"Are drought periods becoming more frequent?"
```

```text
"Analyze long-term rainfall variability."
```

---

## 5. Seasonal & Climate Pattern Analysis

Analyze recurring climate behavior and seasonal structures.

### Example Questions

```text
"Which months are most prone to drought?"
```

```text
"Identify seasonal precipitation patterns."
```

---

## 6. Climate Risk Monitoring

Identify high-risk climate periods using multiple indicators.

The system combines:
- precipitation
- dry days
- humidity
- heat indicators

to estimate climate stress conditions.

### Example Questions

```text
"Identify high-risk climate periods."
```

```text
"Analyze combined drought and heatwave conditions."
```

---

# Core Features

## Conversational Analytics

Users interact with climate data using natural language.

The AI layer interprets the request and routes it to the appropriate analytical engine.

---

## Forecasting Engine

Time-series forecasting using:

- Prophet
- Statsmodels

Future models:
- LSTM
- Transformer-based forecasting

---

## Anomaly Detection Engine

Detect climate anomalies using:

- Isolation Forest
- rolling z-score analysis
- statistical threshold detection

---

## Interactive Visualizations

Generate:

- forecasting plots
- anomaly charts
- trend visualizations
- drought evolution graphs
- climate comparison dashboards

Tools:
- Plotly
- Recharts

---

# Example Workflow

```text
User uploads climate dataset
↓
System detects temporal structure
↓
User asks analytical question
↓
LLM identifies analytical intent
↓
Analytics engine executes operation
↓
Charts and forecasts are generated
↓
LLM explains findings conversationally
```

---

# Tech Stack

## Frontend

- React
- TypeScript
- TailwindCSS

## Backend

- FastAPI
- Python

## Data Processing

- Pandas
- NumPy

## Machine Learning & Analytics

- Prophet
- Scikit-learn
- Statsmodels

## Visualization

- Plotly

## AI Layer

- Ollama
- Local LLMs

---

# Project Structure

```text
ClimateAgent/
│
├── frontend/
├── backend/
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
├── notebooks/
├── scripts/
├── docs/
└── README.md
```

---

# Current MVP Goals

The MVP focuses on:

- climate data ingestion
- preprocessing pipelines
- drought forecasting
- precipitation forecasting
- anomaly detection
- conversational querying
- interactive visualizations

The objective is to build a functional climate intelligence platform before expanding into larger-scale climate-risk analysis.

---

# Future Work

## Economic Impact Intelligence

Future versions of ClimateAgent aim to integrate disaster and economic-loss datasets to connect climate anomalies with real-world socioeconomic impacts.

Potential capabilities include:

- linking droughts to agricultural losses
- correlating floods with economic damages
- analyzing climate-related disaster costs
- identifying high-risk climate periods
- generating climate-risk intelligence dashboards

Potential datasets:

- EM-DAT disaster database
- World Bank disaster-risk indicators
- hydrometeorological risk datasets

### Example Future Questions

```text
"Did severe drought periods correlate with higher economic losses?"
```

```text
"Which years experienced both climate anomalies and major flood damages?"
```

This expansion would transform ClimateAgent from a climate analytics platform into a broader climate-risk and resilience intelligence system.

---

# Motivation

Hydrometeorological hazards are responsible for a significant percentage of global disaster losses worldwide.

Improving climate-data accessibility and analytical capabilities can support:

- climate resilience
- early warning systems
- drought preparedness
- environmental monitoring
- data-driven decision-making

ClimateAgent explores how AI and time-series analytics can make climate intelligence more accessible, interactive, and actionable.

---

# Status

🚧 Currently in MVP development phase.