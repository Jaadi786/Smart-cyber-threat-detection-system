async function get(url){const r=await fetch(url);return r.json()}
function esc(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
async function load(){
 const d=await get('/api/overview'),s=d.stats;
 document.getElementById('metrics').innerHTML=[
  ['Total security events',s.total_events,'LINKED LIST'],
  ['High / critical alerts',s.total_alerts,'MAX HEAP'],
  ['Unique source IPs',s.unique_ips,'HASH TABLE'],
  ['Recent buffer',s.recent_events.length+'/30','CIRCULAR QUEUE']
 ].map(x=>`<div class="metric"><span>${x[0]}</span><strong>${x[1]}</strong><small>${x[2]}</small></div>`).join('');
 document.getElementById('alerts').innerHTML=d.alerts.length?d.alerts.map(e=>`<div class="alert"><div class="bar ${e.severity}"></div><div><b>${esc(e.event_type)} · ${esc(e.source_ip)}</b><small>${esc(e.username)} — ${esc(e.reasons.join(', '))}</small></div><span class="tag">${e.severity}</span></div>`).join(''):'<p class="muted">No high-priority alerts.</p>';
 document.getElementById('graph').innerHTML=d.graph.nodes.map(n=>`<span class="node">${esc(n.label)}</span>`).join('')||'<p class="muted">No graph nodes yet.</p>';
 await loadEvents(); await loadDSA();
}
async function loadEvents(){
 const ip=document.getElementById('ipSearch').value;
 const rows=await get('/api/events?ip='+encodeURIComponent(ip));
 document.getElementById('eventRows').innerHTML=rows.map(e=>`<tr><td><span class="severity ${e.severity}">${e.severity}</span></td><td>${esc(e.event_type)}</td><td>${esc(e.source_ip)}</td><td>${esc(e.username)}</td><td>${e.failed_attempts||0}</td><td>${esc(e.reasons.join(', '))}</td></tr>`).join('')||'<tr><td colspan="6">No matching events.</td></tr>';
}
async function loadDSA(){
 const d=await get('/api/dsa');
 const entries=[['Stack',d.stack],['Queue',d.queue],['Circular Queue',d.circular_queue_size+' recent records'],['Hashing · Chaining',d.hash_chaining_ip_count+' indexed IPs'],['Hashing · Open Addressing',d.hash_open_addressing_ip_count+' occupied slots'],['BST Inorder',JSON.stringify(d.bst_inorder_ids)],['AVL Tree',d.avl_search_demo?'Insertion/search verified':'Ready'],['Max Heap',JSON.stringify(d.heap_priority_order)],['BFS Traversal',JSON.stringify(d.bfs_sample)],['DFS Traversal',JSON.stringify(d.dfs_sample)],['Dijkstra',JSON.stringify(d.dijkstra_sample)],['Kruskal MST',JSON.stringify(d.kruskal_edges)],['Floyd-Warshall',d.floyd_warshall_nodes+' graph vertices'],['Topological Order',JSON.stringify(d.topological_demo_order)],['Adjacency Matrix',JSON.stringify(d.adjacency_matrix_demo)],['Huffman Coding',JSON.stringify(d.huffman_demo_codes)],['Memory Management',d.memory_note]];
 document.getElementById('dsaGrid').innerHTML=entries.map(x=>`<div class="dsa-card"><b>${x[0]}</b><p>${esc(x[1])}</p></div>`).join('');
}
function showForm(){document.getElementById('modal').classList.remove('hidden')}
function hideForm(){document.getElementById('modal').classList.add('hidden')}
async function submitEvent(ev){
 ev.preventDefault();const f=new FormData(ev.target),body=Object.fromEntries(f.entries());
 body.failed_attempts=Number(body.failed_attempts);body.after_hours=f.has('after_hours');
 const r=await fetch('/api/events',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 if(!r.ok){alert((await r.json()).error);return}
 ev.target.reset();hideForm();await load();
}
load();
