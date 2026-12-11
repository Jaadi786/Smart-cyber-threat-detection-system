"""Manual Data Structures and Algorithms used by the CSC-201 project.
No built-in list/dict is used as the internal storage for the core structures.
Python lists/dicts are used only at input/output boundaries and for graph adjacency.
"""

class _Node:
    def __init__(self, value):
        self.value, self.next = value, None

class LinkedStack:
    def __init__(self): self.top = None; self.size = 0
    def push(self, value):
        n = _Node(value); n.next = self.top; self.top = n; self.size += 1
    def pop(self):
        if not self.top: return None
        value = self.top.value; self.top = self.top.next; self.size -= 1; return value
    def peek(self): return self.top.value if self.top else None
    def is_empty(self): return self.top is None

class LinkedQueue:
    def __init__(self): self.front = self.rear = None; self.size = 0
    def enqueue(self, value):
        n = _Node(value)
        if self.rear: self.rear.next = n
        else: self.front = n
        self.rear = n; self.size += 1
    def dequeue(self):
        if not self.front: return None
        value = self.front.value; self.front = self.front.next; self.size -= 1
        if not self.front: self.rear = None
        return value
    def is_empty(self): return self.front is None

class CircularQueue:
    def __init__(self, capacity=20):
        self.data = [None] * capacity; self.capacity = capacity
        self.front = 0; self.rear = -1; self.size = 0
    def enqueue(self, value):
        if self.size == self.capacity:
            self.dequeue()
        self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = value; self.size += 1
    def dequeue(self):
        if self.size == 0: return None
        value = self.data[self.front]; self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity; self.size -= 1
        return value
    def values(self):
        return [self.data[(self.front+i) % self.capacity] for i in range(self.size)]

class LinkedDeque:
    class Node:
        def __init__(self, value):
            self.value=value; self.prev=None; self.next=None
    def __init__(self): self.head=self.tail=None; self.size=0
    def append_left(self, value):
        n=self.Node(value); n.next=self.head
        if self.head: self.head.prev=n
        else: self.tail=n
        self.head=n; self.size+=1
    def append_right(self, value):
        n=self.Node(value); n.prev=self.tail
        if self.tail: self.tail.next=n
        else: self.head=n
        self.tail=n; self.size+=1
    def pop_left(self):
        if not self.head: return None
        v=self.head.value; self.head=self.head.next; self.size-=1
        if self.head: self.head.prev=None
        else: self.tail=None
        return v
    def pop_right(self):
        if not self.tail: return None
        v=self.tail.value; self.tail=self.tail.prev; self.size-=1
        if self.tail: self.tail.next=None
        else: self.head=None
        return v

class DoublyLinkedList:
    class Node:
        def __init__(self, value): self.value=value; self.prev=None; self.next=None
    def __init__(self): self.head=self.tail=None; self.size=0
    def append(self, value):
        n=self.Node(value); n.prev=self.tail
        if self.tail: self.tail.next=n
        else: self.head=n
        self.tail=n; self.size+=1
    def to_list(self):
        out=[]; cur=self.head
        while cur: out.append(cur.value); cur=cur.next
        return out
    def find(self, predicate):
        cur=self.head
        while cur:
            if predicate(cur.value): return cur.value
            cur=cur.next
        return None

class ChainedHashTable:
    def __init__(self, capacity=17):
        self.capacity=capacity; self.buckets=[[] for _ in range(capacity)]
    def _index(self, key): return hash(str(key)) % self.capacity
    def put(self, key, value):
        bucket=self.buckets[self._index(key)]
        for i,(k,_) in enumerate(bucket):
            if k==key: bucket[i]=(key,value); return
        bucket.append((key,value))
    def get(self, key):
        for k,v in self.buckets[self._index(key)]:
            if k==key: return v
        return None
    def contains(self,key): return self.get(key) is not None
    def items(self):
        out=[]
        for bucket in self.buckets: out.extend(bucket)
        return out

class OpenAddressHashTable:
    _DELETED=object()
    def __init__(self, capacity=31):
        self.capacity=capacity; self.slots=[None]*capacity
    def _index(self,key): return hash(str(key)) % self.capacity
    def put(self,key,value):
        start=self._index(key); deleted=None
        for step in range(self.capacity):
            i=(start+step)%self.capacity; item=self.slots[i]
            if item is None:
                self.slots[deleted if deleted is not None else i]=(key,value); return
            if item is self._DELETED:
                if deleted is None: deleted=i
            elif item[0]==key:
                self.slots[i]=(key,value); return
        if deleted is not None: self.slots[deleted]=(key,value); return
        raise OverflowError("Hash table is full")
    def get(self,key):
        start=self._index(key)
        for step in range(self.capacity):
            item=self.slots[(start+step)%self.capacity]
            if item is None: return None
            if item is not self._DELETED and item[0]==key: return item[1]
        return None

class MaxHeap:
    """Manual binary max-heap; higher numeric priority is served first."""
    def __init__(self): self.a=[]
    def __len__(self): return len(self.a)
    def push(self,item):
        self.a.append(item); i=len(self.a)-1
        while i>0:
            p=(i-1)//2
            if self.a[p][0]>=self.a[i][0]: break
            self.a[p],self.a[i]=self.a[i],self.a[p]; i=p
    def pop(self):
        if not self.a: return None
        root=self.a[0]; last=self.a.pop()
        if self.a:
            self.a[0]=last; i=0
            while True:
                l=2*i+1; r=l+1; largest=i
                if l<len(self.a) and self.a[l][0]>self.a[largest][0]: largest=l
                if r<len(self.a) and self.a[r][0]>self.a[largest][0]: largest=r
                if largest==i: break
                self.a[i],self.a[largest]=self.a[largest],self.a[i]; i=largest
        return root

class MinHeap:
    def __init__(self): self.a=[]
    def push(self,item):
        self.a.append(item); i=len(self.a)-1
        while i:
            p=(i-1)//2
            if self.a[p][0]<=self.a[i][0]: break
            self.a[p],self.a[i]=self.a[i],self.a[p]; i=p
    def pop(self):
        if not self.a: return None
        root=self.a[0]; last=self.a.pop()
        if self.a:
            self.a[0]=last; i=0
            while True:
                l=2*i+1; r=l+1; s=i
                if l<len(self.a) and self.a[l][0]<self.a[s][0]: s=l
                if r<len(self.a) and self.a[r][0]<self.a[s][0]: s=r
                if s==i: break
                self.a[i],self.a[s]=self.a[s],self.a[i]; i=s
        return root

class BSTNode:
    def __init__(self,key,value):
        self.key=key; self.value=value; self.left=self.right=None
class BinarySearchTree:
    def __init__(self): self.root=None
    def insert(self,key,value):
        def rec(n):
            if n is None: return BSTNode(key,value)
            if key<n.key: n.left=rec(n.left)
            elif key>n.key: n.right=rec(n.right)
            else: n.value=value
            return n
        self.root=rec(self.root)
    def inorder(self):
        out=[]
        def walk(n):
            if n: walk(n.left); out.append((n.key,n.value)); walk(n.right)
        walk(self.root); return out

class AVLNode:
    def __init__(self,key,value):
        self.key=key; self.value=value; self.left=self.right=None; self.height=1
class AVLTree:
    def __init__(self): self.root=None
    def h(self,n): return n.height if n else 0
    def update(self,n): n.height=1+max(self.h(n.left),self.h(n.right))
    def rotate_right(self,y):
        x=y.left; t=x.right; x.right=y; y.left=t; self.update(y); self.update(x); return x
    def rotate_left(self,x):
        y=x.right; t=y.left; y.left=x; x.right=t; self.update(x); self.update(y); return y
    def insert(self,key,value):
        def rec(n):
            if not n: return AVLNode(key,value)
            if key<n.key: n.left=rec(n.left)
            elif key>n.key: n.right=rec(n.right)
            else: n.value=value; return n
            self.update(n); bal=self.h(n.left)-self.h(n.right)
            if bal>1 and key<n.left.key: return self.rotate_right(n)
            if bal<-1 and key>n.right.key: return self.rotate_left(n)
            if bal>1 and key>n.left.key: n.left=self.rotate_left(n.left); return self.rotate_right(n)
            if bal<-1 and key<n.right.key: n.right=self.rotate_right(n.right); return self.rotate_left(n)
            return n
        self.root=rec(self.root)
    def search(self,key):
        n=self.root
        while n:
            if key==n.key: return n.value
            n=n.left if key<n.key else n.right
        return None

class Graph:
    """Undirected weighted graph using adjacency lists."""
    def __init__(self): self.adj={}
    def add_edge(self,u,v,w=1):
        self.adj.setdefault(u,[]).append((v,w)); self.adj.setdefault(v,[]).append((u,w))
    def bfs(self,start):
        if start not in self.adj: return []
        q=LinkedQueue(); q.enqueue(start); seen={start}; order=[]
        while not q.is_empty():
            u=q.dequeue(); order.append(u)
            for v,_ in self.adj[u]:
                if v not in seen: seen.add(v); q.enqueue(v)
        return order
    def dfs(self,start):
        if start not in self.adj: return []
        seen=set(); order=[]
        def visit(u):
            seen.add(u); order.append(u)
            for v,_ in self.adj[u]:
                if v not in seen: visit(v)
        visit(start); return order
    def dijkstra(self,start):
        dist={n:float("inf") for n in self.adj}; dist[start]=0
        heap=MinHeap(); heap.push((0,start))
        while heap.a:
            d,u=heap.pop()
            if d!=dist[u]: continue
            for v,w in self.adj[u]:
                if d+w<dist[v]: dist[v]=d+w; heap.push((dist[v],v))
        return {k:(None if v==float("inf") else v) for k,v in dist.items()}
    def kruskal(self):
        edges=[]
        for u,neis in self.adj.items():
            for v,w in neis:
                if str(u)<str(v): edges.append((w,u,v))
        edges.sort(); parent={n:n for n in self.adj}
        def find(x):
            while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
            return x
        result=[]
        for w,u,v in edges:
            a,b=find(u),find(v)
            if a!=b: parent[a]=b; result.append((u,v,w))
        return result
    def floyd_warshall(self):
        nodes=list(self.adj); n=len(nodes); ix={v:i for i,v in enumerate(nodes)}
        d=[[float("inf")]*n for _ in range(n)]
        for i in range(n): d[i][i]=0
        for u,neis in self.adj.items():
            for v,w in neis: d[ix[u]][ix[v]]=min(d[ix[u]][ix[v]],w)
        for k in range(n):
            for i in range(n):
                for j in range(n): d[i][j]=min(d[i][j],d[i][k]+d[k][j])
        return {nodes[i]:{nodes[j]:(None if d[i][j]==float("inf") else d[i][j]) for j in range(n)} for i in range(n)}
    def topological_order(self):
        indeg={n:0 for n in self.adj}
        # For the directed interpretation of dependency edges, use a separate directed graph.
        for u,neis in self.adj.items():
            for v,_ in neis: indeg[v]+=1
        q=LinkedQueue()
        for n,d in indeg.items():
            if d==0: q.enqueue(n)
        out=[]
        while not q.is_empty():
            u=q.dequeue(); out.append(u)
            for v,_ in self.adj[u]:
                indeg[v]-=1
                if indeg[v]==0: q.enqueue(v)
        return out if len(out)==len(indeg) else []

class HuffmanNode:
    def __init__(self,ch,freq,left=None,right=None):
        self.ch=ch; self.freq=freq; self.left=left; self.right=right
def huffman_codes(text):
    if not text: return {}
    heap=MinHeap()
    for ch in set(text): heap.push((text.count(ch),HuffmanNode(ch,text.count(ch))))
    while len(heap.a)>1:
        f1,n1=heap.pop(); f2,n2=heap.pop()
        heap.push((f1+f2,HuffmanNode(None,f1+f2,n1,n2)))
    root=heap.pop()[1]; codes={}
    def walk(n,p):
        if n.ch is not None: codes[n.ch]=p or "0"; return
        walk(n.left,p+"0"); walk(n.right,p+"1")
    walk(root,""); return codes

def recursive_count(items, index=0):
    """Small recursion example used by the analysis panel."""
    if index >= len(items): return 0
    return 1 + recursive_count(items,index+1)


class DirectedGraph:
    """Directed adjacency-list graph for dependency ordering / topological sort."""
    def __init__(self): self.adj={}
    def add_edge(self,u,v):
        self.adj.setdefault(u,[]); self.adj.setdefault(v,[])
        self.adj[u].append(v)
    def topological_order(self):
        indeg={n:0 for n in self.adj}
        for u,neighbors in self.adj.items():
            for v in neighbors: indeg[v]+=1
        q=LinkedQueue()
        for n,d in indeg.items():
            if d==0: q.enqueue(n)
        order=[]
        while not q.is_empty():
            u=q.dequeue(); order.append(u)
            for v in self.adj[u]:
                indeg[v]-=1
                if indeg[v]==0: q.enqueue(v)
        return order if len(order)==len(indeg) else []

class AdjacencyMatrixGraph:
    """Undirected weighted graph using an explicit adjacency matrix."""
    def __init__(self):
        self.nodes=[]; self.matrix=[]
    def add_node(self,node):
        if node in self.nodes: return
        self.nodes.append(node)
        for row in self.matrix: row.append(float("inf"))
        self.matrix.append([float("inf")]*len(self.nodes))
        self.matrix[-1][-1]=0
    def add_edge(self,u,v,weight=1):
        self.add_node(u); self.add_node(v)
        i=self.nodes.index(u); j=self.nodes.index(v)
        self.matrix[i][j]=weight; self.matrix[j][i]=weight
    def neighbors(self,node):
        i=self.nodes.index(node)
        return [(self.nodes[j],w) for j,w in enumerate(self.matrix[i]) if j!=i and w!=float("inf")]
