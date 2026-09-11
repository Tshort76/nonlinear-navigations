"""Dracula theme for Plotly. Importing registers the template and sets it as the default."""

import plotly.graph_objects as go
import plotly.io as pio

COLORS = {
    "background": "#282a36",
    "current_line": "#44475a",
    "foreground": "#f8f8f2",
    "comment": "#6272a4",
    "cyan": "#8be9fd",
    "green": "#50fa7b",
    "orange": "#ffb86c",
    "pink": "#ff79c6",
    "purple": "#bd93f9",
    "red": "#ff5555",
    "yellow": "#f1fa8c",
}

_axis = dict(
    gridcolor=COLORS["current_line"],
    linecolor=COLORS["comment"],
    zerolinecolor=COLORS["comment"],
    tickcolor=COLORS["comment"],
)

pio.templates["dracula"] = go.layout.Template(
    layout=dict(
        paper_bgcolor=COLORS["background"],
        plot_bgcolor=COLORS["background"],
        font=dict(color=COLORS["foreground"]),
        colorway=[
            COLORS["purple"],
            COLORS["cyan"],
            COLORS["green"],
            COLORS["pink"],
            COLORS["orange"],
            COLORS["yellow"],
            COLORS["red"],
        ],
        xaxis=_axis,
        yaxis=_axis,
        legend=dict(bgcolor=COLORS["background"], bordercolor=COLORS["comment"]),
    )
)
pio.templates.default = "dracula"
