// Demande d'accès propriétaire : même enregistrement que dans l'application.
{
const $=i=>document.getElementById(i),F=$("demande"),err=$("demande-err"),bouton=$("demande-envoi");
const EXEMPLE={225:"07 00 00 00 00",33:"06 12 34 56 78","":"+81 90 1234 5678"};
$("pays").onchange=()=>$("numero").placeholder=EXEMPLE[$("pays").value]??"Votre numéro";
// Format international. Le 0 initial est gardé en Côte d'Ivoire et en Italie, retiré ailleurs.
const numero=()=>{
 const brut=$("numero").value.trim();let ind=$("pays").value,n=brut.replace(/\D/g,"");
 if(brut.startsWith("+")||n.startsWith("00")){n=n.replace(/^00/,"");if(n.startsWith("225")&&n.length!==13)return null}
 else{if(!ind)return null;if(ind!=="225"&&ind!=="39")n=n.replace(/^0/,"");if(ind==="225"&&n.length!==10||ind==="33"&&n.length!==9||n.length<6)return null;n=ind+n}
 return /^[1-9]\d{7,14}$/.test(n)?"+"+n:null};
const dire=(texte,champ)=>{err.textContent=texte;err.hidden=false;F.querySelectorAll("[aria-invalid]").forEach(x=>x.removeAttribute("aria-invalid"));if(champ){champ.setAttribute("aria-invalid","true");champ.setAttribute("aria-describedby","demande-err");champ.focus()}};
const appel=(chemin,corps)=>fetch(F.dataset.url+chemin,{method:"POST",keepalive:true,headers:{"Content-Type":"application/json",apikey:F.dataset.cle,Authorization:"Bearer "+F.dataset.cle},body:JSON.stringify(corps)});
F.onsubmit=async x=>{
 x.preventDefault();if(bouton.disabled)return;err.hidden=true;
 const prenom=$("prenom").value.trim(),nom=$("nom").value.trim(),email=$("email").value.trim().toLowerCase(),tel=numero(),lot=F.querySelector("[name=logements]:checked");
 if(!prenom)return dire("Écrivez votre prénom.",$("prenom"));
 if(!nom)return dire("Écrivez votre nom.",$("nom"));
 if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))return dire("Vérifiez votre adresse e-mail.",$("email"));
 if(!tel)return dire($("pays").value?"Vérifiez votre numéro WhatsApp : il est incomplet.":"Écrivez le numéro avec l'indicatif du pays, par exemple +81 90 1234 5678.",$("numero"));
 if(!lot)return dire("Choisissez le nombre de logements à gérer.");
 bouton.disabled=true;bouton.textContent="Envoi en cours…";
 try{
  if(!$("site-web").value){
   const r=await appel("/rest/v1/rpc/submit_access_request",{p_email:email,p_first_name:prenom,p_last_name:nom,p_phone:tel,p_logements_count:lot.value});
   if(!r.ok){const e=await r.json().catch(()=>({}));if(e.code!=="23505")throw new Error(e.message||r.status)}
   appel("/functions/v1/notify-admin-request",{email}).catch(()=>{}); // la demande est déjà enregistrée : on n'attend pas l'envoi du mail
  }
  F.hidden=true;$("demande-ok").hidden=false;$("demande-ok").focus();
 }catch{dire("Demande non envoyée. Vérifiez votre connexion et réessayez dans un instant.")}
 bouton.disabled=false;bouton.textContent="Envoyer ma demande"};
}
