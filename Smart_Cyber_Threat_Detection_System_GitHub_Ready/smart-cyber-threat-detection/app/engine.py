from datetime import datetime, timezone
from .dsa import (LinkedStack, LinkedQueue, CircularQueue, LinkedDeque,
                  DoublyLinkedList, ChainedHashTable, OpenAddressHashTable,
                  MaxHeap, BinarySearchTree, AVLTree, Graph, DirectedGraph, AdjacencyMatrixGraph, huffman_codes,
                  recursive_count)

SEVERITY_SCORE = {"LOW": 1, "MEDIUM": 2, "HIGH": 3, "CRITICAL": 4}

def analyze_event(event):
    """Rule-based defensive analysis of a single normalized event."""
    e = dict(event)
    failed = int(e.get("failed_attempts", 0) or 0)
    kind = str(e.get("event_type", "unknown")).lower()
    reasons = []
    score = 1
    if kind in ("login_failed", "failed_login") and failed >= 5:
        score = 4 if failed >= 10 else 3
        reasons.append(f"{failed} failed login attempts")
    if kind in ("privilege_change", "admin_login") and score < 3:
        score = 3; reasons.append("sensitive account activity")
    if e.get("known_bad_ip"):
        score = 4; reasons.append("IP marked in local demonstration threat list")
    if e.get("after_hours") and score < 3:
        score = 2; reasons.append("activity outside configured business hours")
    if not reasons: reasons.append("no high-risk rule matched")
    e["severity"] = next(k for k,v in SEVERITY_SCORE.items() if v==score)
    e["score"] = score
    e["reasons"] = reasons
    e["timestamp"] = e.get("timestamp") or datetime.now(timezone.utc).isoformat()
    e["status"] = e.get("status","NEW")
    return e

class ThreatEngine:
    def __init__(self, seed_events=None):
        self.events = DoublyLinkedList()
        self.incoming = LinkedQueue()
        self.recent = CircularQueue(30)
        self.history = LinkedStack()
        self.alerts = MaxHeap()
        self.ip_chain = ChainedHashTable()
        self.ip_open = OpenAddressHashTable()
        self.by_id = {}
        self.ip_graph = Graph()
        self.bst = BinarySearchTree()
        self.avl = AVLTree()
        self.next_id = 1
        for item in seed_events or []: self.add_event(item)
    def add_event(self, raw):
        e = analyze_event(raw); e["id"]=self.next_id; self.next_id+=1
        self.incoming.enqueue(e)
        processed=self.incoming.dequeue()
        self.events.append(processed); self.recent.enqueue(processed); self.history.push(processed)
        ip=processed.get("source_ip","unknown")
        self.ip_chain.put(ip, (self.ip_chain.get(ip) or 0)+1)
        self.ip_open.put(ip, (self.ip_open.get(ip) or 0)+1)
        self.by_id[processed["id"]]=processed
        self.bst.insert(processed["id"],processed)
        self.avl.insert(processed["id"],processed)
        if processed["score"]>=3: self.alerts.push((processed["score"],processed["id"],processed))
        user=processed.get("username","unknown"); device=processed.get("device","unknown")
        self.ip_graph.add_edge(ip,user,1); self.ip_graph.add_edge(user,device,1)
        return processed
    def all_events(self):
        return self.events.to_list()
    def search_ip(self, ip):
        return [e for e in self.all_events() if ip.lower() in str(e.get("source_ip","")).lower()]
    def sorted_events(self):
        # Manual insertion sort to make the algorithm visible to students.
        arr=self.all_events()
        for i in range(1,len(arr)):
            key=arr[i]; j=i-1
            while j>=0 and arr[j]["score"]<key["score"]:
                arr[j+1]=arr[j]; j-=1
            arr[j+1]=key
        return arr
    def prioritized_alerts(self):
        temp=MaxHeap()
        for e in self.all_events():
            if e["score"]>=3: temp.push((e["score"],e["id"],e))
        out=[]
        while len(temp): out.append(temp.pop()[2])
        return out
    def stats(self):
        events=self.all_events()
        counts={s:sum(1 for e in events if e["severity"]==s) for s in SEVERITY_SCORE}
        return {"total_events":len(events),"total_alerts":sum(counts[s] for s in ("HIGH","CRITICAL")),
                "severity_counts":counts,"unique_ips":len(self.ip_chain.items()),
                "recent_events":self.recent.values(),
                "recursive_event_count":recursive_count(events)}
    def graph_data(self):
        nodes=[]; edges=[]; seen=set()
        for u,neis in self.ip_graph.adj.items():
            nodes.append({"id":u,"label":u})
            for v,w in neis:
                key=tuple(sorted((u,v)))
                if key not in seen: seen.add(key); edges.append({"from":u,"to":v,"weight":w})
        return {"nodes":nodes,"edges":edges}
    def dsa_report(self):
        events=self.all_events()
        sample="".join(e.get("event_type","?")[0] for e in events)
        workflow=DirectedGraph()
        workflow.add_edge("ingest","normalize"); workflow.add_edge("normalize","analyze"); workflow.add_edge("analyze","alert")
        matrix_demo=AdjacencyMatrixGraph()
        matrix_demo.add_edge("sensor-A","sensor-B",2); matrix_demo.add_edge("sensor-B","sensor-C",3)
        return {
            "stack": "Linked-list stack (latest event is top)",
            "queue": "Linked-list queue (FIFO event ingestion)",
            "circular_queue_size": len(self.recent.values()),
            "deque": "Doubly-linked deque implementation available in app.dsa",
            "hash_chaining_ip_count": len(self.ip_chain.items()),
            "hash_open_addressing_ip_count": len(self.ip_open.slots)-sum(1 for x in self.ip_open.slots if x is None),
            "bst_inorder_ids": [k for k,_ in self.bst.inorder()],
            "avl_search_demo": self.avl.search(1) is not None,
            "heap_priority_order": [e["severity"] for e in self.prioritized_alerts()],
            "bfs_sample": self.ip_graph.bfs(next(iter(self.ip_graph.adj), "")),
            "dfs_sample": self.ip_graph.dfs(next(iter(self.ip_graph.adj), "")),
            "dijkstra_sample": self.ip_graph.dijkstra(next(iter(self.ip_graph.adj), "")) if self.ip_graph.adj else {},
            "kruskal_edges": self.ip_graph.kruskal(),
            "floyd_warshall_nodes": len(self.ip_graph.adj),
            "topological_demo_order": workflow.topological_order(),
            "adjacency_matrix_demo": matrix_demo.matrix,
            "huffman_demo_codes": huffman_codes(sample) if sample else {},
            "memory_note": "Python garbage collector manages object memory; this project demonstrates explicit event retention limits via a 30-item circular buffer."
        }
