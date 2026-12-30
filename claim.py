"""Owner claim and pricing page. Pricing approved by Sandhya, 2026-12-31."""

PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="https://prateeekphukar.github.io/sites/claim/">
<meta property="og:title" content="Claim your shop website · Peedeefff Agency">
<meta property="og:description" content="Turn your preview into your shop's official website, on your own domain, live in 7 days.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://prateeekphukar.github.io/sites/claim/">
<title>Claim your shop website · Peedeefff Agency</title>
<meta name="description" content="Turn your Peedeefff preview into your shop's official website, on your own domain, with booking requests sent to you.">
<style>
:root{--bg:#102b2a;--bg2:#173c39;--paper:#f6f0df;--cream:#fffaf0;--ink:#18302d;--muted:#5d6f6a;--gold:#d9a441;--gold2:#f2c96b;--line:#ddd2b8;--radius:18px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:var(--paper);line-height:1.55}
a{color:inherit}.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header{background:radial-gradient(900px 480px at 85% -10%,#2a5a52 0,transparent 60%),linear-gradient(160deg,var(--bg),var(--bg2));color:var(--cream);padding:26px 0 72px}
nav{display:flex;justify-content:space-between;align-items:center;gap:16px}.brand{font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:.86rem}.brand span{color:var(--gold2)}
nav a.cta{border:1px solid #ffffff55;padding:9px 16px;border-radius:999px;text-decoration:none;font-weight:650}
.hero{max-width:780px;margin-top:64px}.eyebrow{color:var(--gold2);font-weight:750;letter-spacing:.16em;text-transform:uppercase;font-size:.78rem}
h1{font-family:Georgia,'Times New Roman',serif;font-size:clamp(2.5rem,6vw,4.4rem);line-height:1.04;margin:14px 0 18px;font-weight:600}
.hero p{font-size:1.16rem;color:#e8e2cf;max-width:640px}.hero .actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.btn{display:inline-block;padding:14px 24px;border-radius:999px;font-weight:750;text-decoration:none;border:1px solid transparent;cursor:pointer;font-size:1rem}
.btn.gold{background:var(--gold);color:#241a05}.btn.gold:hover{background:var(--gold2)}.btn.ghost{border-color:#ffffff66;color:var(--cream);background:transparent}
.note{margin-top:18px;color:#cfd8cf;font-size:.94rem}
section{padding:64px 0}h2{font-family:Georgia,serif;font-size:clamp(1.9rem,4vw,2.7rem);line-height:1.12;margin:0 0 12px;font-weight:600}
.lede{color:var(--muted);max-width:680px;font-size:1.06rem}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:34px}
.card{background:var(--cream);border:1px solid var(--line);border-radius:var(--radius);padding:26px}
.num{width:38px;height:38px;border-radius:50%;background:var(--bg);color:var(--gold2);display:grid;place-items:center;font-weight:800;margin-bottom:14px}
.card h3{margin:0 0 8px;font-size:1.14rem}.card p{margin:0;color:var(--muted)}
.pricing{background:#efe6cf}.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-top:36px;align-items:stretch}
.plan{background:var(--cream);border:1px solid var(--line);border-radius:22px;padding:32px;display:flex;flex-direction:column}
.plan.featured{border:2px solid var(--gold);box-shadow:0 18px 44px #7a5a1422;position:relative}
.badge{position:absolute;top:-14px;left:28px;background:var(--gold);color:#241a05;font-weight:800;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;padding:6px 12px;border-radius:999px}
.plan h3{margin:4px 0 6px;font-size:1.35rem}.plan .for{color:var(--muted);margin:0 0 20px}
.price{font-family:Georgia,serif;font-size:2.7rem;line-height:1}.price small{font-size:1rem;color:var(--muted);font-family:inherit}
.setup{color:var(--muted);margin:8px 0 22px}.plan ul{list-style:none;padding:0;margin:0 0 28px;display:grid;gap:11px}
.plan li{padding-left:28px;position:relative}.plan li:before{content:"✓";position:absolute;left:0;color:#8a6414;font-weight:900}
.plan .btn{margin-top:auto;text-align:center}.btn.dark{background:var(--bg);color:var(--cream)}
.pilot{margin-top:22px;background:var(--bg);color:var(--cream);border-radius:var(--radius);padding:22px 26px;display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center;justify-content:space-between}
.pilot strong{color:var(--gold2)}
.split{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:34px}
.faq{display:grid;gap:14px;margin-top:26px}details{background:var(--cream);border:1px solid var(--line);border-radius:14px;padding:18px 22px}
summary{font-weight:750;cursor:pointer}details p{color:var(--muted);margin:10px 0 2px}
form{background:var(--cream);border:1px solid var(--line);border-radius:22px;padding:30px;display:grid;gap:16px}
label{font-weight:680;display:grid;gap:7px}input,select,textarea{font:inherit;padding:13px 15px;border:1px solid #cbbf9f;border-radius:11px;background:#fff;width:100%}
input:focus,select:focus,textarea:focus{outline:3px solid #d9a44155;border-color:var(--gold)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:640px){.pair{grid-template-columns:1fr}}
.radio{display:flex;gap:10px;align-items:flex-start;font-weight:600;background:#fff;border:1px solid #cbbf9f;border-radius:11px;padding:13px 15px}
.radio input{width:auto;margin-top:4px}.small{color:var(--muted);font-size:.92rem}
#result{display:none;background:#eef5e9;border:1px solid #b9d2a8;border-radius:14px;padding:18px}
#result pre{white-space:pre-wrap;font:inherit;margin:10px 0}
footer{background:var(--bg);color:#d8dfd2;padding:40px 0}footer .wrap{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <nav><div class="brand">Peedeefff <span>Agency</span></div><a class="cta" href="#claim">Claim your site</a></nav>
    <div class="hero">
      <div class="eyebrow">For shop owners</div>
      <h1>Your shop already has a preview. Make it official.</h1>
      <p>We built a website preview for your barbershop or salon — photos, reviews, services, directions and a booking-request button in one place. Claim it and we put it on your own domain, with your correct details, live within 7 days.</p>
      <div class="actions"><a class="btn gold" href="#pricing">See pricing</a><a class="btn ghost" href="#how">How it works</a></div>
      <p class="note">The preview is unofficial until you approve it. Don't want it? Tell us and we remove it — no charge, no argument.</p>
    </div>
  </div>
</header>

<section id="how"><div class="wrap">
  <h2>Three steps, about 15 minutes of your time</h2>
  <p class="lede">You approve the details. We do the building, hosting and updates.</p>
  <div class="steps">
    <div class="card"><div class="num">1</div><h3>Claim your preview</h3><p>Send the short form below with your shop name and preview link. We reply to confirm you own or manage the shop.</p></div>
    <div class="card"><div class="num">2</div><h3>Make it yours</h3><p>Send your services, prices, hours and the photos you want used. We fix anything the preview got wrong and connect booking requests to your phone or email — or link your existing Booksy, Square or similar booking page.</p></div>
    <div class="card"><div class="num">3</div><h3>Go live in 7 days</h3><p>Your site goes live on your own domain, in English and Spanish, ready to link from Google, Instagram and Facebook.</p></div>
  </div>
</div></section>

<section class="pricing" id="pricing"><div class="wrap">
  <h2>Simple pricing</h2>
  <p class="lede">One setup fee, then a small monthly fee for hosting, security and updates. Cancel any time — the domain is registered in your name.</p>
  <div class="plans">
    <div class="plan">
      <h3>Launch</h3><p class="for">Your official website, done for you.</p>
      <div class="price">$29<small>/month</small></div><p class="setup">$249 one-time setup</p>
      <ul>
        <li>Your preview, corrected and made official</li>
        <li>Your own domain, registered in your name</li>
        <li>Services, prices, hours, photos and reviews</li>
        <li>Call, directions and social links</li>
        <li>English and Spanish pages</li>
        <li>Hosting, security and 2 updates a month</li>
      </ul>
      <a class="btn dark" href="#claim" data-plan="Launch — $249 setup + $29/month">Claim with Launch</a>
    </div>
    <div class="plan featured">
      <div class="badge">Most shops pick this</div>
      <h3>Booking</h3><p class="for">Launch, plus appointments coming to you.</p>
      <div class="price">$49<small>/month</small></div><p class="setup">$399 one-time setup</p>
      <ul>
        <li>Everything in Launch</li>
        <li>Booking requests sent to your phone or email</li>
        <li>Or connect your existing Booksy / Square booking</li>
        <li>Review-request link and QR code for the counter</li>
        <li>Google Business Profile link setup</li>
        <li>Priority updates — same business day</li>
      </ul>
      <a class="btn gold" href="#claim" data-plan="Booking — $399 setup + $49/month">Claim with Booking</a>
    </div>
  </div>
  <div class="pilot"><div><strong>Pilot offer — first 10 shops:</strong> Launch setup is $149 instead of $249, in exchange for honest feedback and permission to show your finished site as an example.</div><a class="btn gold" href="#claim" data-plan="Pilot Launch — $149 setup + $29/month">Claim a pilot spot</a></div>
</div></section>

<section><div class="wrap split">
  <div>
    <h2>Questions owners ask</h2>
    <div class="faq">
      <details><summary>Is the preview already my official website?</summary><p>No. It is an unofficial design preview, kept out of Google search results. It only becomes official when you claim it, approve the details and it moves to your domain.</p></details>
      <details><summary>What if the details or photos are wrong?</summary><p>That is exactly what step 2 fixes. Nothing goes live until you approve services, prices, hours and photos. If you would rather we remove the preview, say so in the form and we will.</p></details>
      <details><summary>I already use Booksy or Square. Do I have to switch?</summary><p>No. The Booking plan links your site to the booking system you already use, so your regulars keep booking the way they do now.</p></details>
      <details><summary>Who owns the domain and the site?</summary><p>The domain is registered in your name. If you cancel, you keep the domain and we hand over the site files.</p></details>
      <details><summary>How do I pay?</summary><p>After we confirm your shop, we send a secure payment link for the setup fee. The monthly fee starts when your site goes live. No payment is taken on this page.</p></details>
    </div>
  </div>
  <div id="claim">
    <h2>Claim your site</h2>
    <p class="lede" style="margin-bottom:22px">Two minutes. We reply within one business day to confirm your shop and next steps.</p>
    <form id="claimForm">
      <label>Shop name<input name="shop" id="shop" required placeholder="e.g. HH9 Barber Shop"></label>
      <label>Your preview link<input name="preview" id="preview" placeholder="Paste the preview link we sent you"></label>
      <div class="pair">
        <label>Your name<input name="owner" required autocomplete="name"></label>
        <label>Phone or email<input name="contact" required autocomplete="email" placeholder="Best way to reach you"></label>
      </div>
      <div>
        <p style="font-weight:680;margin:0 0 9px">Plan</p>
        <div style="display:grid;gap:10px">
          <label class="radio"><input type="radio" name="plan" value="Pilot Launch — $149 setup + $29/month" checked><span><strong>Pilot Launch</strong> — $149 setup + $29/month <span class="small">(first 10 shops)</span></span></label>
          <label class="radio"><input type="radio" name="plan" value="Launch — $249 setup + $29/month"><span><strong>Launch</strong> — $249 setup + $29/month</span></label>
          <label class="radio"><input type="radio" name="plan" value="Booking — $399 setup + $49/month"><span><strong>Booking</strong> — $399 setup + $49/month</span></label>
          <label class="radio"><input type="radio" name="plan" value="Remove my preview"><span><strong>Remove my preview</strong> — I don't want a website</span></label>
        </div>
      </div>
      <label>Anything we should fix or add?<textarea name="message" rows="3" placeholder="Correct hours, services, prices, photos…"></textarea></label>
      <button class="btn gold" type="submit">Prepare my claim message</button>
      <p class="small" style="margin:0">This page does not take payment or send your details anywhere. It prepares a message you can copy and send back to us in the same chat where you received your preview.</p>
      <div id="result" role="status">
        <strong>Your message is ready:</strong>
        <pre id="resultText"></pre>
        <button class="btn dark" type="button" id="copyBtn">Copy message</button>
        <span class="small" id="copied"></span>
      </div>
    </form>
  </div>
</div></section>

<footer><div class="wrap"><div><strong>Peedeefff Agency</strong> · Websites for barbershops and salons</div><div>Previews are unofficial until claimed and approved by the shop owner.</div></div></footer>

<script>
// Optional deep links: claim page can be shared as ?shop=HH9%20Barber%20Shop&preview=<url>
const q=new URLSearchParams(location.search);
if(q.get('shop'))document.getElementById('shop').value=q.get('shop');
if(q.get('preview'))document.getElementById('preview').value=q.get('preview');
document.querySelectorAll('[data-plan]').forEach(a=>a.addEventListener('click',()=>{
  const r=document.querySelector(`input[name=plan][value="${a.dataset.plan}"]`); if(r)r.checked=true;
}));
document.getElementById('claimForm').addEventListener('submit',e=>{
  e.preventDefault();
  const f=new FormData(e.target);
  const plan=f.get('plan');
  const lines=[plan==='Remove my preview'
    ? `Hi Peedeefff Agency, please remove the preview for ${f.get('shop')}.`
    : `Hi Peedeefff Agency, I want to claim the website preview for ${f.get('shop')}.`,
    `Plan: ${plan}`,
    f.get('preview')?`Preview: ${f.get('preview')}`:'',
    `Name: ${f.get('owner')}`,
    `Contact: ${f.get('contact')}`,
    f.get('message')?`Notes: ${f.get('message')}`:''].filter(Boolean);
  document.getElementById('resultText').textContent=lines.join('\n');
  const box=document.getElementById('result'); box.style.display='block';
  box.scrollIntoView({behavior:'smooth',block:'center'});
});
document.getElementById('copyBtn').addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(document.getElementById('resultText').textContent);
  document.getElementById('copied').textContent=' Copied — paste it back to us in chat.';}
  catch{ document.getElementById('copied').textContent=' Select the text above and copy it.'; }
});
</script>
</body>
</html>
'''
