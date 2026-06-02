import streamlit as st
import pandas as pd
import plotly.graph_objects as go


import plotly.graph_objects as go

def stock_table(df):
    headercolor = '#0078ff'
    rowevencolor = '#f8fafd'
    rowoddcolor = '#e1efff'

    fig = go.Figure(data=[go.Table(
        header=dict(
            values=["<b>Index</b>"] + ["<b>"+str(col)+"</b>" for col in df.columns],  # fixed
            line_color=headercolor,
            fill_color=headercolor,
            align='center',
            font=dict(color='white', size=15),
            height=35,
        ),
        cells=dict(
            values=[df.index] + [df[col] for col in df.columns],  # no malformed <b> tags
            fill_color=[[rowoddcolor, rowevencolor] * (len(df)//2 + 1)],  # alternating rows
            align='left',
            line_color='white',
            font=dict(color='black', size=15),
        )
    )])

    fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
    return fig
