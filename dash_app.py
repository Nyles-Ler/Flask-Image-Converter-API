from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

# Incorporate data
df = pd.read_csv("https://data.winnipeg.ca/api/views/bmi4-vvs2/rows.csv?accessType=DOWNLOAD")

print(df.head())
print(df.columns)

# Initialize the Dash app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Winnipeg Recreation Facilities Dashboard"),
    html.P("This dashboard will display City of Winnipeg Open Data.")
])

if __name__ == "__main__":
    app.run(debug=True)