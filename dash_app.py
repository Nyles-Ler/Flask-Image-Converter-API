from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

# Incorporate data
df = pd.read_csv("https://data.winnipeg.ca/api/views/bmi4-vvs2/rows.csv?accessType=DOWNLOAD")

# Create a summary of how many complexes have each amenity
amenity_columns = [
    "Arena",
    "Community Centre",
    "Indoor Pool",
    "Indoor Soccer",
    "Library",
    "Outdoor Pool",
    "Fitness Leisure Centre",
    "Skate Park",
    "Spray Pad",
    "Wading Pool"
]

# Select only TRUE/FALSE columns
amenity_counts = df[amenity_columns].sum().reset_index()

# Rename the columns for clarity
amenity_counts.columns = ["Amenity", "Number of Complexes"]

# Create a bar chart to visualize the number of complexes for each amenity
fig = px.bar(
    amenity_counts,
    x="Amenity",
    y="Number of Complexes",
    color="Number of Complexes",
    title="Number of Recreation Complexes by Amenity"
)

# Initialize the Dash app
app = Dash(__name__)

# Define the layout of the app
app.layout = html.Div([
    html.H1("Winnipeg Recreation Facilities Dashboard"),
    html.P("This dashboard displays recreation facility data from the City of Winnipeg Open Data Portal."),
    html.H2("Recreation Facilities Data"),

    # Create a table to display the data
    dag.AgGrid(
        # Convert panda DataFrame to a list of dictionaries for the AgGrid component
        rowData=df.to_dict("records"),
        # Create a column definition for each column in the data set
        columnDefs=[{"field": i} for i in df.columns],
        # Set default column properties
        defaultColDef={
            "filter": True,
            "sortable": True,
            "resizable": True
        },
        style={"height": "400px"}
    ),
    html.H2("Amenity Distribution"),
    dcc.Graph(figure=fig)
])

if __name__ == "__main__":
    app.run(debug=True)