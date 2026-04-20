import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_mock_data():
    countries = ["USA", "India", "Brazil", "Russia", "UK", "France", "Spain", "Italy", "Turkey", "Germany", "Colombia", "Argentina", "Mexico", "Poland", "Iran"]
    continents = ["North America", "Asia", "South America", "Europe", "Europe", "Europe", "Europe", "Europe", "Asia", "Europe", "South America", "South America", "North America", "Europe", "Asia"]
    iso_alphas = ["USA", "IND", "BRA", "RUS", "GBR", "FRA", "ESP", "ITA", "TUR", "DEU", "COL", "ARG", "MEX", "POL", "IRN"]
    
    # Generate covid.csv
    covid_data = {
        'Country/Region': countries,
        'Continent': continents,
        'Population': np.random.randint(10000000, 1000000000, size=15),
        'TotalCases': np.random.randint(100000, 10000000, size=15),
        'NewCases': [np.nan]*15,
        'TotalDeaths': np.random.randint(1000, 200000, size=15),
        'NewDeaths': [np.nan]*15,
        'TotalRecovered': np.random.randint(50000, 8000000, size=15),
        'NewRecovered': [np.nan]*15,
        'ActiveCases': np.random.randint(10000, 2000000, size=15),
        'Tot Cases/1M pop': np.random.rand(15)*10000,
        'Deaths/1M pop': np.random.rand(15)*1000,
        'TotalTests': np.random.randint(1000000, 100000000, size=15),
        'Tests/1M pop': np.random.rand(15)*100000,
        'WHO Region': ['Americas', 'South-East Asia', 'Americas', 'Europe', 'Europe', 'Europe', 'Europe', 'Europe', 'Europe', 'Europe', 'Americas', 'Americas', 'Americas', 'Europe', 'Eastern Mediterranean'],
        'iso_alpha': iso_alphas
    }
    pd.DataFrame(covid_data).to_csv('covid.csv', index=False)

    # Generate covid_grouped.csv
    dates = [(datetime.today() - timedelta(days=x)).strftime('%Y-%m-%d') for x in range(30)]
    grouped_data = []
    for d in dates:
        for c in countries:
            grouped_data.append({
                'Date': d,
                'Country/Region': c,
                'Confirmed': np.random.randint(1000, 50000),
                'Deaths': np.random.randint(10, 1000),
                'Recovered': np.random.randint(500, 30000),
                'Active': np.random.randint(500, 25000),
                'New cases': np.random.randint(0, 5000),
                'New deaths': np.random.randint(0, 100),
                'New recovered': np.random.randint(0, 4000),
                'WHO Region': 'mock',
                'iso_alpha': 'mock'
            })
    pd.DataFrame(grouped_data).to_csv('covid_grouped.csv', index=False)
    print("Mock datasets (covid.csv and covid_grouped.csv) generated successfully.")

if __name__ == '__main__':
    create_mock_data()
