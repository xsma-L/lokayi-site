{const $=i=>document.getElementById(i),F=n=>String(n).replace(/\B(?=(\d{3})+$)/g,".")+" FCFA";
$("loy").oninput=()=>{const n=Math.min(+$("loy").value.replace(/\D/g,"")||0,99999999);$("r1").textContent=$("r2").textContent=F(n*2);$("r3").textContent=F(n*4)}}
