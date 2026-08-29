import csv
import time

import requests
from bs4 import BeautifulSoup

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import figure, close

from data import ItemData

import settings
from settings import CSV_ITEM_FILE, ITEM_NUM_FILE


class Tracker(ItemData):
    
    def __init__(self, URL):
        page = requests.get(URL, headers=settings.headers)
        print("nevwl")
        # print(self.page.content)
        soup0 = BeautifulSoup(page.content, "html.parser")
        soup = BeautifulSoup(soup0.prettify(), "html.parser")
          # Print first 2000 chars
        self.URL = URL
        self.soup = soup
        print(self.soup.prettify()[0:2000])
        self.target_price = self.findTargetPrice()

    def title(self):
        try:
            title = self.soup.find("span", attrs={"id":'productTitle'})
            title_value = title.text
            title_string = title_value.strip()
            print(title_string)
        except AttributeError:
            title_string = ""
        return title_string

    def price(self): 
        try:
            price = self.soup.find("span", attrs={'id':'priceblock_ourprice'})
            print(price.string.strip())
            if price and price.string:
                return price.string.strip()
            price = self.soup.find("span", attrs={'id':'priceblock_dealprice'})
            if price and price.string:
                return price.string.strip()
            # Try new selectors if above fail
            price_whole = self.soup.find(class_="a-price-whole")
            price_fraction = self.soup.find(class_="a-price-fraction")
            if price_whole and price_fraction:
                return f"{price_whole.text.replace(',', '').strip()}.{price_fraction.text.strip()}"
            elif price_whole:
                return price_whole.text.replace(',', '').strip()
        except Exception:
            print("Error fetching price")
            pass
        return ""


    def int_price(self):
        try:
            return float(self.price())
        except (TypeError, ValueError):
            return None

    def compare_prices(self):
        try:
            int_price = self.int_price()
            target_price = float(self.target_price)
            if int_price is None or target_price is None:
                return 'out-of-stock'
            if int_price <= target_price:
                return 'below'
            elif int_price > target_price:
                return 'above'
        except Exception:
            return 'out-of-stock'

    def graph(self):
        csv_file, png_file = self.filesNames()

        try:
            with open(csv_file, "a") as f:
                f.write(f"{int(time.time() - 14400)}, {self.int_price()}, {self.target_price}\n")

            figure(num=None, figsize=(9, 6), dpi=120, facecolor='w', edgecolor='k')

            plt.clf()

            df = pd.read_csv(csv_file, names=['Time', 'Price', 'Target Price'])
            df['Date'] = pd.to_datetime(df['Time'],unit='s')
            df.drop("Time",axis=1,  inplace=True)
            df.set_index("Date", inplace=True)

            df['Price'].plot()
            df['Target Price'].plot()

            plt.legend()

            plt.savefig(png_file)  
            plt.close()

        except Exception:
            pass

