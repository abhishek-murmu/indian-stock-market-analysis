# 📈 NIFTY 50 Stock Market Analysis using Python

A complete Exploratory Data Analysis (EDA) project on NIFTY 50 stock market data using Python, Pandas, NumPy, Matplotlib, and Seaborn.  
This project analyzes stock price trends, moving averages, daily returns, volatility, trading volume, and stock correlations for major Indian companies. :contentReference[oaicite:0]{index=0}

---

## 🚀 Project Overview

The main goal of this project is to perform financial data analysis on selected NIFTY 50 stocks and generate meaningful insights through data visualization.

This project includes:

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Financial Trend Analysis
- Moving Average Analysis
- Daily Return Analysis
- Volatility Comparison
- Correlation Heatmap
- Trading Volume Analysis

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 📂 Dataset

Dataset Source:

🔗 https://www.kaggle.com/datasets/rohanrao/nifty50-stock-market-data?select=NIFTY50_all.csv

### Dataset Information

The dataset contains historical stock market data of NIFTY 50 companies including:

- Date
- Open Price
- High Price
- Low Price
- Close Price
- Volume
- Stock Symbol

### File Used

```bash
NIFTY50_all.csv
```

> ⚠️ Note:
> The dataset is publicly available on Kaggle and is used only for educational and portfolio purposes.

---

## 📊 Stocks Analyzed

The following companies were selected for analysis:

- RELIANCE
- TCS
- INFY
- HDFCBANK
- WIPRO
- HINDUNILVR

:contentReference[oaicite:1]{index=1}

---

# 📈 Analysis Performed

## 1️⃣ Closing Price Analysis

Visualized historical closing price trends of selected NIFTY stocks.

### Insights:
- Long-term growth trends
- Price fluctuations
- Comparative stock performance

---

## 2️⃣ Moving Average Analysis

Calculated:

- 50-Day Moving Average
- 200-Day Moving Average

for RELIANCE stock.

### Purpose:
- Identify bullish and bearish trends
- Understand long-term stock movement

---

## 3️⃣ Daily Returns Analysis

Calculated percentage daily returns for RELIANCE stock.

### Insights:
- Average daily return
- Best performing day
- Worst performing day
- Return distribution

---

## 4️⃣ Volatility Comparison

Compared annualized volatility across selected stocks.

### Purpose:
- Measure stock risk
- Compare market stability

---

## 5️⃣ Correlation Heatmap

Generated correlation matrix using stock daily returns.

### Purpose:
- Understand relationships between stocks
- Analyze diversification opportunities

---

## 6️⃣ Trading Volume Analysis

Analyzed yearly average trading volume for RELIANCE stock.

### Purpose:
- Observe liquidity trends
- Understand market participation over time

---

# 📷 Generated Visualizations

The project generates and saves the following charts automatically:

```bash
chart1_price_history.png
chart2_moving_averages.png
chart3_daily_returns.png
chart4_volatility.png
chart5_correlation.png
chart6_volume.png
```

:contentReference[oaicite:2]{index=2}

---

# 📁 Project Structure

```bash
nifty50-stock-analysis/
│
├── dataset/
│   └── NIFTY50_all.csv
│
├── charts/
│   ├── chart1_price_history.png
│   ├── chart2_moving_averages.png
│   ├── chart3_daily_returns.png
│   ├── chart4_volatility.png
│   ├── chart5_correlation.png
│   └── chart6_volume.png
│
├── stock_analysis.py
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/nifty50-stock-analysis.git
```

---

## Navigate to Project Folder

```bash
cd nifty50-stock-analysis
```

---

## Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn
```

---

# ▶️ Run the Project

```bash
python stock_analysis.py
```

---

# 📚 Learning Outcomes

Through this project, I learned:

- Financial data analysis using Python
- Exploratory Data Analysis (EDA)
- Time-series visualization
- Volatility and risk analysis
- Correlation analysis between stocks
- Data storytelling with visualizations

---

# 🚀 Future Improvements

Possible future enhancements:

- Add interactive dashboards using Plotly
- Build stock price prediction models
- Add candlestick charts
- Portfolio optimization analysis
- Deploy using Streamlit

---

# 🤝 Contributing

Contributions are welcome.

Feel free to fork this repository and improve the project.

---

# 📜 License

This project is created for educational and portfolio purposes only.

---

# 👨‍💻 Author

## Abhishek Murmu

If you found this project useful, consider giving it a ⭐ on GitHub.
