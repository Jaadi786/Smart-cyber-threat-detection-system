import json
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from .engine import ThreatEngine

def create_app():
    app=Flask(__name__)
    sample_path=Path(__file__).resolve().parent.parent/"data"/"sample_events.json"
    seed=json.loads(sample_path.read_text()) if sample_path.exists() else []
    engine=ThreatEngine(seed)

    @app.get("/")
    def home(): return render_template("index.html")

    @app.get("/api/health")
    def health(): return jsonify({"status":"ok","mode":"simulation","message":"Using sample/imported logs; no live network monitoring."})

    @app.get("/api/overview")
    def overview():
        return jsonify({"stats":engine.stats(),"alerts":engine.prioritized_alerts()[:10],
                        "events":engine.sorted_events()[:25],"graph":engine.graph_data()})

    @app.get("/api/events")
    def events():
        ip=request.args.get("ip","").strip()
        return jsonify(engine.search_ip(ip) if ip else engine.sorted_events())

    @app.post("/api/events")
    def add_event():
        payload=request.get_json(silent=True) or {}
        required=("source_ip","username","event_type")
        if any(not payload.get(k) for k in required):
            return jsonify({"error":"source_ip, username and event_type are required"}),400
        return jsonify(engine.add_event(payload)),201

    @app.get("/api/dsa")
    def dsa(): return jsonify(engine.dsa_report())

    @app.get("/api/algorithms/paths")
    def paths():
        start=request.args.get("start")
        if not start or start not in engine.ip_graph.adj:
            return jsonify({"error":"Provide a start node from the current graph."}),400
        return jsonify({"bfs":engine.ip_graph.bfs(start),"dfs":engine.ip_graph.dfs(start),
                        "dijkstra":engine.ip_graph.dijkstra(start)})

    return app

app=create_app()
