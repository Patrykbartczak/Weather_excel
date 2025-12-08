from service.openweather_api import fetch_weather
from service.excel_files import save_to_excel, read_excel_file
from config import Config
# from service.dashboard import line_chart
from service.dashboard import create_plots
from service.mysql_db import create_record

import time

while True:
    weather = fetch_weather()
    save_to_excel(weather)
    create_record(weather)
    # weather_data = read_excel_file(Config.XLSX_PATH)
    # weather_data = read_excel_file('service/pogoda_rozszerzona.xlsx')
    # create_plots(weather_data)
    # line_chart(weather_data)
    print('Pobrałem dane!')



    time.sleep(10000)
