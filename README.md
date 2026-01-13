VectorShift - Frontend Technical Assessment

Overview
- Frontend: React app in `frontend/` (uses React Flow).
- Backend: FastAPI in `backend/` (endpoint `POST /pipelines/parse`).

Quick start (recommended)
1. Start backend (uses the Windows `py` launcher if `python` is not system Python):

```powershell
cd backend
py -3 -m pip install --upgrade pip setuptools wheel
py -3 -m pip install fastapi uvicorn
py -3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

2. Start frontend:

```powershell
cd frontend
npm install
npm start
```

3. Open the UI at http://localhost:3000, build a pipeline, then click the `Submit` button. The frontend posts `nodes` and `edges` to `http://localhost:8000/pipelines/parse` and shows an alert with `num_nodes`, `num_edges`, and `is_dag`.

Temporary Node server
- During verification a temporary Node-based backend was added at `backend/server.js`. It can be removed if you prefer to use only the FastAPI backend:

```powershell
# remove temporary server if desired
rm backend/server.js
```

Troubleshooting
- `uvicorn` not found or `python` points to MySQL Workbench: use the `py` launcher (`py -3`) as shown above.
- If your frontend cannot reach the backend, ensure the backend is running on port 8000 and that the CORS settings in `backend/main.py` include `http://localhost:3000`.
- If React fails to compile, check terminal logs; common fixes: `npm install` and ensure Node is up-to-date.

Files changed/added
- Frontend: refactored nodes to use `frontend/src/nodes/NodeBase.js`, added demo nodes, improved styling, implemented `TextNode` auto-resize and dynamic variable handles, and updated `frontend/src/submit.js` to POST to the backend.
- Backend: implemented POST `/pipelines/parse` in `backend/main.py` to count nodes/edges and check DAG, added CORS.

If you want, I can:
- Remove `backend/server.js` now that FastAPI is running, or
- Add a small `Makefile` / `scripts` to simplify start commands.

