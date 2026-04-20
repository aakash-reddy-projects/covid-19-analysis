import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objs as go
import plotly.io as pio
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Initializing Plotly to render in default browser as standard Python script
pio.renderers.default = 'browser'

def main():
    print("Starting COVID-19 Analysis and Visualization...")
    # Step 2: Importing the Datasets
    try:
        dataset1 = pd.read_csv("covid.csv")
        dataset2 = pd.read_csv("covid_grouped.csv")
        print("Datasets loaded successfully!")
    except FileNotFoundError:
        print("Error: Please ensure 'covid.csv' and 'covid_grouped.csv' are present in the Current Directory.")
        print("You can download relevant COVID-19 datasets from Kaggle/WHO to test this script.")
        return

    # Basic analysis
    print("\nDataset 1 Shape:", dataset1.shape)
    print("\nDataset 1 Info:")
    dataset1.info()

    # Step 3: Dataset cleaning
    # Dropping columns containing high amount of null values if they exist
    cols_to_drop = ['NewCases', 'NewDeaths', 'NewRecovered']
    dataset1.drop([col for col in cols_to_drop if col in dataset1.columns], axis=1, inplace=True)
    
    # Step 4: Bar graphs (Total Cases by Top 15 Countries, colored by Deaths)
    print("\nGenerating Bar Graph...")
    fig1 = px.bar(dataset1.head(15), 
                 x='Country/Region', 
                 y='TotalCases', 
                 color='TotalDeaths', 
                 height=500, 
                 hover_data=['Country/Region', 'Continent'],
                 title='Top 15 Countries by Total Cases')
    fig1.show()

    # Step 5: Scatter Plots and Bubble Charts
    print("\nGenerating Bubble Chart...")
    fig2 = px.scatter(dataset1.head(50), 
                     x='TotalCases', 
                     y='TotalDeaths', 
                     size='Population', 
                     color='Continent', 
                     hover_name='Country/Region', 
                     log_x=True, 
                     log_y=True, 
                     size_max=60, 
                     height=600,
                     title='Total Cases vs Total Deaths (Log Scale)')
    fig2.show()

    # Step 6: Visualizing Trend over Time with Line Graphs
    print("\nGenerating Line Graph...")
    if 'Date' in dataset2.columns:
        trend_data = dataset2.groupby('Date')[['Confirmed', 'Deaths', 'Recovered', 'Active']].sum().reset_index()
        fig3 = px.line(trend_data, 
                      x='Date', 
                      y=['Confirmed', 'Deaths', 'Recovered', 'Active'], 
                      title='Global COVID-19 Trend Over Time',
                      labels={'value': 'Number of Cases', 'variable': 'Condition'})
        fig3.show()
    else:
        print("Date column missing in dataset 2.")

    # Step 7: Geographical Visualization using Choropleth Maps
    print("\nGenerating Choropleth Map...")
    if 'iso_alpha' in dataset1.columns:
        fig4 = px.choropleth(dataset1, 
                            locations="iso_alpha", 
                            color="ActiveCases", 
                            hover_name="Country/Region", 
                            color_continuous_scale=px.colors.sequential.Plasma,
                            title="Global Distribution of Active Cases",
                            projection="natural earth")
        fig4.show()

    # Step 7.1: Active Cases over Time (Area Chart)
    print("\nGenerating Area Chart for Active Cases...")
    if 'Date' in dataset2.columns:
        fig5 = px.area(trend_data, 
                       x='Date', 
                       y='Active', 
                       title='Active Cases Over Time',
                       color_discrete_sequence=['#ff7f0e'])
        fig5.show()

    # Step 7.2: Top 10 Countries by Total Deaths (Pie Chart)
    print("\nGenerating Pie Chart for Total Deaths...")
    top_deaths = dataset1.nlargest(10, 'TotalDeaths')
    fig6 = px.pie(top_deaths, 
                  values='TotalDeaths', 
                  names='Country/Region', 
                  title='Top 10 Countries by Total Deaths',
                  hole=0.3)
    fig6.show()

    # Step 7.3: Tree Map of Cases by Continent and Country
    print("\nGenerating Tree Map for Total Cases...")
    if 'Continent' in dataset1.columns:
        dataset1_treemap = dataset1.copy()
        dataset1_treemap['Continent'] = dataset1_treemap['Continent'].fillna('Unknown')
        fig7 = px.treemap(dataset1_treemap, 
                          path=[px.Constant("Global"), 'Continent', 'Country/Region'], 
                          values='TotalCases',
                          color='ActiveCases',
                          color_continuous_scale='RdBu',
                          title='Global Tree Map of Total Cases by Continent and Country')
        fig7.show()

    # Step 8: Generating a WordCloud
    print("\nGenerating Word Cloud...")
    # Replace NaN or missing with 0 to prevent errors
    dataset1['TotalCases'] = dataset1['TotalCases'].fillna(0)
    country_cases_dict = dict(zip(dataset1['Country/Region'], dataset1['TotalCases']))
    
    wordcloud = WordCloud(width=800, height=400, background_color='black', colormap='Reds')
    wordcloud.generate_from_frequencies(frequencies=country_cases_dict)

    plt.figure(figsize=(15, 8))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud of Countries by Total COVID-19 Cases", fontsize=20)
    plt.show()

if __name__ == "__main__":
    main()
