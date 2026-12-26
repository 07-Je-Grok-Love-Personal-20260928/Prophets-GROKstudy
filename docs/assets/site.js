(function(){
var d=document,h=d.documentElement,LS=window.localStorage;
function g(k){try{return LS.getItem(k)}catch(e){return null}}function s(k,v){try{LS.setItem(k,v)}catch(e){}}
var VV=(d.currentScript&&d.currentScript.src.split('?v=')[1])||'';
var wide=function(){return window.matchMedia('(min-width:1100px)').matches};
// ===== v3 目录：三级树 · 折叠 · 分级展开 · 拖宽 · 滚动高亮 =====
var toc=d.getElementById('toc'),bd=toc&&toc.querySelector('.toc-bd'),tb=d.getElementById('tocBtn');
function closeDrawer(){h.classList.remove('toc-open')}
if(tb)tb.addEventListener('click',function(){if(wide()){h.classList.toggle('toc-off');s('prophets.toc',h.classList.contains('toc-off')?'off':'on')}else h.classList.toggle('toc-open')});
var sc=d.querySelector('.scrim');if(sc)sc.addEventListener('click',closeDrawer);
d.addEventListener('keydown',function(e){if(e.key==='Escape')closeDrawer()});
function lvOf(li){var m=/lv(\d)/.exec(li.className);return m?+m[1]:1}
function setOpen(li,o){li.classList.toggle('closed',!o);var b=li.firstChild&&li.firstChild.firstChild;if(b&&b.classList.contains('tg'))b.setAttribute('aria-expanded',o)}
function expandTo(n){toc.querySelectorAll('.tree li.has').forEach(function(li){setOpen(li,lvOf(li)<n)})}
if(toc){
 toc.addEventListener('click',function(e){var t=e.target;
  var tab=t.closest('[role=tab][data-tt]');if(tab){var k=tab.getAttribute('data-tt');toc.querySelectorAll('[role=tab]').forEach(function(x){x.setAttribute('aria-selected',x===tab)});toc.querySelectorAll('.toc-pane').forEach(function(p){p.classList.toggle('on',p.getAttribute('data-tt')===k)});return}
  var tg=t.closest('.tg');if(tg){var li=tg.closest('li');setOpen(li,li.classList.contains('closed'));return}
  var lv=t.closest('.lvb [data-lv]');if(lv){expandTo(+lv.getAttribute('data-lv'));return}
  if(t.closest('#tocAll')){var any=toc.querySelector('.tree li.has.closed');toc.querySelectorAll('.tree li.has').forEach(function(li){setOpen(li,!!any)});return}
  if(t.closest('#tocWrap')){var nw=!h.classList.contains('toc-nw');h.classList.toggle('toc-nw',nw);s('prophets.tocnw',nw?'1':'0');t.closest('#tocWrap').setAttribute('aria-pressed',nw);return}
  if(t.closest('.tree a,.site a')&&!wide())closeDrawer()});
 var tw=d.getElementById('tocWrap');if(tw)tw.setAttribute('aria-pressed',h.classList.contains('toc-nw'));
 var ti=d.getElementById('tocQ');if(ti)ti.addEventListener('input',function(){var q=ti.value.trim();toc.querySelectorAll('.tree li').forEach(function(li){li.style.display=!q||li.textContent.indexOf(q)>=0?'':'none';if(q&&li.classList.contains('has'))setOpen(li,true)})});
 // 拖宽：鼠标 / 触控 / 触笔（Pointer Events），宽度存 localStorage
 var rs=toc.querySelector('.toc-rs'),drag=null,raf=0,nx=0;
 function lim(){return wide()?[200,Math.max(240,Math.min(760,innerWidth-480))]:[220,Math.max(240,innerWidth-24)]}
 function key(){return wide()?['--tocw','prophets.tocw']:['--tocm','prophets.tocwm']}
 function setW(w,save){var L=lim(),k=key();w=Math.round(Math.max(L[0],Math.min(L[1],w)));h.style.setProperty(k[0],w+'px');rs.setAttribute('aria-valuenow',w);rs.setAttribute('aria-valuemin',L[0]);rs.setAttribute('aria-valuemax',L[1]);if(save)s(k[1],w);return w}
 if(rs){
  /* v4：触控命中调整可能把手指判给整个目录，所以在目录上监听，并把右缘 28px 视为拖动区 */
  toc.addEventListener('pointerdown',function(e){if(e.button>0)return;var r=toc.getBoundingClientRect(),dx=r.right-e.clientX;if(!(e.target.closest&&e.target.closest('.toc-rs'))&&!(e.pointerType!=='mouse'&&dx<28&&dx>-6&&!(e.target.closest&&e.target.closest('a,button,input,summary'))))return;e.preventDefault();try{toc.setPointerCapture(e.pointerId)}catch(x){}drag={x:e.clientX,w:r.width};nx=e.clientX;h.classList.add('toc-drag')});
  toc.addEventListener('pointermove',function(e){if(!drag)return;nx=e.clientX;if(!raf)raf=requestAnimationFrame(function(){raf=0;if(drag)drag.cur=setW(drag.w+nx-drag.x)})});
  function end(){if(!drag)return;setW(drag.cur||drag.w,true);drag=null;h.classList.remove('toc-drag')}
  toc.addEventListener('pointerup',end);toc.addEventListener('pointercancel',end);toc.addEventListener('lostpointercapture',end);
  rs.addEventListener('dblclick',function(){var k=key();h.style.removeProperty(k[0]);try{LS.removeItem(k[1])}catch(x){}});
  rs.addEventListener('keydown',function(e){var w=toc.getBoundingClientRect().width,L=lim(),n=null;if(e.key==='ArrowLeft')n=w-24;else if(e.key==='ArrowRight')n=w+24;else if(e.key==='Home')n=L[0];else if(e.key==='End')n=L[1];if(n!==null){e.preventDefault();setW(n,true)}});
  window.ProphetsToc={setW:setW,lim:lim};
 }
}
// theme
var th=d.getElementById('thBtn');if(th)th.addEventListener('click',function(){var n=h.getAttribute('data-theme')==='paper'?'night':'paper';h.classList.add('notr');h.setAttribute('data-theme',n);s('prophets.theme',n);var mt=d.querySelector('meta[name=theme-color]');if(mt)mt.content=n==='paper'?'#f7f1e4':'#0c1024';requestAnimationFrame(function(){requestAnimationFrame(function(){h.classList.remove('notr')})})});
// 阅读进度：优先用 CSS 滚动驱动动画（合成线程，零 JS）；不支持时才用 rAF 节流
var pr=d.querySelector('.prog');
if(pr&&!(window.CSS&&CSS.supports&&CSS.supports('animation-timeline:scroll()'))){var tick=false;window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){var m=h.scrollHeight-h.clientHeight;pr.style.transform='scaleX('+(m>0?h.scrollTop/m:0)+')';tick=false})},{passive:true})}
// 滚动高亮（IntersectionObserver，无 scroll 监听）：当前小节 + 祖先路径，自动展开
var links={};if(toc)toc.querySelectorAll('.tree a').forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
var curA=null,vis=new Map(),pend=0;
function mark(a){if(a===curA)return;if(curA){curA.classList.remove('on');toc.querySelectorAll('.tree a.path').forEach(function(x){x.classList.remove('path')})}curA=a;a.classList.add('on');
 var li=a.closest('li'),p=li&&li.parentElement.closest('li');while(p){setOpen(p,true);var pa=p.querySelector('a');if(pa)pa.classList.add('path');p=p.parentElement.closest('li')}
 if(li&&li.classList.contains('has')&&lvOf(li)<3)setOpen(li,true);
 if(bd&&(wide()?!h.classList.contains('toc-off'):h.classList.contains('toc-open'))){var r=a.getBoundingClientRect(),b=bd.getBoundingClientRect();if(r.top<b.top+40||r.bottom>b.bottom-40)bd.scrollTop+=r.top-b.top-b.height/3}}
function spyInit(){if(!('IntersectionObserver' in window&&toc))return;
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)vis.set(e.target,1);else vis.delete(e.target)});
  if(pend)return;pend=requestAnimationFrame(function(){pend=0;var best=null;vis.forEach(function(_,el){if(!best||(best.compareDocumentPosition(el)&Node.DOCUMENT_POSITION_PRECEDING))best=el});if(best&&links[best.id])mark(links[best.id])})},{rootMargin:'-64px 0px -62% 0px'});
 d.querySelectorAll('main [data-no]').forEach(function(x){if(links[x.id])io.observe(x)});
}
if('requestIdleCallback' in window)requestIdleCallback(spyInit,{timeout:300});else setTimeout(spyInit,1);

// 其余交互延后到空闲时初始化（不占首屏主线程）
function lateInit(){
// story stepper
d.querySelectorAll('.story').forEach(function(st){var ss=st.querySelectorAll('.st'),ds=st.querySelectorAll('.dot'),i=0,tm=null;
 function go(n){i=(n+ss.length)%ss.length;ss.forEach(function(x,j){x.classList.toggle('on',j===i)});ds.forEach(function(x,j){x.classList.toggle('on',j===i)})}
 ds.forEach(function(b,j){b.addEventListener('click',function(){stop();go(j)})});
 var pv=st.querySelector('[data-a=p]'),nx=st.querySelector('[data-a=n]'),pl=st.querySelector('[data-a=play]');
 function stop(){if(tm){clearInterval(tm);tm=null;if(pl)pl.textContent='▶ 自动播放'}}
 if(pv)pv.addEventListener('click',function(){stop();go(i-1)});if(nx)nx.addEventListener('click',function(){stop();go(i+1)});
 if(pl)pl.addEventListener('click',function(){if(tm){stop();return}pl.textContent='⏸ 暂停';tm=setInterval(function(){go(i+1)},4200)});go(0)});
// flip cards
d.querySelectorAll('.flip').forEach(function(f){f.setAttribute('tabindex','0');function t(){f.classList.toggle('on')}f.addEventListener('click',t);f.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});
var fa=d.getElementById('flipAll');if(fa)fa.addEventListener('click',function(){var fs=d.querySelectorAll('.flip'),any=d.querySelectorAll('.flip.on').length;fs.forEach(function(f){f.classList.toggle('on',!any)})});
// quiz
d.querySelectorAll('.quiz').forEach(function(q){var tot=q.querySelectorAll('.qq').length,ok=0,sc=q.querySelector('.score');
 q.querySelectorAll('.qq').forEach(function(x){x.querySelectorAll('button.o').forEach(function(b){b.addEventListener('click',function(){if(x.classList.contains('done'))return;x.classList.add('done');
  if(b.hasAttribute('data-ok')){b.classList.add('ok');ok++}else{b.classList.add('no');var r=x.querySelector('[data-ok]');if(r)r.classList.add('ok')}
  if(sc)sc.textContent='得分 '+ok+' / '+tot})})});
 var rs=q.querySelector('[data-a=reset]');if(rs)rs.addEventListener('click',function(){ok=0;q.querySelectorAll('.qq').forEach(function(x){x.classList.remove('done');x.querySelectorAll('.o').forEach(function(b){b.classList.remove('ok','no')})});if(sc)sc.textContent='得分 0 / '+tot})});
// recite mode
d.querySelectorAll('[data-recite]').forEach(function(b){var c=d.getElementById(b.getAttribute('data-recite'));b.addEventListener('click',function(){c.classList.toggle('recite');c.querySelectorAll('.ln').forEach(function(l){l.classList.remove('show')});b.textContent=c.classList.contains('recite')?'👁️ 显示全文':'🙈 背诵模式（遮盖）'})});
d.querySelectorAll('.creed').forEach(function(c){c.addEventListener('click',function(e){var l=e.target.closest('.ln');if(l&&c.classList.contains('recite'))l.classList.toggle('show')})});
d.querySelectorAll('[data-big]').forEach(function(b){var c=d.getElementById(b.getAttribute('data-big'));b.addEventListener('click',function(){var f=parseFloat(getComputedStyle(c).fontSize);c.style.fontSize=(f*(b.getAttribute('data-d')==='+'?1.1:0.9))+'px'})});
var top=d.getElementById('toTop');if(top)top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
// ===== v2 =====
var RM=window.matchMedia('(prefers-reduced-motion:reduce)').matches,V=(d.currentScript&&d.currentScript.src.split('?v=')[1])||'';
// 图片断网重试一次
d.querySelectorAll('img').forEach(function(im){im.addEventListener('error',function(){if(im.dataset.retry)return;im.dataset.retry=1;setTimeout(function(){im.src=im.src.split('&r=')[0]+(im.src.indexOf('?')>0?'&':'?')+'r='+Date.now()},1500)})});
// 地图：讲解图 / 地形图 / 实时地图
var lmLoading=null;function loadLM(){if(window.ProphetsLiveMap)return Promise.resolve();if(lmLoading)return lmLoading;lmLoading=new Promise(function(res,rej){var s=d.createElement('script');s.src='assets/livemap.js?v='+V;s.onload=res;s.onerror=function(){lmLoading=null;rej()};d.head.appendChild(s)});return lmLoading}
d.querySelectorAll('.gmap').forEach(function(m){var z=1,li=m.querySelectorAll('.gm-leg li'),tabs=m.querySelectorAll('.mx-tabs [role=tab]'),panes=m.querySelectorAll('.mx-pane'),cur='c';
 function act(){return m.querySelector('.mx-pane.on')||m}
 function sw(p){cur=p;tabs.forEach(function(t){t.setAttribute('aria-selected',t.getAttribute('data-p')===p)});panes.forEach(function(x){x.classList.toggle('on',x.getAttribute('data-p')===p)});m.setAttribute('data-p',p);
  var pn=act();pn.querySelectorAll('img[data-src]').forEach(function(im){im.src=im.getAttribute('data-src');im.removeAttribute('data-src')});
  if(p==='l'){var st=pn.querySelector('.lm-st');if(st)st.textContent='⏳ 正在载入地图引擎…';loadLM().then(function(){var a=window.ProphetsLiveMap.init(m);if(a.dead)a.retry();a.resize()},function(){if(st)st.textContent='⚠️ 地图脚本加载失败，已切回本地讲解图';sw('c')})}}
 m._switch=sw;tabs.forEach(function(t){t.addEventListener('click',function(){sw(t.getAttribute('data-p'))})});
 m.querySelectorAll('.gm-z button').forEach(function(b){b.addEventListener('click',function(){var k=+b.getAttribute('data-z');z=k===0?1:Math.max(1,Math.min(3,z+k*.5));
  if(cur==='l'&&m._lm&&m._lm.map){k===0?m._lm.map.fitBounds([[JSON.parse(m.getAttribute('data-map')).b[2],JSON.parse(m.getAttribute('data-map')).b[0]],[JSON.parse(m.getAttribute('data-map')).b[3],JSON.parse(m.getAttribute('data-map')).b[1]]]):m._lm.map.setZoom(m._lm.map.getZoom()+k);return}
  m.querySelectorAll('.gm-in').forEach(function(inn){inn.style.width=(z*100)+'%'})})});
 function on(i,scroll){var hs=m.querySelectorAll('.hs');hs.forEach(function(x,j){x.classList.toggle('on',j==i)});li.forEach(function(x,j){x.classList.toggle('on',j==i)});
  if(cur==='l'&&m._lm){m._lm.fly(+i);return}
  if(scroll==='map'&&cur==='t'&&hs[i]){var v=act().querySelector('.gm-view'),r=hs[i];v.scrollTo({left:r.offsetLeft-v.clientWidth/2,top:r.offsetTop-v.clientHeight/2,behavior:RM?'auto':'smooth'})}
  if(scroll==='leg'&&li[i]){var p=li[i].parentElement;if(p.scrollHeight>p.clientHeight)p.scrollTop=li[i].offsetTop-p.offsetTop-40}}
 m.addEventListener('click',function(e){var b=e.target.closest('.hs');if(b)on(b.getAttribute('data-i'),'leg')});
 li.forEach(function(x){function f(){on(x.getAttribute('data-i'),'map')}x.addEventListener('click',f);x.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}})})});
// 视频：点击才加载（YouTube 无 Cookie 域名；备用 MP4 直链）
d.querySelectorAll('.vid').forEach(function(v){var box=v.querySelector('.vbox');
 function put(html){box.innerHTML=html;v.classList.add('playing')}
 v.querySelector('[data-a=yt]').addEventListener('click',function(){put('<iframe src="https://www.youtube-nocookie.com/embed/'+v.getAttribute('data-yt')+'?autoplay=1&rel=0&cc_lang_pref=zh-Hans" title="'+(v.getAttribute('data-t')||'视频')+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe>')});
 var mp=v.querySelector('[data-a=mp4]');if(mp)mp.addEventListener('click',function(){put('<video controls autoplay playsinline preload="metadata" src="'+v.getAttribute('data-mp4')+'"></video>')})});
// 标记系统：图例开关、彩色/简洁、遮盖重点（背诵）
function setMode(k,on){h.classList.toggle(k,on);s('prophets.'+k,on?'1':'0');d.querySelectorAll('[data-mode="'+k+'"]').forEach(function(b){b.setAttribute('aria-pressed',on)})}
['plain','cloze'].forEach(function(k){if(g('prophets.'+k)==='1')setMode(k,true)});
d.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-mode');setMode(k,!h.classList.contains(k));if(k==='cloze')d.querySelectorAll('.k.show,.cv.show,.xr.show').forEach(function(x){x.classList.remove('show')})})});
d.addEventListener('click',function(e){if(!h.classList.contains('cloze'))return;var t=e.target.closest('main .k,main .xr,main .cv');if(t&&!t.closest('a,button')){t.classList.toggle('show')}});
// 预取：悬停/触摸站内链接时预取下一页（不支持 Speculation Rules 的浏览器）
if(!(HTMLScriptElement.supports&&HTMLScriptElement.supports('speculationrules'))){var pf={};function pre(a){var u=a.getAttribute('href');if(!u||pf[u]||/^(https?:|#|mailto:)/.test(u))return;pf[u]=1;var l=d.createElement('link');l.rel='prefetch';l.href=u;d.head.appendChild(l)}
 d.addEventListener('pointerover',function(e){var a=e.target.closest&&e.target.closest('a[href$=".html"]');if(a)pre(a)},{passive:true});d.addEventListener('touchstart',function(e){var a=e.target.closest&&e.target.closest('a[href$=".html"]');if(a)pre(a)},{passive:true})}
}
if('requestIdleCallback' in window)requestIdleCallback(lateInit,{timeout:700});else setTimeout(lateInit,30);
// 离线缓存（Service Worker：同源页面与资源）
if('serviceWorker' in navigator&&location.protocol.indexOf('http')===0){window.addEventListener('load',function(){navigator.serviceWorker.register('sw.js?v='+VV).catch(function(){})})}
})();
/* v5 图标记忆地图：五种模式切换 · 滑动指示条 · 进入视口错落进场（只动 transform/opacity） */
(function(){
var maps=document.querySelectorAll('[data-mmx]');if(!maps.length)return;
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function ind(m){var on=m.querySelector('.mmx-tab.on'),i=m.querySelector('.mmx-ind');if(!on||!i)return;
  i.style.setProperty('--x',on.offsetLeft+'px');i.style.setProperty('--y',on.offsetTop+'px');i.style.setProperty('--h',on.offsetHeight+'px');i.style.setProperty('--s',(on.offsetWidth/100).toFixed(3))}
function play(p){if(RM||!p)return;p.classList.remove('play');void p.offsetWidth;p.classList.add('play');clearTimeout(p._t);p._t=setTimeout(function(){p.classList.remove('play')},1400)}
function show(m,k,anim){var tabs=m.querySelectorAll('.mmx-tab'),ps=m.querySelectorAll('.mmx-pane'),cur=null;
  tabs.forEach(function(t){var on=t.dataset.p===k;t.classList.toggle('on',on);t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1});
  ps.forEach(function(p){var on=p.dataset.p===k;if(on){p.hidden=false;cur=p}else p.hidden=true});
  ind(m);if(anim)play(cur)}
maps.forEach(function(m){m.querySelector('.mmx-tabs').addEventListener('click',function(e){var t=e.target.closest('.mmx-tab');if(!t)return;show(m,t.dataset.p,true)});
  m.querySelector('.mmx-tabs').addEventListener('keydown',function(e){if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;var ts=[].slice.call(m.querySelectorAll('.mmx-tab')),i=ts.indexOf(document.activeElement);if(i<0)return;
    var n=ts[(i+(e.key==='ArrowRight'?1:ts.length-1))%ts.length];n.focus();show(m,n.dataset.p,true);e.preventDefault()});
  m.querySelectorAll('.mmx-tab').forEach(function(t){t.tabIndex=t.classList.contains('on')?0:-1})});
function idle(f){(window.requestIdleCallback||function(c){setTimeout(c,60)})(f)}
idle(function(){maps.forEach(ind)});
var rz=0;addEventListener('resize',function(){cancelAnimationFrame(rz);rz=requestAnimationFrame(function(){maps.forEach(ind)})},{passive:true});
if('IntersectionObserver' in window&&!RM){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);ind(e.target);play(e.target.querySelector('.mmx-pane:not([hidden])'))}})},{rootMargin:'0px 0px -10% 0px'});
  maps.forEach(function(m){io.observe(m)})}
})();

/* v6 site-wide search, hash details auto-open & 关键词谱 tooltip */
(function(){
  function openTarget(id){
    if(!id) return;
    var el=document.getElementById(id);
    if(!el) return;
    var pr=el.parentElement;
    while(pr){if(pr.tagName==='DETAILS')pr.open=true;pr=pr.parentElement}
    el.scrollIntoView({behavior:'smooth',block:'center'});
    el.classList.remove('ch-hi');void el.offsetWidth;el.classList.add('ch-hi');
  }
  if(location.hash&&location.hash.length>1){setTimeout(function(){openTarget(decodeURIComponent(location.hash.slice(1)))},120)}
  window.addEventListener('hashchange',function(){if(location.hash.length>1)openTarget(decodeURIComponent(location.hash.slice(1)))});

  document.addEventListener('pointerover',function(e){
    var cell=e.target.closest('.mmx-cells i[data-ht]');if(!cell)return;
    var h=cell.closest('.mmx-heat'),tip=h&&h.querySelector('.mmx-htip');
    if(tip) tip.textContent=cell.dataset.ht;
  });
  document.addEventListener('click',function(e){
    var cell=e.target.closest('.mmx-cells i[data-ht]');if(!cell)return;
    var h=cell.closest('.mmx-heat'),tip=h&&h.querySelector('.mmx-htip');
    if(tip) tip.textContent=cell.dataset.ht;
  });

  var btn=document.getElementById('sbtn'),mod=document.getElementById('smod'),
      inp=document.getElementById('sinp'),res=document.getElementById('sres'),cls=document.getElementById('scls');
  if(!btn||!mod||!inp||!res) return;
  var idx=null,loading=false;
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(m){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]})}
  function loadIdx(cb){
    if(idx){cb(idx);return}
    if(loading) return;
    loading=true;res.innerHTML='<p class="sm">正在加载全站索引…</p>';
    fetch('assets/data/search.json').then(function(r){return r.json()}).then(function(d){idx=d;loading=false;cb(idx)}).catch(function(){loading=false;res.innerHTML='<p class="sm">索引加载失败。</p>'});
  }
  function render(q){
    var norm=function(x){return String(x||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()}; q=norm((q||'').trim());
    if(!q){res.innerHTML='<p class="sm">输入关键词搜索全站 17 页、250 章逐章导读与 16 个希伯来/亚兰文关键词（如：受苦仆人、新约、hesed、以西结新殿、巴比伦）。</p>';return}
    var ts=q.split(/\s+/).filter(Boolean),hits=[];
    for(var i=0;i<idx.length;i++){
      var it=idx[i],hay=norm(it.t+' '+it.p+' '+(it.s||'')+' '+it.k),ok=true;
      for(var j=0;j<ts.length;j++){if(hay.indexOf(ts[j])<0){ok=false;break}}
      if(ok){hits.push(it);if(hits.length>=36)break}
    }
    if(!hits.length){res.innerHTML='<p class="sm">未找到与“'+esc(q)+'”相关的条目，试试更简短的关键词。</p>';return}
    res.innerHTML=hits.map(function(it){
      return '<a class="sr-i" href="'+esc(it.u)+'"><span class="sr-k">'+esc(it.k)+'</span><b>'+esc(it.t)+'</b><small>'+esc(it.p)+(it.s?' · '+esc(it.s):'')+'</small></a>';
    }).join('');
  }
  function open(){mod.hidden=false;inp.focus();inp.select();loadIdx(function(){render(inp.value)})}
  function close(){mod.hidden=true}
  btn.addEventListener('click',open);
  if(cls) cls.addEventListener('click',close);
  mod.addEventListener('click',function(e){if(e.target===mod)close();if(e.target.closest('.sr-i'))close()});
  inp.addEventListener('input',function(){if(idx)render(inp.value);else loadIdx(function(){render(inp.value)})});
  document.addEventListener('keydown',function(e){
    if(e.key==='/'&&!mod.hidden)return;
    if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test((document.activeElement||{}).tagName||'')){e.preventDefault();open()}
    else if(e.key==='Escape'&&!mod.hidden)close();
  });
})();

/* v7 reference nav, 2-dot launcher (6 themes + quick nav), TOC close & active bubble-to-top */
(function(){
  var R=document.documentElement;
  // 1. Grouped top-bar dropdowns
  var ngs=Array.from(document.querySelectorAll('.top .ng'));
  function closeAllNg(){ngs.forEach(function(g){g.classList.remove('open');var b=g.querySelector('.ngb');if(b)b.setAttribute('aria-expanded','false')})}
  ngs.forEach(function(g){
    var b=g.querySelector('.ngb');if(!b)return;
    b.addEventListener('click',function(e){
      e.stopPropagation();
      var was=g.classList.contains('open');
      closeAllNg();
      if(!was){g.classList.add('open');b.setAttribute('aria-expanded','true')}
    });
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.top .ng'))closeAllNg()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAllNg()});

  // 2. TOC close button inside TOC header
  var tc=document.getElementById('tocClose'),tb=document.getElementById('tocBtn');
  if(tc&&tb){tc.addEventListener('click',function(){tb.click()})}

  // 3. Active Level-1 TOC section bubbles to top while inactive siblings collapse (unless user expanded all or filtered)
  var tocList=document.querySelector('#toc .toc-list');
  var userManual=false;
  var tocAll=document.getElementById('tocAll'),tocQ=document.getElementById('tocQ');
  if(tocAll) tocAll.addEventListener('click',function(){userManual=true;setTimeout(function(){userManual=false},4000)});
  if(tocQ) tocQ.addEventListener('input',function(){userManual=!!tocQ.value.trim()});
  if(tocList){
    var mo=new MutationObserver(function(){
      if(userManual)return;
      var on=tocList.querySelector('a.on');if(!on)return;
      var l1=on.closest('li.lv1');if(!l1)return;
      if(l1.classList.contains('act-top'))return;
      Array.from(tocList.children).forEach(function(li){
        if(li===l1){li.classList.add('act-top');li.classList.remove('closed');var tg=li.querySelector(':scope>.row>.tg');if(tg)tg.setAttribute('aria-expanded','true')}
        else{li.classList.remove('act-top');if(li.classList.contains('has')){li.classList.add('closed');var tg2=li.querySelector(':scope>.row>.tg');if(tg2)tg2.setAttribute('aria-expanded','false')}}
      });
    });
    mo.observe(tocList,{subtree:true,attributes:true,attributeFilter:['class']});
  }

  // 4. 2-dot bottom-right floating launcher: Theme Picker (6 themes) + Quick Nav
  var thDot=document.getElementById('thmDot'),thPop=document.getElementById('thmPop');
  var nvDot=document.getElementById('navDot'),nvPop=document.getElementById('navPop');
  function syncThemeBtns(){
    var cur=R.getAttribute('data-theme')||'night';
    if(!thPop)return;
    thPop.querySelectorAll('[data-th]').forEach(function(b){b.classList.toggle('on',b.dataset.th===cur)});
  }
  syncThemeBtns();
  function closeFab(){
    if(thPop){thPop.hidden=true;if(thDot)thDot.setAttribute('aria-expanded','false')}
    if(nvPop){nvPop.hidden=true;if(nvDot)nvDot.setAttribute('aria-expanded','false')}
  }
  if(thDot&&thPop){
    thDot.addEventListener('click',function(e){
      e.stopPropagation();var o=thPop.hidden;closeFab();
      if(o){thPop.hidden=false;thDot.setAttribute('aria-expanded','true');syncThemeBtns()}
    });
    thPop.addEventListener('click',function(e){
      var b=e.target.closest('[data-th]');if(!b)return;
      var t=b.dataset.th;R.setAttribute('data-theme',t);
      try{localStorage.setItem('prophets.theme',t)}catch(err){}
      syncThemeBtns();closeFab();
    });
  }
  if(nvDot&&nvPop){
    nvDot.addEventListener('click',function(e){
      e.stopPropagation();var o=nvPop.hidden;closeFab();
      if(o){nvPop.hidden=false;nvDot.setAttribute('aria-expanded','true')}
    });
    nvPop.addEventListener('click',function(e){
      var b=e.target.closest('[data-fa]');if(!b)return;
      var a=b.dataset.fa;closeFab();
      if(a==='top')window.scrollTo({top:0,behavior:'smooth'});
      else if(a==='bot')window.scrollTo({top:document.documentElement.scrollHeight,behavior:'smooth'});
      else if(a==='back'){if(history.length>1)history.back();else location.href='index.html'}
      else if(a==='fwd')history.forward();
    });
  }
  document.addEventListener('click',function(e){if(!e.target.closest('.fab2'))closeFab()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeFab()});

  // 5. Scroll progress ring on nav dot
  var ring=document.querySelector('.fring circle');
  if(ring){
    var C=2*Math.PI*18;ring.style.strokeDasharray=C;ring.style.strokeDashoffset=C;
    var raf=0;
    function updRing(){
      raf=0;var mx=Math.max(1,R.scrollHeight-innerHeight);
      var pct=Math.min(1,Math.max(0,scrollY/mx));
      ring.style.strokeDashoffset=(C*(1-pct)).toFixed(1);
    }
    window.addEventListener('scroll',function(){if(!raf)raf=requestAnimationFrame(updRing)},{passive:true});
    updRing();
  }
})();
