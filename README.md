# Supply Chain Analytics and Optimization System

## About the Project

This project focuses on analyzing supply chain data using Python, data analytics, and machine learning.

The main purpose is to understand sales performance, product categories, customer segments, and delivery patterns. I also implemented three machine learning techniques to explore product clustering, product associations, and delivery risk prediction.

An interactive dashboard was developed using Streamlit to display the analysis and machine learning results.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- MLxtend
- Jupyter Notebook
- Streamlit
- Joblib

## Dataset

**Dataset Name:** DataCo Smart Supply Chain Dataset

**Source:** Kaggle

[Download Dataset](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)

- Total records: 180,519
- Original columns: 53

The dataset contains information about orders, products, customers, sales, and shipping.

Personal information such as customer email addresses and passwords was excluded during data cleaning.

Note: Dataset CSV files and saved model files are not included in this repository. They need to be downloaded or generated separately.

## Project Steps

### 1. Data Understanding

In this stage, I explored the dataset to understand its structure and contents.

- Checked the number of rows and columns.
- Identified missing values.
- Checked duplicate records.
- Examined product categories and customer segments.
- Analyzed shipping modes and order status.

Notebook: `data_understanding.ipynb`

### 2. Data Cleaning

The dataset was cleaned before performing further analysis.

- Handled missing values.
- Removed unnecessary columns.
- Converted date columns into datetime format.
- Removed personal customer information.
- Removed unwanted spaces from text columns.

Notebook: `data_cleaning.ipynb`

### 3. Exploratory Data Analysis

Performed analysis to understand different aspects of supply chain operations.

The analysis includes:

- Sales by product category.
- Monthly sales.
- Sales and profit by customer segment.
- Delivery status.
- Shipping mode analysis.
- Late delivery risk.
- Order status distribution.

Notebook: `eda.ipynb`

### 4. Machine Learning

I implemented three machine learning techniques in this project.

#### K-Means Clustering

**Type:** Unsupervised Learning

Used K-Means to group product categories based on their sales, profit, and order quantities.

Steps performed:
- Selected relevant product features.
- Applied StandardScaler.
- Used the Elbow Method to select the number of clusters.
- Applied K-Means with 4 clusters.

The result grouped 50 product categories into four clusters based on their performance.

Notebook: `kmeans_clustering.ipynb`

#### Apriori Algorithm

**Type:** Unsupervised Learning

Used the Apriori algorithm to analyze product combinations within orders.

Steps performed:
- Grouped products using Order ID.
- Applied TransactionEncoder.
- Generated frequent itemsets.
- Generated association rules.

Results:
- 124 frequent itemsets.
- 211 association rules.
- No rules with lift greater than 1 were found in the analyzed transactions.

Notebook: `apriori_analysis.ipynb`

#### Random Forest Classification

**Type:** Supervised Learning

Used Random Forest Classifier to predict late delivery risk.

Target column: `Late_delivery_risk`

Steps performed:
- Selected relevant features.
- Converted categorical columns using one-hot encoding.
- Split the data into training and testing sets.
- Trained the Random Forest model.
- Evaluated the model using accuracy, classification report, and confusion matrix.

**Model Accuracy: 67.32%**

This is the result obtained from the current model and dataset. Further improvements may be possible through feature selection and model tuning.

Notebook: `random_forest_delivery_prediction.ipynb`

## Streamlit Dashboard

I developed an interactive dashboard using Streamlit and Plotly.

The dashboard has five sections.

**1. Overview**
- Total orders
- Total sales
- Unique products
- Late delivery risk orders
- Dataset preview

**2. Sales Analysis**
- Sales by product category
- Monthly sales
- Sales by customer segment

**3. Delivery Analysis**
- Delivery status distribution
- Late delivery risk
- Delivery performance by shipping mode

**4. Customer Analysis**
- Sales by customer segment
- Profit by customer segment
- Order distribution by customer segment

**5. Machine Learning Insights**
- K-Means clustering results
- Apriori analysis results
- Random Forest prediction results
- Model performance

The dashboard displays the results generated from the notebooks. The models are not trained again when the dashboard is started.

## Project Structure

```text
Supply Chain Analytics and Optimization System/
│
├── dataset/
├── models/
├── notebooks/
│   ├── data_understanding.ipynb
│   ├── data_cleaning.ipynb
│   ├── eda.ipynb
│   ├── kmeans_clustering.ipynb
│   ├── apriori_analysis.ipynb
│   └── random_forest_delivery_prediction.ipynb
│
├── src/
├── visualization/
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

Note: Dataset and model files are excluded from GitHub.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Kavin-Prakash-MK/-Supply-Chain-Analytics-and-Optimization.git
```

### 2. Open the Project Folder

```bash
cd -Supply-Chain-Analytics-and-Optimization
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install the Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Download the Dataset

Download the DataCo Smart Supply Chain Dataset from Kaggle and place the original CSV file inside the `dataset` folder.

### 7. Run the Notebooks

Run the notebooks in this order:

1. Data Understanding
2. Data Cleaning
3. EDA
4. K-Means Clustering
5. Apriori Analysis
6. Random Forest Delivery Prediction

This will generate the cleaned dataset and machine learning result files needed by the dashboard.

### 8. Start the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Results

Through this project, I completed:

- Analysis of 180,519 supply chain records.
- Data cleaning and exploratory data analysis.
- Product grouping using K-Means.
- Product association analysis using Apriori.
- Delivery risk classification using Random Forest.
- An interactive dashboard with five sections.

## Future Improvements

- Improve the accuracy of delivery risk prediction.
- Try other machine learning algorithms.
- Add more visualizations.
- Explore additional supply chain optimization methods.
- Add real-time data support.

## Author

**Kavin Prakash**

GitHub: https://github.com/Kavin-Prakash-MK