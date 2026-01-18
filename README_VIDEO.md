Video Walkthrough Script — VectorShift Frontend Technical Assessment

Line-by-line Teleprompter Script — VectorShift Frontend Technical Assessment

0:00 — 0:05
1. Hi, I'm [Your Name].

0:05 — 0:15
2. Today I'll walk through my VectorShift frontend technical assessment, explain what I changed, and demo the app.

Line-by-line Teleprompter Script — VectorShift Frontend Technical Assessment (8–10 minutes)

0:00
1 Hi, I'm [Your Name].

0:06
2 Today I'll walk through my VectorShift frontend technical assessment, explain what I changed, and demo the app.

0:18
3 I'll show the code, the UI, and how the frontend talks to the backend.

0:26
4 First I'll show the repository structure and the files I changed.

0:32
5 Display the project root and `README.md` on screen now.

0:40
6 The project contains a React frontend in the `frontend` folder and a FastAPI backend in the `backend` folder.

0:48
7 I added run instructions to `README.md` and a video script in `README_VIDEO.md`.

0:56
8 Now I'll explain the primary engineering work I did, starting with node abstraction.

1:04
9 Open `frontend/src/nodes/NodeBase.js` and zoom to the file.

1:12
10 `NodeBase` centralizes node rendering, layout, and handle placement.

1:20
11 This prevents duplicated code for each node and makes styling consistent.

1:28
12 It accepts props: `id`, `title`, `inputs`, `outputs`, `dynamicInputs`, and `style`.

1:36
13 The left side renders `target` handles for `inputs` and `dynamicInputs`.

1:44
14 The right side renders `source` handles for `outputs`.

1:52
15 Handles are positioned dynamically using a small formula so they are evenly spaced vertically.

2:00
16 This makes nodes flexible — add or remove handles without editing the layout code.

2:08
17 Next, the `Text` node logic adds dynamic handles based on user input.

2:16
18 Open `frontend/src/nodes/textNode.js` and zoom to the textarea code.

2:24
19 The `Text` node stores entered text in local state and updates the node data in the store.

2:32
20 The textarea auto-resizes by setting its height to its `scrollHeight` on each change.

2:40
21 That improves usability because users can see long templates without scrolling.

2:48
22 The code also extracts variable names from the text using a regex.

2:56
23 The regex is: `/\\{\\{\\s*([a-zA-Z_$][\\w$]*)\\s*\\}\\}/g`.

3:04
24 This matches valid JavaScript-like variable names inside `{{ }}`.

3:12
25 Extracted variable names are deduplicated and passed to `NodeBase` as `dynamicInputs`.

3:20
26 `NodeBase` then renders a `target` handle for each variable on the left side of the node.

3:28
27 This allows users to wire inputs into those variables visually.

3:36
28 For the demo, I'll drag a `Text` node onto the canvas and type: `Hello, {{ user }}, your input is {{ input }}`.

3:48
29 Pause while I perform that action on-screen.

3:54
30 You can see the `user` and `input` handles appear on the left automatically.

4:00
31 Now I'll connect an `Input` node to the `Text` node's `input` handle.

4:06
32 The `Input` node is implemented to expose a `value` output handle on the right.

4:12
33 Connecting edges is done by dragging from an output handle to a target handle.

4:18
34 Next I added several compact demo nodes to show how `NodeBase` simplifies creation.

4:24
35 Open the `frontend/src/nodes` folder to show `markdownNode.js`, `filterNode.js`, `transformNode.js`, `combineNode.js`, and `statsNode.js`.

4:34
36 Each demo node simply imports `NodeBase`, sets `title`, `inputs`, and `outputs`, and provides a small descriptive body.

4:42
37 This demonstrates how a new node can be created in a few lines, reducing boilerplate.

4:50
38 Now I'll explain styling choices briefly and show the canvas UI.

4:56
39 The app uses a dark theme with subtle card shadows, rounded corners, and color-coded handles for clarity.

5:04
40 I updated `index.css` with a background gradient and small theme tokens for the node visuals.

5:12
41 These style choices focus attention on the canvas while keeping controls legible.

5:18
42 Now let's talk about backend integration and the submit flow.

5:24
43 Open `frontend/src/submit.js` to show the submit button implementation.

5:30
44 The submit handler reads `nodes` and `edges` from the store and POSTs them to `/pipelines/parse` as JSON.

5:38
45 Example fetch call uses content-type `application/json` and includes the pipeline payload.

5:44
46 On the backend, I updated `backend/main.py` to accept this payload.

5:50
47 The endpoint expects a JSON object with `nodes` and `edges` arrays and returns `num_nodes`, `num_edges`, and `is_dag`.

5:58
48 The `is_dag` function builds an adjacency list keyed by node id.

6:04
49 It runs a DFS from every unvisited node tracking a recursion stack to detect cycles.

6:10
50 If the DFS ever finds a neighbor on the recursion stack, we report a cycle and `is_dag` is false.

6:18
51 This is a standard and efficient way to validate DAG properties for small to medium pipelines.

6:24
52 Next I will demonstrate the submit flow end-to-end.

6:28
53 I will connect three nodes, add two edges, and then click submit.

6:34
54 Pause while I perform these actions on-screen.

6:40
55 You should see an alert that reports something like: `Pipeline: 3 nodes, 2 edges — DAG: true`.

6:46
56 This confirms the backend computed counts and the DAG flag successfully.

6:52
57 Now I'll cover a few edge cases and further improvements.

6:56
58 Variable name collisions are deduplicated: the `Text` node only creates one handle per unique variable.

7:02
59 If you use the same variable name in multiple nodes, you can connect the same source to multiple targets.

7:08
60 The DAG check treats node IDs strictly as graph vertices — if you have custom node shapes, their `id` must be unique.

7:14
61 For larger pipelines, consider incremental checks or breaking validation into smaller chunks to keep performance smooth.

7:20
62 Suggested future work: persist pipelines to a database, add node configuration dialogs, and add unit tests for the DAG check.

7:28
63 Another enhancement: show handle labels on hover and allow renaming variables from the node UI.

7:34
64 Now I'll show how to run this project locally; display terminal commands on screen.

7:40
65 Backend commands:

7:42
66 cd backend

7:44
67 py -3 -m pip install fastapi uvicorn

7:46
68 py -3 -m uvicorn main:app --reload

7:50
69 Frontend commands:

7:52
70 cd frontend

7:54
71 npm install

7:56
72 npm start

8:00
73 If you see `uvicorn` not found, use the `py` launcher as shown, or install Python from python.org and ensure it's on your PATH.

8:08
74 I included troubleshooting notes in `README.md` to help with common Windows issues.

8:14
75 Closing thoughts: this implementation emphasizes small, composable components and a clear separation between UI and backend logic.

8:22
76 It is simple to extend: add new node types by importing `NodeBase` and specifying handles.

8:28
77 If you want, I can add example unit tests for the DAG check and small integration tests for the submit flow.

8:36
78 That wraps up the walkthrough. Thank you for watching.

8:42
79 Final line: "Thanks — I'm [Your Name], goodbye." 

33. That concludes the demo. If you'd like, I can walk through any file line-by-line or add tests and documentation.

3:50 — 3:55 (Final line)
34. Thanks for watching — I'm [Your Name], goodbye.

Notes for recording:
- Read each numbered line exactly when its timestamp arrives.
- When the script says “Show …”, switch the window to the file or UI and pause 1–2 seconds.
- For code lines (regex, commands), either show the file or paste the snippet on-screen so viewers can read it.

If you want, I can:
- Convert this to a teleprompter-friendly single-column file,
- Expand it to a longer line‑by‑line 8–10 minute script with deeper code commentary,
- Or produce SRT captions for the exact lines above. Which do you prefer?

