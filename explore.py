"""Create the native relationship index and inspect its paths."""
from originchain import Client
from run import HOME, read_sample

SCHEMA = "unishop.modules_graph"
RELATION = "requires"

with Client.from_env() as db:
    if SCHEMA not in db.schemas.list():
        db.schemas.register((HOME / "graph.toml").read_text())
        for record in read_sample():
            node = {"id": record["id"]}
            if record.get("parent"):
                node["parent"] = record["parent"]
            db.rows.put(SCHEMA, node)
    # Read the actual native edges, including edges to missing cards.
    edges = {r["id"]: db.graph.neighbors_of(SCHEMA, r["id"], RELATION)
             for r in read_sample()}
    for start in edges:
        path = [start]
        while edges.get(path[-1]):
            target = edges[path[-1]][0]  # Each card has at most one outgoing edge.
            path.append(target)
            if target in path[:-1] or target not in edges:
                break
        note = "cycle" if path[-1] in path[:-1] else "missing" if path[-1] not in edges else "end"
        incoming = [key for key, links in edges.items() if start in links]
        print(" -> ".join(path), f"({note})", "direct children", incoming)
