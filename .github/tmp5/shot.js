const {chromium}=require('playwright');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1400,height:1000},deviceScaleFactor:1.5});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{ if(m.type()==='error') errs.push(m.text()); });
  await p.goto('http://127.0.0.1:8765/index.html',{waitUntil:'networkidle',timeout:90000});
  await p.evaluate(()=>setAba('resultados')); await p.waitForTimeout(5000); await p.addStyleTag({content:'header.top{position:static!important}'});
  await p.screenshot({path:'out/resumo-pagina.png',fullPage:true});
  const secs=await p.$$('#app .painel');
  for(let i=0;i<secs.length&&i<4;i++) await secs[i].screenshot({path:`out/resumo-${i}.png`});
  const txt=await p.evaluate(()=>document.querySelector('#app').innerText);
  require('fs').writeFileSync('out/texto.txt',txt+'\n\nERROS:'+JSON.stringify(errs));
  await b.close();
})();
