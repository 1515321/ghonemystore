html_v10 = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#09090f">
<meta name="description" content="GHONEMY STORE: PSN, Xbox and gaming gift cards, subscriptions and top-ups in Egypt, priced in EGP.">
<title>GHONEMY STORE</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800;900&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>
:root{--bg:#08090e;--surface:#10121b;--surface2:#151827;--line:#252a3b;--text:#f7f8ff;--muted:#9299ad;--purple:#8b5cf6;--blue:#477bff;--cyan:#42d9e8;--green:#36d399;--amber:#f59e0b;--danger:#ff627d;--radius:18px;--max:1280px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.6 Inter,Arial,sans-serif}body:before{content:"";position:fixed;inset:0;pointer-events:none;z-index:-1;background:radial-gradient(ellipse at 78% 0%,#31205a33,transparent 35%),radial-gradient(ellipse at 0% 35%,#132c5b22,transparent 30%);background-size:180% 180%;animation:ambientGlow 18s ease-in-out infinite alternate}@keyframes ambientGlow{0%{background-position:0% 0%}100%{background-position:100% 100%}}button,input,select,textarea{font:inherit}button{cursor:pointer}a{color:inherit;text-decoration:none}.wrap{width:min(var(--max),95%);margin:auto}.muted{color:var(--muted)}.eyebrow{font-size:11px;font-weight:800;letter-spacing:2.4px;text-transform:uppercase;color:#b6a0ff}.display{font-family:"Barlow Condensed",Impact,sans-serif;text-transform:uppercase;letter-spacing:.2px;line-height:.94}.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border:1px solid var(--line);background:#171a27;color:white;border-radius:11px;padding:11px 16px;font-weight:800;transition:.2s}.btn:hover{transform:translateY(-2px);border-color:#7160bd}.btn.primary{border:0;background:linear-gradient(110deg,var(--purple),var(--blue));box-shadow:0 8px 26px #7049dc35}.btn.ghost{background:transparent}.btn.danger{background:#3b1926;color:#ffb8c6;border-color:#6d2c42}.btn.success{background:#102d22;color:#8ef5c8;border-color:#266b50}.btn.small{padding:7px 11px;font-size:12px}.btn:disabled{opacity:.4;cursor:not-allowed;transform:none}
.topbar{background:#090b12;border-bottom:1px solid var(--line);font-size:11px;color:#aeb4c5}.topbar .wrap{display:flex;justify-content:space-between;padding:7px 0;gap:10px}.topbar strong{color:#d8ccff}
.site-header{position:sticky;top:0;z-index:30;background:#090a10ed;backdrop-filter:blur(18px);border-bottom:1px solid #292c3d}
.nav2{display:flex;align-items:center;gap:10px;height:auto;padding:10px 0;flex-wrap:wrap}
.nav2 .brand{margin-right:auto}
.brand{display:flex;align-items:center;gap:10px;font-weight:900;letter-spacing:.5px;font-size:16px;white-space:nowrap}
.brand-mark{width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:linear-gradient(140deg,#9b67ff,#426dff);font-size:19px;box-shadow:0 5px 22px #7549df55;overflow:hidden;flex:0 0 38px}.brand-mark img{width:100%;height:100%;object-fit:cover;display:block}
.brand span:last-child{line-height:1.1}.brand small{display:block;font-size:8px;letter-spacing:2.4px;color:#a69abf;margin-top:4px}
.hsearch{order:3;width:100%}.hsearch input{width:100%;background:#11141e;color:#fff;border:1px solid var(--line);border-radius:12px;padding:11px 14px;outline:none}.hsearch input:focus{border-color:#8666dc}
.nav-right{margin-left:0;display:flex;align-items:center;gap:8px}
.iconbtn{width:40px;height:40px;border:1px solid var(--line);border-radius:11px;background:#121522;color:white;position:relative;display:grid;place-items:center}
.cart-count{position:absolute;right:-6px;top:-7px;background:var(--purple);border-radius:20px;min-width:18px;height:18px;font-size:10px;font-weight:900;display:grid;place-items:center;padding:0 4px}
.catbar{border-top:1px solid #20243a;background:#0b0d14}.catbar .wrap{display:flex;gap:4px;overflow-x:auto;padding:4px 0;scrollbar-width:none}.catbar a{padding:9px 12px;font-weight:700;font-size:12px;color:#aab0c0;white-space:nowrap;border-radius:9px}.catbar a:hover{color:#fff;background:#1b1e30}

.hero{padding:28px 0 22px}.hero-box{position:relative;overflow:hidden;min-height:380px;border:1px solid #35304e;border-radius:24px;background:linear-gradient(105deg,#111321 0%,#17152b 48%,#111522 100%);display:grid;grid-template-columns:1.08fr .92fr;align-items:center;padding:42px 5%;isolation:isolate}.hero-box:before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(circle at 80% 48%,#8a5cf633,transparent 31%),linear-gradient(120deg,transparent 40%,#526dff0c)}.hero-copy{max-width:570px}.hero h1{font-size:clamp(42px,5.2vw,74px);margin:12px 0 14px}.hero h1 em{font-style:normal;color:#a78bfa}.hero-copy p{max-width:500px;color:#aeb3c4;font-size:14px;line-height:1.75}.hero-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}.hero-art{position:relative;height:270px;display:grid;place-items:center}.orb{position:absolute;width:240px;height:240px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#c7b5ff,#7146d8 34%,#24234f 70%,transparent 72%);filter:drop-shadow(0 0 55px #8b5cf655);opacity:.85}.console{position:relative;width:min(100%,350px);height:205px;transform:rotate(-11deg);border-radius:34px;background:linear-gradient(145deg,#30364b,#10131e 55%,#252b3c);border:1px solid #777b98;box-shadow:0 30px 50px #0009,inset 0 2px 8px #ffffff22;display:grid;place-items:center}.console:before{content:"";position:absolute;inset:14px;border:1px solid #ffffff1c;border-radius:25px}.console-screen{width:65%;height:66%;border-radius:13px;background:linear-gradient(135deg,#7650e8,#1e6bdc 60%,#31c4d1);box-shadow:0 0 35px #7650e855;display:grid;place-items:center;font-size:42px}.floating-chip{position:absolute;padding:9px 13px;border:1px solid #ffffff2b;background:#111525d9;backdrop-filter:blur(12px);border-radius:12px;font-size:11px;font-weight:800;box-shadow:0 12px 30px #0005}.chip-one{top:14px;right:3%}.chip-two{bottom:14px;left:0}

.trust-row{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}.trust-item{border:1px solid var(--line);border-radius:14px;background:#0f1119;padding:12px 14px;display:flex;align-items:center;gap:10px}.trust-icon{width:34px;height:34px;flex:0 0 34px;border-radius:10px;background:#27203f;color:#c2adff;display:grid;place-items:center;font-size:16px}.trust-item b{display:block;font-size:11.5px}.trust-item small{display:block;color:var(--muted);font-size:10.5px;margin-top:2px;line-height:1.35}

.section{padding:32px 0}.section-head{display:flex;align-items:end;justify-content:space-between;gap:12px;margin-bottom:16px}.section-title{font-size:34px;margin:4px 0 0}

.category-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.category{position:relative;overflow:hidden;isolation:isolate;min-height:118px;padding:14px;border:1px solid var(--line);border-radius:16px;background:linear-gradient(145deg,#151827,#0e1018);display:flex;align-items:center;gap:11px;transition:.2s;cursor:pointer}
.category:before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#0c0e16f2,#0c0e16b8 62%,#0c0e164d),var(--cat-bg,none);background-position:center;background-size:cover;transition:transform .3s ease}
.category:hover{transform:translateY(-3px);border-color:#7660bb}
.category:hover:before{transform:scale(1.05)}
.category-icon{flex:0 0 46px;width:46px;height:46px;border-radius:12px;background:#17152be6;border:1px solid #ffffff24;display:grid;place-items:center;font-size:20px;overflow:hidden;box-shadow:0 6px 18px #0007}
.category-icon img{width:100%;height:100%;object-fit:cover}
.category b{display:block;font-size:12px;line-height:1.25;text-shadow:0 2px 8px #000}.category small{color:#cfd4e2;font-size:10.5px;text-shadow:0 2px 8px #000}

.product-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.product-card{overflow:hidden;background:linear-gradient(160deg,#151826,#10121b 70%);border:1px solid var(--line);border-radius:16px;transition:.22s;position:relative;cursor:pointer}.product-card:hover{transform:translateY(-4px);border-color:#62539a;box-shadow:0 15px 35px #0005}.product-visual{height:auto;aspect-ratio:8/5;background:radial-gradient(circle at 50% 30%,#3b2b6b,#171a2a 68%);display:grid;place-items:center;overflow:hidden;position:relative}.product-visual img{width:100%;height:100%;object-fit:cover;transition:.3s}.product-card:hover .product-visual img{transform:scale(1.05)}.product-placeholder{font-size:42px}.product-info{padding:13px}.product-info h3{font-size:13px;margin:4px 0 3px;line-height:1.35}.product-meta{font-size:10.5px;color:var(--muted);min-height:16px}.product-bottom{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:12px}.price{font-size:16px;font-weight:900}.price small{font-size:9.5px;color:var(--muted);font-weight:600}.add-btn{width:34px;height:34px;border:0;border-radius:10px;background:linear-gradient(130deg,var(--purple),var(--blue));color:white;font-size:19px;font-weight:700}
.stock-pill{position:absolute;top:9px;left:9px;padding:4px 8px;border-radius:20px;font-size:9px;font-weight:900;letter-spacing:.4px;text-transform:uppercase;backdrop-filter:blur(8px)}
.stock-pill.out{background:#3b1420e6;border:1px solid #ff627d88;color:#ffb8c6}
.stock-pill.low{background:#38260be6;border:1px solid #f59e0b88;color:#fde68a}
.stock-pill.feat{background:#231847e6;border:1px solid #8b5cf688;color:#ddd6fe}

.crumb{font-size:12px;color:var(--muted);margin:0 0 10px}.crumb a{color:#b9bfd2}.crumb a:hover{color:#fff}
.shop-title{font-size:clamp(32px,5vw,50px);margin:4px 0 6px}
.shop-layout{display:grid;gap:16px;grid-template-columns:minmax(0,1fr);margin-top:18px}
.filters{background:#11131d;border:1px solid var(--line);border-radius:16px;padding:4px 14px;align-self:start}
.filters summary{font-weight:800;padding:11px 0;cursor:pointer}
.fgroup{border-top:1px solid var(--line);padding:10px 0}.fgroup h4{margin:0 0 6px;font-size:12px}
.opt{display:flex;align-items:center;gap:9px;padding:5px 0;font-size:12px;cursor:pointer;color:#cfd3e0}.opt input{accent-color:#8b5cf6;width:16px;height:16px;flex:none}.opt em{margin-inline-start:auto;font-style:normal;color:var(--muted)}
.sortbar{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#11131d;border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin-bottom:16px;font-size:12px}.sortbar .control{background:#0b0e17;color:#fff;border:1px solid var(--line);border-radius:9px;padding:7px 10px;margin-inline-start:6px}

.footer{border-top:1px solid var(--line);margin-top:34px;padding:30px 0 20px;background:#090b11}.footer-grid{display:grid;grid-template-columns:1.5fr repeat(4,1fr);gap:22px}.footer p,.footer a{font-size:11px;color:var(--muted)}.footer h4{font-size:11px;letter-spacing:1px;text-transform:uppercase;margin:0 0 10px}.footer-links{display:grid;gap:8px}.footer-payments{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.payment-chip{border:1px solid var(--line);border-radius:7px;padding:6px 10px;color:#aeb4c5;font-size:9px;font-weight:800}.copyright{border-top:1px solid var(--line);margin-top:22px;padding-top:15px;color:#737b90;font-size:10px;display:flex;justify-content:space-between;gap:12px}

.view{padding:28px 0;min-height:60vh}.page-heading{margin-bottom:18px}.page-heading h1{font-size:40px;margin:4px 0}.panel{padding:18px;border:1px solid var(--line);border-radius:16px;background:#11131d}
.cart-layout{display:grid;grid-template-columns:1.45fr .85fr;gap:16px}.cart-row{display:grid;grid-template-columns:1fr auto auto;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid var(--line)}.cart-row b{font-size:13px}.cart-row small{display:block;color:var(--muted);font-size:10.5px}.qty{display:flex;align-items:center;gap:8px}.qty button{width:27px;height:27px;border:1px solid var(--line);background:#191c2a;color:white;border-radius:8px}.summary-line{display:flex;justify-content:space-between;margin:11px 0;font-size:12px}.summary-total{font-size:18px;font-weight:900;border-top:1px solid var(--line);padding-top:13px}.empty-state{text-align:center;padding:48px 14px;color:var(--muted)}.empty-state .big{font-size:40px;margin-bottom:8px}

.detail-top{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(300px,.95fr);gap:24px;align-items:start}.detail-gallery{border:1px solid var(--line);border-radius:18px;overflow:hidden;background:#11131d}.detail-main-image{height:340px;display:grid;place-items:center;background:radial-gradient(circle at 50% 35%,#30275b,#10131e 70%)}.detail-main-image img{width:100%;height:100%;object-fit:cover}.detail-copy h1{font-size:clamp(30px,4vw,48px);margin:8px 0 10px}.detail-description{color:#c2c6d4;line-height:1.7}.detail-price{font-size:28px;font-weight:900;margin:14px 0}.detail-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}.detail-facts{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-top:18px}.detail-fact{border:1px solid var(--line);border-radius:12px;padding:11px;background:#11131b}.detail-fact small{display:block;color:var(--muted);font-size:10px}.detail-fact b{font-size:12px}
.buyer-box{margin-top:14px;padding:14px;border:1px solid #353052;border-radius:14px;background:#0c0e17}
.buyer-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.field-error{color:#ff8fa3;font-size:11.5px;font-weight:700;margin-top:6px;display:none}
.field-error.show{display:block}

.admin-shell{display:grid;grid-template-columns:230px 1fr;gap:18px}.admin-side{padding:14px;border:1px solid var(--line);border-radius:16px;background:#10121b;height:max-content}.admin-side button{width:100%;text-align:left;margin:3px 0;background:transparent;border-color:transparent;color:#aab0c1}.admin-side button.active{background:#28203f;border-color:#544080;color:white}.admin-main{min-width:0}.admin-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:16px;flex-wrap:wrap}
.form-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.field{display:flex;flex-direction:column;gap:5px}.field.full{grid-column:1/-1}.field label{font-size:10px;color:var(--muted);font-weight:800;text-transform:uppercase;letter-spacing:.7px}.field input,.field select,.field textarea{width:100%;background:#090b12;color:white;border:1px solid var(--line);border-radius:10px;padding:10px 12px;outline:none}.field input:focus,.field select:focus,.field textarea:focus{border-color:#8b5cf6}.field textarea{min-height:76px;resize:vertical}
.checkline{display:flex;align-items:center;gap:9px;color:#cfd4e4;font-size:12px;padding-top:6px}
.admin-item{display:grid;grid-template-columns:66px 1fr auto;gap:14px;align-items:center;padding:13px 0;border-bottom:1px solid var(--line)}.admin-item img.cat-thumb{width:66px;height:50px;border-radius:10px;object-fit:cover;background:#1a1e2e;border:1px solid var(--line)}.admin-item b{font-size:13px}.admin-item small{display:block;color:var(--muted);font-size:11px;word-break:break-all}.admin-actions{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.notice{padding:12px 14px;border:1px solid #23664e;background:#10291f;color:#a9f5d2;border-radius:10px;margin:12px 0;font-size:12px}

.badge-status{display:inline-block;padding:3px 9px;border-radius:20px;font-size:10px;font-weight:800;text-transform:uppercase}
.badge-status.pending{background:#38260b;color:#fde68a;border:1px solid #f59e0b66}
.badge-status.paid{background:#122b4a;color:#93c5fd;border:1px solid #3b82f666}
.badge-status.delivered{background:#102d22;color:#8ef5c8;border:1px solid #10b98166}
.badge-status.cancelled{background:#3b1926;color:#ffb8c6;border:1px solid #ff627d66}

.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:16px}
.stat-card{border:1px solid var(--line);border-radius:14px;background:#0c0e17;padding:13px}
.stat-card small{display:block;color:var(--muted);font-size:10px;text-transform:uppercase;letter-spacing:.7px}
.stat-card b{display:block;font-size:21px;margin-top:4px}

.login-box{max-width:440px;margin:24px auto;padding:24px;border:1px solid #363052;border-radius:20px;background:#11131d;box-shadow:0 20px 50px #0008}
.chat-log-item{border:1px solid var(--line);border-radius:12px;padding:12px;margin-bottom:10px;background:#0b0e17}
.chat-log-item.user{border-color:#5a468f;background:#171327}
.chat-log-item small{color:var(--muted);display:block;margin-bottom:4px}

.toast{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);z-index:100;background:#202538;border:1px solid #474d68;border-radius:12px;padding:12px 17px;box-shadow:0 12px 35px #0009;font-size:12px;max-width:92%;text-align:center}

.support-launch{position:fixed;right:14px;bottom:14px;z-index:70;border:0;border-radius:50px;padding:12px 16px;color:white;font-weight:900;background:linear-gradient(120deg,#8656ee,#356ce8);box-shadow:0 10px 35px #0009}
.support-panel{position:fixed;right:14px;bottom:70px;width:min(380px,calc(100vw - 28px));height:450px;max-height:74vh;z-index:75;background:#10131e;border:1px solid #48405f;border-radius:18px;box-shadow:0 20px 60px #000b;display:none;overflow:hidden}.support-panel.open{display:flex;flex-direction:column}.support-head{padding:13px 14px;background:linear-gradient(110deg,#302052,#172444);display:flex;justify-content:space-between;align-items:center}.support-messages{padding:12px;flex:1;overflow:auto;display:flex;flex-direction:column;gap:9px}.support-msg{max-width:88%;padding:10px 12px;border-radius:12px;background:#202638;font-size:12.5px;line-height:1.5;white-space:pre-wrap}.support-msg.user{align-self:flex-end;background:#443477}.support-form{display:flex;gap:8px;padding:10px;border-top:1px solid var(--line)}.support-form input{flex:1;background:#080b13;color:white;border:1px solid var(--line);border-radius:10px;padding:10px}

.rtl{direction:rtl;text-align:right}.rtl .nav2 .brand{margin-right:0;margin-left:auto}.rtl .admin-side button{text-align:right}.rtl .stock-pill{left:auto;right:10px}

@media(min-width:900px){
 .hsearch{order:0;width:auto;flex:1;max-width:520px}
 .nav2{flex-wrap:nowrap;gap:22px}
 .nav2 .brand{margin-right:0}
 .nav-right{margin-left:auto}
 .shop-layout{grid-template-columns:260px minmax(0,1fr)}
 .shop .product-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media(min-width:1150px){.shop .product-grid{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:900px){.trust-row,.stat-grid{grid-template-columns:repeat(2,1fr)}.category-grid{grid-template-columns:repeat(3,1fr)}.product-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.admin-shell{grid-template-columns:1fr}.admin-side{display:flex;overflow:auto;gap:5px}.admin-side button{white-space:nowrap;width:auto}}
@media(max-width:620px){
 .wrap{width:97%}
 .topbar .wrap{justify-content:center}
 .topbar .wrap span:last-child{display:none}
 .hero{padding:16px 0 14px}
 .hero-box{grid-template-columns:1fr;padding:20px 16px 14px;min-height:0;border-radius:18px}
 .hero h1{font-size:44px;margin:8px 0 10px}
 .hero-copy p{font-size:13px;line-height:1.55}
 .hero-actions{margin-top:14px;gap:8px}
 .hero-actions .btn{flex:1 1 auto;padding:10px 12px;font-size:12.5px}
 .hero-art{height:155px}
 .orb{width:145px;height:145px}
 .console{width:225px;height:132px;border-radius:22px}
 .console-screen{font-size:32px}
 .floating-chip{padding:7px 10px;font-size:10px}
 .trust-row{grid-template-columns:repeat(2,1fr);gap:8px;margin-top:10px}
 .trust-item{padding:10px;gap:8px;border-radius:11px}
 .section{padding:22px 0}
 .section-title{font-size:28px}
 .category-grid{grid-template-columns:repeat(2,1fr);gap:8px}
 .category{min-height:84px;padding:10px;gap:8px;border-radius:13px}
 .category-icon{width:36px;height:36px;flex-basis:36px;font-size:17px}
 .product-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .product-info{padding:10px}
 .product-info h3{font-size:12px}
 .price{font-size:14.5px}
 .add-btn{width:30px;height:30px;font-size:17px}
 .cart-layout,.detail-top,.form-grid,.buyer-grid{grid-template-columns:1fr}
 .footer-grid{grid-template-columns:1fr 1fr;gap:16px}
 .admin-item{grid-template-columns:56px 1fr;gap:10px}
 .admin-actions{grid-column:1/-1}
}
</style>
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <span><strong id="topBadge">LEVEL UP YOUR GAME</strong> &nbsp; <span id="topSub">Digital gaming products in one place</span></span>
    <span id="topRight">Fast WhatsApp support · Prices in EGP</span>
  </div>
</div>

<header class="site-header">
  <div class="wrap nav2">
    <a class="brand" href="#" onclick="go('home');return false">
      <div class="brand-mark">G</div>
      <span>GHONEMY STORE<small>DIGITAL GAMING</small></span>
    </a>
    <div class="hsearch">
      <input id="headerSearch" type="search" placeholder="Search PSN, Xbox, Steam, FC Points..." oninput="onHeaderSearch(this.value)">
    </div>
    <div class="nav-right">
      <button class="btn small ghost" onclick="toggleLang()" id="langBtn">العربية</button>
      <button class="iconbtn" onclick="go('cart')" aria-label="Cart">
        🛒<span class="cart-count" id="cartCount">0</span>
      </button>
    </div>
  </div>
  <div class="catbar">
    <div class="wrap" id="catBar"></div>
  </div>
</header>

<main id="app" class="wrap"></main>

<button class="support-launch" onclick="toggleSupport()">💬 Support</button>
<div class="support-panel" id="supportPanel">
  <div class="support-head">
    <div>
      <strong>GHONEMY Assistant</strong>
      <small id="supportStatus">Smart Store AI · Instant Help</small>
    </div>
    <button class="btn small ghost" onclick="toggleSupport()">✕</button>
  </div>
  <div class="support-messages" id="supportMessages"></div>
  <form class="support-form" onsubmit="sendSupport(event)">
    <input id="supportInput" type="text" placeholder="Ask anything about games, prices, payments..." required>
    <button class="btn small primary" type="submit">Send</button>
  </form>
</div>

<div class="toast" id="toast" style="display:none"></div>

<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="brand" style="margin-bottom:10px">
          <div class="brand-mark">G</div>
          <span>GHONEMY STORE<small>DIGITAL GAMING</small></span>
        </div>
        <p id="footerDesc">Digital gaming gift cards, subscriptions, and top-ups across Egypt with clear EGP pricing.</p>
        <div class="footer-payments">
          <span class="payment-chip">INSTAPAY</span>
          <span class="payment-chip">VODAFONE CASH</span>
          <span class="payment-chip">TELDA</span>
          <span class="payment-chip">WHATSAPP</span>
        </div>
      </div>
      <div>
        <h4>Store</h4>
        <div class="footer-links">
          <a href="#" onclick="go('home');return false">Home</a>
          <a href="#" onclick="go('shop');return false">All Products</a>
          <a href="#" onclick="go('cart');return false">Cart</a>
        </div>
      </div>
      <div>
        <h4>Categories</h4>
        <div class="footer-links" id="footerCats"></div>
      </div>
      <div>
        <h4>Support</h4>
        <div class="footer-links">
          <a href="#" onclick="openWhatsAppOrder();return false">WhatsApp Order</a>
          <a href="#" onclick="toggleSupport();return false">Live AI Chat</a>
        </div>
      </div>
      <div>
        <h4>Payments</h4>
        <div class="footer-links">
          <span>InstaPay</span>
          <span>Vodafone Cash</span>
          <span>Telda</span>
        </div>
      </div>
    </div>
    <div class="copyright">
      <span>© 2026 GHONEMY STORE. All rights reserved.</span>
      <span>Prices in EGP · <a href="#admin" onclick="go('admin');return false" style="color:#6d758c">Admin</a></span>
    </div>
  </div>
</footer>

<script>
function makeArtPhoto(label, c1, c2, badge) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="600" height="380" viewBox="0 0 600 380">
    <defs>
      <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="${c1}"/>
        <stop offset="100%" stop-color="${c2}"/>
      </linearGradient>
    </defs>
    <rect width="600" height="380" fill="url(#g)"/>
    <circle cx="490" cy="70" r="130" fill="#ffffff" fill-opacity="0.08"/>
    <circle cx="95" cy="330" r="150" fill="#000000" fill-opacity="0.22"/>
    <rect x="38" y="38" width="524" height="304" rx="24" fill="#090b12" fill-opacity="0.35" stroke="#ffffff" stroke-opacity="0.18"/>
    <text x="68" y="102" fill="#ffffff" fill-opacity="0.75" font-family="Inter,Arial,sans-serif" font-size="18" font-weight="800" letter-spacing="3">${badge}</text>
    <text x="68" y="210" fill="#ffffff" font-family="Barlow Condensed,Impact,sans-serif" font-size="68" font-weight="800">${label}</text>
    <text x="68" y="266" fill="#e2e8f0" fill-opacity="0.85" font-family="Inter,Arial,sans-serif" font-size="22" font-weight="600">GHONEMY DIGITAL STORE · EGP</text>
  </svg>`;
  return 'data:image/svg+xml;charset=UTF-8,' + encodeURIComponent(svg);
}

const STORAGE_KEYS = {
  cats: 'ghonemy_categories_v3',
  products: 'ghonemy_products_v3',
  orders: 'ghonemy_orders_v3',
  cart: 'ghonemy_cart_v3',
  lang: 'ghonemy_lang_v3',
  chats: 'ghonemy_chats_v3',
  settings: 'ghonemy_settings_v3',
  adminAuth: 'ghonemy_admin_auth_v3',
  adminSession: 'ghonemy_admin_session_v3',
  visitorId: 'ghonemy_visitor_id_v1'
};

const DEFAULT_SETTINGS = {
  whatsapp: '201000000000',
  logo: '',
  supabaseUrl: '',
  supabaseKey: '',
  aiApiKey: '',
  topBadge: 'LEVEL UP YOUR GAME',
  topSub: 'Digital gaming products in one place',
  topRight: 'Fast WhatsApp support · Prices in EGP',
  footerDesc: 'Digital gaming gift cards, subscriptions, and top-ups across Egypt with clear EGP pricing.'
};

const DEFAULT_CATEGORIES = [
  { id: 'psn-usa', nameEn: 'PlayStation Gift Cards (USA)', nameAr: 'بطاقات بلايستيشن (أمريكي)', icon: '🎫', image: makeArtPhoto('PSN USA', '#1d4ed8', '#312e81', 'PLAYSTATION US') },
  { id: 'psn-uae', nameEn: 'PlayStation Gift Cards (UAE)', nameAr: 'بطاقات بلايستيشن (إماراتي)', icon: '🌍', image: makeArtPhoto('PSN UAE', '#0284c7', '#1e3a8a', 'PLAYSTATION UAE') },
  { id: 'ps-plus', nameEn: 'PlayStation Plus', nameAr: 'بلايستيشن بلس', icon: '⭐', image: makeArtPhoto('PS PLUS', '#eab308', '#78350f', 'SUBSCRIPTION') },
  { id: 'psn-cards', nameEn: 'PlayStation Network Cards', nameAr: 'بطاقات شبكة بلايستيشن', icon: '🎮', image: makeArtPhoto('PSN WALLET', '#4f46e5', '#0f172a', 'PS STORE') },
  { id: 'xbox', nameEn: 'Xbox Gift Cards & Subscriptions', nameAr: 'بطاقات واشتراكات إكس بوكس', icon: '🟩', image: makeArtPhoto('XBOX', '#16a34a', '#064e3b', 'GAME PASS & CODES') },
  { id: 'steam', nameEn: 'Steam Gift Cards', nameAr: 'بطاقات ستيم', icon: '🖥️', image: makeArtPhoto('STEAM', '#2563eb', '#0f172a', 'PC GAMING') },
  { id: 'nintendo', nameEn: 'Nintendo eShop', nameAr: 'نينتندو إي شوب', icon: '🍄', image: makeArtPhoto('NINTENDO', '#e11d48', '#4c0519', 'ESHOP') },
  { id: 'apple', nameEn: 'Apple & iTunes', nameAr: 'آبل وآيتونز', icon: '🍎', image: makeArtPhoto('APPLE ITUNES', '#ec4899', '#311042', 'APP & MEDIA') },
  { id: 'google-play', nameEn: 'Google Play', nameAr: 'جوجل بلاي', icon: '▶️', image: makeArtPhoto('GOOGLE PLAY', '#06b6d4', '#0f172a', 'ANDROID & GAMES') },
  { id: 'amazon', nameEn: 'Amazon Gift Cards', nameAr: 'بطاقات أمازون', icon: '📦', image: makeArtPhoto('AMAZON', '#f59e0b', '#1e293b', 'SHOPPING CARD') },
  { id: 'roblox', nameEn: 'Roblox', nameAr: 'روبلوكس', icon: '🧱', image: makeArtPhoto('ROBLOX', '#ef4444', '#18181b', 'ROBUX') },
  { id: 'pubg', nameEn: 'PUBG Mobile UC', nameAr: 'شدات ببجي موبايل', icon: '🎯', image: makeArtPhoto('PUBG UC', '#d97706', '#292524', 'MOBILE TOP-UP') },
  { id: 'freefire', nameEn: 'Free Fire Diamonds', nameAr: 'جواهر فري فاير', icon: '🔥', image: makeArtPhoto('FREE FIRE', '#f97316', '#431407', 'DIAMONDS') },
  { id: 'valorant', nameEn: 'Valorant Points', nameAr: 'نقاط فالورانت', icon: '💥', image: makeArtPhoto('VALORANT', '#f43f5e', '#1e1b4b', 'VP TOP-UP') },
  { id: 'eafc', nameEn: 'EA SPORTS FC Points', nameAr: 'نقاط EA SPORTS FC', icon: '⚽', image: makeArtPhoto('EA FC POINTS', '#10b981', '#064e3b', 'FOOTBALL') }
];

const DEFAULT_PRODUCTS = [
  { id: 'p1', titleEn: 'PSN $10 Gift Card (USA)', titleAr: 'بطاقة بلايستيشن 10$ أمريكي', catId: 'psn-usa', region: 'USA', price: 560, stock: 20, featured: true, image: makeArtPhoto('PSN $10 US', '#2563eb', '#1e1b4b', 'USA REGION'), desc: 'Digital PlayStation Network wallet code for US accounts.' },
  { id: 'p2', titleEn: 'PSN $25 Gift Card (USA)', titleAr: 'بطاقة بلايستيشن 25$ أمريكي', catId: 'psn-usa', region: 'USA', price: 1380, stock: 15, featured: true, image: makeArtPhoto('PSN $25 US', '#3b82f6', '#172554', 'USA REGION'), desc: 'Instant digital code for US PlayStation Store.' },
  { id: 'p3', titleEn: 'PSN $50 Gift Card (UAE)', titleAr: 'بطاقة بلايستيشن 50$ إماراتي', catId: 'psn-uae', region: 'UAE', price: 2720, stock: 10, featured: true, image: makeArtPhoto('PSN $50 UAE', '#0ea5e9', '#0c4a6e', 'UAE REGION'), desc: 'Digital wallet top-up for UAE PlayStation accounts.' },
  { id: 'p4', titleEn: 'PS Plus Deluxe — 1 Month', titleAr: 'بلايستيشن بلس ديلوكس — شهر', catId: 'ps-plus', region: 'Global', price: 490, stock: 25, featured: true, image: makeArtPhoto('PS PLUS 1M', '#eab308', '#422006', 'DELUXE'), desc: 'Online multiplayer, monthly games, and game catalog access.' },
  { id: 'p5', titleEn: 'Xbox Game Pass Ultimate — 1 Month', titleAr: 'إكس بوكس جيم باس ألتيميت — شهر', catId: 'xbox', region: 'Global', price: 520, stock: 18, featured: true, image: makeArtPhoto('GAME PASS', '#22c55e', '#052e16', 'XBOX & PC'), desc: 'Console, PC, and online multiplayer subscription.' },
  { id: 'p6', titleEn: 'EA Sports FC Points — 1050', titleAr: 'نقاط إي إيه سبورتس إف سي — 1050', catId: 'eafc', region: 'Global', price: 590, stock: 30, featured: true, image: makeArtPhoto('1050 FC PTS', '#10b981', '#022c22', 'EA SPORTS FC'), desc: 'In-game points delivered fast after order confirmation.' }
];

const DEFAULT_CHATS = [
  { role: 'bot', visitor: 'System', text: 'Hey! Ask me anything—whether it is about PSN/Xbox/Steam/FC Points, prices in EGP, InstaPay/Vodafone Cash/Telda, or general questions.', time: 'Welcome' }
];

function getVisitorId() {
  let id = localStorage.getItem(STORAGE_KEYS.visitorId);
  if (!id) {
    id = 'Visitor-' + Math.floor(1000 + Math.random() * 9000);
    localStorage.setItem(STORAGE_KEYS.visitorId, id);
  }
  return id;
}

let sbClient = null;

let state = {
  view: window.location.hash === '#admin' ? 'admin' : 'home',
  lang: localStorage.getItem(STORAGE_KEYS.lang) || 'en',
  settings: { ...DEFAULT_SETTINGS, ...loadJson(STORAGE_KEYS.settings, DEFAULT_SETTINGS) },
  categories: loadJson(STORAGE_KEYS.cats, DEFAULT_CATEGORIES),
  products: loadJson(STORAGE_KEYS.products, DEFAULT_PRODUCTS),
  orders: loadJson(STORAGE_KEYS.orders, []),
  cart: loadJson(STORAGE_KEYS.cart, []),
  chats: loadJson(STORAGE_KEYS.chats, DEFAULT_CHATS),
  adminCreds: loadJson(STORAGE_KEYS.adminAuth, null),
  adminAuthed: sessionStorage.getItem(STORAGE_KEYS.adminSession) === '1',
  shop: { cat: 'all', q: '', sort: 'featured' },
  selectedProductId: null,
  adminTab: 'orders',
  editingCatId: null,
  editingProdId: null,
  checkoutPayment: 'InstaPay',
  buyerName: '',
  buyerPhone: '',
  visitorId: getVisitorId(),
  cloudConnected: false
};

function loadJson(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : structuredClone(fallback);
  } catch {
    return structuredClone(fallback);
  }
}

function saveState() {
  localStorage.setItem(STORAGE_KEYS.cats, JSON.stringify(state.categories));
  localStorage.setItem(STORAGE_KEYS.products, JSON.stringify(state.products));
  localStorage.setItem(STORAGE_KEYS.orders, JSON.stringify(state.orders));
  localStorage.setItem(STORAGE_KEYS.cart, JSON.stringify(state.cart));
  localStorage.setItem(STORAGE_KEYS.lang, state.lang);
  localStorage.setItem(STORAGE_KEYS.chats, JSON.stringify(state.chats));
  localStorage.setItem(STORAGE_KEYS.settings, JSON.stringify(state.settings));
  if (state.adminCreds) {
    localStorage.setItem(STORAGE_KEYS.adminAuth, JSON.stringify(state.adminCreds));
  }
}

function normalizeSupabaseUrl(raw) {
  let u = String(raw || '').trim();
  if (!u) return '';
  if (!/^https?:\/\//i.test(u)) {
    if (!u.includes('.')) u = `https://${u}.supabase.co`;
    else u = `https://${u}`;
  }
  return u.replace(/\/+$/, '');
}

function initSupabase() {
  const url = normalizeSupabaseUrl(state.settings.supabaseUrl);
  const key = (state.settings.supabaseKey || '').trim();
  if (url && key && window.supabase && typeof window.supabase.createClient === 'function') {
    try {
      sbClient = window.supabase.createClient(url, key);
      state.cloudConnected = true;
      syncFromCloud();
    } catch {
      sbClient = null;
      state.cloudConnected = false;
    }
  } else {
    sbClient = null;
    state.cloudConnected = false;
  }
}

async function syncFromCloud() {
  if (!sbClient) return;
  try {
    const [ordRes, chatRes] = await Promise.all([
      sbClient.from('orders').select('*').order('created_at', { ascending: false }).limit(200),
      sbClient.from('chats').select('*').order('created_at', { ascending: true }).limit(300)
    ]);
    if (ordRes.data && Array.isArray(ordRes.data)) {
      state.orders = ordRes.data.map(r => ({
        id: String(r.order_code || r.id),
        dbId: r.id,
        customer: r.customer || 'Customer',
        phone: r.phone || '',
        payment: r.payment || 'InstaPay',
        items: r.items || '',
        total: Number(r.total || 0),
        status: r.status || 'pending',
        createdAt: r.created_at ? new Date(r.created_at).toLocaleString() : ''
      }));
    }
    if (chatRes.data && Array.isArray(chatRes.data) && chatRes.data.length) {
      state.chats = chatRes.data.map(r => ({
        dbId: r.id,
        role: r.role || 'user',
        visitor: r.visitor || 'Customer',
        text: r.text || '',
        time: r.created_at ? new Date(r.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : ''
      }));
      renderSupportBox();
    }
    saveState();
    if (state.view === 'admin') renderApp();
  } catch (err) {
    console.warn('Cloud sync skipped:', err);
  }
}

async function pushOrderToCloud(order) {
  if (!sbClient) return;
  try {
    await sbClient.from('orders').insert([{
      order_code: order.id,
      customer: order.customer,
      phone: order.phone || '',
      payment: order.payment,
      items: order.items,
      total: order.total,
      status: order.status
    }]);
  } catch (err) {
    console.warn('Order cloud insert failed:', err);
  }
}

async function pushChatToCloud(msg) {
  if (!sbClient) return;
  try {
    await sbClient.from('chats').insert([{
      role: msg.role,
      visitor: msg.visitor || state.visitorId,
      text: msg.text
    }]);
  } catch (err) {
    console.warn('Chat cloud insert failed:', err);
  }
}

function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.style.display = 'block';
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => { el.style.display = 'none'; }, 2800);
}

function catName(cat) {
  return state.lang === 'ar' ? (cat.nameAr || cat.nameEn) : cat.nameEn;
}

function prodTitle(p) {
  return state.lang === 'ar' ? (p.titleAr || p.titleEn) : p.titleEn;
}

function go(view, opts = {}) {
  state.view = view;
  if (opts.cat !== undefined) state.shop.cat = opts.cat;
  if (opts.productId) state.selectedProductId = opts.productId;
  if (view === 'admin' && sbClient) syncFromCloud();
  renderAll();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

window.addEventListener('hashchange', () => {
  if (window.location.hash === '#admin') go('admin');
});

function toggleLang() {
  state.lang = state.lang === 'en' ? 'ar' : 'en';
  document.documentElement.lang = state.lang;
  document.body.classList.toggle('rtl', state.lang === 'ar');
  document.getElementById('langBtn').textContent = state.lang === 'en' ? 'العربية' : 'English';
  saveState();
  renderAll();
}

function onHeaderSearch(val) {
  state.shop.q = val.trim();
  if (state.view !== 'shop') state.view = 'shop';
  renderApp();
}

function addToCart(prodId, e) {
  if (e) e.stopPropagation();
  const prod = state.products.find(p => p.id === prodId);
  if (!prod) return;
  if (Number(prod.stock) <= 0) {
    showToast(state.lang === 'ar' ? 'هذا المنتج غير متوفر حالياً' : 'This item is currently out of stock');
    return;
  }
  const existing = state.cart.find(item => item.id === prodId);
  if (existing) existing.qty += 1;
  else state.cart.push({ id: prodId, qty: 1 });
  saveState();
  updateCartBadge();
  showToast(state.lang === 'ar' ? 'تمت الإضافة إلى السلة' : `Added ${prodTitle(prod)} to cart`);
}

function updateQty(prodId, delta) {
  const idx = state.cart.findIndex(item => item.id === prodId);
  if (idx === -1) return;
  state.cart[idx].qty += delta;
  if (state.cart[idx].qty <= 0) state.cart.splice(idx, 1);
  saveState();
  renderAll();
}

function updateCartBadge() {
  const total = state.cart.reduce((sum, i) => sum + i.qty, 0);
  document.getElementById('cartCount').textContent = total;
}

function applyChromeSettings() {
  document.getElementById('topBadge').textContent = state.settings.topBadge || DEFAULT_SETTINGS.topBadge;
  document.getElementById('topSub').textContent = state.settings.topSub || DEFAULT_SETTINGS.topSub;
  document.getElementById('topRight').textContent = state.settings.topRight || DEFAULT_SETTINGS.topRight;
  document.getElementById('footerDesc').textContent = state.settings.footerDesc || DEFAULT_SETTINGS.footerDesc;
  const customLogo = (state.settings.logo || '').trim();
  document.querySelectorAll('.brand-mark').forEach(mark => {
    if (customLogo) {
      mark.style.background = '#121522';
      mark.innerHTML = `<img src="${escapeAttr(customLogo)}" alt="GHONEMY STORE Logo" onerror="this.parentElement.style.background='linear-gradient(140deg,#9b67ff,#426dff)';this.parentElement.textContent='G'">`;
    } else {
      mark.style.background = 'linear-gradient(140deg,#9b67ff,#426dff)';
      mark.textContent = 'G';
    }
  });
}

function renderCatBarAndFooter() {
  const bar = document.getElementById('catBar');
  const foot = document.getElementById('footerCats');
  bar.innerHTML = `<a href="#" onclick="go('shop',{cat:'all'});return false">${state.lang === 'ar' ? 'الكل' : 'All'}</a>` +
    state.categories.map(c => `<a href="#" onclick="go('shop',{cat:'${c.id}'});return false">${escapeHtml(catName(c))}</a>`).join('');
  foot.innerHTML = state.categories.slice(0, 6).map(c =>
    `<a href="#" onclick="go('shop',{cat:'${c.id}'});return false">${escapeHtml(catName(c))}</a>`
  ).join('');
}

function renderCategoryCard(cat) {
  const count = state.products.filter(p => p.catId === cat.id).length;
  const bgStyle = cat.image ? `--cat-bg:url("${escapeAttr(cat.image)}")` : '';
  const iconContent = cat.image
    ? `<img src="${escapeAttr(cat.image)}" alt="${escapeAttr(catName(cat))}" onerror="this.parentElement.textContent='${escapeAttr(cat.icon || '🎮')}'">`
    : (cat.icon || '🎮');
  return `
    <div class="category" style="${bgStyle}" onclick="go('shop',{cat:'${cat.id}'})">
      <div class="category-icon">${iconContent}</div>
      <div>
        <b>${escapeHtml(catName(cat))}</b>
        <small>${count} ${state.lang === 'ar' ? 'منتج' : (count === 1 ? 'product' : 'products')}</small>
      </div>
    </div>
  `;
}

function renderProductCard(p) {
  const cat = state.categories.find(c => c.id === p.catId);
  const stock = Number(p.stock ?? 0);
  let pill = '';
  if (stock <= 0) pill = `<span class="stock-pill out">${state.lang === 'ar' ? 'نفد المخزون' : 'Out of Stock'}</span>`;
  else if (stock <= 3) pill = `<span class="stock-pill low">${state.lang === 'ar' ? 'كمية محدودة' : `Only ${stock} left`}</span>`;
  else if (p.featured) pill = `<span class="stock-pill feat">${state.lang === 'ar' ? 'مميز' : 'Featured'}</span>`;

  const imgHtml = p.image
    ? `<img src="${escapeAttr(p.image)}" alt="${escapeAttr(prodTitle(p))}" onerror="this.outerHTML='<div class=product-placeholder>${escapeAttr(cat?.icon || '🎮')}</div>'">`
    : `<div class="product-placeholder">${escapeHtml(cat?.icon || '🎮')}</div>`;

  return `
    <div class="product-card" onclick="go('product',{productId:'${p.id}'})">
      <div class="product-visual">${pill}${imgHtml}</div>
      <div class="product-info">
        <div class="product-meta">${escapeHtml(cat ? catName(cat) : '')} ${p.region ? '· ' + escapeHtml(p.region) : ''}</div>
        <h3>${escapeHtml(prodTitle(p))}</h3>
        <div class="product-bottom">
          <div class="price">${Number(p.price).toLocaleString()} <small>EGP</small></div>
          <button class="add-btn" ${stock <= 0 ? 'disabled' : ''} onclick="addToCart('${p.id}',event)" aria-label="Add">+</button>
        </div>
      </div>
    </div>
  `;
}

function renderHome() {
  const featuredList = state.products.filter(p => p.featured);
  const displayList = (featuredList.length ? featuredList : state.products).slice(0, 8);

  return `
    <section class="hero">
      <div class="hero-box">
        <div class="hero-copy">
          <div class="eyebrow">${state.lang === 'ar' ? 'متجر البطاقات الرقمية' : 'DIGITAL GAMING STORE'}</div>
          <h1 class="display">${state.lang === 'ar' ? 'بطاقاتك <em>الرقمية</em> في ثوانٍ' : 'LEVEL UP YOUR <em>GAME</em>'}</h1>
          <p>${state.lang === 'ar' ? 'بطاقات بلايستيشن، إكس بوكس، ستيم، وشحن الألعاب بأسعار واضحة بالجنيه المصري ودعم سريع عبر واتساب.' : 'Gift cards, subscriptions, and in-game top-ups across Egypt with transparent EGP pricing and fast support.'}</p>
          <div class="hero-actions">
            <button class="btn primary" onclick="go('shop',{cat:'all'})">${state.lang === 'ar' ? 'تصفح المنتجات' : 'Browse Catalog'}</button>
            <button class="btn" onclick="openWhatsAppOrder()">${state.lang === 'ar' ? 'اطلب عبر واتساب' : 'Order via WhatsApp'}</button>
          </div>
        </div>
        <div class="hero-art">
          <div class="orb"></div>
          <div class="console"><div class="console-screen">🎮</div></div>
          <div class="floating-chip chip-one">⚡ Instant EGP Pricing</div>
          <div class="floating-chip chip-two">💬 InstaPay · Vodafone Cash</div>
        </div>
      </div>
      <div class="trust-row">
        <div class="trust-item"><div class="trust-icon">⚡</div><div><b>Fast Delivery</b><small>Quick digital code fulfillment</small></div></div>
        <div class="trust-item"><div class="trust-icon">💳</div><div><b>Local Payments</b><small>InstaPay, Vodafone Cash, Telda</small></div></div>
        <div class="trust-item"><div class="trust-icon">🌍</div><div><b>Multiple Regions</b><small>USA, UAE, Global & more</small></div></div>
        <div class="trust-item"><div class="trust-icon">💬</div><div><b>Direct Support</b><small>WhatsApp & live AI help</small></div></div>
      </div>
    </section>

    <section class="section">
      <div class="section-head">
        <div>
          <div class="eyebrow">${state.lang === 'ar' ? 'الأقسام' : 'CATEGORIES'}</div>
          <h2 class="section-title display">${state.lang === 'ar' ? 'اختر القسم' : 'Shop by Category'}</h2>
        </div>
        <button class="btn small" onclick="go('shop',{cat:'all'})">${state.lang === 'ar' ? 'عرض الكل' : 'View All'}</button>
      </div>
      <div class="category-grid">
        ${state.categories.map(renderCategoryCard).join('')}
      </div>
    </section>

    <section class="section">
      <div class="section-head">
        <div>
          <div class="eyebrow">${state.lang === 'ar' ? 'الأكثر طلباً' : 'FEATURED'}</div>
          <h2 class="section-title display">${state.lang === 'ar' ? 'منتجات مميزة' : 'Popular Products'}</h2>
        </div>
        <button class="btn small" onclick="go('shop',{cat:'all'})">${state.lang === 'ar' ? 'كل المنتجات' : 'All Products'}</button>
      </div>
      <div class="product-grid">
        ${displayList.map(renderProductCard).join('')}
      </div>
    </section>
  `;
}

function renderShop() {
  const q = state.shop.q.toLowerCase();
  let list = state.products.filter(p => {
    const matchCat = state.shop.cat === 'all' || p.catId === state.shop.cat;
    const matchQ = !q || prodTitle(p).toLowerCase().includes(q) || (p.region || '').toLowerCase().includes(q);
    return matchCat && matchQ;
  });
  if (state.shop.sort === 'price-asc') list.sort((a, b) => a.price - b.price);
  else if (state.shop.sort === 'price-desc') list.sort((a, b) => b.price - a.price);
  else list.sort((a, b) => (b.featured ? 1 : 0) - (a.featured ? 1 : 0));

  const activeCat = state.categories.find(c => c.id === state.shop.cat);
  return `
    <section class="view shop">
      <div class="crumb"><a href="#" onclick="go('home');return false">Home</a> / <span>Catalog</span></div>
      <h1 class="shop-title display">${activeCat ? escapeHtml(catName(activeCat)) : 'All Products'}</h1>
      <div class="shop-layout">
        <aside class="filters">
          <details open>
            <summary>Filters</summary>
            <div class="fgroup">
              <h4>Categories</h4>
              <label class="opt">
                <input type="radio" name="fcat" ${state.shop.cat === 'all' ? 'checked' : ''} onchange="go('shop',{cat:'all'})">
                <span>All Categories</span>
                <em>${state.products.length}</em>
              </label>
              ${state.categories.map(c => {
                const n = state.products.filter(p => p.catId === c.id).length;
                return `<label class="opt">
                  <input type="radio" name="fcat" ${state.shop.cat === c.id ? 'checked' : ''} onchange="go('shop',{cat:'${c.id}'})">
                  <span>${escapeHtml(catName(c))}</span>
                  <em>${n}</em>
                </label>`;
              }).join('')}
            </div>
          </details>
        </aside>
        <div>
          <div class="sortbar">
            <span>${list.length} results</span>
            <label>Sort:
              <select class="control" onchange="state.shop.sort=this.value;renderApp()">
                <option value="featured" ${state.shop.sort === 'featured' ? 'selected' : ''}>Featured</option>
                <option value="price-asc" ${state.shop.sort === 'price-asc' ? 'selected' : ''}>Price: Low to High</option>
                <option value="price-desc" ${state.shop.sort === 'price-desc' ? 'selected' : ''}>Price: High to Low</option>
              </select>
            </label>
          </div>
          <div class="product-grid">
            ${list.length ? list.map(renderProductCard).join('') : `<div class="empty-state" style="grid-column:1/-1"><div class="big">🔍</div>No matching products found.</div>`}
          </div>
        </div>
      </div>
    </section>
  `;
}

function renderProductDetail() {
  const p = state.products.find(x => x.id === state.selectedProductId) || state.products[0];
  if (!p) return renderShop();
  const cat = state.categories.find(c => c.id === p.catId);
  const stock = Number(p.stock ?? 0);
  const imgHtml = p.image
    ? `<img src="${escapeAttr(p.image)}" alt="${escapeAttr(prodTitle(p))}">`
    : `<div style="font-size:72px">${escapeHtml(cat?.icon || '🎮')}</div>`;
  return `
    <section class="view">
      <div class="crumb"><a href="#" onclick="go('home');return false">Home</a> / <a href="#" onclick="go('shop',{cat:'${p.catId}'});return false">${escapeHtml(cat ? catName(cat) : 'Shop')}</a> / <span>${escapeHtml(prodTitle(p))}</span></div>
      <div class="detail-top">
        <div class="detail-gallery">
          <div class="detail-main-image">${imgHtml}</div>
        </div>
        <div class="detail-copy">
          <div class="eyebrow">${escapeHtml(cat ? catName(cat) : 'DIGITAL CODE')}</div>
          <h1 class="display">${escapeHtml(prodTitle(p))}</h1>
          <p class="detail-description">${escapeHtml(p.desc || 'Digital gaming code / top-up.')}</p>
          <div class="detail-price">${Number(p.price).toLocaleString()} EGP</div>

          <div class="buyer-box">
            <div class="buyer-grid">
              <div class="field">
                <label>Your Name</label>
                <input id="detailBuyerName" type="text" value="${escapeAttr(state.buyerName)}" placeholder="Enter your name" oninput="state.buyerName=this.value;hideInfoError('detailInfoError')">
              </div>
              <div class="field">
                <label>Phone Number</label>
                <input id="detailBuyerPhone" type="tel" value="${escapeAttr(state.buyerPhone)}" placeholder="01012345678" oninput="state.buyerPhone=this.value;hideInfoError('detailInfoError')">
              </div>
            </div>
            <div id="detailInfoError" class="field-error">type info to complete order</div>
          </div>

          <div class="detail-actions">
            <button class="btn primary" ${stock <= 0 ? 'disabled' : ''} onclick="addToCart('${p.id}')">${stock > 0 ? 'Add to Cart' : 'Out of Stock'}</button>
            <button class="btn" onclick="openWhatsAppOrder('${p.id}','detailInfoError')">Order on WhatsApp</button>
          </div>
          <div class="detail-facts">
            <div class="detail-fact"><small>Region</small><b>${escapeHtml(p.region || 'Global')}</b></div>
            <div class="detail-fact"><small>Availability</small><b>${stock > 0 ? 'In Stock (' + stock + ')' : 'Out of Stock'}</b></div>
          </div>
        </div>
      </div>
    </section>
  `;
}

function hideInfoError(id) {
  const el = document.getElementById(id);
  if (el) el.classList.remove('show');
}

function validateBuyerInfo(nameVal, phoneVal, errorId) {
  const cleanName = (nameVal || '').trim();
  const cleanPhone = (phoneVal || '').trim();
  if (!cleanName || !cleanPhone) {
    const errEl = document.getElementById(errorId);
    if (errEl) errEl.classList.add('show');
    showToast('type info to complete order');
    return null;
  }
  state.buyerName = cleanName;
  state.buyerPhone = cleanPhone;
  return { name: cleanName, phone: cleanPhone };
}

function renderCart() {
  if (!state.cart.length) {
    return `
      <section class="view">
        <div class="page-heading"><div class="eyebrow">CART</div><h1 class="display">Your Cart</h1></div>
        <div class="panel empty-state">
          <div class="big">🛒</div>
          <p>Your cart is empty.</p>
          <button class="btn primary" onclick="go('shop',{cat:'all'})">Browse Products</button>
        </div>
      </section>
    `;
  }
  let subtotal = 0;
  const rows = state.cart.map(item => {
    const p = state.products.find(x => x.id === item.id);
    if (!p) return '';
    const lineTotal = p.price * item.qty;
    subtotal += lineTotal;
    return `
      <div class="cart-row">
        <div>
          <b>${escapeHtml(prodTitle(p))}</b>
          <small>${Number(p.price).toLocaleString()} EGP each</small>
        </div>
        <div class="qty">
          <button onclick="updateQty('${p.id}',-1)">-</button>
          <span>${item.qty}</span>
          <button onclick="updateQty('${p.id}',1)">+</button>
        </div>
        <div class="row-total"><b>${lineTotal.toLocaleString()} EGP</b></div>
      </div>
    `;
  }).join('');

  return `
    <section class="view">
      <div class="page-heading"><div class="eyebrow">CHECKOUT</div><h1 class="display">Your Cart</h1></div>
      <div class="cart-layout">
        <div class="panel">${rows}</div>
        <div class="panel">
          <h3>Order Summary</h3>
          <div class="field" style="margin-bottom:10px">
            <label>Your Name</label>
            <input id="checkoutName" type="text" value="${escapeAttr(state.buyerName)}" placeholder="Enter your name" oninput="state.buyerName=this.value;hideInfoError('cartInfoError')">
          </div>
          <div class="field" style="margin-bottom:10px">
            <label>Phone Number</label>
            <input id="checkoutPhone" type="tel" value="${escapeAttr(state.buyerPhone)}" placeholder="01012345678" oninput="state.buyerPhone=this.value;hideInfoError('cartInfoError')">
          </div>
          <div class="field" style="margin-bottom:12px">
            <label>Preferred Payment Method</label>
            <select id="checkoutPay" onchange="state.checkoutPayment=this.value">
              <option value="InstaPay" ${state.checkoutPayment === 'InstaPay' ? 'selected' : ''}>InstaPay</option>
              <option value="Vodafone Cash" ${state.checkoutPayment === 'Vodafone Cash' ? 'selected' : ''}>Vodafone Cash</option>
              <option value="Telda" ${state.checkoutPayment === 'Telda' ? 'selected' : ''}>Telda</option>
            </select>
          </div>
          <div id="cartInfoError" class="field-error">type info to complete order</div>
          <div class="summary-line"><span>Subtotal</span><b>${subtotal.toLocaleString()} EGP</b></div>
          <div class="summary-line summary-total"><span>Total</span><span>${subtotal.toLocaleString()} EGP</span></div>
          <button class="btn primary" style="width:100%;margin-top:12px" onclick="checkoutAndWhatsApp()">Place Order & Open WhatsApp</button>
        </div>
      </div>
    </section>
  `;
}

function renderAdminLogin() {
  const isFirstSetup = !state.adminCreds;
  return `
    <section class="view">
      <div class="login-box">
        <div class="eyebrow">${isFirstSetup ? 'FIRST-TIME ADMIN SETUP' : 'PROTECTED AREA'}</div>
        <h2 class="display" style="font-size:36px;margin:6px 0 10px">${isFirstSetup ? 'Set Admin Login' : 'Admin Sign In'}</h2>
        <p class="muted" style="font-size:12px;margin-top:0">
          ${isFirstSetup
            ? 'Enter your admin email and password once to lock the dashboard with your credentials.'
            : 'Sign in with your admin email and password to manage categories, products, orders, and settings.'}
        </p>
        <form class="form-grid" onsubmit="handleAdminLogin(event)">
          <div class="field full">
            <label>Admin Email</label>
            <input id="adminLoginEmail" type="email" required placeholder="you@example.com">
          </div>
          <div class="field full">
            <label>Admin Password</label>
            <input id="adminLoginPass" type="password" required placeholder="••••••••">
          </div>
          <div class="field full">
            <button class="btn primary" type="submit" style="width:100%">${isFirstSetup ? 'Save & Unlock Admin' : 'Unlock Dashboard'}</button>
          </div>
        </form>
      </div>
    </section>
  `;
}

function handleAdminLogin(e) {
  e.preventDefault();
  const email = document.getElementById('adminLoginEmail').value.trim().toLowerCase();
  const password = document.getElementById('adminLoginPass').value;
  if (!email || !password) return;

  if (!state.adminCreds) {
    state.adminCreds = { email, password };
    state.adminAuthed = true;
    sessionStorage.setItem(STORAGE_KEYS.adminSession, '1');
    saveState();
    showToast('Admin credentials saved & unlocked!');
    renderApp();
    return;
  }

  if (email === state.adminCreds.email && password === state.adminCreds.password) {
    state.adminAuthed = true;
    sessionStorage.setItem(STORAGE_KEYS.adminSession, '1');
    showToast('Welcome back!');
    renderApp();
  } else {
    showToast('Incorrect admin email or password');
  }
}

function logoutAdmin() {
  state.adminAuthed = false;
  sessionStorage.removeItem(STORAGE_KEYS.adminSession);
  showToast('Admin locked');
  go('home');
}

function renderAdmin() {
  if (!state.adminAuthed) return renderAdminLogin();

  const pendingOrders = state.orders.filter(o => o.status === 'pending').length;

  return `
    <section class="view">
      <div class="admin-top">
        <div>
          <div class="eyebrow">STORE MANAGEMENT ${state.cloudConnected ? '· 🟢 CLOUD SYNCED' : '· 🟡 LOCAL BROWSER ONLY'}</div>
          <h1 class="display" style="font-size:42px;margin:4px 0 0">Admin Dashboard</h1>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          ${state.cloudConnected ? `<button class="btn small primary" onclick="syncFromCloud();showToast('Synced latest orders & chats!')">🔄 Refresh Cloud</button>` : ''}
          <button class="btn small ghost" onclick="logoutAdmin()">🔒 Lock Admin</button>
          <button class="btn small ghost" onclick="resetDemoData()">Reset Default Data</button>
        </div>
      </div>
      ${!state.cloudConnected ? `<div class="notice"><strong>Want to see orders & AI chats from ALL visitors/phones?</strong> Add your free Supabase URL & Anon Key in <strong>Settings & Cloud</strong> so every customer order and chat saves to your shared database automatically!</div>` : ''}
      <div class="admin-shell">
        <aside class="admin-side">
          <button class="btn ${state.adminTab === 'orders' ? 'active' : ''}" onclick="state.adminTab='orders';renderApp()">📦 <span>Orders (${pendingOrders ? pendingOrders + ' new' : state.orders.length})</span></button>
          <button class="btn ${state.adminTab === 'categories' ? 'active' : ''}" onclick="state.adminTab='categories';state.editingCatId=null;renderApp()">🖼️ <span>Categories & Photos</span></button>
          <button class="btn ${state.adminTab === 'products' ? 'active' : ''}" onclick="state.adminTab='products';state.editingProdId=null;renderApp()">🎮 <span>Products & Stock</span></button>
          <button class="btn ${state.adminTab === 'chats' ? 'active' : ''}" onclick="state.adminTab='chats';renderApp()">💬 <span>AI Chats (${state.chats.length})</span></button>
          <button class="btn ${state.adminTab === 'settings' ? 'active' : ''}" onclick="state.adminTab='settings';renderApp()">⚙️ <span>Settings & Cloud</span></button>
        </aside>
        <div class="admin-main">
          ${state.adminTab === 'orders' ? renderAdminOrders() : ''}
          ${state.adminTab === 'categories' ? renderAdminCategories() : ''}
          ${state.adminTab === 'products' ? renderAdminProducts() : ''}
          ${state.adminTab === 'chats' ? renderAdminChats() : ''}
          ${state.adminTab === 'settings' ? renderAdminSettings() : ''}
        </div>
      </div>
    </section>
  `;
}

function renderAdminOrders() {
  const totalRevenue = state.orders
    .filter(o => o.status === 'paid' || o.status === 'delivered')
    .reduce((sum, o) => sum + Number(o.total || 0), 0);
  const pendingCount = state.orders.filter(o => o.status === 'pending').length;
  const deliveredCount = state.orders.filter(o => o.status === 'delivered').length;

  return `
    <div class="stat-grid">
      <div class="stat-card"><small>Total Orders</small><b>${state.orders.length}</b></div>
      <div class="stat-card"><small>Pending Payment</small><b style="color:#fde68a">${pendingCount}</b></div>
      <div class="stat-card"><small>Delivered</small><b style="color:#8ef5c8">${deliveredCount}</b></div>
      <div class="stat-card"><small>Confirmed Revenue</small><b>${totalRevenue.toLocaleString()} EGP</b></div>
    </div>

    <div class="panel" style="margin-bottom:18px">
      <h3>Automatic & Manual Orders (${state.orders.length})</h3>
      <p class="muted" style="font-size:12px;margin-top:0">
        Every time a customer enters their name & phone and clicks <strong>Order on WhatsApp</strong> or <strong>Place Order & Open WhatsApp</strong>, their order is saved here automatically!
      </p>
      ${state.orders.length ? state.orders.map(o => `
        <div class="admin-item" style="grid-template-columns:1fr auto">
          <div>
            <b>#${escapeHtml(o.id)} · ${escapeHtml(o.customer || 'Customer')}${o.phone ? ' (' + escapeHtml(o.phone) + ')' : ''}</b>
            <small>${escapeHtml(o.items)} — <strong>${Number(o.total).toLocaleString()} EGP</strong> (${escapeHtml(o.payment || 'InstaPay')})</small>
            <small>${escapeHtml(o.createdAt || '')} · <span class="badge-status ${escapeAttr(o.status)}">${escapeHtml(o.status)}</span></small>
          </div>
          <div class="admin-actions">
            <select class="control" style="background:#090b12;color:#fff;border:1px solid var(--line);border-radius:9px;padding:6px 9px;font-size:12px" onchange="setOrderStatus('${o.id}',this.value)">
              <option value="pending" ${o.status === 'pending' ? 'selected' : ''}>Pending</option>
              <option value="paid" ${o.status === 'paid' ? 'selected' : ''}>Paid</option>
              <option value="delivered" ${o.status === 'delivered' ? 'selected' : ''}>Delivered</option>
              <option value="cancelled" ${o.status === 'cancelled' ? 'selected' : ''}>Cancelled</option>
            </select>
            <button class="btn small danger" onclick="deleteOrder('${o.id}')">Delete</button>
          </div>
        </div>
      `).join('') : `<div class="empty-state">No orders yet. Once a customer enters their info and orders on WhatsApp or from the Cart, it appears here automatically.</div>`}
    </div>

    <div class="panel">
      <h3>+ Add Custom / DM Order Manually</h3>
      <form class="form-grid" onsubmit="addManualOrder(event)">
        <div class="field">
          <label>Customer Name</label>
          <input id="ordCust" type="text" required placeholder="e.g. Omar">
        </div>
        <div class="field">
          <label>Phone Number</label>
          <input id="ordPhone" type="tel" required placeholder="01012345678">
        </div>
        <div class="field">
          <label>Payment Method</label>
          <select id="ordPay">
            <option value="InstaPay">InstaPay</option>
            <option value="Vodafone Cash">Vodafone Cash</option>
            <option value="Telda">Telda</option>
          </select>
        </div>
        <div class="field">
          <label>Items Ordered</label>
          <input id="ordItems" type="text" required placeholder="e.g. PSN $25 USA x1">
        </div>
        <div class="field full">
          <label>Total (EGP)</label>
          <input id="ordTotal" type="number" min="0" required placeholder="1380">
        </div>
        <div class="field full">
          <button class="btn" type="submit">Add Manual Order</button>
        </div>
      </form>
    </div>
  `;
}

function recordOrderAutomatically({ customer, phone, payment, items, total }) {
  const order = {
    id: String(Math.floor(1000 + Math.random() * 9000)),
    customer: customer || state.visitorId,
    phone: phone || '',
    payment: payment || 'WhatsApp Direct',
    items,
    total: Number(total) || 0,
    status: 'pending',
    createdAt: new Date().toLocaleString()
  };
  state.orders.unshift(order);
  saveState();
  pushOrderToCloud(order);
  return order;
}

function addManualOrder(e) {
  e.preventDefault();
  recordOrderAutomatically({
    customer: document.getElementById('ordCust').value.trim(),
    phone: document.getElementById('ordPhone').value.trim(),
    payment: document.getElementById('ordPay').value,
    items: document.getElementById('ordItems').value.trim(),
    total: Number(document.getElementById('ordTotal').value) || 0
  });
  showToast('Order logged!');
  renderApp();
}

async function setOrderStatus(id, status) {
  const o = state.orders.find(x => x.id === id);
  if (!o) return;
  o.status = status;
  saveState();
  if (sbClient) {
    try {
      await sbClient.from('orders').update({ status }).eq('order_code', id);
    } catch {}
  }
  showToast(`Order #${id} marked ${status}`);
  renderApp();
}

async function deleteOrder(id) {
  state.orders = state.orders.filter(o => o.id !== id);
  saveState();
  if (sbClient) {
    try {
      await sbClient.from('orders').delete().eq('order_code', id);
    } catch {}
  }
  showToast('Order removed');
  renderApp();
}

function renderAdminCategories() {
  const editing = state.categories.find(c => c.id === state.editingCatId) || null;
  const currentImg = editing ? (editing.image || '') : '';
  const previewSrc = currentImg ? escapeAttr(currentImg) : '';

  return `
    <div class="panel" style="margin-bottom:18px">
      <h3>${editing ? `Edit Category — ${escapeHtml(editing.nameEn)}` : 'Edit Category Photo'}</h3>
      <p class="muted" style="font-size:12px;margin-top:0">
        Click <strong>Edit Photo</strong> on any category below, then paste a photo URL or upload a photo file from your device.
      </p>
      ${editing ? `
        <form class="form-grid" onsubmit="saveCategoryPhoto(event,'${editing.id}')">
          <div class="field">
            <label>Category Name (EN)</label>
            <input id="catNameEnInput" type="text" value="${escapeAttr(editing.nameEn)}" required>
          </div>
          <div class="field">
            <label>Category Name (AR)</label>
            <input id="catNameArInput" type="text" value="${escapeAttr(editing.nameAr || '')}">
          </div>
          <div class="field full">
            <label>Photo URL (https://... or images/...)</label>
            <input id="catImgUrlInput" type="text" value="${escapeAttr(editing.image || '')}" placeholder="https://example.com/psn-card.jpg" oninput="updateCatPreview(this.value)">
          </div>
          <div class="field full">
            <label>Or Upload Photo File (JPG, PNG, WEBP)</label>
            <input id="catImgFileInput" type="file" accept="image/*" onchange="handleCatFileUpload(event)">
          </div>
          <div class="field full">
            <label>Live Preview</label>
            <div style="display:flex;align-items:center;gap:14px;padding:12px;border:1px solid var(--line);border-radius:12px;background:#090b12">
              <img id="catEditPreview" src="${previewSrc}" alt="Preview" style="width:110px;height:70px;object-fit:cover;border-radius:10px;border:1px solid var(--line);display:${previewSrc ? 'block' : 'none'}">
              <span id="catEditNoImg" class="muted" style="font-size:12px;display:${previewSrc ? 'none' : 'inline'}">No photo set yet — showing fallback icon (${escapeHtml(editing.icon || '🎮')})</span>
            </div>
          </div>
          <div class="field full" style="flex-direction:row;gap:10px;flex-wrap:wrap">
            <button class="btn primary" type="submit">Save Category</button>
            <button class="btn danger" type="button" onclick="clearCategoryPhoto('${editing.id}')">Remove Photo</button>
            <button class="btn ghost" type="button" onclick="state.editingCatId=null;renderApp()">Cancel</button>
          </div>
        </form>
      ` : `<div class="notice">Select <strong>Edit Photo</strong> next to any category below to update its photo.</div>`}
    </div>

    <div class="panel">
      <h3>All Categories (${state.categories.length})</h3>
      ${state.categories.map(c => {
        const hasImg = Boolean(c.image);
        const label = !hasImg ? 'Using default icon' : (c.image.startsWith('data:image/svg') ? 'Built-in category artwork (editable)' : (c.image.startsWith('data:') ? 'Uploaded photo file' : c.image));
        return `
          <div class="admin-item">
            ${hasImg
              ? `<img class="cat-thumb" src="${escapeAttr(c.image)}" alt="${escapeAttr(c.nameEn)}" onerror="this.style.display='none'">`
              : `<div class="category-icon" style="width:66px;height:50px;border-radius:10px">${escapeHtml(c.icon || '🎮')}</div>`
            }
            <div>
              <b>${escapeHtml(c.nameEn)}</b>
              <small>${escapeHtml(c.nameAr || '')}</small>
              <small>${escapeHtml(label)}</small>
            </div>
            <div class="admin-actions">
              <button class="btn small primary" onclick="startEditCategory('${c.id}')">Edit Photo</button>
              ${hasImg ? `<button class="btn small ghost" onclick="clearCategoryPhoto('${c.id}')">Clear</button>` : ''}
            </div>
          </div>
        `;
      }).join('')}
    </div>
  `;
}

function startEditCategory(catId) {
  state.editingCatId = catId;
  renderApp();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function updateCatPreview(val) {
  const img = document.getElementById('catEditPreview');
  const empty = document.getElementById('catEditNoImg');
  if (!img || !empty) return;
  const trimmed = (val || '').trim();
  if (trimmed) {
    img.src = trimmed;
    img.style.display = 'block';
    empty.style.display = 'none';
  } else {
    img.removeAttribute('src');
    img.style.display = 'none';
    empty.style.display = 'inline';
  }
}

function handleCatFileUpload(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const dataUrl = String(reader.result || '');
    const urlInput = document.getElementById('catImgUrlInput');
    if (urlInput) urlInput.value = dataUrl;
    updateCatPreview(dataUrl);
  };
  reader.readAsDataURL(file);
}

function saveCategoryPhoto(e, catId) {
  e.preventDefault();
  const cat = state.categories.find(c => c.id === catId);
  if (!cat) return;
  cat.nameEn = document.getElementById('catNameEnInput').value.trim() || cat.nameEn;
  cat.nameAr = document.getElementById('catNameArInput').value.trim();
  cat.image = document.getElementById('catImgUrlInput').value.trim();
  saveState();
  state.editingCatId = null;
  showToast('Category updated!');
  renderAll();
}

function clearCategoryPhoto(catId) {
  const cat = state.categories.find(c => c.id === catId);
  if (!cat) return;
  cat.image = '';
  saveState();
  if (state.editingCatId === catId) {
    const urlInput = document.getElementById('catImgUrlInput');
    if (urlInput) urlInput.value = '';
    updateCatPreview('');
  }
  showToast('Category photo removed');
  renderAll();
}

function renderAdminProducts() {
  const editing = state.products.find(p => p.id === state.editingProdId) || null;
  const formTitle = editing ? `Edit Product — ${escapeHtml(editing.titleEn)}` : 'Add New Product';
  const v = editing || {
    titleEn: '', titleAr: '', catId: state.categories[0]?.id || 'psn-usa',
    region: 'Global', price: '', stock: 10, featured: true, image: '', desc: ''
  };

  return `
    <div class="panel" style="margin-bottom:18px">
      <h3>${formTitle}</h3>
      <form class="form-grid" onsubmit="saveProduct(event)">
        <div class="field">
          <label>Title (EN)</label>
          <input id="prodTitleEn" type="text" required value="${escapeAttr(v.titleEn)}" placeholder="e.g. PSN $20 Gift Card">
        </div>
        <div class="field">
          <label>Title (AR)</label>
          <input id="prodTitleAr" type="text" value="${escapeAttr(v.titleAr || '')}" placeholder="بطاقة بلايستيشن 20$">
        </div>
        <div class="field">
          <label>Category</label>
          <select id="prodCat">
            ${state.categories.map(c => `<option value="${c.id}" ${v.catId === c.id ? 'selected' : ''}>${escapeHtml(c.nameEn)}</option>`).join('')}
          </select>
        </div>
        <div class="field">
          <label>Price (EGP)</label>
          <input id="prodPrice" type="number" min="1" required value="${escapeAttr(v.price)}" placeholder="1000">
        </div>
        <div class="field">
          <label>Region</label>
          <input id="prodRegion" type="text" value="${escapeAttr(v.region || 'Global')}" placeholder="USA / UAE / Global">
        </div>
        <div class="field">
          <label>Stock Quantity (0 = Out of Stock)</label>
          <input id="prodStock" type="number" min="0" value="${escapeAttr(v.stock ?? 10)}">
        </div>
        <div class="field full">
          <label class="checkline">
            <input id="prodFeatured" type="checkbox" ${v.featured ? 'checked' : ''} style="width:16px;height:16px;accent-color:#8b5cf6">
            <span>Show in Featured / Popular Products on Home Page</span>
          </label>
        </div>
        <div class="field full">
          <label>Product Image URL</label>
          <input id="prodImg" type="text" value="${escapeAttr(v.image || '')}" placeholder="https://example.com/product.jpg" oninput="updateProdPreview(this.value)">
        </div>
        <div class="field full">
          <label>Or Upload Product Image</label>
          <input type="file" accept="image/*" onchange="handleProdFileUpload(event)">
        </div>
        <div class="field full">
          <label>Image Preview</label>
          <div style="display:flex;align-items:center;gap:12px;padding:10px;border:1px solid var(--line);border-radius:10px;background:#090b12">
            <img id="prodEditPreview" src="${escapeAttr(v.image || '')}" alt="Preview" style="width:96px;height:60px;object-fit:cover;border-radius:8px;display:${v.image ? 'block' : 'none'}">
            <span id="prodEditNoImg" class="muted" style="font-size:12px;display:${v.image ? 'none' : 'inline'}">No product image set</span>
          </div>
        </div>
        <div class="field full">
          <label>Description</label>
          <textarea id="prodDesc" placeholder="Short description of the digital product...">${escapeHtml(v.desc || '')}</textarea>
        </div>
        <div class="field full" style="flex-direction:row;gap:10px;flex-wrap:wrap">
          <button class="btn primary" type="submit">${editing ? 'Save Product Changes' : 'Add Product'}</button>
          ${editing ? `<button class="btn ghost" type="button" onclick="state.editingProdId=null;renderApp()">Cancel Edit</button>` : ''}
        </div>
      </form>
    </div>

    <div class="panel">
      <h3>All Products (${state.products.length})</h3>
      ${state.products.map(p => {
        const stock = Number(p.stock ?? 0);
        return `
        <div class="admin-item">
          <div class="category-icon" style="width:66px;height:50px;border-radius:10px">
            ${p.image ? `<img src="${escapeAttr(p.image)}" alt="${escapeAttr(p.titleEn)}">` : '🎮'}
          </div>
          <div>
            <b>${escapeHtml(p.titleEn)} ${p.featured ? '⭐' : ''}</b>
            <small>${Number(p.price).toLocaleString()} EGP · ${escapeHtml(p.region || 'Global')} · Stock: <strong>${stock}</strong></small>
          </div>
          <div class="admin-actions">
            <button class="btn small ${stock > 0 ? 'success' : 'danger'}" onclick="toggleQuickStock('${p.id}')">${stock > 0 ? 'In Stock' : 'Out of Stock'}</button>
            <button class="btn small primary" onclick="startEditProduct('${p.id}')">Edit</button>
            <button class="btn small danger" onclick="deleteProduct('${p.id}')">Delete</button>
          </div>
        </div>
      `;}).join('')}
    </div>
  `;
}

function toggleQuickStock(id) {
  const p = state.products.find(x => x.id === id);
  if (!p) return;
  p.stock = Number(p.stock) > 0 ? 0 : 10;
  saveState();
  showToast(p.stock > 0 ? 'Marked In Stock (10)' : 'Marked Out of Stock');
  renderAll();
}

function startEditProduct(id) {
  state.editingProdId = id;
  renderApp();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function updateProdPreview(val) {
  const img = document.getElementById('prodEditPreview');
  const empty = document.getElementById('prodEditNoImg');
  if (!img || !empty) return;
  const trimmed = (val || '').trim();
  if (trimmed) {
    img.src = trimmed;
    img.style.display = 'block';
    empty.style.display = 'none';
  } else {
    img.removeAttribute('src');
    img.style.display = 'none';
    empty.style.display = 'inline';
  }
}

function handleProdFileUpload(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const dataUrl = String(reader.result || '');
    const input = document.getElementById('prodImg');
    if (input) input.value = dataUrl;
    updateProdPreview(dataUrl);
  };
  reader.readAsDataURL(file);
}

function saveProduct(e) {
  e.preventDefault();
  const payload = {
    titleEn: document.getElementById('prodTitleEn').value.trim(),
    titleAr: document.getElementById('prodTitleAr').value.trim(),
    catId: document.getElementById('prodCat').value,
    price: Number(document.getElementById('prodPrice').value) || 0,
    region: document.getElementById('prodRegion').value.trim() || 'Global',
    stock: Number(document.getElementById('prodStock').value) || 0,
    featured: document.getElementById('prodFeatured').checked,
    image: document.getElementById('prodImg').value.trim(),
    desc: document.getElementById('prodDesc').value.trim()
  };

  if (state.editingProdId) {
    const idx = state.products.findIndex(p => p.id === state.editingProdId);
    if (idx !== -1) {
      state.products[idx] = { ...state.products[idx], ...payload };
      showToast('Product updated!');
    }
    state.editingProdId = null;
  } else {
    state.products.unshift({ id: 'p_' + Date.now(), ...payload });
    showToast('Product added!');
  }

  saveState();
  renderAll();
}

function deleteProduct(id) {
  if (state.editingProdId === id) state.editingProdId = null;
  state.products = state.products.filter(p => p.id !== id);
  saveState();
  showToast('Product deleted');
  renderAll();
}

function renderAdminChats() {
  return `
    <div class="panel">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:14px">
        <h3 style="margin:0">Customer & AI Chat History (${state.chats.length})</h3>
        <div style="display:flex;gap:8px">
          ${state.cloudConnected ? `<button class="btn small primary" onclick="syncFromCloud()">🔄 Refresh</button>` : ''}
          <button class="btn small danger" onclick="clearChats()">Clear Chats</button>
        </div>
      </div>
      ${state.chats.length ? state.chats.map(m => `
        <div class="chat-log-item ${m.role === 'user' ? 'user' : ''}">
          <small><strong>${m.role === 'user' ? escapeHtml(m.visitor || 'Customer') : 'GHONEMY AI'}</strong> · ${escapeHtml(m.time || '')}</small>
          <div>${escapeHtml(m.text)}</div>
        </div>
      `).join('') : `<div class="empty-state">No chat messages yet.</div>`}
    </div>
  `;
}

async function clearChats() {
  state.chats = structuredClone(DEFAULT_CHATS);
  saveState();
  if (sbClient) {
    try {
      await sbClient.from('chats').delete().neq('id', 0);
    } catch {}
  }
  renderSupportBox();
  renderApp();
  showToast('Chat log cleared');
}

function renderAdminSettings() {
  const sqlSnippet = `create table if not exists orders (
  id bigint generated by default as identity primary key,
  order_code text, customer text, phone text, payment text,
  items text, total numeric, status text default 'pending',
  created_at timestamptz default now()
);
create table if not exists chats (
  id bigint generated by default as identity primary key,
  role text, visitor text, text text,
  created_at timestamptz default now()
);
alter table orders enable row level security;
alter table chats enable row level security;
create policy "public_orders" on orders for all using (true) with check (true);
create policy "public_chats" on chats for all using (true) with check (true);`;

  return `
    <div class="panel" style="margin-bottom:18px">
      <h3>Store Settings & WhatsApp</h3>
      <form class="form-grid" onsubmit="saveSettings(event)">
        <div class="field">
          <label>WhatsApp Number (Country Code + Digits, e.g. 201012345678)</label>
          <input id="setWa" type="text" value="${escapeAttr(state.settings.whatsapp || '')}" placeholder="201012345678">
        </div>
        <div class="field">
          <label>Store Logo URL (PNG, JPG, SVG)</label>
          <input id="setLogo" type="text" value="${escapeAttr(state.settings.logo || '')}" placeholder="https://example.com/logo.png" oninput="updateLogoPreview(this.value)">
        </div>
        <div class="field full">
          <label>Or Upload Logo File</label>
          <input type="file" accept="image/*" onchange="handleLogoFileUpload(event)">
        </div>
        <div class="field full">
          <label>Logo Preview</label>
          <div style="display:flex;align-items:center;gap:12px;padding:10px;border:1px solid var(--line);border-radius:10px;background:#090b12">
            <img id="logoEditPreview" src="${escapeAttr(state.settings.logo || '')}" alt="Logo Preview" style="width:48px;height:48px;object-fit:cover;border-radius:10px;border:1px solid var(--line);display:${state.settings.logo ? 'block' : 'none'}">
            <span id="logoEditNoImg" class="muted" style="font-size:12px;display:${state.settings.logo ? 'none' : 'inline'}">No custom logo set — showing default "G" mark</span>
            <button class="btn small ghost" type="button" onclick="clearCustomLogo()">Reset Logo</button>
          </div>
        </div>
        <div class="field">
          <label>Top Bar Badge</label>
          <input id="setBadge" type="text" value="${escapeAttr(state.settings.topBadge || '')}">
        </div>
        <div class="field">
          <label>Top Bar Subtitle</label>
          <input id="setSub" type="text" value="${escapeAttr(state.settings.topSub || '')}">
        </div>
        <div class="field">
          <label>Top Bar Right Text</label>
          <input id="setRight" type="text" value="${escapeAttr(state.settings.topRight || '')}">
        </div>
        <div class="field full">
          <label>Footer Description</label>
          <textarea id="setFooter">${escapeAttr(state.settings.footerDesc || '')}</textarea>
        </div>
        <div class="field full">
          <button class="btn primary" type="submit">Save Store Settings</button>
        </div>
      </form>
    </div>

    <div class="panel" style="margin-bottom:18px">
      <h3>☁️ Cloud Sync & Real AI (Orders, Chats & Smart Replies)</h3>
      <p class="muted" style="font-size:12px;margin-top:0">
        Add a free <strong>Supabase</strong> URL & Anon Key so orders and chats from mobile & PC save in one shared place, and add a <strong>Gemini API Key</strong> so the AI answers any question naturally.
      </p>
      <form class="form-grid" onsubmit="saveCloudAndAi(event)">
        <div class="field">
          <label>Supabase Project URL</label>
          <input id="setSbUrl" type="text" value="${escapeAttr(state.settings.supabaseUrl || '')}" placeholder="https://xyzcompany.supabase.co">
        </div>
        <div class="field">
          <label>Supabase Anon Public Key</label>
          <input id="setSbKey" type="text" value="${escapeAttr(state.settings.supabaseKey || '')}" placeholder="eyJhbGciOi...">
        </div>
        <div class="field full">
          <label>Gemini API Key (For Natural AI Replies on Any Topic)</label>
          <input id="setAiKey" type="password" value="${escapeAttr(state.settings.aiApiKey || '')}" placeholder="AQ.... or AIzaSy...">
        </div>
        <div class="field full">
          <button class="btn primary" type="submit">Save & Connect Cloud / AI</button>
        </div>
      </form>
      <details style="margin-top:12px">
        <summary style="cursor:pointer;font-size:12px;color:#b6a0ff;font-weight:700">Show 1-Click Supabase SQL Setup</summary>
        <pre style="background:#080a10;border:1px solid var(--line);padding:12px;border-radius:10px;font-size:11px;overflow:auto;color:#cfd4e4">${escapeHtml(sqlSnippet)}</pre>
      </details>
    </div>

    <div class="panel" style="margin-bottom:18px">
      <h3>Change Admin Email & Password</h3>
      <form class="form-grid" onsubmit="updateAdminCreds(event)">
        <div class="field">
          <label>Admin Email</label>
          <input id="updAdminEmail" type="email" required value="${escapeAttr(state.adminCreds?.email || '')}">
        </div>
        <div class="field">
          <label>New Password</label>
          <input id="updAdminPass" type="password" required placeholder="Enter new password">
        </div>
        <div class="field full">
          <button class="btn" type="submit">Update Login Credentials</button>
        </div>
      </form>
    </div>

    <div class="panel">
      <h3>Backup & Restore Store Data</h3>
      <p class="muted" style="font-size:12px;margin-top:0">Export a JSON backup of all your categories, photos, products, and orders so you never lose your edits.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <button class="btn primary" type="button" onclick="exportBackupJson()">⬇️ Download Backup (.json)</button>
        <label class="btn" style="margin:0;cursor:pointer">
          ⬆️ Restore Backup (.json)
          <input type="file" accept=".json,application/json" style="display:none" onchange="importBackupJson(event)">
        </label>
      </div>
    </div>
  `;
}

function saveCloudAndAi(e) {
  e.preventDefault();
  const normalizedUrl = normalizeSupabaseUrl(document.getElementById('setSbUrl').value);
  state.settings.supabaseUrl = normalizedUrl;
  state.settings.supabaseKey = document.getElementById('setSbKey').value.trim();
  state.settings.aiApiKey = document.getElementById('setAiKey').value.trim();
  saveState();
  initSupabase();
  showToast(state.cloudConnected ? 'Connected to Supabase Cloud!' : 'AI & Cloud settings saved!');
  renderApp();
}

function updateAdminCreds(e) {
  e.preventDefault();
  const email = document.getElementById('updAdminEmail').value.trim().toLowerCase();
  const password = document.getElementById('updAdminPass').value;
  if (!email || !password) return;
  state.adminCreds = { email, password };
  saveState();
  showToast('Admin email & password updated!');
}

function exportBackupJson() {
  const payload = {
    exportedAt: new Date().toISOString(),
    settings: state.settings,
    categories: state.categories,
    products: state.products,
    orders: state.orders
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ghonemy-store-backup-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(a.href);
  showToast('Backup downloaded!');
}

function importBackupJson(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const data = JSON.parse(String(reader.result || '{}'));
      if (Array.isArray(data.categories)) state.categories = data.categories;
      if (Array.isArray(data.products)) state.products = data.products;
      if (Array.isArray(data.orders)) state.orders = data.orders;
      if (data.settings && typeof data.settings === 'object') state.settings = { ...DEFAULT_SETTINGS, ...data.settings };
      saveState();
      renderAll();
      showToast('Backup restored!');
    } catch {
      showToast('Invalid backup file');
    }
  };
  reader.readAsText(file);
}

function updateLogoPreview(val) {
  const img = document.getElementById('logoEditPreview');
  const empty = document.getElementById('logoEditNoImg');
  if (!img || !empty) return;
  const trimmed = (val || '').trim();
  if (trimmed) {
    img.src = trimmed;
    img.style.display = 'block';
    empty.style.display = 'none';
  } else {
    img.removeAttribute('src');
    img.style.display = 'none';
    empty.style.display = 'inline';
  }
}

function handleLogoFileUpload(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const dataUrl = String(reader.result || '');
    const input = document.getElementById('setLogo');
    if (input) input.value = dataUrl;
    updateLogoPreview(dataUrl);
  };
  reader.readAsDataURL(file);
}

function clearCustomLogo() {
  const input = document.getElementById('setLogo');
  if (input) input.value = '';
  state.settings.logo = '';
  saveState();
  updateLogoPreview('');
  applyChromeSettings();
  showToast('Logo reset to default');
}

function normalizeWhatsAppDigits(raw) {
  let digits = String(raw || '').replace(/[^\d]/g, '');
  if (!digits) return '';
  if (digits.startsWith('00')) digits = digits.slice(2);
  if (digits.startsWith('01') && digits.length === 11) digits = '2' + digits;
  return digits;
}

function buildWhatsAppUrl(messageText) {
  const phone = normalizeWhatsAppDigits(state.settings.whatsapp);
  const encoded = encodeURIComponent(messageText);
  return phone ? `https://api.whatsapp.com/send?phone=${phone}&text=${encoded}` : `https://api.whatsapp.com/send?text=${encoded}`;
}

function launchWhatsAppDirect(messageText) {
  const url = buildWhatsAppUrl(messageText);
  const isMobile = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent);
  if (isMobile) {
    window.location.href = url;
  } else {
    window.open(url, '_blank', 'noopener');
  }
}

function saveSettings(e) {
  e.preventDefault();
  const cleanWa = normalizeWhatsAppDigits(document.getElementById('setWa').value);
  state.settings = {
    ...state.settings,
    whatsapp: cleanWa,
    logo: document.getElementById('setLogo').value.trim(),
    topBadge: document.getElementById('setBadge').value.trim(),
    topSub: document.getElementById('setSub').value.trim(),
    topRight: document.getElementById('setRight').value.trim(),
    footerDesc: document.getElementById('setFooter').value.trim()
  };
  saveState();
  applyChromeSettings();
  showToast(cleanWa ? `Settings saved! WhatsApp: +${cleanWa}` : 'Settings saved! (Add WhatsApp number for direct chat)');
}

function resetDemoData() {
  [STORAGE_KEYS.cats, STORAGE_KEYS.products, STORAGE_KEYS.orders, STORAGE_KEYS.settings].forEach(k => localStorage.removeItem(k));
  state.categories = structuredClone(DEFAULT_CATEGORIES);
  state.products = structuredClone(DEFAULT_PRODUCTS);
  state.orders = [];
  state.settings = structuredClone(DEFAULT_SETTINGS);
  state.cart = [];
  state.editingCatId = null;
  state.editingProdId = null;
  saveState();
  applyChromeSettings();
  renderSupportBox();
  showToast('Reset store data (AI chats preserved)');
  renderAll();
}

function checkoutAndWhatsApp() {
  const buyer = validateBuyerInfo(
    document.getElementById('checkoutName')?.value,
    document.getElementById('checkoutPhone')?.value,
    'cartInfoError'
  );
  if (!buyer) return;

  const payment = document.getElementById('checkoutPay')?.value || state.checkoutPayment || 'InstaPay';
  let total = 0;
  const lines = state.cart.map(i => {
    const p = state.products.find(x => x.id === i.id);
    if (!p) return '';
    total += p.price * i.qty;
    return `- ${p.titleEn} x${i.qty} (${p.price * i.qty} EGP)`;
  }).filter(Boolean);

  if (!lines.length) return;

  const order = recordOrderAutomatically({
    customer: buyer.name,
    phone: buyer.phone,
    payment,
    items: lines.join(', '),
    total
  });

  const msg = `Hello GHONEMY STORE,\nOrder #${order.id}\nName: ${buyer.name}\nPhone: ${buyer.phone}\nPayment: ${payment}\nItems:\n${lines.join('\n')}\nTotal: ${total} EGP`;
  showToast(`Order #${order.id} saved! Opening WhatsApp...`);
  launchWhatsAppDirect(msg);
}

function openWhatsAppOrder(singleProdId, errorId) {
  if (singleProdId) {
    const buyer = validateBuyerInfo(
      document.getElementById('detailBuyerName')?.value,
      document.getElementById('detailBuyerPhone')?.value,
      errorId || 'detailInfoError'
    );
    if (!buyer) return;

    const p = state.products.find(x => x.id === singleProdId);
    if (p) {
      const order = recordOrderAutomatically({
        customer: buyer.name,
        phone: buyer.phone,
        payment: 'WhatsApp Direct',
        items: `${p.titleEn} x1`,
        total: p.price
      });
      const msg = `Hello GHONEMY STORE,\nOrder #${order.id}\nName: ${buyer.name}\nPhone: ${buyer.phone}\nItem: ${p.titleEn} (${p.price} EGP)`;
      showToast(`Order #${order.id} saved! Opening WhatsApp...`);
      launchWhatsAppDirect(msg);
      return;
    }
  }

  let itemsText = 'Gaming codes inquiry';
  if (state.cart.length) {
    let total = 0;
    const lines = state.cart.map(i => {
      const p = state.products.find(x => x.id === i.id);
      if (!p) return '';
      total += p.price * i.qty;
      return `- ${p.titleEn} x${i.qty} (${p.price * i.qty} EGP)`;
    }).filter(Boolean);
    const order = recordOrderAutomatically({
      customer: state.buyerName || state.visitorId,
      phone: state.buyerPhone || '',
      payment: 'WhatsApp Direct',
      items: lines.join(', '),
      total
    });
    itemsText = `Order #${order.id}\n${lines.join('\n')}\nTotal: ${total} EGP`;
  }

  const msg = `Hello GHONEMY STORE, I would like to order:\n${itemsText}`;
  launchWhatsAppDirect(msg);
}

function toggleSupport() {
  document.getElementById('supportPanel').classList.toggle('open');
}

function renderSupportBox() {
  const box = document.getElementById('supportMessages');
  box.innerHTML = state.chats.map(m =>
    `<div class="support-msg ${m.role === 'user' ? 'user' : ''}">${escapeHtml(m.text)}</div>`
  ).join('');
  box.scrollTop = box.scrollHeight;
}

function hasProfanity(text) {
  return /\b(fuck|shit|bitch|asshole|bastard|dick|idiot|stupid|dumb|كسم|احا|شرموط|خول|معرص|غبي|زبالة)\b/i.test(text);
}

function generateSmartStoreReply(userText) {
  const raw = userText.trim();
  const q = raw.toLowerCase();

  if (hasProfanity(raw)) {
    return 'Keep it respectful—I can help with store cards, EGP prices, regions, or InstaPay/Vodafone Cash/Telda payments.';
  }

  const words = q.replace(/[^\w\s\u0600-\u06FF$]/g, '').split(/\s+/).filter(w => w.length > 1 && !['how', 'much', 'is', 'the', 'for', 'do', 'you', 'have', 'price', 'cost', 'card', 'gift', 'what', 'about', 'can', 'tell', 'me', 'بكام', 'سعر', 'عايز', 'عندكم', 'ايه'].includes(w));
  if (words.length && !/^(hi|hello|hey|salam|اهلا|ازيك|السلام|مرحبا|who are you|what can you do|مين انت)\b/.test(q)) {
    const matches = state.products.filter(p => {
      const hay = `${p.titleEn} ${p.titleAr || ''} ${p.region || ''} ${p.desc || ''}`.toLowerCase();
      return words.some(w => hay.includes(w));
    });
    if (matches.length && /(price|cost|much|stock|available|region|psn|xbox|steam|fc|roblox|pubg|valorant|بكام|سعر|موجود|ريجون)/.test(q)) {
      const top = matches.slice(0, 4).map(p =>
        `• ${p.titleEn} — ${Number(p.price).toLocaleString()} EGP (${Number(p.stock) > 0 ? 'In Stock' : 'Out of Stock'})`
      ).join('\n');
      return `Here is what we have for that:\n${top}\n\nWant me to help you pick a region or payment method?`;
    }
  }

  if (/^(hi|hello|hey|salam|اهلا|ازيك|السلام|مرحبا)\b/.test(q)) {
    return 'Hey! How can I help you today? You can ask me anything—whether about store cards, EGP prices, InstaPay/Vodafone Cash/Telda, gaming, or any general question.';
  }

  if (/(who are you|what are you|are you ai|real ai|مين انت|انت مين|ذكاء)/.test(q)) {
    return `I'm GHONEMY Assistant! I can answer questions about GHONEMY STORE (PSN, Xbox, Steam, FC Points, EGP prices, regions, and InstaPay/Vodafone Cash/Telda) as well as everyday questions. (Tip: add a Gemini API key in Admin → Settings & Cloud for full open-ended AI on every topic.)`;
  }

  if (/(pay|payment|instapay|vodafone|telda|فودافون|انستا|تيلدا|دفع|تحويل)/.test(q)) {
    return 'You can pay in EGP using InstaPay, Vodafone Cash, or Telda. Once you enter your name and phone number and submit your order, WhatsApp opens with your order details so we can send transfer info right away.';
  }

  if (/(how|long|deliver|delivery|fast|instant|code|استلام|توصيل|ازاي|وقت|سريع)/.test(q)) {
    return 'Orders are digital and handled quickly on WhatsApp once payment is confirmed. Just double-check that your card region matches your account region before redeeming.';
  }

  if (/(region|usa|uae|uk|egypt|account|ريجون|امريكي|اماراتي|حساب)/.test(q)) {
    return 'Digital gift cards are region-locked—for example, a USA PSN card needs a US PlayStation account, and a UAE card needs a UAE account. Tell me which account region you use and I can point you to the right option.';
  }

  const cleaned = raw.replace(/\?+$/, '').trim();
  return `Good question about "${cleaned}". For store items, I can check prices in EGP, regions (USA/UAE/Global), stock, or InstaPay/Vodafone Cash/Telda payments—or if you want full AI answers to any general question, add your Gemini API key in Admin → Settings & Cloud and I'll reply with full AI directly.`;
}

async function askGeminiIfConfigured(userText) {
  const apiKey = (state.settings.aiApiKey || '').trim();
  if (!apiKey) return null;
  try {
    const catalogSummary = state.products.map(p => `${p.titleEn} (${p.region}): ${p.price} EGP, stock=${p.stock}`).join('; ');
    const recentHistory = state.chats.slice(-8).map(m => `${m.role === 'user' ? 'User' : 'Assistant'}: ${m.text}`).join('\n');
    const prompt = `You are GHONEMY Assistant, a helpful, natural, conversational AI on the GHONEMY STORE website (an Egyptian digital gaming store priced in EGP with InstaPay, Vodafone Cash, and Telda). Store catalog: ${catalogSummary}.\nRecent conversation:\n${recentHistory}\nUser: ${userText}\nReply naturally, clearly, and helpfully.`;
    const headers = { 'Content-Type': 'application/json' };
    let endpoint = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent';
    if (apiKey.startsWith('AQ.')) {
      headers['Authorization'] = `Bearer ${apiKey}`;
    } else {
      endpoint += `?key=${encodeURIComponent(apiKey)}`;
    }
    const res = await fetch(endpoint, {
      method: 'POST',
      headers,
      body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }] })
    });
    if (!res.ok) return null;
    const data = await res.json();
    return data?.candidates?.[0]?.content?.parts?.[0]?.text?.trim() || null;
  } catch {
    return null;
  }
}

async function sendSupport(e) {
  e.preventDefault();
  const input = document.getElementById('supportInput');
  const text = input.value.trim();
  if (!text) return;
  const now = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

  const userMsg = { role: 'user', visitor: state.visitorId, text, time: now };
  state.chats.push(userMsg);
  saveState();
  pushChatToCloud(userMsg);
  input.value = '';
  renderSupportBox();
  if (state.view === 'admin' && state.adminTab === 'chats') renderApp();

  const statusEl = document.getElementById('supportStatus');
  if (statusEl) statusEl.textContent = 'Typing...';

  let replyText = await askGeminiIfConfigured(text);
  if (!replyText) replyText = generateSmartStoreReply(text);

  if (statusEl) statusEl.textContent = 'Smart Store AI · Instant Help';

  const botMsg = { role: 'bot', visitor: state.visitorId, text: replyText, time: now };
  state.chats.push(botMsg);
  saveState();
  pushChatToCloud(botMsg);
  renderSupportBox();
  if (state.view === 'admin' && state.adminTab === 'chats') renderApp();
}

function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
}

function escapeAttr(s) {
  return escapeHtml(s);
}

function renderApp() {
  const app = document.getElementById('app');
  if (state.view === 'shop') app.innerHTML = renderShop();
  else if (state.view === 'product') app.innerHTML = renderProductDetail();
  else if (state.view === 'cart') app.innerHTML = renderCart();
  else if (state.view === 'admin') app.innerHTML = renderAdmin();
  else app.innerHTML = renderHome();
}

function renderAll() {
  applyChromeSettings();
  renderCatBarAndFooter();
  renderApp();
  updateCartBadge();
}

if (state.lang === 'ar') {
  document.documentElement.lang = 'ar';
  document.body.classList.add('rtl');
  document.getElementById('langBtn').textContent = 'English';
}
initSupabase();
renderSupportBox();
renderAll();
</script>
</body>
</html>
"""

with open("ghonemy-store-v10.html", "w", encoding="utf-8") as f:
    f.write(html_v10)

print("Saved ghonemy-store-v10.html successfully.")