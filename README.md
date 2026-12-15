# 📈 Real-Time Stock Market Dashboard

A web dashboard that tracks and visualizes live stock market data, built with Python and Streamlit.

## Features
- Search any stock by symbol (e.g. `AAPL`, `TSLA`, `TCS.NS`, `RELIANCE.NS`)
- Live price, highest, lowest and volume indicators
- Interactive candlestick chart with 20 and 50 period moving averages
- Trading volume chart
- Choose the time period and interval
- Data refreshes automatically every 60 seconds

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- yfinance (Yahoo Finance data)

## Screenshot
![Dashboard](screenshot.png)

## How to Run
1. Clone or download this repository
2. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   python -m streamlit run app.py
   ```
4. Open `http://localhost:8501` in your browser

## Project Info
Industrial project completed as part of the Python Development internship at Codec Technologies.

**Author:** Aman Yadav

## Disclaimer
This project is for learning purposes only and is not financial advice.
