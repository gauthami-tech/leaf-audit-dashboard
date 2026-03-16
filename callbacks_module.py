import pandas as pd
from dash import Input, Output, State, dash_table, dcc
from utils import clean_user, format_sql
from database import fetch_month_data

def register_callbacks(app):

    # --------------------------------------------------------
    # Load data when month/year changes
    # --------------------------------------------------------
    @app.callback(
        Output("stored-month-data", "data"),
        Input("year-dropdown", "value"),
        Input("month-dropdown", "value"),
    )
    def load_month_data(year, month):
        if not year or not month:
            return {}
        df = fetch_month_data(year, month)

        if df.empty:
            return {}

        # Clean user
        df["User"] = df["User"].apply(clean_user)

        # Format SQL
        df["SqlFormatted"] = df["SqlStatements"].apply(format_sql)

        return df.to_json(date_format="iso")

    # --------------------------------------------------------
    # Populate user dropdown + update charts + drilldown table
    # --------------------------------------------------------
    @app.callback(
        Output("user-dropdown", "options"),
        Output("kpi-total-queries", "children"),
        Output("kpi-unique-users", "children"),
        Output("kpi-total-cohort", "children"),
        Output("bar-chart", "figure"),
        Output("line-chart", "figure"),
        Output("data-table", "data"),
        Output("data-table", "columns"),
        Input("stored-month-data", "data"),
        Input("user-dropdown", "value")
    )
    def update_dashboard(json_data, selected_users):

        if not json_data:
            return [], 0, 0, 0, {}, {}, [], []

        df = pd.read_json(json_data)

        # Dropdown options
        users = sorted(df["User"].unique())
        options = [{"label": "All Users", "value": "ALL"}] + [{"label": u, "value": u} for u in users]

        # Filtering logic
        if not selected_users or "ALL" in selected_users:
            df_f = df.copy()
        else:
            df_f = df[df["User"].isin(selected_users)]

        # KPI Cards
        total_queries = len(df_f)
        unique_users = df_f["User"].nunique()
        total_cohort = df_f["CohortCount"].fillna(0).astype(int).sum()

        # Bar Chart (Queries by user)
        bar_fig = {
            "data": [
                {
                    "x": df_f["User"].value_counts().index,
                    "y": df_f["User"].value_counts().values,
                    "type": "bar",
                    "marker": {"color": "#17a2b8"},
                }
            ],
            "layout": {"title": "Queries by User", "height": 350}
        }

        # Line Chart (Time Trend)
        df_f["Timestamp"] = pd.to_datetime(df_f["Timestamp"])
        daily = df_f.groupby(df_f["Timestamp"].dt.date).size()

        line_fig = {
            "data": [
                {"x": daily.index, "y": daily.values, "type": "line", "marker": {"color": "#0f6d6e"}}
            ],
            "layout": {"title": "Query Trend Over Time", "height": 350}
        }

        # Drilldown Table
        df_f = df_f[["User", "Timestamp", "CohortCount", "SqlFormatted"]]

        table_data = []
        for _, row in df_f.iterrows():
            table_data.append({
                "User": row["User"],
                "Timestamp": row["Timestamp"],
                "CohortCount": row["CohortCount"],
                "SqlFormatted": f'<div class="sql-cell"><span class="copy-button" data-sql="{row["SqlFormatted"]}">⧉ Copy</span>{row["SqlFormatted"]}</div>'
            })

        columns = [
            {"name": "User", "id": "User"},
            {"name": "Timestamp", "id": "Timestamp"},
            {"name": "Cohort Count", "id": "CohortCount"},
            {"name": "SQL", "id": "SqlFormatted", "presentation": "markdown"},
        ]

        return options, total_queries, unique_users, total_cohort, bar_fig, line_fig, table_data, columns

    # --------------------------------------------------------
    # CSV Download
    # --------------------------------------------------------
    @app.callback(
        Output("download-csv", "data"),
        Input("btn-csv", "n_clicks"),
        State("stored-month-data", "data"),
        prevent_initial_call=True
    )
    def download_csv(n_clicks, json_data):
        if not json_data:
            return None
        df = pd.read_json(json_data)
        return dcc.send_data_frame(df.to_csv, "leaf_audit_export.csv", index=False)
