import re

def clean_user(u):
    if not u:
        return ""
    return u.split("@urn")[0]

def format_sql(sql):
    if not sql:
        return ""
    sql = sql.replace(";", ";\n")
    sql = "\n".join([line.strip() for line in sql.split("\n")])
    return sql
