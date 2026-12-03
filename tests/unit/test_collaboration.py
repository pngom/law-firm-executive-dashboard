from law_firm_dashboard.collaboration import build_graph


def test_graph_has_evidence_edges():
    graph = build_graph()
    assert graph.number_of_nodes() == 12 and graph.number_of_edges() > 0
    assert all("weight" in edge for _, _, edge in graph.edges(data=True))
