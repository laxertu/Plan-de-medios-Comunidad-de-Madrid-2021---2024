import json

import pandas as pd
from highcharts_core.options import HighchartsOptions

#import app
from highcharts_core.chart import Chart
from streamlit import container


def resumen_por_tipo(df):
    return df.groupby("Tipo")["Importe"].sum()

def cargar_datos():
    df = pd.read_csv("Plan_consolidado.csv", sep=";", encoding="utf-8-sig")
    df["Importe"] = (
        df["Importe"].astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )
    df["Importe"] = pd.to_numeric(df["Importe"], errors="coerce").fillna(0)
    df["Periodo"] = pd.to_numeric(df["Periodo"], errors="coerce")
    return df[df["Periodo"].between(2021, 2024)]


df = cargar_datos()

#df2 = pd.DataFrame(data=app.resumen_por_tipo(df))
#print(df2.head())
d = resumen_por_tipo(df).to_dict()
d2 = [{"name": k, "y": v} for k, v in d.items()]

c = {
    "chart": {
        "renderTo": "container",
    },
    "series": [{
        "type": "pie",
        "data": d2
    }]
}

#print(json.dumps(c, indent=2))

options: HighchartsOptions = HighchartsOptions.from_dict(c)


donut_chart: Chart = Chart.from_options(options)
donut_chart.container = 'container'
h = "\n".join(donut_chart.get_script_tags())
with open("donut_chart.html", "w") as f:
    f.write(f"<!DOCTYPE html><html><head>{h}<script>{donut_chart.to_js_literal()}</script></head><body><div id='container'></div></body></html>")


#my_chart = Chart.from_pandas(df2)
#print(my_chart.to_js_literal())