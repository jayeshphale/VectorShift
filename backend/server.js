const express = require('express');
const app = express();
app.use(express.json());

function isDAG(nodes, edges) {
  const adj = {};
  nodes.forEach(n => { adj[n.id] = []; });
  edges.forEach(e => {
    if (!adj[e.source]) adj[e.source] = [];
    adj[e.source].push(e.target);
  });

  const visited = new Set();
  const onStack = new Set();

  function dfs(u) {
    visited.add(u);
    onStack.add(u);
    const nbrs = adj[u] || [];
    for (const v of nbrs) {
      if (!visited.has(v)) {
        if (!dfs(v)) return false;
      } else if (onStack.has(v)) {
        return false;
      }
    }
    onStack.delete(u);
    return true;
  }

  for (const n of Object.keys(adj)) {
    if (!visited.has(n)) {
      if (!dfs(n)) return false;
    }
  }
  return true;
}

app.post('/pipelines/parse', (req, res) => {
  const { nodes = [], edges = [] } = req.body || {};
  const num_nodes = nodes.length;
  const num_edges = edges.length;
  const dag = isDAG(nodes, edges);
  res.json({ num_nodes, num_edges, is_dag: dag });
});

app.get('/', (req, res) => res.json({ ping: 'pong' }));

const port = process.env.PORT || 8000;
app.listen(port, () => console.log('Temp server listening on', port));
