from django.urls import path
from .views import *

urlpatterns = [
    # path('api/stock/', get_stock_data),
    path('api/stock/sma/' , get_sma_signals),
    path('api/rsi_strategy/', rsi_strategy),
]


