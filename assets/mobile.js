// Tutoriels sur téléphone : de grands boutons dans l'ordre à suivre, puis la vidéo sur tout l'écran.
{
const A=document.getElementById("mob"),q=s=>A.querySelector(s),pv=q(".pv"),C=window.TC,V=window.VOIX||{},petit=matchMedia("(max-width:720px)"),calme=matchMedia("(prefers-reduced-motion:reduce)");
const D_={crayon:"M4 20l1-5L16 4l4 4L9 19zM13 7l4 4",billet:"M2 7h20v11H2zM15 12.500a3 3 0 11-6 0 3 3 0 016 0zM5 10v0M19 15v0",avance:"M4 6h16v15H4zM4 10h16M8 3v4M16 3v4M8 15.500l3 3 5-5",cle:"M15 9a4 4 0 11-8 0 4 4 0 018 0zM11 13v8M11 17h3M11 21h3",jour:"M4 6h16v15H4zM4 10h16M8 3v4M16 3v4M9 15h6",carte:"M3 6h18v13H3zM3 10h18M7 15h4",plusqui:"M13 8a4 4 0 11-8 0 4 4 0 018 0zM2 21a7 7 0 0114 0M19 7v6M16 10h6",signe:"M4 17c3-9 6-9 5-3s3 4 5 1 3 0 6 0M4 21h16",annonce:"M4 10v4h4l9 5V5l-9 5zM20 9v6",deux:"M12 8a4 4 0 11-8 0 4 4 0 018 0zM1 21a7 7 0 0114 0M16 4a4 4 0 010 8M18 15a7 7 0 015 6",oeil:"M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM15 12a3 3 0 11-6 0 3 3 0 016 0z"};
const DESSIN={p:["qui","cle","imm","maison","jour","carte","plusqui","crayon","signe","billet","outil","annonce","deux"],l:["qui","carte","avance","recu","outil","oeil","cloche","micro"]};
const son=new Audio();son.preload="auto";
let r="p",c=0,t=0,run=0,last=0,e=-1,cle="",X=150,Y=315,X0=150,Y0=315,attendu=0,bouton=null;
const borne=(m,a,z)=>Math.min(z,Math.max(a,m)),L=()=>C[r][c][1],voix=()=>V[r+c],dur=x=>Math.max(3.4,1.4+x[2].split(" ").length/2.5);
const debuts=()=>{if(voix())return voix().d;let a=0;return[0,...L().map(x=>a+=dur(x))]};
const ecran=(i,g,u)=>{const s={};L().slice(0,i).forEach(y=>Object.assign(s,y[3]));Object.assign(s,L()[i][4]);const f=L()[i][3]||{};if(g)for(const m in f)if(typeof f[m]==="string"){s[m]=f[m].slice(0,Math.min(f[m].length,Math.ceil((u-1.35)/.9*f[m].length)));if(u<3)s.$=m}else s[m]=f[m];return s};
const pose=()=>{const v=q(".vue"),W=v.clientWidth,H=v.clientHeight;if(!W)return;const D=debuts();let i=0;while(i<L().length-1&&t>=D[i+1]-.001)i++;const u=t-D[i],x=L()[i],g=u>=1.35;
 if(i!==e){X0=X;Y0=Y;e=i;q(".leg").textContent=x[2]}
 const s=ecran(i,g,u),vise=!!x[1]&&u<1.6,k=JSON.stringify([r,c,i,s,vise,W,H]),cam=q(".cam");
 if(k!==cle){cle=k;cam.querySelector(".ec").innerHTML=window.TS[x[0]](s);const el=x[1]&&cam.querySelector(`[data-c="${x[1]}"]`),sc=W/300,h=630*sc;let cy=null;
  if(el){if(vise)el.classList.add("vis");const a=el.getBoundingClientRect(),z=cam.getBoundingClientRect(),R=z.width/300;X=(a.left-z.left)/R+Math.min(a.width/R*.6,a.width/R-14);Y=cy=(a.top-z.top+a.height*.58)/R}
  // l'écran occupe toute la largeur et glisse pour garder au centre l'endroit à toucher
  cam.style.transform=`translate(0,${h>H?borne(cy==null?0:H*.48-cy*sc,H-h,0):(H-h)/2}px) scale(${sc})`}
 const p=calme.matches?1:borne((u-.2)/.85,0,1),w=p*p*(3-2*p),x1=X0+(X-X0)*w,y1=Y0+(Y-Y0)*w,cu=q(".doigt"),on=q(".rond"),o=(u-1.15)/.6;
 cu.style.transform=`translate(${x1-2}px,${y1-2}px) scale(${u>1.15&&u<1.45?.82:1})`;cu.style.opacity=x[1]?1:0;on.style.transform=`translate(${x1}px,${y1}px) scale(${.35+Math.max(0,o)*.8})`;on.style.opacity=x[1]&&o>0&&o<1?1-o:0;
 q(".ba i").style.width=borne(t/D.at(-1)*100,0,100)+"%"};
const arret=()=>{run=0;son.pause();pv.classList.add("pz")};
const fin=()=>{arret();t=debuts().at(-1)-.05;pose();q(".ba i").style.width="100%";const s=C[r][c+1];q(".su").hidden=!s;q(".su").textContent=s?"Vidéo suivante : "+s[0]:"";q(".fi").hidden=false};
const tic=k=>{if(!run)return;if(voix()&&!son.error){if(son.readyState>1&&!son.seeking)t=son.ended?debuts().at(-1):son.currentTime}else t+=Math.min(.1,(k-last)/1000);last=k;if(t>=debuts().at(-1)-.05)return fin();pose();requestAnimationFrame(tic)};
const lance=()=>{q(".fi").hidden=true;pv.classList.remove("pz");run=1;last=performance.now();const v=voix();if(v){if(son.dataset.f!==v.f){son.dataset.f=v.f;son.src=v.f}const p=()=>{if(Math.abs(son.currentTime-t)>.05)son.currentTime=t};son.readyState?p():son.addEventListener("loadedmetadata",p,{once:true});son.play().catch(x=>{if(x.name!=="AbortError")arret()})}requestAnimationFrame(tic)};
const montre=(i,joue)=>{arret();c=i;t=0;e=-1;cle="";X=X0=150;Y=Y0=315;q("#pv-titre").textContent=C[r][c][0];q(".fi").hidden=true;pv.hidden=false;document.body.style.overflow="hidden";pose();q(".ht .rb").focus({preventScroll:true});if(joue)lance()};
const cache=()=>{arret();pv.hidden=true;document.body.style.overflow="";bouton?.focus({preventScroll:true})};
// Le bouton retour du téléphone ferme la vidéo au lieu de quitter la page.
const ouvre=(i,joue)=>{if(!history.state?.video)history.pushState({video:1},"");montre(i,joue)};
const ferme=()=>{cache();if(history.state?.video){attendu++;history.back()}};
addEventListener("popstate",()=>{if(attendu)attendu--;else if(!pv.hidden)cache()});
const menu=()=>{A.querySelectorAll(".ro button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.i===r));q(".g3").innerHTML=C[r].map((x,i)=>`<li><button data-do="joue" data-i="${i}"><div>${I(D_[DESSIN[r][i]]||ICO[DESSIN[r][i]])}<i aria-hidden="true">${i+1}</i></div><span>${x[0]}</span></button></li>`).join("")};
const F={joue:b=>{bouton=b;ouvre(+b.dataset.i,1)},role:b=>{r=b.dataset.i;menu()},pause:()=>run?arret():lance(),son:b=>{son.muted=!son.muted;b.setAttribute("aria-pressed",!son.muted)},fermer:ferme,revoir:()=>montre(c,1),suite:()=>montre(c+1,1)};
A.onclick=x=>{const b=x.target.closest("[data-do]");if(b)F[b.dataset.do](b)};
A.addEventListener("keydown",x=>{if(pv.hidden)return;if(x.key==="Escape")ferme();if(x.key==="Tab"){const l=[...pv.querySelectorAll("button")].filter(b=>b.offsetParent),a=l.indexOf(document.activeElement),n=(a+(x.shiftKey?-1:1)+l.length)%l.length;x.preventDefault();l[n].focus()}});
document.addEventListener("visibilitychange",()=>{if(document.hidden&&run)arret()});
petit.addEventListener("change",()=>{if(!petit.matches&&!pv.hidden)ferme()});
new ResizeObserver(()=>{if(!pv.hidden){cle="";pose()}}).observe(q(".vue"));
// Liens de l'application : #locataire, ou le titre d'un sujet, qui s'ouvre prêt à lire.
const nom=x=>x.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[^a-z0-9]+/g,"-");
const lien=()=>{const h=location.hash.slice(1);if(h==="locataire"||h==="proprietaire")r=h==="locataire"?"l":"p";for(const k of ["p","l"]){const i=C[k].findIndex(x=>nom(x[0])===h);if(i>=0){r=k;menu();if(petit.matches)montre(i,0);return}}menu()};
lien();addEventListener("hashchange",lien);
}
