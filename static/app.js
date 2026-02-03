async function post(url, body){
  const res = await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  return res.json();
}

async function loadRecords(){
  try{
    const r = await fetch('/api/records');
    const data = await r.json();
    const tbody = document.querySelector('#records tbody');
    tbody.innerHTML='';
    for(const row of data.records){
      const tr = document.createElement('tr');
      tr.innerHTML=`<td>${row.timestamp}</td><td>${row.name}</td><td>${row.status}</td><td>${row.note || ''}</td>`;
      tbody.appendChild(tr);
    }
  }catch(e){console.error(e)}
}

document.getElementById('checkin').addEventListener('click',async ()=>{
  const name = document.getElementById('name').value.trim();
  const note = document.getElementById('note').value.trim();
  if(!name){document.getElementById('message').textContent='Please enter a name.';return}
  document.getElementById('message').textContent='Saving...';
  const res = await post('/api/checkin',{name, note});
  if(res.success){document.getElementById('message').textContent='Checked in.';document.getElementById('name').value='';document.getElementById('note').value='';loadRecords()}else{document.getElementById('message').textContent=res.error||'Error'}
});

document.getElementById('checkout').addEventListener('click',async ()=>{
  const name = document.getElementById('name').value.trim();
  const note = document.getElementById('note').value.trim();
  if(!name){document.getElementById('message').textContent='Please enter a name.';return}
  document.getElementById('message').textContent='Saving...';
  const res = await post('/api/checkout',{name, note});
  if(res.success){document.getElementById('message').textContent='Checked out.';document.getElementById('name').value='';document.getElementById('note').value='';loadRecords()}else{document.getElementById('message').textContent=res.error||'Error'}
});

loadRecords();
setInterval(loadRecords,5000);