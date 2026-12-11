# Smart Cyber Threat Detection System
**CSC-201 — Data Structures and Algorithms**  
**Student:** Jawad Ali · **ARID No:** 25 · **Registration:** ARID 1226

A defensive cybersecurity event-analysis simulator built with Python and manually implemented data structures and algorithms. It demonstrates how core CSC-201 topics can support security-event ingestion, suspicious-pattern detection, alert prioritization, and investigation.

> **Important scope:** This is an educational simulation. It analyzes seeded sample events and events submitted through the dashboard/API. It does not sniff traffic, scan networks, access devices, or claim to provide production-grade intrusion detection.

## Features
- Dashboard with event counts, alert counts, unique source IPs, and recent-event buffer.
- Rule-based detection for repeated failed logins, sensitive account activity, marked demonstration IPs, and after-hours activity.
- Severity levels: LOW, MEDIUM, HIGH, CRITICAL.
- Security-event search and manual insertion sort by severity.
- Priority alert ordering using a manually implemented max heap.
- Relationship graph connecting source IPs, usernames, and devices.
- API endpoints for health, events, overview, DSA report, and graph traversals.
- Sample data and unit tests.

## CSC-201 syllabus mapping

| Course outline topic | Implementation / demonstration |
|---|---|
| Stack linked-list implementation | `LinkedStack`; event history |
| Recursion using linked list | Recursive event counter (`recursive_count`) |
| Linked-list operations / sorted list | `DoublyLinkedList`; manual insertion sort for event view |
| Queue linked-list implementation | `LinkedQueue` event ingestion |
| Circular queue | `CircularQueue` recent 30 events |
| Deque / doubly linked list | `LinkedDeque` and `DoublyLinkedList` |
| Priority queue | `MaxHeap` alert prioritization |
| Hashing and indexing | `ChainedHashTable` and `OpenAddressHashTable` |
| Binary tree / BST / traversals | `BinarySearchTree` with inorder traversal |
| AVL tree | `AVLTree` insertion, rotations, search |
| Max and min heaps | `MaxHeap`, `MinHeap` |
| Huffman coding | `huffman_codes` report demonstration |
| Graph representations | Weighted adjacency-list `Graph` |
| BFS and DFS | `Graph.bfs`, `Graph.dfs` |
| Dijkstra | `Graph.dijkstra` |
| Kruskal | `Graph.kruskal` |
| Topological order | `DirectedGraph.topological_order` on a directed event-processing workflow |
| Shortest paths / adjacency list | Dijkstra on adjacency-list graph |
| Adjacency matrix | `AdjacencyMatrixGraph` explicit matrix representation and demo |
| Floyd-Warshall | `Graph.floyd_warshall` all-pairs paths |
| Memory management / garbage collection | Python runtime GC plus bounded 30-event circular recent buffer; conceptual discussion in report |

**Course-scope note:** The security relationship graph is undirected. Topological ordering is demonstrated separately on a directed event-processing workflow (`ingest → normalize → analyze → alert`). Both adjacency-list and explicit adjacency-matrix representations are included.

## Requirements
- Python 3.10+
- pip

## Run locally
```bash
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2. Install packages
pip install -r requirements.txt

# 3. Start the app
python run.py
```
Open http://127.0.0.1:5000

## Run tests
```bash
python -m unittest discover -s tests -v
```

## API quick reference
- `GET /api/health` — status and simulation notice.
- `GET /api/overview` — dashboard metrics, alerts, events, graph.
- `GET /api/events` — all sorted events.
- `GET /api/events?ip=203.0.113.10` — filter events by IP.
- `POST /api/events` — add an event as JSON.
- `GET /api/dsa` — course-topic demonstration report.
- `GET /api/algorithms/paths?start=203.0.113.10` — BFS, DFS, Dijkstra from a graph node.

Example POST:
```json
{
  "source_ip": "203.0.113.50",
  "username": "student",
  "device": "lab-pc-01",
  "event_type": "login_failed",
  "failed_attempts": 8,
  "after_hours": false
}
```

## Deploy to Render
This app is a Flask web service and can be deployed on Render (or another Python web-service host).

1. Create a GitHub repository, for example `smart-cyber-threat-detection`.
2. Upload/push the project files to the repository root.
3. Sign in to Render and choose **New → Web Service**.
4. Connect the GitHub repository.
5. Set:
   - **Runtime:** Python
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `gunicorn run:app`
   - **Instance:** Free instance for a classroom demo, if available in your account/region.
6. Deploy and open the generated `onrender.com` URL.

### Git commands
```bash
git init
git add .
git commit -m "Initial Smart Cyber Threat Detection System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-cyber-threat-detection.git
git push -u origin main
```

### Important deployment note
The current app stores events in memory. On a Render restart/redeploy, manually added events reset to the seeded sample data. For persistent multi-user use, add a database such as PostgreSQL. Do not upload real personal logs, secrets, passwords, or sensitive IP intelligence to a public demo.

## Project structure
```text
smart-cyber-threat-detection/
├── app/
│   ├── __init__.py
│   ├── dsa.py
│   ├── engine.py
│   ├── templates/index.html
│   └── static/
│       ├── app.js
│       └── style.css
├── data/sample_events.json
├── tests/test_dsa.py
├── requirements.txt
├── run.py
└── README.md
```

## Complexity overview
| Structure / algorithm | Typical time complexity |
|---|---|
| Linked stack push/pop | O(1) |
| Linked queue enqueue/dequeue | O(1) |
| Circular queue enqueue/dequeue | O(1) |
| Hash table lookup/insert | Average O(1), worst O(n) |
| Binary heap push/pop | O(log n) |
| BST search/insert | Average O(log n), worst O(n) |
| AVL search/insert | O(log n) |
| BFS / DFS | O(V + E) |
| Dijkstra with binary heap | O((V + E) log V) |
| Kruskal | O(E log E) |
| Floyd-Warshall | O(V³) |
| Huffman tree construction | O(k log k) with k distinct symbols |

## Academic demonstration checklist
- Explain why a linked queue is suitable for FIFO event ingestion.
- Show how a max heap brings the most severe alert to the top.
- Demonstrate hash collisions and compare chaining with open addressing.
- Insert ordered keys into the AVL tree and show rotations.
- Run BFS, DFS, and Dijkstra on the IP/user/device graph.
- Explain the difference between a shortest-path tree and a minimum spanning tree.
- Explain why Floyd-Warshall is O(V³).
- Discuss Python automatic memory management versus the project's bounded recent-event buffer.

## Author
**Jawad Ali**  
ARID No. 25 · ARID 1226  
CSC-201 — Data Structures and Algorithms
