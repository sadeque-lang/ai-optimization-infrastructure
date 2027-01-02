(() => {
  "use strict";
  const D = window.PORTAL_DATA;
  if (!D) return;
  const $ = (s, root=document) => root.querySelector(s);
  const $$ = (s, root=document) => [...root.querySelectorAll(s)];
  const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const repo = D.repository;
  const safeHref = value => {
    try {
      const url = new URL(String(value ?? "").trim(), location.origin);
      return url.protocol === "https:" || url.protocol === "http:" ? url.href : "#";
    } catch { return "#"; }
  };
  const hrefFor = path => /^https?:\/\//i.test(String(path ?? ""))
    ? safeHref(path)
    : safeHref(repo + "/blob/main/" + String(path ?? "").trim().replace(/^\//,""));
  const externalAttrs = 'target="_blank" rel="noopener noreferrer"';
  const empty = (message) => '<div class="empty-state">'+esc(message)+'</div>';

  // Status overview
  $("#statusGrid").innerHTML = D.statuses.map(s => '<article class="status-item"><small>'+esc(s.label)+'</small><b class="status-value '+esc(s.tone)+'">'+esc(s.value)+'</b><p>'+esc(s.detail)+'</p></article>').join("");

  // Architecture layer selector
  const layerList = $("#layerList");
  function showLayer(i) {
    const layer = D.layers[i];
    $$(".layer-button", layerList).forEach((b,n)=>{b.classList.toggle("active",n===i);b.setAttribute("aria-selected",String(n===i))});
    $("#layerTag").textContent = "LAYER " + layer.n + " · " + layer.tag;
    $("#layerNum").textContent = layer.n + " / 06";
    $("#layerGlyph").textContent = ["◉","⌕","⌘","⚙","✳","✓"][i];
    $("#layerName").textContent = layer.name;
    $("#layerPurpose").textContent = layer.purpose;
    $("#layerHow").textContent = layer.how;
    $("#layerGate").textContent = layer.gate;
    $("#layerTools").innerHTML = layer.tools.map(t=>"<span>"+esc(t)+"</span>").join("");
  }
  layerList.innerHTML = D.layers.map((l,i)=>'<button class="layer-button '+(i===0?"active":"")+'" type="button" role="tab" aria-selected="'+(i===0)+'" data-index="'+i+'"><span class="layer-number">'+esc(l.n)+'</span><span><b>'+esc(l.name)+'</b><small>'+esc(l.tag)+'</small></span><span class="arrow">↗</span></button>').join("");
  $$(".layer-button",layerList).forEach(b=>b.addEventListener("click",()=>showLayer(Number(b.dataset.index))));
  showLayer(0);

  // Workflows and their inspectable steps
  const workflowGrid = $("#workflowGrid");
  function renderWorkflows(filter="All") {
    const items = D.workflows.filter(w=>filter==="All"||w.topic===filter);
    workflowGrid.innerHTML = items.map(w=>'<article class="workflow-card" data-id="'+esc(w.id)+'"><button class="workflow-toggle" type="button" aria-expanded="false"><span><span class="workflow-title">'+esc(w.title)+'</span><span class="workflow-meta">'+esc(w.topic.toUpperCase())+' · '+esc(w.trigger)+'</span></span><span class="workflow-state">'+esc(w.state)+'</span></button><div class="workflow-body"><p><b>Execution sequence</b></p><ol>'+w.steps.map(s=>'<li>'+esc(s)+'</li>').join("")+'</ol><div class="workflow-output"><b>OUTPUTS</b>'+esc(w.outputs)+'</div><div class="workflow-gate"><b>ACCEPTANCE GATE · </b>'+esc(w.gate)+'</div><div class="workflow-links">'+w.links.map(p=>'<a href="'+esc(hrefFor(p))+'" '+externalAttrs+'>'+esc(p.trim().split("/").pop())+' ↗</a>').join("")+'</div></div></article>').join("") || empty("No workflows match this filter.");
    $$(".workflow-toggle",workflowGrid).forEach(btn=>btn.addEventListener("click",()=>{const card=btn.closest(".workflow-card");const open=card.classList.toggle("open");btn.setAttribute("aria-expanded",String(open))}));
  }
  renderWorkflows();
  $$("#workflowFilters button").forEach(btn=>btn.addEventListener("click",()=>{$$("#workflowFilters button").forEach(b=>{b.classList.toggle("selected",b===btn);b.setAttribute("aria-pressed",String(b===btn))});renderWorkflows(btn.dataset.filter)}));

  // Native ChatGPT/Codex subagent role guide
  const subagentGrid = $("#subagentGrid");
  if (subagentGrid && D.subagentGuide) {
    subagentGrid.innerHTML = D.subagentGuide.roles.map(role =>
      '<article class="workflow-card"><div class="workflow-toggle"><span><span class="workflow-title">'+esc(role.name)+'</span><span class="workflow-meta">'+esc(role.kind)+'</span></span><span class="workflow-state">PROJECT ROLE</span></div><div class="workflow-body" style="display:block"><p>'+esc(role.task)+'</p><div class="workflow-links"><a href="'+esc(hrefFor(role.file))+'" '+externalAttrs+'>'+esc(role.file)+' ↗</a></div></div></article>'
    ).join("") + D.subagentGuide.rules.map(rule =>
      '<article class="workflow-card"><div class="workflow-body" style="display:block"><p>'+esc(rule)+'</p></div></article>'
    ).join("");
  }

  // Deployment plans
  $("#deploymentGrid").innerHTML = D.deployments.map(d=>'<article class="deployment-card"><div class="deployment-top"><span class="deployment-target">'+esc(d.target)+'</span><span class="deployment-status">'+esc(d.status)+'</span></div><h3>'+esc(d.name)+'</h3><ol>'+d.plan.map(x=>'<li>'+esc(x)+'</li>').join("")+'</ol><div class="deployment-rollback"><b>ROLLBACK / RECOVERY</b>'+esc(d.rollback)+'</div><a class="deployment-link" href="'+esc(hrefFor(d.link))+'" '+externalAttrs+'>Open deployment guide ↗</a></article>').join("");

  // Curated question/answer search; no model/API call is made.
  const askInput=$("#askInput"), answerArea=$("#answerArea");
  function tokenise(s){return String(s).toLowerCase().replace(/[^a-z0-9+#.\s-]/g," ").split(/\s+/).filter(x=>x.length>2)}
  function answerQuery(q) {
    const query=q.trim();
    if(!query){answerArea.innerHTML='<div class="answer-empty"><span>↳</span><div><b>Ask a project question</b><p>Try a suggested query or type your own. Search runs locally against this curated knowledge base.</p></div></div>';return}
    const terms=[...new Set(tokenise(query))];
    const ranked=D.questions.map(item=>{
      const hay=(item.q+" "+item.tags.join(" ")+" "+item.answer).toLowerCase();
      let score=0;terms.forEach(t=>{if(item.q.toLowerCase().includes(t))score+=5;if(item.tags.some(tag=>tag.toLowerCase().includes(t)))score+=4;if(hay.includes(t))score+=1});
      if(item.q.toLowerCase()===query.toLowerCase())score+=12;
      return {item,score};
    }).sort((a,b)=>b.score-a.score);
    const best=ranked[0];
    if(best && best.score>=3){
      const item=best.item;
      answerArea.innerHTML='<article class="answer-card"><span class="answer-label">CURATED PROJECT ANSWER · MATCHED TOPIC</span><h3>'+esc(item.q)+'</h3><p>'+esc(item.answer)+'</p><div class="answer-links">'+item.links.map(p=>'<a href="'+esc(hrefFor(p))+'" '+externalAttrs+'>'+esc(p.trim().split("/").pop())+' ↗</a>').join("")+'</div></article><p class="answer-suggestions">For exact current status, open the linked GitHub run or commit. This is a static, reviewed answer set — not a live LLM response.</p>';
    } else {
      const resourceHits=D.resources.map(r=>({r,score:terms.reduce((n,t)=>n+((r.title+" "+r.topic+" "+r.summary).toLowerCase().includes(t)?1:0),0)})).filter(x=>x.score>0).sort((a,b)=>b.score-a.score).slice(0,3);
      const docHits=D.docs.flatMap(g=>g.items.map(([name,path])=>({name,path,score:terms.reduce((n,t)=>n+((name+" "+path).toLowerCase().includes(t)?1:0),0)}))).filter(x=>x.score>0).sort((a,b)=>b.score-a.score).slice(0,4);
      answerArea.innerHTML='<div class="answer-card"><span class="answer-label">NO EXACT CURATED ANSWER</span><h3>Related project material</h3><p>The local answer set did not find a strong match. These resources may help; broaden the query or open the documentation index.</p><div class="answer-links">'+resourceHits.map(x=>'<a href="'+esc(x.r.url)+'" '+externalAttrs+'>'+esc(x.r.title)+' ↗</a>').join("")+docHits.map(x=>'<a href="'+esc(hrefFor(x.path))+'" '+externalAttrs+'>'+esc(x.name)+' ↗</a>').join("")+'<a href="'+esc(repo+'/blob/main/docs/README.md')+'" '+externalAttrs+'>Documentation index ↗</a></div></div>';
    }
  }
  askInput.addEventListener("input",()=>answerQuery(askInput.value));
  $("#askClear").addEventListener("click",()=>{askInput.value="";answerQuery("");askInput.focus()});
  $$("#queryChips button").forEach(btn=>btn.addEventListener("click",()=>{askInput.value=btn.dataset.query;answerQuery(askInput.value);askInput.focus()}));

  // Research library filtering
  let typeFilter="All",topicFilter="All";
  const resourceSearch=$("#resourceSearch");
  function renderResources(){
    const q=resourceSearch.value.trim().toLowerCase();
    const items=D.resources.filter(r=>(typeFilter==="All"||r.type===typeFilter)&&(topicFilter==="All"||r.topic===topicFilter)&&(!q||(r.title+" "+r.publisher+" "+r.topic+" "+r.summary+" "+r.caveat).toLowerCase().includes(q)));
    $("#allCount").textContent=D.resources.length;
    $("#resourceGrid").innerHTML=items.map(r=>'<article class="resource-card"><div class="resource-top"><small>'+esc(r.topic.toUpperCase())+'</small><small class="resource-type">'+esc(r.type.toUpperCase())+'</small></div><h3>'+esc(r.title)+'</h3><span class="resource-publisher">'+esc(r.publisher)+' · '+esc(r.date)+'</span><p>'+esc(r.summary)+'</p><p class="resource-caveat">SOURCE NOTE · '+esc(r.caveat)+'</p><a class="resource-open" href="'+esc(safeHref(r.url))+'" '+externalAttrs+'>OPEN SOURCE ↗</a></article>').join("")||empty("No resources match these filters. Try another topic or clear the search.");
  }
  $$("#resourceFilters button").forEach(btn=>btn.addEventListener("click",()=>{typeFilter=btn.dataset.type;$$("#resourceFilters button").forEach(b=>{b.classList.toggle("selected",b===btn);b.setAttribute("aria-pressed",String(b===btn))});renderResources()}));
  $$("#topicFilters button").forEach(btn=>btn.addEventListener("click",()=>{topicFilter=btn.dataset.topic;$$("#topicFilters button").forEach(b=>{b.classList.toggle("selected",b===btn);b.setAttribute("aria-pressed",String(b===btn))});renderResources()}));
  resourceSearch.addEventListener("input",renderResources);
  renderResources();

  // Development log
  $("#changelog").innerHTML=D.changelog.map(x=>'<article class="log-row"><div><span class="log-date">'+esc(x.date)+'</span><h3>'+esc(x.title)+'</h3><p>'+esc(x.summary)+'</p></div><a class="log-pr" href="'+esc(safeHref(x.url))+'" '+externalAttrs+'>PR '+esc(x.pr)+' ↗</a><a class="log-ci" href="https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/'+esc(x.check)+'" '+externalAttrs+'>'+esc(x.check)+' ↗</a></article>').join("");

  // Canonical docs index with client-side filtering
  const docsGrid=$("#docsGrid"), docsSearch=$("#docsSearch");
  function renderDocs(){
    const q=docsSearch.value.trim().toLowerCase();let count=0;
    docsGrid.innerHTML=D.docs.map(group=>{
      const items=group.items.filter(([name,path])=>!q||(name+" "+path+" "+group.group).toLowerCase().includes(q));
      count+=items.length;
      return items.length?'<section class="docs-group"><h3>'+esc(group.group.toUpperCase())+'</h3>'+items.map(([name,path])=>'<a class="doc-link" href="'+esc(hrefFor(path))+'" '+externalAttrs+'><span>'+esc(name)+'</span><span>↗</span></a>').join("")+'</section>':"";
    }).join("")||empty("No documents match this search.");
    $("#docsCount").textContent=count+" DOCUMENTS";
  }
  docsSearch.addEventListener("input",renderDocs);renderDocs();

  // Responsive navigation
  const toggle=$("#mobileToggle"),nav=$("#mobileNav");
  toggle.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.setAttribute("aria-label",open?"Close menu":"Open menu");toggle.textContent=open?"×":"☰"});
  function closeMobileNav(){nav.classList.remove("open");toggle.setAttribute("aria-expanded","false");toggle.setAttribute("aria-label","Open menu");toggle.textContent="☰";}
  $$("a",nav).forEach(a=>a.addEventListener("click",closeMobileNav));
  document.addEventListener("keydown",event=>{if(event.key==="Escape")closeMobileNav();});
  const sectionLinks=$$(".nav a, .mobile-nav a");
  const observedSections=sectionLinks.map(link=>link.getAttribute("href")).filter(href=>href && href.startsWith("#")).map(href=>$(href)).filter(Boolean);
  if("IntersectionObserver" in window){
    const observer=new IntersectionObserver(entries=>{
      const visible=entries.filter(entry=>entry.isIntersecting).sort((a,b)=>b.intersectionRatio-a.intersectionRatio)[0];
      if(!visible)return;
      sectionLinks.forEach(link=>{
        if(link.getAttribute("href")==="#"+visible.target.id)link.setAttribute("aria-current","location");
        else link.removeAttribute("aria-current");
      });
    },{rootMargin:"-18% 0px -68% 0px",threshold:[0,.2,.5]});
    [...new Set(observedSections)].forEach(section=>observer.observe(section));
  }
  $("#queryCount").textContent=D.questions.length+" CURATED ANSWERS";
})();