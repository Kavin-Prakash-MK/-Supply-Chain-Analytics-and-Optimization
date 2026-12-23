# Supply Chain Analytics and Optimization System

## 1. Project Overview

The Supply Chain Analytics and Optimization System is a data analytics and machine learning project developed using Python.

The project analyzes historical supply chain data to understand sales performance, product categories, customer segments and delivery operations.

It uses machine learning algorithms to identify product clusters, discover product associations and predict delivery risk.

An interactive dashboard built using Streamlit and Plotly allows users to explore business insights through visualizations.

## 2. Project Objectives

- Analyze historical supply chain data.
- Identify high-performing product categories.
- Understand monthly sales trends.
- Analyze customer segments and profitability.
- Evaluate delivery performance and late-delivery risk.
- Group product categories using K-Means clustering.
- Discover product associations using the Apriori algorithm.
- Predict delivery risk using Random Forest classification.
- Present insights through an interactive dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Scikit-learn | Machine learning |
| MLxtend | Apriori algorithm |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Development and experimentation |

## 4. Dataset Information

**Dataset:** DataCo Smart Supply Chain Dataset

**Source:** Kaggle

[Download Dataset](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)

Dataset details:

- Records: 180,519
- Original columns: 53
- Cleaned dataset columns: 46
- Data includes product information, customer segments, sales, shipping details and delivery information.

## 5. Project Workflow

### Phase 1: Dataset Understanding

- Loaded and explored the dataset.
- Examined dataset dimensions and data types.
- Identified missing values and duplicate records.
- Understood important business columns.

### Phase 2: Data Cleaning and Preprocessing

- Handled missing values.
- Removed unnecessary columns.
- Removed personal customer information.
- Converted date columns into datetime format.
- Removed unnecessary whitespace.
- Exported the cleaned dataset.

### Phase 3: Exploratory Data Analysis (EDA)

Performed analysis on:

- Customer segments.
- Product categories.
- Shipping modes.
- Order status.
- Monthly sales.
- Product sales and profitability.
- Delivery performance.

### Phase 4: Machine Learning

**1. K-Means Clustering**

- Used to group product categories based on sales, profit and order quantities.
- Applied StandardScaler for feature scaling.
- Used the Elbow Method to select the number of clusters.
- Identified four product clusters.

**2. Apriori Association Rule Mining**

- Used to discover relationships between products purchased together.
- Applied TransactionEncoder.
- Generated frequent itemsets and association rules.
- Evaluated rules using support, confidence and lift.

**3. Random Forest Classification**

- Used to classify delivery risk.
- Applied one-hot encoding to categorical features.
- Split the dataset into training and testing sets.
- Evaluated the model using accuracy, classification report and confusion matrix.

**Model Accuracy: 67.32%**

Note: This is the accuracy obtained from the current experimental dataset and feature selection. It should not be interpreted as proof of production-ready delivery prediction.

### Phase 5: Interactive Dashboard

Developed an interactive dashboard using Streamlit and Plotly.

Dashboard sections:

**Overview**
- Total orders.
- Total sales.
- Unique products.
- Late-delivery risk orders.
- Dataset preview.

**Sales Analysis**
- Sales by product category.
- Monthly sales trends.
- Sales by customer segment.

**Delivery Analysis**
- Delivery status distribution.
- Late-delivery risk analysis.
- Delivery performance by shipping mode.

**Customer Analysis**
- Sales by customer segment.
- Profit by customer segment.
- Orders by customer segment.

**Machine Learning Insights**
- K-Means clustering results.
- Apriori association rules.
- Random Forest prediction results.
- Confusion matrix and classification report.

## 6. Project Structure

```text
Supply Chain Analytics and Optimization System/
│
├── dataset/
│   ├── DataCoSupplyChainDataset.csv
│   ├── cleaned_supply_chain.csv
│   ├── product_clustering_results.csv
│   ├── delivery_risk_predictions.csv
│   ├── apriori_frequent_itemsets.csv
│   └── apriori_association_rules.csv
│
├── notebooks/
│   ├── data_understanding.ipynb
│   ├── data_cleaning.ipynb
│   ├── eda.ipynb
│   ├── kmeans_clustering.ipynb
│   ├── apriori_analysis.ipynb
│   └── random_forest_delivery_prediction.ipynb
│
├── models/
│   ├── kmeans_model.pkl
│   ├── kmeans_scaler.pkl
│   └── random_forest_delivery_model.pkl
│
├── visualizations/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd "Supply Chain Analytics and Optimization System"
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 8. Results

The project provides the following insights:

- Identifies high-performing and lower-performing product categories.
- Analyzes monthly sales trends.
- Compares sales and profitability across customer segments.
- Examines delivery status and shipping performance.
- Groups product categories into four clusters.
- Generates product association rules.
- Evaluates delivery risk classification using Random Forest.

## 9. Future Enhancements

- Deploy the dashboard online.
- Improve delivery risk prediction.
- Add interactive filters for dates, products and customer segments.
- Integrate real-time supply chain data.
- Develop demand forecasting capabilities.

## 10. Author

Developed as a Supply Chain Analytics and Machine Learning project using Python.