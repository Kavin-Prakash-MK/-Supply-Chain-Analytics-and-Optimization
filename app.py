import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Supply Chain Analytics Dashboard",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Supply Chain Analytics and Optimization System")

st.write(
    "An interactive dashboard for analyzing supply chain "
    "performance, sales, customers and machine learning results."
)


BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"


@st.cache_data
def load_main_data():
    return pd.read_csv(
        DATASET_DIR / "cleaned_supply_chain.csv",
        parse_dates=["order date (DateOrders)"]
    )


@st.cache_data
def load_optional_data(filename):
    path = DATASET_DIR / filename

    if path.exists():
        return pd.read_csv(path)

    return None


df = load_main_data()

# One record per order for order-level analysis
order_df = df.drop_duplicates(subset=["Order Id"]).copy()

st.sidebar.title("Dashboard Navigation")

st.sidebar.write("Select a section to explore.")

section = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Sales Analysis",
        "Delivery Analysis",
        "Customer Analysis",
        "Machine Learning Insights"
    ]
)


# =====================================================
# 4. OVERVIEW
# =====================================================

if section == "Overview":

    st.header("Business Overview")

    total_orders = df["Order Id"].nunique()

    total_sales = df["Sales"].sum()

    total_products = df["Product Name"].nunique()

    late_orders = order_df.loc[
        order_df["Late_delivery_risk"] == 1,
        "Order Id"
    ].nunique()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Orders", f"{total_orders:,}")

    col2.metric("Total Sales", f"${total_sales:,.2f}")

    col3.metric("Unique Products", f"{total_products:,}")

    col4.metric("Late Delivery Risk Orders", f"{late_orders:,}")

    st.divider()

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    col1.metric("Total Records", f"{df.shape[0]:,}")

    col2.metric("Total Columns", f"{df.shape[1]:,}")

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(),
        use_container_width=True
    )


elif section == "Sales Analysis":

    st.header("Sales Analysis")

    # Sales by Category

    st.subheader("Sales by Product Category")

    category_sales = (
        df.groupby("Category Name", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    fig_category = px.bar(
        category_sales,
        x="Category Name",
        y="Sales",
        color="Sales",
        color_continuous_scale="Blues",
        title="Total Sales by Product Category"
    )

    fig_category.update_layout(
        xaxis_title="Product Category",
        yaxis_title="Total Sales",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

    st.divider()

    # Monthly Sales

    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        df.groupby(
            df["order date (DateOrders)"].dt.month
        )["Sales"]
        .sum()
        .reset_index()
    )

    monthly_sales.columns = ["Month", "Sales"]

    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar",
        4: "Apr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Aug", 9: "Sep",
        10: "Oct", 11: "Nov", 12: "Dec"
    }

    monthly_sales["Month Name"] = (
        monthly_sales["Month"].map(month_names)
    )

    fig_monthly = px.line(
        monthly_sales,
        x="Month Name",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Total Sales",
        xaxis=dict(
            categoryorder="array",
            categoryarray=list(month_names.values())
        )
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

    st.divider()

    # Sales by Customer Segment

    st.subheader("Sales by Customer Segment")

    segment_sales = (
        df.groupby("Customer Segment", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    fig_segment = px.bar(
        segment_sales,
        x="Customer Segment",
        y="Sales",
        color="Customer Segment",
        title="Total Sales by Customer Segment"
    )

    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )


elif section == "Delivery Analysis":

    st.header("Delivery Performance Analysis")

    # Delivery Status

    st.subheader("Delivery Status Distribution")

    delivery_status = (
        order_df["Delivery Status"]
        .value_counts()
        .reset_index()
    )

    delivery_status.columns = [
        "Delivery Status",
        "Orders"
    ]

    fig_delivery = px.pie(
        delivery_status,
        names="Delivery Status",
        values="Orders",
        hole=0.4,
        title="Orders by Delivery Status"
    )

    st.plotly_chart(
        fig_delivery,
        use_container_width=True
    )

    st.divider()

    # Late Delivery Risk

    st.subheader("Late Delivery Risk Analysis")

    risk_data = (
        order_df["Late_delivery_risk"]
        .value_counts()
        .reindex([0, 1], fill_value=0)
        .reset_index()
    )

    risk_data.columns = ["Risk", "Orders"]

    risk_data["Risk"] = risk_data["Risk"].map({
        0: "No Late Delivery Risk",
        1: "Late Delivery Risk"
    })

    fig_risk = px.bar(
        risk_data,
        x="Risk",
        y="Orders",
        color="Risk",
        text="Orders",
        title="Orders With and Without Late Delivery Risk"
    )

    fig_risk.update_layout(
        xaxis_title="Delivery Risk",
        yaxis_title="Number of Orders",
        showlegend=False
    )

    st.plotly_chart(
        fig_risk,
        use_container_width=True
    )

    st.divider()

    # Shipping Mode

    st.subheader("Delivery Performance by Shipping Mode")

    shipping_data = (
        order_df.groupby(
            ["Shipping Mode", "Delivery Status"]
        )
        .size()
        .reset_index(name="Orders")
    )

    fig_shipping = px.bar(
        shipping_data,
        x="Shipping Mode",
        y="Orders",
        color="Delivery Status",
        barmode="stack",
        title="Delivery Status Across Shipping Modes"
    )

    st.plotly_chart(
        fig_shipping,
        use_container_width=True
    )


elif section == "Customer Analysis":

    st.header("Customer Analysis")

    # Sales by Segment

    st.subheader("Sales by Customer Segment")

    segment_data = (
        df.groupby("Customer Segment", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Order Profit Per Order", "sum"),
            Orders=("Order Id", "nunique")
        )
    )

    fig_customer_sales = px.bar(
        segment_data,
        x="Customer Segment",
        y="Sales",
        color="Customer Segment",
        title="Sales by Customer Segment"
    )

    st.plotly_chart(
        fig_customer_sales,
        use_container_width=True
    )

    st.divider()

    # Profit by Segment

    st.subheader("Profit by Customer Segment")

    fig_customer_profit = px.bar(
        segment_data,
        x="Customer Segment",
        y="Profit",
        color="Customer Segment",
        title="Profit by Customer Segment"
    )

    st.plotly_chart(
        fig_customer_profit,
        use_container_width=True
    )

    st.divider()

    # Orders by Segment

    st.subheader("Orders by Customer Segment")

    fig_customer_orders = px.pie(
        segment_data,
        names="Customer Segment",
        values="Orders",
        hole=0.4,
        title="Order Distribution by Customer Segment"
    )

    st.plotly_chart(
        fig_customer_orders,
        use_container_width=True
    )

    st.subheader("Customer Segment Summary")

    st.dataframe(
        segment_data,
        use_container_width=True
    )


elif section == "Machine Learning Insights":

    st.header("Machine Learning Insights")

    st.write(
        "Explore the results generated by the three "
        "machine learning algorithms used in this project."
    )

    st.subheader("1. K-Means Product Clustering")

    kmeans_data = load_optional_data(
        "product_clustering_results.csv"
    )

    if kmeans_data is not None:

        # Handle the saved DataFrame index
        if "Category Name" not in kmeans_data.columns:
            kmeans_data = kmeans_data.rename(
                columns={kmeans_data.columns[0]: "Category Name"}
            )

        if "Cluster" in kmeans_data.columns:

            cluster_counts = (
                kmeans_data["Cluster"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            cluster_counts.columns = [
                "Cluster",
                "Categories"
            ]

            fig_clusters = px.bar(
                cluster_counts,
                x="Cluster",
                y="Categories",
                color="Cluster",
                title="Product Categories in Each Cluster"
            )

            st.plotly_chart(
                fig_clusters,
                use_container_width=True
            )

            st.subheader("Product Clustering Results")

            st.dataframe(
                kmeans_data,
                use_container_width=True
            )

        else:
            st.warning("Cluster column not found in the results file.")

    else:
        st.warning("K-Means results file is not available.")


    st.divider()


    st.subheader("2. Apriori Product Association Analysis")

    apriori_data = load_optional_data(
        "apriori_association_rules.csv"
    )

    if apriori_data is not None:

        st.write(
            "Association rules identify relationships "
            "between products purchased together."
        )

        if not apriori_data.empty:

            if "lift" in apriori_data.columns:

                fig_lift = px.histogram(
                    apriori_data,
                    x="lift",
                    nbins=20,
                    title="Distribution of Association Rule Lift"
                )

                st.plotly_chart(
                    fig_lift,
                    use_container_width=True
                )

                positive_rules = apriori_data[
                    apriori_data["lift"] > 1
                ]

                st.metric(
                    "Rules with Lift Greater Than 1",
                    f"{len(positive_rules):,}"
                )

            st.subheader("Association Rules")

            st.dataframe(
                apriori_data.sort_values(
                    "lift",
                    ascending=False
                ) if "lift" in apriori_data.columns
                else apriori_data,
                use_container_width=True
            )

        else:
            st.info("No association rules are available.")

    else:
        st.warning("Apriori results file is not available.")


    st.divider()


    st.subheader("3. Random Forest Delivery Risk Prediction")

    prediction_data = load_optional_data(
        "delivery_risk_predictions.csv"
    )

    if prediction_data is not None:

        st.write(
            "Compare the actual delivery risk labels "
            "with the Random Forest model predictions."
        )

        if {"Actual", "Predicted"}.issubset(
            prediction_data.columns
        ):

            from sklearn.metrics import (
                accuracy_score,
                confusion_matrix,
                classification_report
            )

            actual = prediction_data["Actual"]
            predicted = prediction_data["Predicted"]

            accuracy = accuracy_score(
                actual,
                predicted
            )

            st.metric(
                "Model Accuracy",
                f"{accuracy * 100:.2f}%"
            )

            # Confusion Matrix

            cm = confusion_matrix(
                actual,
                predicted,
                labels=[0, 1]
            )

            fig_cm = px.imshow(
                cm,
                text_auto=True,
                x=["Predicted 0", "Predicted 1"],
                y=["Actual 0", "Actual 1"],
                color_continuous_scale="Blues",
                title="Random Forest Confusion Matrix"
            )

            st.plotly_chart(
                fig_cm,
                use_container_width=True
            )

            # Classification Report

            report = classification_report(
                actual,
                predicted,
                output_dict=True,
                zero_division=0
            )

            report_df = pd.DataFrame(report).transpose()

            st.subheader("Classification Report")

            st.dataframe(
                report_df,
                use_container_width=True
            )

        else:
            st.warning(
                "Actual and Predicted columns are missing "
                "from the prediction file."
            )

    else:
        st.warning("Random Forest prediction file is not available.")

st.divider()

st.caption(
    "Supply Chain Analytics and Optimization System | "
    "Python | Pandas | Plotly | Streamlit | Machine Learning"
)