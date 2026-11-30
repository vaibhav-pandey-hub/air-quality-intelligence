# Air Quality Intelligence — Forecasting and Pollution Risk Analysis

An end-to-end data science project focused on analysing air pollution patterns, forecasting future PM2.5 concentrations, and classifying pollution risk levels using machine learning.

The project uses historical hourly air quality data from the Aotizhongxin monitoring station in Beijing, China. It combines exploratory data analysis, time-series forecasting, machine learning, and an interactive Streamlit dashboard.

GitHub repository: https://github.com/vaibhav-pandey-hub/air-quality-intelligence
View the live dashboard on: https://vaibhav-air-quality.streamlit.app/

## Project Overview

Air pollution is a major environmental concern, and understanding how pollutant concentrations evolve over time can support better environmental analysis and risk assessment.

This project investigates historical air quality patterns and develops predictive models for:

- Forecasting PM2.5 concentrations at 6-hour, 12-hour, and 24-hour horizons.
- Classifying future pollution levels into six categories.
- Evaluating model performance using chronological validation and testing.
- Analysing the factors contributing to model predictions.
- Presenting the analytical findings through an interactive dashboard.

## Dataset

**Source:** [Beijing Multi-Site Air Quality Dataset — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data)

- Monitoring station: Aotizhongxin, Beijing.
- Time period: 1 March 2013 – 28 February 2017.
- Observations: 35,064 hourly records.
- Original variables: 18.

The analysis uses pollutant measurements and meteorological variables, including PM2.5, PM10, SO2, NO2, CO, O3, temperature, pressure, humidity, wind direction, and wind speed.

## Methodology

### 1. Data Inspection and Exploratory Analysis
- Data quality assessment and missing-value analysis.
- Time-series visualisation and trend analysis.
- Distribution analysis of pollutant concentrations.
- Correlation analysis between air quality and meteorological variables.

### 2. PM2.5 Forecasting
Regression models were developed to predict hourly PM2.5 concentrations at three future horizons:

- 6 hours ahead
- 12 hours ahead
- 24 hours ahead

A Gradient Boosting model was selected following model comparison and validation. Its performance was evaluated against a persistence baseline.

### 3. Pollution Risk Classification
Future pollution levels were classified into six categories:

- Excellent
- Good
- Light
- Moderate
- Heavy
- Severe

The classification framework follows the PM2.5 concentration breakpoints specified in China's HJ 633–2012 technical regulation. Classification models were evaluated separately for each forecasting horizon.

### 4. Model Evaluation
The project uses metrics including MAE, RMSE, R², accuracy, precision, recall, and F1-score. Confusion matrices and feature importance analysis were also used to examine model performance.

## Key Results

### PM2.5 Forecasting — Final Test Results

| Forecast Horizon | MAE | RMSE | R² |
|---|---:|---:|---:|
| 6 hours | 33.77 | 56.99 | 0.630 |
| 12 hours | 45.85 | 71.72 | 0.416 |
| 24 hours | 57.47 | 82.02 | 0.239 |

The Gradient Boosting model outperformed the persistence baseline across all three forecasting horizons.

### Pollution Risk Classification — Final Test Results

| Forecast Horizon | Selected Model | Accuracy | Macro F1 |
|---|---|---:|---:|
| 6 hours | Balanced Random Forest | 0.395 | 0.326 |
| 12 hours | Random Forest | 0.339 | 0.269 |
| 24 hours | Logistic Regression | 0.225 | 0.209 |

Classification performance varied across forecasting horizons, reflecting the difficulty of predicting future pollution categories, particularly less frequent severe-pollution observations.

## Interactive Dashboard

An interactive dashboard was developed using **Streamlit** and **Plotly** to present the project's analytical findings.

The dashboard includes:

- Project overview and methodology.
- Exploratory data analysis and visualisations.
- PM2.5 forecasting results and model comparisons.
- Pollution classification performance and confusion matrices.
- Model evaluation and key findings.

The dashboard presents historical analysis and completed model results. It is not a live air quality monitoring or real-time forecasting system.

## Repository Structure

```text
air-quality-intelligence/
│
├── data/
│   └── PRSA_Data_Aotizhongxin_20130301-20170228.csv
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_forecasting_and_model_comparison.ipynb
│   └── 03_pollution_risk_classification.ipynb
│
├── dashboard/
│   └── app.py
│
├── figures/
│   ├── classification_confusion_matrices.png
│   ├── classification_performance_comparison.png
│   ├── regression_actual_vs_predicted.png
│   ├── regression_error_comparison.png
│   ├── regression_prediction_scatter.png
│   └── severe_pollution_detection.png
│
├── results/
│   ├── classification_confusion_matrix_6h.csv
│   ├── classification_confusion_matrix_12h.csv
│   ├── classification_confusion_matrix_24h.csv
│   ├── final_classification_test_results.csv
│   ├── final_regression_test_results.csv
│   └── figures/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Usage

### Prerequisites
- Python 3.11 or compatible version.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/vaibhav-pandey-hub/air-quality-intelligence.git
cd air-quality-intelligence
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the Streamlit dashboard

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open in your browser at `http://localhost:8501`.

The dataset is expected at the path specified in the project, under the `data/` directory.

## Limitations

- The analysis focuses on a single monitoring station, Aotizhongxin.
- Model performance may vary across locations and environmental conditions.
- Classification performance is affected by class imbalance, particularly for severe pollution categories.
- The dashboard presents historical analysis and precomputed model outputs rather than live predictions.

## Acknowledgements

- UCI Machine Learning Repository for providing the Beijing Multi-Site Air Quality Dataset.
- The IDEAS initiative at the Indian Statistical Institute, Kolkata, for the internship programme during which this project was developed.

