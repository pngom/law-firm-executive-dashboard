"""Collaboration graph model and visualization."""

import networkx as nx
import numpy as np
import plotly.graph_objects as go

from .data import PRACTICES

COLORS = ["#4285F4", "#EA4335", "#FBBC05", "#34A853", "#A142F4", "#00ACC1"]


def build_graph():
    rng = np.random.default_rng(14)
    names = [
        "M. Chen",
        "R. Patel",
        "J. Williams",
        "A. Rivera",
        "D. Brooks",
        "S. Kim",
        "E. Foster",
        "K. Singh",
        "L. Morgan",
        "T. Nguyen",
        "P. Allen",
        "C. Jones",
    ]
    graph = nx.Graph()
    for name, practice in zip(names, [p for p in PRACTICES for _ in range(2)]):
        graph.add_node(name, practice=practice)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if rng.random() < (
                0.58 if graph.nodes[names[i]]["practice"] == graph.nodes[names[j]]["practice"] else 0.15
            ):
                graph.add_edge(names[i], names[j], weight=int(rng.integers(20, 260)), matters=int(rng.integers(1, 9)))
    return graph


def figure(graph):
    pos = nx.spring_layout(graph, seed=9, k=0.75)
    fig = go.Figure()
    for a, b, d in graph.edges(data=True):
        fig.add_trace(
            go.Scatter(
                x=[pos[a][0], pos[b][0]],
                y=[pos[a][1], pos[b][1]],
                mode="lines",
                line=dict(width=max(1, d["weight"] / 55), color="#B8C2CC"),
                text=f"{a} ↔ {b}<br>{d['matters']} shared matters · {d['weight']} collaboration hours",
                hoverinfo="text",
                showlegend=False,
            )
        )
    for i, practice in enumerate(PRACTICES):
        nodes = [n for n, d in graph.nodes(data=True) if d["practice"] == practice]
        fig.add_trace(
            go.Scatter(
                x=[pos[n][0] for n in nodes],
                y=[pos[n][1] for n in nodes],
                mode="markers+text",
                text=nodes,
                textposition="top center",
                name=practice,
                marker=dict(
                    size=[17 + 3 * graph.degree(n) for n in nodes], color=COLORS[i], line=dict(width=2, color="white")
                ),
            )
        )
    return fig.update_layout(
        height=570,
        margin=dict(l=0, r=0, t=10, b=0),
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        legend=dict(orientation="h", y=-0.05),
    )
