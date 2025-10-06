import yfinance as yf
import pandas as pd
import numpy as np
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import JsonResponse

def generate_sma_signals(ticker):
    # Download stock data
    ticker = 'AAPL'  # Apple Inc.
    data = yf.download(ticker, start="2023-01-01", auto_adjust=True)
    # MultiIndex [('Close', 'AAPL'), ('High','AAPL')... ]
    # NAME = ['Price', 'Ticker']
    # take only LEVEL 0, fixing Ticker level and dropping it
    data = data.xs('AAPL', axis=1, level='Ticker')
    data.reset_index(inplace=True)
    data.columns = data.columns.str.lower()
    

    data['sma50'] = data['close'].rolling(window=50).mean()
    data['sma200'] = data['close'].rolling(window=200).mean()    
    
    # Signal: 1 for buy, -1 for sell, 0 otherwise
    data['signal'] = 0
    # Calculate the signal only for the valid range
    signal_values = np.where(
        data['sma50'][50:] > data['sma200'][50:], 1, -1
    )
    data.iloc[50:, data.columns.get_loc('signal')] = signal_values

    # Generate buy/sell points only on crossovers
    data['position'] = data['signal'].diff()
    
    
    return data.tail(500)



# get_sma_signal
@api_view(['GET'])
def get_sma_signals(request):
    ticker = request.GET.get('ticker', 'AAPL')
    data = generate_sma_signals(ticker)

    #to replace NAN to None
    clean_data = data.replace({np.nan: None})
    return JsonResponse(clean_data.to_dict(orient='records'), safe=False)
    # print(data)
    # output includes list of dict (each record) [{'close', 'high', 'low', 'open', 'volumn', 'sma50', 'sma200', 'signal', 'position'}]


def calculate_rsi(series, period=14):
    delta = series.diff()
    # clip values lower than 0 and make it 0
    gain = delta.clip(lower=0)
    # clip values higher than 0 and make it 0
    # -1 makes negative diff positive
    loss = -1 * delta.clip(upper=0)
    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))
    return rsi


# get_rsi_signal
@api_view(['GET'])
def rsi_strategy(request):
    
    ticker = 'AAPL'  # Apple Inc.
    data = yf.download(ticker, start="2023-01-01", auto_adjust=True)
    data = data.xs('AAPL', axis=1, level='Ticker')
    data.reset_index(inplace=True)
    data.columns = data.columns.str.lower()

    #rsi strategy
    data['rsi'] = calculate_rsi(data['close'], 14)

    # Generate buy/sell signals
    # Buy when RSI < 30, Sell when RSI > 70, else hold (0)
    data['position'] = 0
    data.loc[data['rsi'] < 30, 'position'] = 1  # buy
    data.loc[data['rsi'] > 70, 'position'] = -1  # sell
    # print(data.tail())

    #to replace NAN to None
    clean_data = data.replace({np.nan: None})
    return JsonResponse(clean_data.to_dict(orient='records'), safe=False)
    # print(data)
    # output includes list of dict (each record) [{'close', 'high', 'low', 'open', 'volumn', 'rsi',  'position'}]