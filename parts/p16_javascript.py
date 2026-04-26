JAVASCRIPT_HTML = r'''
<script>
/* ===== Opportunity Table ===== */
const oppData = OPP_DATA_PLACEHOLDER;
let oppSortKey = 'total', oppSortAsc = true;
function renderOppTable(data) {
  const b = document.getElementById('oppBody');
  b.innerHTML = data.map(r => {
    const tagClass = r.total==='极高'?'tag-green':r.total==='高'?'tag-green':r.total==='中高'?'tag-blue':r.total==='中'?'tag-gray':'tag-red';
    return `<tr onclick="showOppDetail('${r.name.replace(/'/g,"\\'")}','${r.detail.replace(/'/g,"\\'")}')" style="cursor:pointer;">
      <td><strong>${r.name}</strong></td><td>${r.demand}</td><td>${r.comp}</td><td>${r.diff}</td>
      <td>${r.supply}</td><td>${r.logistics}</td><td>${r.risk}</td><td>${r.profit}</td>
      <td>${r.brand}</td><td>${r.newbie}</td><td><span class="tag ${tagClass}">${r.total}</span></td></tr>`;
  }).join('');
}
function showOppDetail(name,detail){
  const d=document.getElementById('oppDetail');
  d.classList.remove('hidden');
  d.innerHTML=`<h3>${name}</h3><p style="margin-top:8px;">${detail}</p>`;
}
function filterOppTable(){
  const q=document.getElementById('oppSearch').value.toLowerCase();
  renderOppTable(oppData.filter(r=>r.name.toLowerCase().includes(q)));
}
function sortOppTable(key){
  const order={'极高':4,'高':3,'中高':2,'中':1,'低':0};
  if(key==='total'){oppData.sort((a,b)=>(order[b.total]||0)-(order[a.total]||0));}
  else if(key==='name'){oppData.sort((a,b)=>a.name.localeCompare(b.name,'zh'));}
  else{oppData.sort((a,b)=>b[key]-a[key]);}
  renderOppTable(oppData);
}
renderOppTable(oppData);

/* ===== Params Table ===== */
const paramData = PARAM_DATA_PLACEHOLDER;
function renderParamTable(data){
  document.getElementById('paramBody').innerHTML=data.map(r=>{
    const keyTag=r[2]==='是'?'<span class="tag tag-green">是</span>':r[2]==='否'?'<span class="tag tag-gray">否</span>':'<span class="tag tag-blue">中</span>';
    const fakeTag=r[7].includes('极易')?'<span class="tag tag-red">'+r[7]+'</span>':r[7].includes('是')?'<span class="tag tag-orange">'+r[7]+'</span>':'<span class="tag tag-gray">'+r[7]+'</span>';
    return `<tr><td>${r[0]}</td><td><strong>${r[1]}</strong></td><td>${keyTag}</td><td>${r[3]}</td><td>${r[4]}</td><td>${r[5]}</td><td style="font-size:0.82rem;">${r[6]}</td><td>${fakeTag}</td></tr>`;
  }).join('');
}
function filterParamTable(){
  const q=document.getElementById('paramSearch').value.toLowerCase();
  const kf=document.getElementById('paramKeyFilter').value;
  const ff=document.getElementById('paramFakeFilter').value;
  renderParamTable(paramData.filter(r=>{
    if(q&&!r[1].toLowerCase().includes(q)&&!r[3].toLowerCase().includes(q))return false;
    if(kf&&r[2]!==kf)return false;
    if(ff==='yes'&&!r[7].includes('是')&&!r[7].includes('极易'))return false;
    if(ff==='no'&&(r[7].includes('是')||r[7].includes('极易')))return false;
    return true;
  }));
}
renderParamTable(paramData);

/* ===== Components Table ===== */
const compData = COMP_DATA_PLACEHOLDER;
function renderCompTable(){
  document.getElementById('compBody').innerHTML=compData.map(r=>{
    const impTag=r[3]==='极高'?'tag-red':r[3]==='高'?'tag-orange':'tag-gray';
    return `<tr><td>${r[0]}</td><td><strong>${r[1]}</strong></td><td>${r[2]}</td><td><span class="tag ${impTag}">${r[3]}</span></td><td style="font-size:0.82rem;">${r[4]}</td><td>${r[5]}</td><td style="font-size:0.82rem;">${r[6]}</td><td style="font-size:0.82rem;">${r[7]}</td></tr>`;
  }).join('');
}
renderCompTable();

/* ===== Competitors Cards ===== */
const competitorData = COMPETITOR_DATA_PLACEHOLDER;
function renderCompetitors(data){
  document.getElementById('compCards').innerHTML=data.map(c=>{
    const refTag=c.ref==='极高'?'tag-green':c.ref==='有条件'?'tag-blue':'tag-red';
    return `<div class="card" data-ref="${c.ref}" data-price="${c.priceRange}">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
        <h3 style="margin:0;">${c.name}</h3><span class="tag ${refTag}">借鉴: ${c.ref}</span>
      </div>
      <p style="font-size:0.85rem;margin:6px 0;color:var(--gray-500);">${c.position} · ${c.price}</p>
      <p style="font-size:0.82rem;"><strong>刀盘/配置：</strong>${c.burr}</p>
      <p style="font-size:0.82rem;"><strong>目标用户：</strong>${c.target}</p>
      <details style="margin:8px 0;"><summary style="font-size:0.85rem;padding:8px 12px;">👍 好评 / 👎 差评 / 💡 借鉴</summary>
        <div class="details-body">
          <p style="font-size:0.82rem;"><strong style="color:var(--green-500);">好评：</strong>${c.pros}</p>
          <p style="font-size:0.82rem;margin-top:6px;"><strong style="color:var(--red-500);">差评：</strong>${c.cons}</p>
          <p style="font-size:0.82rem;margin-top:6px;"><strong style="color:var(--blue-500);">可借鉴：</strong>${c.learn}</p>
          <p style="font-size:0.82rem;margin-top:6px;"><strong style="color:var(--orange-500);">不模仿：</strong>${c.avoid}</p>
          <p style="font-size:0.82rem;margin-top:6px;"><strong>底层逻辑：</strong>${c.logic}</p>
        </div>
      </details>
    </div>`;
  }).join('');
}
function filterCompetitors(){
  const q=document.getElementById('compSearchInput').value.toLowerCase();
  const rf=document.getElementById('compRefFilter').value;
  const pf=document.getElementById('compPriceFilter').value;
  renderCompetitors(competitorData.filter(c=>{
    if(q&&!c.name.toLowerCase().includes(q))return false;
    if(rf==='极高'&&c.ref!=='极高')return false;
    if(rf==='有条件'&&c.ref!=='有条件')return false;
    if(rf==='不建议'&&c.ref!=='不建议')return false;
    if(pf&&c.priceRange!==pf)return false;
    return true;
  }));
}
renderCompetitors(competitorData);

/* ===== Supplier Checklist ===== */
function updateSupplierProgress(){
  const checks=document.querySelectorAll('#supplierChecklist input[type=checkbox]');
  const done=[...checks].filter(c=>c.checked).length;
  document.getElementById('supplierProgressText').textContent=`完成进度: ${done} / ${checks.length}`;
  document.getElementById('supplierProgressFill').style.width=`${(done/checks.length*100).toFixed(0)}%`;
}
function copySupplierQuestions(){
  const items=[
    "1. 刀盘来源: 核心刀盘是自己CNC还是外购？HRC标准？",
    "2. 主轴公差: 径向跳动能否控制在0.02mm以内？",
    "3. 齿轮箱: 全金属还是混用塑料？是否有过载离合？",
    "4. 等离子发生器: 寿命多久？是否经过深烘出油豆验证？",
    "5. 代工经验: 是否有Breville/Delonghi/Fellow等代工经验？",
    "6. 食品认证: 食品接触面是否通过FDA/LFGB，提供SGS/TUV报告？",
    "7. 噪音限值: 大货空转噪音不高于封样3dB？",
    "8. 包装测试: 是否通过ISTA 3A跌落振动测试？",
    "9. 退货责任: 核心零部件批量退货(>3%)如何承担？",
    "10. CNC车间: 是否自主CNC车间？",
    "11. 检测设备: 有声学实验室和三坐标测量仪？",
    "12. 封样验货: 是否接受严格封样和第三方拆机验货？"
  ].join('\n');
  navigator.clipboard.writeText(items).then(()=>alert('供应商提问清单已复制到剪贴板！'));
}

/* ===== Testing Checklist ===== */
function updateTestProgress(){
  const checks=document.querySelectorAll('#testChecklist input[type=checkbox]');
  const done=[...checks].filter(c=>c.checked).length;
  document.getElementById('testProgressText').textContent=`测试完成度: ${done} / ${checks.length}`;
  document.getElementById('testProgressFill').style.width=`${(done/checks.length*100).toFixed(0)}%`;
}

/* ===== Copy Spec ===== */
function copySpec(){
  const rows=document.querySelectorAll('#specBlueprint table tbody tr');
  const text=[...rows].map(r=>{
    const cells=r.querySelectorAll('td');
    return cells[0].textContent.trim()+': '+cells[1].textContent.trim();
  }).join('\n');
  navigator.clipboard.writeText(text).then(()=>alert('推荐配置已复制到剪贴板！'));
}

/* ===== Global Search ===== */
function globalSearchFn(q){
  if(!q){document.querySelectorAll('.search-highlight').forEach(el=>{el.outerHTML=el.textContent;});return;}
  // Simple: scroll to first match
  const all=document.querySelectorAll('section');
  for(const sec of all){
    if(sec.textContent.toLowerCase().includes(q.toLowerCase())){
      sec.scrollIntoView({behavior:'smooth',block:'start'});
      break;
    }
  }
}

/* ===== Raw Report Toggle ===== */
function toggleRawReport(){
  const el=document.getElementById('rawReportContent');
  const btn=document.getElementById('rawToggleBtn');
  if(el.classList.contains('hidden')){el.classList.remove('hidden');btn.textContent='收起原始报告';}
  else{el.classList.add('hidden');btn.textContent='展开原始报告';}
}
</script>
'''
