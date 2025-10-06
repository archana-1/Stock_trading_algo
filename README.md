Description: This project aims to fetch a ticker details, and use it to display buy/sell chart. It uses two trading strategies namely
SMA approach, RSI approach to display buy/sell signals on various timestamps. 

Approach:
1. Backend: fetching yfinance data  
	          giving this data to get_sma_signals 
	          setting the position key logic based on buy/sell signal key -(depict crossovers)
	          making the data ready with required keys 
	          ['date','close', 'high', 'low', 'open', 'volumn', 'sma50', 'sma200', 'signal', 'position'] 

2. Frontend: Uses React chart.js to operate on the api data and display charts


Tech Stack: Django/React/yfinance/pandas/chart.js

Learnings: 
1. Getting the right stock data provider
2. The flow details-> how the frontend should interact with backend
3. Revisiting dataframe/pandas method-> yfinance data was multiindexed
4. Understanding SMA/RSI techniques and how they can really impact our portfolios

SMA chart with Backtesting


<img width="300"  alt="Sma" src="https://github.com/user-attachments/assets/877baf85-490e-4354-81af-a5a5bede2418" />

<img width="300"  alt="Equity" src="https://github.com/user-attachments/assets/54b3aa46-9b1e-4531-b92b-64e53af76fe5" />

<img width="300"  alt="Backtesting" src="https://github.com/user-attachments/assets/9de8c369-f635-4326-89b5-a480769e2a9a" />

RSI chart with Backtesting

<img width="300"  alt="rsi" src="https://github.com/user-attachments/assets/4a86b592-7062-4f1f-ab0f-2014d5868aaa" />

<img width="300"  alt="equity" src="https://github.com/user-attachments/assets/47af872c-f051-4d36-bffd-ebdf6bf7e28f" />

<img width="300"  alt="backtesting" src="https://github.com/user-attachments/assets/ee7a27cc-a76e-475e-95ae-ecbec5c179ba" />



