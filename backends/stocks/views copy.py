from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
# Create your views here.
import pandas as pd
import yfinance as yf
import requests
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.conf import settings

API_KEY = settings.API_KEY
BASE_URL = 'https://www.alphavantage.co/query'

# @api_view(['GET'])
def get_stock_data(symbol='AAPL', function='TIME_SERIES_INTRADAY', interval='1min'):
    # url example
    # url = 'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol=IBM&interval=5min&apikey=demo'

    #  trying to key-value data from 
    # symbol = request.GET.get('symbol', 'AAPL')
    # function = request.GET.get('function', 'TIME_SERIES_INTRADAY')
    # interval = request.GET.get('interval', '1min')


    params = {
        'function': function,
        'symbol': symbol,
        'interval': interval,
        'apikey': API_KEY,
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json() # converts to dict
    return data


def sma_strategy(request):
    '''data = get_stock_data() # data in dict format   
    # get the timeseries dict
    timeseries = data.get('Time Series (1min)', {})
    # list of dicts candles =[{data, open, high, low, close
    
    candles = [
            {
                'date': date,
                'open': float(values['1. open']),
                'high': float(values['2. high']),
                'low': float(values['3. low']),
                'close': float(values['4. close']),
            }
            for date, values in sorted(timeseries.items())  # oldest to newest
        ]
        print(candles)
        df = pd.DataFrame(candles)'''

    #    df['SMA_50'] = df['close'].rolling(window=50).mean()
    #    df['SMA_200'] = df['close'].rolling(window=200).mean()
    # signals array [{type, date, price}]
    
    ticker_symbol = "AAPL"

    # Create a Ticker object
    

    ticker = yf.Ticker(ticker_symbol)

    # Fetch historical market data
    historical_data = ticker.history(period="1y")  # data for the last year
    print("Historical Data:")
    print(historical_data.tail())
    signals = []
   
        #    return JsonResponse(candles, safe= False)
    


