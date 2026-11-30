
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Air Quality Intelligence",
    page_icon="🌫️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
FIGURES_DIR = PROJECT_DIR / "figures"

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        font-size: 1.05rem;
        color: #808080;
        margin-bottom: 1.5rem;
    }
    .section-title {
        font-size: 1.4rem;
        font-weight: 600;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🌫️ Air Quality Intelligence")
st.sidebar.caption("Forecasting and Pollution Risk Analysis")

page = st.sidebar.radio(
    "Navigation",
    [
        "Project Overview",
        "Exploratory Data Analysis",
        "PM2.5 Forecasting",
        "Pollution Classification",
        "Model Evaluation"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("**Dataset Information**")
st.sidebar.write("Station: Aotizhongxin")
st.sidebar.write("Location: Beijing, China")
st.sidebar.write("Period: 2013–2017")
st.sidebar.write("Frequency: Hourly")

st.sidebar.divider()
st.sidebar.caption("IDEAS – ISI Kolkata | Data Science Internship")

# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

if page == "Project Overview":

    st.markdown(
        '<div class="main-title">Air Quality Intelligence</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Forecasting and Pollution Risk Analysis'
        '</div>',
        unsafe_allow_html=True
    )

    st.info(
        "An analytical dashboard presenting hourly PM2.5 "
        "exploration, multi-horizon forecasting and "
        "pollution-risk classification."
    )

    st.markdown("### Project at a Glance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Observations", "35,064")
    col2.metric("Original Variables", "18")
    col3.metric("Forecast Horizons", "3")
    col4.metric("Pollution Categories", "6")

    st.divider()

    st.markdown("### Project Description")

    st.write(
        """
        This project investigates air pollution patterns using the
        Beijing Multi-Site Air Quality Dataset, focusing on the
        Aotizhongxin monitoring station.

        The study combines exploratory data analysis, machine
        learning-based PM2.5 forecasting and future pollution-category
        classification.

        Two prediction tasks are considered:
        """
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1. PM2.5 Forecasting")
        st.write(
            """
            Regression models estimate hourly PM2.5 concentrations
            at three forecast horizons:
            - 6 hours ahead
            - 12 hours ahead
            - 24 hours ahead
            """
        )

    with col2:
        st.markdown("#### 2. Pollution Classification")
        st.write(
            """
            Classification models predict future 24-hour average
            PM2.5 pollution categories across six levels:
            - Excellent
            - Good
            - Light Pollution
            - Moderate Pollution
            - Heavy Pollution
            - Severe Pollution
            """
        )

    st.divider()

    st.markdown("### Analytical Workflow")

    st.write(
        """
        Data Collection → Data Cleaning → Exploratory Analysis →
        Feature Engineering → Model Development → Model Evaluation
        """
    )

    st.caption(
        "This dashboard presents completed experimental results. "
        "It does not provide live air-quality monitoring or "
        "real-time predictions."
    )

# --------------------------------------------------
# PLACEHOLDER FOR REMAINING SECTIONS
# --------------------------------------------------


elif page == "Exploratory Data Analysis":

    st.title("Exploratory Data Analysis")
    st.caption(
        "Exploration of historical hourly air-quality observations "
        "from the Aotizhongxin monitoring station, Beijing."
    )

    data_file = (
        PROJECT_DIR / "data" /
        "PRSA_Data_Aotizhongxin_20130301-20170228.csv"
    )

    if not data_file.exists():
        st.error(f"Dataset not found: {data_file}")
        st.stop()

    eda_df = pd.read_csv(data_file)

    # Construct timestamp from date and hour columns
    eda_df["datetime"] = pd.to_datetime(
        eda_df[["year", "month", "day", "hour"]]
    )

    # Overview metrics
    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Observations", f"{len(eda_df):,}")

    with col2:
        st.metric(
            "Variables",
            len(eda_df.columns) - 1
        )

    with col3:
        st.metric(
            "Average PM2.5",
            f'{eda_df["PM2.5"].mean():.2f} µg/m³'
        )

    with col4:
        st.metric(
            "Missing PM2.5",
            f'{eda_df["PM2.5"].isna().sum():,}'
        )

    st.caption(
        "Original hourly observations from 1 March 2013 "
        "to 28 February 2017. Missing values are retained "
        "in this exploratory analysis."
    )

    st.divider()

    # 1. PM2.5 distribution
    st.subheader("1. PM2.5 Concentration Distribution")

    fig_dist = px.histogram(
        eda_df.dropna(subset=["PM2.5"]),
        x="PM2.5",
        nbins=50,
        title="Distribution of Hourly PM2.5 Concentrations",
        labels={"PM2.5": "PM2.5 Concentration (µg/m³)"}
    )

    st.plotly_chart(fig_dist, use_container_width=True)

    st.caption(
        "The distribution illustrates the frequency and spread "
        "of observed hourly PM2.5 concentrations."
    )

    st.divider()

    # 2. Daily PM2.5 trend
    st.subheader("2. PM2.5 Concentration Over Time")

    daily_pm25 = (
        eda_df.set_index("datetime")["PM2.5"]
        .resample("D")
        .mean()
        .reset_index()
    )

    fig_daily = px.line(
        daily_pm25,
        x="datetime",
        y="PM2.5",
        title="Daily Average PM2.5 Concentration",
        labels={
            "datetime": "Date",
            "PM2.5": "PM2.5 (µg/m³)"
        }
    )

    st.plotly_chart(fig_daily, use_container_width=True)

    st.divider()

    # 3. Monthly trends
    st.subheader("3. Monthly Pollution Trends")

    monthly_data = eda_df.dropna(subset=["PM2.5"]).copy()

    monthly_data["month_start"] = pd.to_datetime(
        monthly_data[["year", "month"]].assign(day=1)
    )

    monthly_pm25 = (
        monthly_data.groupby("month_start")["PM2.5"]
        .mean()
        .reset_index()
    )

    fig_monthly = px.line(
        monthly_pm25,
        x="month_start",
        y="PM2.5",
        markers=True,
        title="Monthly Average PM2.5 Concentration",
        labels={
            "month_start": "Month",
            "PM2.5": "PM2.5 (µg/m³)"
        }
    )

    st.plotly_chart(fig_monthly, use_container_width=True)

    st.divider()

    # 4. Pollutant correlation
    st.subheader("4. Pollutant Correlation Analysis")

    pollutants = [
        "PM2.5", "PM10", "SO2", "NO2", "CO", "O3"
    ]

    correlation_matrix = eda_df[pollutants].corr()

    fig_corr = px.imshow(
        correlation_matrix,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Matrix of Major Air Pollutants"
    )

    st.plotly_chart(fig_corr, use_container_width=True)

    st.caption(
        "Correlation measures the strength and direction of "
        "linear relationships between pollutant variables. "
        "Correlation does not imply causation."
    )

    st.divider()

    # 5. Missing values
    st.subheader("5. Missing Value Analysis")

    missing_df = pd.DataFrame({
        "Variable": eda_df.columns,
        "Missing Values": eda_df.isna().sum().values
    })

    missing_df = (
        missing_df[missing_df["Missing Values"] > 0]
        .sort_values("Missing Values", ascending=False)
    )

    if not missing_df.empty:

        fig_missing = px.bar(
            missing_df,
            x="Variable",
            y="Missing Values",
            text_auto=True,
            title="Missing Observations by Variable"
        )

        st.plotly_chart(fig_missing, use_container_width=True)

    else:
        st.success("No missing values found in the dataset.")

    st.caption(
        "Missing-value counts are calculated from the original "
        "dataset before any imputation."
    )



elif page == "PM2.5 Forecasting":

    st.title("PM2.5 Forecasting")
    st.caption(
        "Multi-horizon PM2.5 concentration forecasting "
        "using Gradient Boosting and Persistence."
    )

    # Load regression results
    regression_file = RESULTS_DIR / "final_regression_test_results.csv"

    if not regression_file.exists():
        st.error(f"Regression results file not found: {regression_file}")
        st.stop()

    regression_df = pd.read_csv(regression_file)

    # Display test results
    st.subheader("Final Test Performance")

    col1, col2, col3 = st.columns(3)

    for col, horizon in zip([col1, col2, col3], ["6h", "12h", "24h"]):
        row = regression_df[
            regression_df["Forecast Horizon"] == horizon
        ].iloc[0]

        with col:
            st.metric(
                label=f"{horizon} Forecast",
                value=f'{row["GB MAE (µg/m³)"]:.2f}',
                help="Gradient Boosting Mean Absolute Error"
            )

    st.caption("Values shown above represent Gradient Boosting MAE in µg/m³.")

    st.divider()

    # MAE comparison
    st.subheader("Mean Absolute Error (MAE) Comparison")

    mae_df = regression_df.melt(
        id_vars="Forecast Horizon",
        value_vars=[
            "GB MAE (µg/m³)",
            "Persistence MAE (µg/m³)"
        ],
        var_name="Model",
        value_name="MAE"
    )

    fig_mae = px.bar(
        mae_df,
        x="Forecast Horizon",
        y="MAE",
        color="Model",
        barmode="group",
        text_auto=".2f",
        title="Gradient Boosting vs Persistence — MAE",
        labels={
            "Forecast Horizon": "Forecast Horizon",
            "MAE": "MAE (µg/m³)"
        }
    )

    st.plotly_chart(fig_mae, use_container_width=True)

    # RMSE comparison
    st.subheader("Root Mean Squared Error (RMSE) Comparison")

    rmse_df = regression_df.melt(
        id_vars="Forecast Horizon",
        value_vars=[
            "GB RMSE (µg/m³)",
            "Persistence RMSE (µg/m³)"
        ],
        var_name="Model",
        value_name="RMSE"
    )

    fig_rmse = px.bar(
        rmse_df,
        x="Forecast Horizon",
        y="RMSE",
        color="Model",
        barmode="group",
        text_auto=".2f",
        title="Gradient Boosting vs Persistence — RMSE",
        labels={
            "Forecast Horizon": "Forecast Horizon",
            "RMSE": "RMSE (µg/m³)"
        }
    )

    st.plotly_chart(fig_rmse, use_container_width=True)

    # R2 comparison
    st.subheader("R² Score Comparison")

    r2_df = regression_df.melt(
        id_vars="Forecast Horizon",
        value_vars=[
            "GB R²",
            "Persistence R²"
        ],
        var_name="Model",
        value_name="R²"
    )

    fig_r2 = px.bar(
        r2_df,
        x="Forecast Horizon",
        y="R²",
        color="Model",
        barmode="group",
        text_auto=".3f",
        title="Model Explanatory Performance",
        labels={
            "Forecast Horizon": "Forecast Horizon",
            "R²": "R² Score"
        }
    )

    st.plotly_chart(fig_r2, use_container_width=True)

    st.divider()

    # Improvement over baseline
    st.subheader("Improvement over Persistence Baseline")

    improvement_df = regression_df[
        [
            "Forecast Horizon",
            "MAE Improvement (%)",
            "RMSE Improvement (%)"
        ]
    ].set_index("Forecast Horizon")

    st.dataframe(
        improvement_df.round(2),
        use_container_width=True
    )

    st.info(
        "Gradient Boosting achieved lower MAE and RMSE than "
        "the Persistence baseline at all three forecast horizons. "
        "Forecasting errors increased as the prediction horizon "
        "extended from 6 to 24 hours."
    )

    # Saved actual vs predicted plot
    st.divider()
    st.subheader("Actual vs Predicted PM2.5")

    actual_pred_file = FIGURES_DIR / "regression_actual_vs_predicted.png"

    if actual_pred_file.exists():
        st.image(
            str(actual_pred_file),
            caption="Actual vs predicted PM2.5 concentrations",
            use_container_width=True
        )
    else:
        st.warning("Actual vs predicted figure was not found.")



elif page == "Pollution Classification":

    st.title("Pollution Classification")
    st.caption(
        "Prediction of future 24-hour average PM2.5 pollution "
        "categories across three forecast horizons."
    )

    classification_file = (
        RESULTS_DIR / "final_classification_test_results.csv"
    )

    if not classification_file.exists():
        st.error(f"Classification results file not found: {classification_file}")
        st.stop()

    classification_df = pd.read_csv(classification_file)

    st.subheader("Final Test Performance")

    # Display performance metrics for all forecast horizons
    display_df = classification_df[
        [
            "Horizon",
            "Selected Model",
            "Accuracy",
            "Macro F1",
            "Weighted F1",
            "Severe Precision",
            "Severe Recall",
            "Severe F1"
        ]
    ].copy()

    percentage_columns = [
        "Accuracy",
        "Macro F1",
        "Weighted F1",
        "Severe Precision",
        "Severe Recall",
        "Severe F1"
    ]

    display_df[percentage_columns] = (
        display_df[percentage_columns] * 100
    ).round(2)

    st.dataframe(display_df, use_container_width=True, hide_index=True)

    st.caption(
        "Metrics are percentages. Macro F1 gives equal importance "
        "to each pollution category, while weighted F1 accounts "
        "for category frequency."
    )

    st.divider()

    st.subheader("Explore Confusion Matrices")

    selected_horizon = st.selectbox(
        "Select forecast horizon",
        ["6h", "12h", "24h"]
    )

    matrix_file = (
        RESULTS_DIR /
        f"classification_confusion_matrix_{selected_horizon}.csv"
    )

    if matrix_file.exists():

        cm = pd.read_csv(matrix_file, index_col=0)

        fig_cm = px.imshow(
            cm,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Blues",
            labels={
                "x": "Predicted Category",
                "y": "Actual Category",
                "color": "Observations"
            },
            title=f"{selected_horizon} Forecast — Confusion Matrix"
        )

        st.plotly_chart(fig_cm, use_container_width=True)

        st.caption(
            "Rows represent actual pollution categories; "
            "columns represent predicted categories. "
            "Diagonal values indicate correct classifications."
        )

    else:
        st.warning(f"Confusion matrix not found: {matrix_file}")

    st.divider()

    
    st.subheader("Classification Performance Comparison")

    performance_file = (
        FIGURES_DIR / "classification_performance_comparison.png"
    )

    if performance_file.exists():
        st.image(
            str(performance_file),
            caption="Classification model performance comparison",
            use_container_width=True
        )
    else:
        st.warning("Classification performance figure was not found.")

    st.divider()

    st.subheader("Severe Pollution Detection")


    severe_file = FIGURES_DIR / "severe_pollution_detection.png"

    if severe_file.exists():
        st.image(
            str(severe_file),
            caption="Severe pollution prediction performance",
            use_container_width=True
        )
    else:
        st.warning("Severe pollution figure was not found.")

    st.info(
        "Classification performance varies across forecast horizons. "
        "Severe pollution detection remains challenging: a high recall "
        "at the 24-hour horizon is accompanied by low precision, "
        "indicating a substantial number of false-positive predictions. "
        "These models should therefore not be treated as standalone "
        "public warning systems."
    )



elif page == "Model Evaluation":

    st.title("Model Evaluation")
    st.caption(
        "Visual assessment of forecasting errors, prediction patterns "
        "and overall model performance."
    )

    st.subheader("Regression Error Comparison")

    error_file = FIGURES_DIR / "regression_error_comparison.png"

    if error_file.exists():
        st.image(
            str(error_file),
            caption="Regression forecasting error comparison",
            use_container_width=True
        )
    else:
        st.warning("Regression error comparison figure was not found.")

    st.divider()

    st.subheader("Prediction Scatter Analysis")

    scatter_file = FIGURES_DIR / "regression_prediction_scatter.png"

    if scatter_file.exists():
        st.image(
            str(scatter_file),
            caption="Regression prediction scatter plots",
            use_container_width=True
        )
    else:
        st.warning("Regression prediction scatter figure was not found.")

    st.divider()

    st.subheader("Key Findings")

    st.markdown("""
    **Regression**
    - Gradient Boosting outperformed the Persistence baseline
      across all three forecast horizons.
    - Forecasting errors increased as the prediction horizon
      extended from 6 to 24 hours.
    - Model performance declined at longer horizons, reflecting
      the greater uncertainty associated with longer-term forecasts.

    **Classification**
    - Classification performance varied across forecast horizons.
    - Severe pollution detection remained challenging due to
      imbalanced category distributions.
    - At the 24-hour horizon, severe pollution recall was higher,
      but precision remained low, indicating frequent false positives.
    """)

    st.divider()

    st.subheader("Evaluation Limitations")

    st.markdown("""
    - Results are based on historical data from the Aotizhongxin
      monitoring station in Beijing.
    - Performance on other monitoring stations or geographical
      locations has not been established.
    - The dashboard presents completed experimental results;
      it is not a live air-quality monitoring or forecasting system.
    """)

