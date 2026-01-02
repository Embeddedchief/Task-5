# test_app.py
import pytest
from dash import Dash
from dash.testing.application_runners import import_app

# to launch the app
@pytest.fixture
def dash_app(dash_duo):
    # Import your app module
    app = import_app("soulFoodApp")  # remove .py extension
    dash_duo.start_server(app)
    return dash_duo

# check if header is present
def test_header_present(dash_app):
    dash_duo = dash_app
    header = dash_duo.find_element("h1")
    assert "Pink Morsel Sales Over Time" in header.text

# check if line chart is present
def test_chart_present(dash_app):
    dash_duo = dash_app
    chart = dash_duo.find_element("#sales-line-chart")
    assert chart is not None  # the chart element exists

# check region picker is present
def test_region_picker_present(dash_app):
    dash_duo = dash_app
    radio = dash_duo.find_element("#region-selector")
    assert radio is not None  # radio button exists
