from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

# allow local frontend running on 3000 to access this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Edge(BaseModel):
    id: str = None
    source: str
    target: str


class PipelinePayload(BaseModel):
    nodes: List[Dict]
    edges: List[Edge]


@app.get('/')
def read_root():
    return {'Ping': 'Pong'}


def is_dag(nodes: List[Dict], edges: List[Edge]) -> bool:
    # build adjacency list
    adj = {n['id']: [] for n in nodes}
    for e in edges:
        if e.source in adj:
            adj[e.source].append(e.target)
        else:
            adj[e.source] = [e.target]

    visited = set()
    onstack = set()

    def dfs(u):
        visited.add(u)
        onstack.add(u)
        for v in adj.get(u, []):
            if v not in visited:
                if not dfs(v):
                    return False
            elif v in onstack:
                return False
        onstack.remove(u)
        return True

    for node in adj.keys():
        if node not in visited:
            if not dfs(node):
                return False
    return True


@app.post('/pipelines/parse')
def parse_pipeline(payload: PipelinePayload):
    num_nodes = len(payload.nodes or [])
    num_edges = len(payload.edges or [])
    dag = is_dag(payload.nodes or [], payload.edges or [])
    return {"num_nodes": num_nodes, "num_edges": num_edges, "is_dag": dag}
