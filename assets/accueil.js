{const $=i=>document.getElementById(i);
let sel=-1;const pose=(i,foc)=>{sel=i;$("fac").innerHTML=facade(i);$("tel").innerHTML=i<0?tel("imm"):tel("lot",i);if(foc)$("fac").querySelectorAll(".fen")[i<0?foc-1:i].focus({preventScroll:true})};
const clic=g=>{const i=+g.dataset.i;pose(i===sel?-1:i,i+1)};
$("fac").onclick=e=>{const g=e.target.closest(".fen");if(g)clic(g)};$("fac").onkeydown=e=>{const g=e.target.closest(".fen");if(g&&(e.key==="Enter"||e.key===" ")){e.preventDefault();clic(g)}};pose(-1);
for(const d of document.querySelectorAll("[data-tel]"))d.innerHTML=tel(d.dataset.tel);
if(location.hash.length>1)document.querySelector(location.hash)?.scrollIntoView()}
