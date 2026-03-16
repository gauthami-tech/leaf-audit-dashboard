import dash
import dash_bootstrap_components as dbc
from dash import Dash

from layout import create_layout
from callbacks_module import register_callbacks

external_stylesheets = [dbc.themes.MINTY]

app = Dash(
    __name__,
    external_stylesheets=external_stylesheets,
    suppress_callback_exceptions=True,
    title="Leaf Audit Dashboard"
)

server = app.server

app.layout = create_layout()

register_callbacks(app)

if __name__ == "__main__":
    app.run_server(
        host="0.0.0.0",
        port=8050,
        debug=False
    )
