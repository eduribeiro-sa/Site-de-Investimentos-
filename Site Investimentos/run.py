import pandas as pd
import yfinance as yf 
import matplotlib.pyplot as plt

def calcula_investimento(ticker, inicio='2010-01-01', termino='2020-01-01', aporte_mensal=1000.0):
    lista_de_dividendos = yf.Ticker(ticker).dividends
    hist = yf.download(ticker, start=inicio, end=termino, interval='1mo')
    return hist
calcula_investimento ('AAPL')





