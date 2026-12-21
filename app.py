
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
import hashlib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DataDetective",
    page_icon="🔍",
    layout="wide"
)

# ==========================================
# SESSION STATE
# ==========================================

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None

if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🔎 DataDetective")
st.sidebar.write("Smart CSV Analyzer")
st.sidebar.divider()

st.sidebar.info(
    "Upload your CSV file and explore your dataset."
)

st.sidebar.markdown("### Features")
st.sidebar.write("📁 CSV Upload")
st.sidebar.write("📊 Data Analysis")
st.sidebar.write("🔍 Missing Values")
st.sidebar.write("📈 Data Visualization")
st.sidebar.write("🧹 Advanced Data Cleaning")
st.sidebar.write("⬇️ Download Data")

st.sidebar.divider()
st.sidebar.caption("Developed using Python")

# ==========================================
# MAIN DASHBOARD
# ==========================================

st.title("🔍 DataDetective")
st.subheader("Smart CSV Data Quality Analyzer")

st.write(
    "Upload your CSV dataset and analyze "
    "its data quality easily."
)

st.success("Welcome to DataDetective!")
st.info("Your Data Analysis Journey Starts Here!")

st.divider()

# ==========================================
# DATASET INFORMATION
# ==========================================

st.markdown("### 📋 Dataset Information")

st.write(
    "Explore your dataset and understand "
    "its quality using DataDetective."
)

# ==========================================
# CSV UPLOAD
# ==========================================

st.header("📁 Upload CSV Dataset")

uploaded_file = st.file_uploader(
    "Choose your CSV file",
    type=["csv"],
    key="main_csv_uploader"
)

if uploaded_file is not None:

    try:

        file_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(
            file_bytes
        ).hexdigest()

        df = pd.read_csv(
            io.BytesIO(file_bytes)
        )

        if df.empty or len(df.columns) == 0:
            st.warning("The uploaded CSV file is empty.")
            st.stop()

        # Reset cleaning results for new files

        if st.session_state.file_hash != file_hash:

            st.session_state.file_hash = file_hash
            st.session_state.cleaned_df = None

        st.success("CSV File Uploaded Successfully!")

        # ==========================================
        # DATASET OVERVIEW
        # ==========================================

        st.header("📊 Dataset Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Rows", df.shape[0])

        with col2:
            st.metric("Total Columns", df.shape[1])

        with col3:
            st.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

        with col4:
            st.metric(
                "Duplicate Rows",
                int(df.duplicated().sum())
            )

        # ==========================================
        # DATASET PREVIEW
        # ==========================================

        st.header("📋 Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        # ==========================================
        # MISSING VALUES ANALYSIS
        # ==========================================

        st.header("🔍 Missing Values Analysis")

        missing = df.isnull().sum()

        missing_df = missing.rename(
            "Missing Values"
        ).reset_index()

        missing_df.columns = [
            "Column",
            "Missing Values"
        ]

        st.dataframe(
            missing_df,
            use_container_width=True,
            hide_index=True
        )

        if missing.sum() > 0:

            st.warning("Missing values detected!")

            st.bar_chart(missing)

        else:

            st.success("No Missing Values Found!")

        # ==========================================
        # DATA TYPES
        # ==========================================

        st.header("📝 Data Types")

        dtype_df = df.dtypes.astype(str).rename(
            "Data Type"
        ).reset_index()

        dtype_df.columns = [
            "Column",
            "Data Type"
        ]

        st.dataframe(
            dtype_df,
            use_container_width=True,
            hide_index=True
        )

        # ==========================================
        # STATISTICAL ANALYSIS
        # ==========================================

        st.header("📈 Statistical Analysis")

        numeric_df = df.select_dtypes(
            include="number"
        )

        if not numeric_df.empty:

            st.dataframe(
                numeric_df.describe(),
                use_container_width=True
            )

        else:

            st.info("No numerical columns found.")

        # ==========================================
        # ADVANCED DATA VISUALIZATION
        # ==========================================

        st.header("📊 Data Visualization")

        st.write(
            "Create different charts to understand "
            "your dataset visually."
        )

        chart_type = st.selectbox(
            "Choose Chart Type",
            [
                "Histogram",
                "Bar Chart",
                "Line Chart",
                "Box Plot",
                "Pie Chart"
            ],
            key="chart_type"
        )

        selected_column = st.selectbox(
            "Select Column for Visualization",
            df.columns,
            key="visualization_column"
        )

        values = df[selected_column].dropna()

        if values.empty:

            st.warning(
                "This column does not contain any valid data."
            )

        elif chart_type in [
            "Histogram",
            "Line Chart",
            "Box Plot"
        ]:

            if not pd.api.types.is_numeric_dtype(
                df[selected_column]
            ):

                st.warning(
                    f"{chart_type} requires a numerical column. "
                    "Please select a numeric column."
                )

            else:

                fig, ax = plt.subplots(figsize=(10, 5))

                if chart_type == "Histogram":

                    ax.hist(
                        values,
                        bins=15,
                        edgecolor="black",
                        alpha=0.8
                    )

                    ax.set_xlabel(selected_column)
                    ax.set_ylabel("Frequency")

                elif chart_type == "Line Chart":

                    ax.plot(
                        range(len(values)),
                        values.values,
                        marker="o",
                        linewidth=2
                    )

                    ax.set_xlabel("Index")
                    ax.set_ylabel(selected_column)

                elif chart_type == "Box Plot":

                    ax.boxplot(
                        values,
                        patch_artist=True
                    )

                    ax.set_ylabel(selected_column)

                ax.set_title(
                    f"{chart_type} of {selected_column}"
                )

                ax.grid(
                    axis="y",
                    alpha=0.3
                )

                plt.tight_layout()

                st.pyplot(fig)

                plt.close(fig)

        elif chart_type == "Bar Chart":

            chart_data = values.value_counts().head(20)

            fig, ax = plt.subplots(figsize=(10, 5))

            chart_data.plot(
                kind="bar",
                ax=ax,
                edgecolor="black"
            )

            ax.set_title(
                f"Bar Chart of {selected_column}"
            )

            ax.set_xlabel(selected_column)
            ax.set_ylabel("Count")

            ax.tick_params(
                axis="x",
                rotation=45
            )

            ax.grid(
                axis="y",
                alpha=0.3
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

            if len(values.unique()) > 20:

                st.caption(
                    "Showing the top 20 most frequent values."
                )

        elif chart_type == "Pie Chart":

            chart_data = values.value_counts()

            # Group smaller categories into Other

            if len(chart_data) > 8:

                top_values = chart_data.head(7)

                other_count = chart_data.iloc[7:].sum()

                chart_data = pd.concat([
                    top_values,
                    pd.Series(
                        {"Other": other_count}
                    )
                ])

            fig, ax = plt.subplots(figsize=(8, 6))

            ax.pie(
                chart_data.values,
                labels=chart_data.index.astype(str),
                autopct="%1.1f%%",
                startangle=90,
                wedgeprops={
                    "edgecolor": "white"
                }
            )

            ax.set_title(
                f"Pie Chart of {selected_column}"
            )

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

        # ==========================================
        # ADVANCED DATA CLEANING
        # ==========================================

        st.header("🧹 Advanced Data Cleaning")

        st.write(
            "Choose a cleaning method to improve "
            "your dataset quality."
        )

        cleaning_method = st.selectbox(
            "Choose Cleaning Method",
            [
                "Remove Duplicate Rows",
                "Remove Missing Rows",
                "Fill Missing Values with Mean",
                "Fill Missing Values with Median",
                "Fill Missing Values with Mode",
                "Fill Missing Values with 0",
                "Remove Duplicates and Fill with Mean"
            ],
            key="cleaning_method"
        )

        st.info(
            "Tip: Mean and Median are suitable for numerical "
            "columns. Mode is useful for categorical columns."
        )

        # ==========================================
        # CLEANING FUNCTIONS
        # ==========================================

        def fill_with_mean(data):

            for column in data.columns:

                if data[column].isnull().any():

                    if pd.api.types.is_numeric_dtype(
                        data[column]
                    ):

                        value = data[column].mean()

                        if pd.notna(value):

                            data[column] = data[column].fillna(
                                value
                            )

                    else:

                        mode_value = data[column].mode()

                        if not mode_value.empty:

                            data[column] = data[column].fillna(
                                mode_value.iloc[0]
                            )

            return data

        def fill_with_median(data):

            for column in data.columns:

                if data[column].isnull().any():

                    if pd.api.types.is_numeric_dtype(
                        data[column]
                    ):

                        value = data[column].median()

                        if pd.notna(value):

                            data[column] = data[column].fillna(
                                value
                            )

                    else:

                        mode_value = data[column].mode()

                        if not mode_value.empty:

                            data[column] = data[column].fillna(
                                mode_value.iloc[0]
                            )

            return data

        def fill_with_mode(data):

            for column in data.columns:

                if data[column].isnull().any():

                    mode_value = data[column].mode()

                    if not mode_value.empty:

                        data[column] = data[column].fillna(
                            mode_value.iloc[0]
                        )

            return data

        # ==========================================
        # CLEAN DATASET BUTTON
        # ==========================================

        if st.button(
            "🧹 Clean Dataset",
            key="clean_dataset_button"
        ):

            cleaned_df = df.copy()

            if cleaning_method == "Remove Duplicate Rows":

                cleaned_df = cleaned_df.drop_duplicates()

            elif cleaning_method == "Remove Missing Rows":

                cleaned_df = cleaned_df.dropna()

            elif cleaning_method == "Fill Missing Values with Mean":

                cleaned_df = fill_with_mean(cleaned_df)

            elif cleaning_method == "Fill Missing Values with Median":

                cleaned_df = fill_with_median(cleaned_df)

            elif cleaning_method == "Fill Missing Values with Mode":

                cleaned_df = fill_with_mode(cleaned_df)

            elif cleaning_method == "Fill Missing Values with 0":

                cleaned_df = cleaned_df.fillna(0)

            elif cleaning_method == "Remove Duplicates and Fill with Mean":

                cleaned_df = cleaned_df.drop_duplicates()

                cleaned_df = fill_with_mean(cleaned_df)

            st.session_state.cleaned_df = cleaned_df

            st.success("Dataset Cleaned Successfully!")

        # ==========================================
        # CLEANING RESULTS
        # ==========================================

        if st.session_state.cleaned_df is not None:

            cleaned_df = st.session_state.cleaned_df

            st.divider()

            st.subheader("📊 Cleaning Results")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Original Rows",
                    len(df)
                )

            with col2:

                st.metric(
                    "Cleaned Rows",
                    len(cleaned_df),
                    delta=len(cleaned_df) - len(df)
                )

            with col3:

                st.metric(
                    "Remaining Missing Values",
                    int(cleaned_df.isnull().sum().sum())
                )

            st.write("### Cleaned Dataset Preview")

            st.dataframe(
                cleaned_df,
                use_container_width=True
            )

            # ==========================================
            # DOWNLOAD CLEANED DATASET
            # ==========================================

            st.header("⬇️ Download Cleaned Dataset")

            csv_data = cleaned_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Cleaned CSV",
                data=csv_data,
                file_name="cleaned_dataset.csv",
                mime="text/csv",
                key="download_cleaned_csv"
            )

    except pd.errors.EmptyDataError:

        st.error(
            "The uploaded CSV file contains no data."
        )

    except pd.errors.ParserError:

        st.error(
            "Invalid CSV format. Please upload a valid CSV file."
        )

    except Exception as e:

        st.error(
            f"Error processing CSV: {e}"
        )

else:

    st.info(
        "Please upload a CSV file to start analysis."
    )

# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()
st.sidebar.caption("DataDetective | Version 3.0")
