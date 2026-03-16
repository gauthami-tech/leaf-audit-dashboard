import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table

def create_layout():

    return dbc.Container(
        fluid=True,
        children=[

            # ---------- HEADER ----------
            dbc.Row(
                dbc.Col(
                    html.H2("Leaf Audit Dashboard", className="mt-3 mb-4 text-center dashboard-title")
                )
            ),

            # ---------- FILTER BAR ----------
            dbc.Card(
                dbc.CardBody(
                    dbc.Row([
                        # Year Dropdown
                        dbc.Col(
                            [
                                html.Label("Year"),
                                dcc.Dropdown(
                                    id="year-dropdown",
                                    options=[{"label": str(y), "value": y} for y in range(2021, 2031)],
                                    placeholder="Select Year",
                                    clearable=False,
                                )
                            ],
                            md=3,
                        ),

                        # Month Dropdown
                        dbc.Col(
                            [
                                html.Label("Month"),
                                dcc.Dropdown(
                                    id="month-dropdown",
                                    options=[
                                        {"label": "January", "value": 1},
                                        {"label": "February", "value": 2},
                                        {"label": "March", "value": 3},
                                        {"label": "April", "value": 4},
                                        {"label": "May", "value": 5},
                                        {"label": "June", "value": 6},
                                        {"label": "July", "value": 7},
                                        {"label": "August", "value": 8},
                                        {"label": "September", "value": 9},
                                        {"label": "October", "value": 10},
                                        {"label": "November", "value": 11},
                                        {"label": "December", "value": 12},
                                    ],
                                    placeholder="Select Month",
                                    clearable=False,
                                )
                            ],
                            md=3,
                        ),

                        # User Multi-select
                        dbc.Col(
                            [
                                html.Label("Users"),
                                dcc.Dropdown(
                                    id="user-dropdown",
                                    multi=True,
                                    placeholder="Select user(s)…"
                                ),
                            ],
                            md=4,
                        ),

                        # Download Button
                        dbc.Col(
                            html.Div(
                                [
                                    html.Label(""),
                                    dbc.Button(
                                        "Download CSV",
                                        id="btn-csv",
                                        color="success",
                                        className="w-100"
                                    ),
                                    dcc.Download(id="download-csv")
                                ]
                            ),
                            md=2,
                        ),
                    ])
                ),
                className="shadow-sm sticky-top mb-4 filter-card"
            ),

            # ---------- KPI CARDS ----------
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H5("Total Queries", className="card-title"),
                                    html.H2(id="kpi-total-queries", className="kpi-number"),
                                ]
                            ),
                            className="kpi-card"
                        ),
                        md=4
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H5("Unique Users", className="card-title"),
                                    html.H2(id="kpi-unique-users", className="kpi-number"),
                                ]
                            ),
                            className="kpi-card"
                        ),
                        md=4
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H5("Total Cohort Count", className="card-title"),
                                    html.H2(id="kpi-total-cohort", className="kpi-number"),
                                ]
                            ),
                            className="kpi-card"
                        ),
                        md=4
                    ),
                ],
                className="mb-4"
            ),

            # ---------- CHARTS ----------
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                dcc.Graph(id="bar-chart")
                            ),
                            className="chart-card"
                        ),
                        md=6
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                dcc.Graph(id="line-chart")
                            ),
                            className="chart-card"
                        ),
                        md=6
                    ),
                ],
                className="mb-4"
            ),

            # ---------- DRILLDOWN TABLE ----------
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody([
                            html.H4("User Drilldown", className="mb-3"),

                            dash_table.DataTable(
                                id="data-table",
                                page_size=20,
                                style_table={"overflowX": "auto"},
                                style_cell={
                                    "whiteSpace": "normal",
                                    "textAlign": "left",
                                    "padding": "8px",
                                },
                                style_header={
                                    "fontWeight": "bold",
                                    "backgroundColor": "#E8F6F3",
                                    "border": "1px solid #D1D1D1",
                                },
                            ),
                        ]),
                        className="shadow-sm"
                    )
                )
            ),

            # Hidden store for monthly cache
            dcc.Store(id="stored-month-data"),
        ],
    )
