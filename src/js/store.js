const KEY="halu-store-v4";
const BASE={cart:[],wishlist:[],compare:[],orders:[],user:null,userProducts:[],voucher:""};
export function loadState(){try{return {...BASE,...JSON.parse(localStorage.getItem(KEY)||"{}")}}catch{return {...BASE}}}
export function saveState(s){localStorage.setItem(KEY,JSON.stringify(s));window.dispatchEvent(new CustomEvent("halu:change"))}
export const money=n=>new Intl.NumberFormat("id-ID",{style:"currency",currency:"IDR",maximumFractionDigits:0}).format(n||0);
export const safe=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));