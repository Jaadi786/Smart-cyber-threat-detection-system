import unittest
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("dsa_module", Path(__file__).resolve().parents[1] / "app" / "dsa.py")
dsa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dsa)
LinkedStack, LinkedQueue, CircularQueue = dsa.LinkedStack, dsa.LinkedQueue, dsa.CircularQueue
ChainedHashTable, OpenAddressHashTable = dsa.ChainedHashTable, dsa.OpenAddressHashTable
MaxHeap, MinHeap, AVLTree, Graph = dsa.MaxHeap, dsa.MinHeap, dsa.AVLTree, dsa.Graph
huffman_codes, DoublyLinkedList = dsa.huffman_codes, dsa.DoublyLinkedList
DirectedGraph, AdjacencyMatrixGraph = dsa.DirectedGraph, dsa.AdjacencyMatrixGraph

class TestDSA(unittest.TestCase):
    def test_stack(self):
        s=LinkedStack(); s.push(1); s.push(2); self.assertEqual(s.pop(),2); self.assertEqual(s.peek(),1)
    def test_queue(self):
        q=LinkedQueue(); q.enqueue("a"); q.enqueue("b"); self.assertEqual(q.dequeue(),"a")
    def test_circular_queue(self):
        q=CircularQueue(2); q.enqueue(1); q.enqueue(2); q.enqueue(3); self.assertEqual(q.values(),[2,3])
    def test_hash_tables(self):
        h=ChainedHashTable(3); h.put("ip",4); self.assertEqual(h.get("ip"),4)
        o=OpenAddressHashTable(5); o.put("ip",4); self.assertEqual(o.get("ip"),4)
    def test_heaps(self):
        h=MaxHeap(); h.push((1,"a")); h.push((5,"b")); self.assertEqual(h.pop()[1],"b")
        m=MinHeap(); m.push((5,"a")); m.push((1,"b")); self.assertEqual(m.pop()[1],"b")
    def test_avl(self):
        t=AVLTree()
        for n in [30,20,10,25,40,50]: t.insert(n,str(n))
        self.assertEqual(t.search(25),"25")
    def test_graph_algorithms(self):
        g=Graph(); g.add_edge("a","b",2); g.add_edge("b","c",3); g.add_edge("a","c",9)
        self.assertEqual(g.dijkstra("a")["c"],5)
        self.assertEqual(set(g.bfs("a")),{"a","b","c"})
        self.assertEqual(len(g.kruskal()),2)
        self.assertEqual(g.floyd_warshall()["a"]["c"],5)
    def test_huffman(self):
        codes=huffman_codes("aaabbc")
        self.assertTrue(all(codes.values()))
    def test_topological_sort(self):
        g=DirectedGraph()
        g.add_edge("collect","normalize"); g.add_edge("normalize","analyze"); g.add_edge("analyze","alert")
        order=g.topological_order()
        self.assertLess(order.index("collect"),order.index("normalize"))
        self.assertLess(order.index("normalize"),order.index("analyze"))
    def test_adjacency_matrix(self):
        g=AdjacencyMatrixGraph(); g.add_edge("x","y",7)
        self.assertEqual(g.neighbors("x"),[("y",7)])
    def test_doubly_linked_list(self):
        d=DoublyLinkedList(); d.append(1); d.append(2); self.assertEqual(d.to_list(),[1,2])

if __name__=="__main__": unittest.main()
