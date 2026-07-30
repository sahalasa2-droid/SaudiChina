#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate index.html for 香港沙中國際商貿有限公司"""

html = r"""<!DOCTYPE html>
<html lang="zh-CN" data-lang="zh">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>香港沙中國際商貿有限公司 | Hong Kong Saudi China International Trading</title>
  <meta name="description" content="香港沙中國際商貿有限公司 — 连接沙特优质农业资源与全球市场的国际贸易桥梁。专业从事沙特椰枣进口、品牌推广及国际贸易。">
  <style>
    :root {
      --bg-1: #0a1620; --bg-2: #0e1f2e; --bg-3: #122a35;
      --card: rgba(10,50,70,0.55); --card-border: rgba(0,200,220,0.25);
      --card-hover: rgba(0,200,220,0.65);
      --text: #e0f7f6; --muted: #7fc9cc; --accent: #f4c66d;
      --green: #00d9e0; --green-dim: rgba(0,217,224,0.12);
      --shadow: 0 20px 60px rgba(0,0,0,0.6);
      --glow: 0 0 25px rgba(0,217,224,0.35);
      --radius: 16px; --container: min(1200px, calc(100vw - 32px));
    }
    *{box-sizing:border-box;margin:0;padding:0;}
    html{scroll-behavior:smooth;}
    body{color:var(--text);font-family:"Noto Sans SC","PingFang SC","Segoe UI",sans-serif;line-height:1.7;background:var(--bg-1);overflow-x:hidden;}

    /* BG */
    .bg-layer{position:fixed;inset:0;pointer-events:none;z-index:0;}
    .bg-g{position:absolute;inset:0;background:radial-gradient(ellipse 80% 50% at 10% 5%,rgba(0,217,224,.15),transparent 60%),radial-gradient(ellipse 60% 40% at 90% 15%,rgba(244,198,109,.06),transparent 55%),linear-gradient(160deg,var(--bg-1),var(--bg-2) 50%,var(--bg-3));}
    .bg-grid{position:absolute;inset:0;opacity:.08;background-image:linear-gradient(rgba(0,217,224,.4) 1px,transparent 1px),linear-gradient(90deg,rgba(0,217,224,.4) 1px,transparent 1px);background-size:40px 40px;}
    .orb{position:absolute;border-radius:50%;filter:blur(80px);animation:float 8s ease-in-out infinite;}
    .orb1{width:400px;height:400px;top:-10%;left:-5%;background:rgba(0,217,224,.08);}
    .orb2{width:300px;height:300px;top:30%;right:5%;background:rgba(244,198,109,.04);animation-delay:3s;}
    .orb3{width:350px;height:350px;bottom:10%;left:30%;background:rgba(0,217,224,.06);animation-delay:6s;}
    .orb{position:absolute;border-radius:50%;filter:blur(80px);animation:float 8s ease-in-out infinite;}
    .orb1{width:400px;height:400px;top:-10%;left:-5%;background:rgba(46,204,113,.06);}
    .orb2{width:300px;height:300px;top:30%;right:5%;background:rgba(232,194,106,.05);animation-delay:3s;}
    .orb3{width:350px;height:350px;bottom:10%;left:30%;background:rgba(46,204,113,.04);animation-delay:6s;}
    @keyframes float{0%,100%{transform:translateY(0) scale(1)}50%{transform:translateY(-30px) scale(1.05)}}

    /* LAYOUT */
    .wrap{position:relative;z-index:1;width:var(--container);margin:0 auto;padding:0 0 80px;}

    /* NAV */
    .topbar{position:sticky;top:0;z-index:100;width:100%;backdrop-filter:blur(16px) saturate(180%);background:rgba(5,15,10,.82);border-bottom:1px solid rgba(46,204,113,.15);box-shadow:0 2px 20px rgba(0,0,0,.4);}
    .topbar-inner{width:var(--container);margin:0 auto;display:flex;gap:10px;align-items:center;justify-content:space-between;padding:12px 0;flex-wrap:wrap;}
    .brand{display:flex;flex-direction:column;gap:2px;}
    .brand-main{font-size:clamp(1rem,2vw,1.45rem);font-weight:800;letter-spacing:.02em;background:linear-gradient(135deg,#2ecc71,#e8c26a);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
    .brand-sub{font-size:.7rem;color:var(--muted);letter-spacing:.05em;}
    nav{display:flex;gap:4px;align-items:center;flex-wrap:wrap;}
    nav a{color:var(--muted);text-decoration:none;font-size:.82rem;font-weight:500;padding:6px 11px;border-radius:6px;border:1px solid transparent;transition:all .2s;white-space:nowrap;}
    nav a:hover{color:var(--text);border-color:var(--card-border);background:var(--green-dim);}
    nav a.active{color:#050f0a;background:var(--green);border-color:var(--green);}
    .lang{display:inline-flex;background:rgba(46,204,113,.07);border:1px solid var(--card-border);border-radius:999px;padding:3px;gap:3px;}
    .lang button{border:0;background:transparent;color:var(--muted);border-radius:999px;padding:5px 10px;cursor:pointer;font-weight:600;font-size:.8rem;transition:all .2s;}
    .lang button.active{background:var(--accent);color:#1a0f00;}

    /* HERO */
    .hero{position:relative;min-height:560px;display:flex;align-items:center;padding:80px 0 60px;overflow:hidden;}
    .hero-bg{position:absolute;inset:0;background:url('images/hero-bg.jpg') center/cover no-repeat;opacity:.1;filter:saturate(.4);}
    .hero-overlay{position:absolute;inset:0;background:linear-gradient(135deg,rgba(5,15,10,.6) 0%,transparent 60%);}
    .hero-content{position:relative;z-index:1;max-width:780px;}
    .hero-badge{display:inline-flex;align-items:center;gap:8px;font-size:.75rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--green);background:rgba(46,204,113,.1);border:1px solid rgba(46,204,113,.3);border-radius:999px;padding:5px 14px;margin-bottom:22px;}
    .hero-badge::before{content:"";width:7px;height:7px;background:var(--green);border-radius:50%;box-shadow:0 0 8px var(--green);animation:pulse 2s ease-in-out infinite;}
    @keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.5;transform:scale(.8)}}
    .hero h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.15;margin-bottom:18px;text-shadow:0 0 40px rgba(46,204,113,.2);}
    .hero h1 em{font-style:normal;background:linear-gradient(135deg,#2ecc71,#e8c26a);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
    .hero-sub{font-size:1.1rem;font-weight:600;color:var(--accent);margin-bottom:14px;}
    .hero p{font-size:.98rem;color:var(--muted);max-width:600px;margin-bottom:12px;line-height:1.8;}
    .hero-quote{font-style:italic;color:var(--accent);border-left:3px solid var(--accent);padding-left:16px;margin:24px 0 32px;font-size:1rem;line-height:1.7;}
    .hero-btns{display:flex;gap:14px;flex-wrap:wrap;}
    .btn-primary{display:inline-flex;align-items:center;gap:8px;background:linear-gradient(135deg,#2ecc71,#27ae60);color:#050f0a;font-weight:700;font-size:.95rem;padding:13px 28px;border-radius:8px;text-decoration:none;box-shadow:0 0 20px rgba(46,204,113,.35);transition:all .3s;}
    .btn-primary:hover{transform:translateY(-2px);box-shadow:0 0 30px rgba(46,204,113,.5);}
    .btn-secondary{display:inline-flex;align-items:center;gap:8px;background:transparent;color:var(--text);font-weight:600;font-size:.95rem;padding:12px 26px;border-radius:8px;text-decoration:none;border:1px solid rgba(46,204,113,.4);transition:all .3s;}
    .btn-secondary:hover{background:var(--green-dim);border-color:var(--green);}

    /* STATS */
    .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-bottom:64px;}
    .stat-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:20px;text-align:center;position:relative;overflow:hidden;transition:border-color .3s,box-shadow .3s;animation:rise .6s ease both;opacity:0;}
    .stat-card::before{content:"";position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,var(--green),transparent);opacity:.6;}
    .stat-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .stat-num{font-size:2rem;font-weight:800;background:linear-gradient(135deg,#2ecc71,#a8e6c0);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1;margin-bottom:6px;}
    .stat-label{font-size:.8rem;color:var(--muted);}

    /* SECTIONS */
    section{padding:64px 0;}
    .sec-label{display:inline-flex;align-items:center;gap:8px;font-size:.7rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--green);margin-bottom:12px;}
    .sec-label::before{content:"";width:20px;height:2px;background:var(--green);}
    .sec-title{font-size:clamp(1.7rem,3.5vw,2.5rem);font-weight:800;margin-bottom:14px;line-height:1.25;}
    .sec-desc{color:var(--muted);max-width:640px;font-size:.98rem;line-height:1.8;margin-bottom:40px;}

    /* DIVIDER */
    .divider{width:100%;height:1px;background:linear-gradient(90deg,transparent,rgba(46,204,113,.25),transparent);margin:0;}

    /* ABOUT */
    .about-grid{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:start;}
    .about-text h3{font-size:1.35rem;color:var(--accent);margin-bottom:12px;}
    .about-text p{color:var(--muted);font-size:.95rem;line-height:1.85;margin-bottom:16px;}
    .about-cards{display:grid;grid-template-columns:1fr 1fr;gap:14px;}
    .value-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:20px;transition:all .3s;animation:rise .7s ease both;opacity:0;}
    .value-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .value-card .icon{font-size:1.8rem;margin-bottom:10px;display:block;}
    .value-card h4{font-size:.95rem;color:var(--accent);margin-bottom:6px;}
    .value-card p{font-size:.84rem;color:var(--muted);line-height:1.6;}

    /* MISSION VISION */
    .mv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-top:40px;}
    .mv-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:28px;animation:rise .7s ease both;opacity:0;}
    .mv-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .mv-card h3{font-size:1.15rem;color:var(--green);margin-bottom:12px;display:flex;align-items:center;gap:10px;}
    .mv-card h3::before{content:"";width:4px;height:20px;background:var(--green);border-radius:2px;flex-shrink:0;}
    .mv-card p,.mv-card li{font-size:.9rem;color:var(--muted);line-height:1.7;}
    .mv-card ul{padding-left:18px;margin-top:8px;}
    .mv-card li{margin-bottom:4px;}

    /* PRODUCTS */
    .products-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;}
    .prod-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);overflow:hidden;transition:all .3s;animation:rise .7s ease both;opacity:0;}
    .prod-card:hover{transform:translateY(-5px);border-color:var(--card-hover);box-shadow:var(--glow),var(--shadow);}
    .prod-card img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;transition:transform .4s;}
    .prod-card:hover img{transform:scale(1.04);}
    .prod-body{padding:18px;}
    .prod-tag{display:inline-block;font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;background:rgba(46,204,113,.12);color:var(--green);border:1px solid rgba(46,204,113,.25);border-radius:4px;padding:2px 8px;margin-bottom:10px;}
    .prod-body h3{font-size:1.05rem;margin-bottom:4px;}
    .prod-body .sub{font-size:.82rem;color:var(--accent);margin-bottom:10px;}
    .prod-body p{font-size:.88rem;color:var(--muted);line-height:1.6;margin-bottom:12px;}
    .prod-feats{list-style:none;padding:0;margin-bottom:12px;}
    .prod-feats li{font-size:.82rem;color:var(--muted);padding:3px 0;display:flex;align-items:center;gap:6px;}
    .prod-feats li::before{content:"✓";color:var(--green);font-weight:700;flex-shrink:0;}
    .prod-uses{font-size:.78rem;background:rgba(232,194,106,.08);border:1px solid rgba(232,194,106,.2);border-radius:8px;padding:10px 12px;color:var(--accent);}

    /* GIFT */
    .gift-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:36px;display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:center;animation:rise .7s ease both;opacity:0;}
    .gift-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .gift-visual{text-align:center;font-size:5rem;}
    .gift-img{width:100%;border-radius:var(--radius);aspect-ratio:4/3;object-fit:cover;border:1px solid var(--card-border);}
    .gift-body h3{font-size:1.35rem;color:var(--accent);margin-bottom:10px;}
    .gift-body p{font-size:.92rem;color:var(--muted);margin-bottom:16px;line-height:1.75;}
    .gift-list{list-style:none;padding:0;}
    .gift-list li{padding:5px 0;font-size:.9rem;color:var(--muted);display:flex;align-items:center;gap:8px;}
    .gift-list li::before{content:"🎁";font-size:.85rem;flex-shrink:0;}

    /* CULTURE */
    .culture-intro{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-bottom:48px;align-items:center;}
    .culture-intro img{width:100%;border-radius:var(--radius);aspect-ratio:16/10;object-fit:cover;border:1px solid var(--card-border);}
    .culture-intro-text h3{font-size:1.2rem;color:var(--accent);margin-bottom:12px;}
    .culture-intro-text p{font-size:.93rem;color:var(--muted);line-height:1.8;margin-bottom:12px;}
    .culture-meaning{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px;margin-bottom:48px;}
    .meaning-item{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:18px;text-align:center;animation:rise .6s ease both;}
    .meaning-item:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .meaning-item .icon{font-size:2rem;margin-bottom:8px;display:block;}
    .meaning-item span{font-size:.88rem;color:var(--muted);}
    .regions-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-bottom:48px;}
    .region-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:20px;animation:rise .6s ease both;opacity:0;}
    .region-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .region-card h4{font-size:1rem;color:var(--green);margin-bottom:6px;}
    .region-card .variety{font-size:.82rem;color:var(--accent);margin-bottom:6px;}
    .region-card p{font-size:.85rem;color:var(--muted);}
    .growth-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;}
    .step-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:20px;text-align:center;position:relative;animation:rise .6s ease both;opacity:0;}
    .step-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .step-num{position:absolute;top:12px;right:14px;font-size:.7rem;font-family:"Courier New",monospace;color:rgba(46,204,113,.4);font-weight:700;}
    .step-icon{font-size:2.2rem;margin-bottom:10px;display:block;}
    .step-card h4{font-size:.95rem;color:var(--accent);margin-bottom:6px;}
    .step-card p{font-size:.83rem;color:var(--muted);line-height:1.6;}

    /* SUPPLY CHAIN */
    .chain-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0;position:relative;}
    .chain-step{background:var(--card);border:1px solid var(--card-border);padding:28px 22px;position:relative;animation:rise .6s ease both;opacity:0;}
    .chain-step:first-child{border-radius:var(--radius) 0 0 var(--radius);}
    .chain-step:last-child{border-radius:0 var(--radius) var(--radius) 0;}
    .chain-step:not(:last-child){border-right:none;}
    .chain-step:hover{border-color:var(--card-hover);box-shadow:var(--glow);z-index:1;}
    .chain-num{font-size:2.5rem;font-weight:900;color:rgba(46,204,113,.15);line-height:1;margin-bottom:10px;font-family:"Courier New",monospace;}
    .chain-step h4{font-size:1rem;color:var(--green);margin-bottom:8px;}
    .chain-step p{font-size:.85rem;color:var(--muted);line-height:1.6;}
    .chain-step ul{list-style:none;padding:0;margin-top:8px;}
    .chain-step li{font-size:.83rem;color:var(--muted);padding:2px 0;display:flex;align-items:center;gap:6px;}
    .chain-step li::before{content:"▸";color:var(--green);font-size:.7rem;}

    /* COOPERATION */
    .coop-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;}
    .coop-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:26px;animation:rise .7s ease both;opacity:0;}
    .coop-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .coop-card .icon{font-size:2.4rem;margin-bottom:14px;display:block;}
    .coop-card h3{font-size:1.05rem;color:var(--accent);margin-bottom:10px;}
    .coop-card p{font-size:.88rem;color:var(--muted);line-height:1.7;margin-bottom:12px;}
    .coop-card ul{list-style:none;padding:0;}
    .coop-card li{font-size:.85rem;color:var(--muted);padding:3px 0;display:flex;align-items:center;gap:8px;}
    .coop-card li::before{content:"·";color:var(--green);font-size:1.2rem;}

    /* NEWS */
    .news-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;}
    .news-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);overflow:hidden;animation:rise .7s ease both;transition:all .3s;display:flex;flex-direction:column;opacity:0;}
    .news-card:hover{transform:translateY(-4px);border-color:var(--card-hover);box-shadow:var(--glow);}
    .news-card img{width:100%;height:190px;object-fit:cover;display:block;}
    .news-card-cover{height:190px;display:flex;align-items:center;justify-content:center;font-size:3rem;}
    .news-body{padding:20px;flex:1;display:flex;flex-direction:column;}
    .news-date{font-size:.72rem;color:var(--green);letter-spacing:.08em;margin-bottom:8px;font-family:"Courier New",monospace;}
    .news-body h4{font-size:1.02rem;margin-bottom:10px;line-height:1.4;}
    .news-body p{color:var(--muted);font-size:.87rem;line-height:1.65;flex:1;}
    .news-read{display:inline-flex;align-items:center;gap:4px;font-size:.78rem;color:var(--green);font-weight:600;margin-top:14px;cursor:pointer;}
    .news-read::after{content:"→";}

    /* CONTACT */
    .contact-wrap{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:start;}
    .contact-intro p{font-size:.95rem;color:var(--muted);line-height:1.8;margin-bottom:14px;}
    .contact-intro ul{list-style:none;padding:0;margin-bottom:24px;}
    .contact-intro li{font-size:.9rem;color:var(--muted);padding:4px 0;display:flex;align-items:center;gap:8px;}
    .contact-intro li::before{content:"✓";color:var(--green);font-weight:700;}
    .contact-cards{display:flex;flex-direction:column;gap:14px;}
    .contact-card{background:var(--card);border:1px solid var(--card-border);border-radius:var(--radius);padding:22px;transition:all .3s;opacity:0;animation:rise .7s ease both;}
    .contact-card:hover{border-color:var(--card-hover);box-shadow:var(--glow);}
    .contact-card .label{font-size:.7rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--green);margin-bottom:8px;}
    .contact-card p{font-size:.9rem;color:var(--text);line-height:1.7;}
    .contact-card a{color:var(--accent);text-decoration:none;}
    .contact-card a:hover{text-decoration:underline;}

    /* FOOTER */
    .site-footer{border-top:1px solid rgba(46,204,113,.12);padding:48px 0 24px;margin-top:40px;}
    .footer-inner{width:var(--container);margin:0 auto;}
    .footer-top{display:grid;grid-template-columns:2fr 1fr 1fr;gap:32px;margin-bottom:40px;}
    .footer-brand-name{font-size:1.2rem;font-weight:800;background:linear-gradient(135deg,#2ecc71,#e8c26a);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin-bottom:4px;}
    .footer-brand-en{font-size:.75rem;color:rgba(141,204,168,.6);margin-bottom:14px;}
    .footer-tagline{font-size:.88rem;color:var(--muted);line-height:1.7;}
    .footer-tagline em{font-style:normal;color:var(--accent);}
    .footer-col h4{font-size:.82rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--green);margin-bottom:14px;}
    .footer-col a{display:block;color:var(--muted);text-decoration:none;font-size:.84rem;padding:4px 0;transition:color .2s;}
    .footer-col a:hover{color:var(--green);}
    .footer-bottom{border-top:1px solid rgba(46,204,113,.08);padding-top:20px;text-align:center;color:rgba(141,204,168,.4);font-size:.76rem;}

    /* ANIM */
    @keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
    @keyframes slideInUp{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:translateY(0)}}
    @keyframes slideInLeft{from{opacity:0;transform:translateX(-30px)}to{opacity:1;transform:translateX(0)}}
    @keyframes slideInRight{from{opacity:0;transform:translateX(30px)}to{opacity:1;transform:translateX(0)}}
    @keyframes fadeInScale{from{opacity:0;transform:scale(0.95)}to{opacity:1;transform:scale(1)}}
    
    /* Intersection Observer動畫 */
    .observe-fade{animation:rise .7s ease forwards;opacity:0;}
    .observe-left{animation:slideInLeft .8s ease forwards;opacity:0;}
    .observe-right{animation:slideInRight .8s ease forwards;opacity:0;}

    /* RTL */
    html[data-lang="ar"] body{font-family:"Noto Naskh Arabic","Segoe UI",sans-serif;}
    html[data-lang="ar"] .wrap,
    html[data-lang="ar"] .topbar-inner,
    html[data-lang="ar"] .footer-inner{direction:rtl;}

    /* RESPONSIVE */
    @media(max-width:900px){
      .about-grid,.culture-intro,.contact-wrap,.footer-top{grid-template-columns:1fr;}
      .gift-card{grid-template-columns:1fr;}
      .chain-steps{grid-template-columns:1fr 1fr;}
      .chain-step{border-radius:0;border-right:1px solid var(--card-border)!important;}
    }
    @media(max-width:640px){
      .hero{min-height:auto;padding:60px 0 40px;}
      .hero h1{font-size:clamp(1.7rem,7vw,2.4rem);}
      nav a{font-size:.75rem;padding:5px 8px;}
      .about-cards{grid-template-columns:1fr;}
      .chain-steps{grid-template-columns:1fr;}
    }
  </style>
</head>
<body>
<div class="bg-layer">
  <div class="bg-g"></div>
  <div class="bg-grid"></div>
  <div class="orb orb1"></div>
  <div class="orb orb2"></div>
  <div class="orb orb3"></div>
</div>

<!-- TOPBAR -->
<div class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-main" id="navBrand">香港沙中國際商貿有限公司</div>
      <div class="brand-sub">Hong Kong Saudi China International Trading Co., Ltd.</div>
    </div>
    <nav>
      <a href="#home"       data-nav="home"    class="active">首页</a>
      <a href="#about"      data-nav="about">关于我们</a>
      <a href="#products"   data-nav="products">产品中心</a>
      <a href="#culture"    data-nav="culture">椰枣文化</a>
      <a href="#supply"     data-nav="supply">供应链</a>
      <a href="#coop"       data-nav="coop">合作招商</a>
      <a href="#news"       data-nav="news">新闻</a>
      <a href="#contact"    data-nav="contact">联系我们</a>
    </nav>
    <div class="lang" aria-label="Language switcher">
      <button type="button" class="active" data-lang-btn="zh">中文</button>
      <button type="button" data-lang-btn="en">EN</button>
      <button type="button" data-lang-btn="ar">العربية</button>
    </div>
  </div>
</div>

<div class="wrap">

  <!-- HERO -->
  <section class="hero" id="home">
    <div class="hero-bg"></div>
    <div class="hero-overlay"></div>
    <div class="hero-content">
      <div class="hero-badge" id="heroBadge">沙特直供 · 品质认证 · 港企出品</div>
      <h1 id="heroTitle">源自沙特绿洲的<br><em>珍贵椰枣</em></h1>
      <div class="hero-sub" id="heroSub">连接沙特优质农业资源与全球市场的国际贸易桥梁</div>
      <p id="heroP1">香港沙中國際商貿有限公司专注于沙特阿拉伯优质椰枣产品进口、品牌推广及国际贸易。</p>
      <p id="heroP2">我们依托沙特丰富的椰枣产业资源、香港国际贸易平台优势以及中沙双方合作资源，将具有千年历史文化价值的沙特椰枣带向中国及全球市场。</p>
      <div class="hero-quote" id="heroQuote">
        一颗椰枣，连接沙特土地；<br>一份甜蜜，传递世界友谊。
      </div>
      <div class="hero-btns">
        <a href="#products" class="btn-primary" id="heroCta1">探索产品</a>
        <a href="#contact" class="btn-secondary" id="heroCta2">联系我们</a>
      </div>
    </div>
  </section>

  <!-- STATS -->
  <div class="stats">
    <div class="stat-card" style="animation-delay:.0s"><div class="stat-num" id="s1n">6+</div><div class="stat-label" id="s1l">精选椰枣品种</div></div>
    <div class="stat-card" style="animation-delay:.1s"><div class="stat-num" id="s2n">20+</div><div class="stat-label" id="s2l">合作国家与地区</div></div>
    <div class="stat-card" style="animation-delay:.2s"><div class="stat-num" id="s3n">500+</div><div class="stat-label" id="s3l">全球合作客户</div></div>
    <div class="stat-card" style="animation-delay:.3s"><div class="stat-num" id="s4n">10+</div><div class="stat-label" id="s4l">行业经验（年）</div></div>
    <div class="stat-card" style="animation-delay:.4s"><div class="stat-num" id="s5n">HK</div><div class="stat-label" id="s5l">香港注册企业</div></div>
  </div>

  <div class="divider"></div>

  <!-- ABOUT -->
  <section id="about">
    <div class="sec-label" id="aboutLabel">关于我们</div>
    <div class="sec-title" id="aboutTitle">香港沙中國際商貿有限公司</div>
    <div class="about-grid">
      <div class="about-text">
        <h3 id="aboutH3">专注沙特椰枣的国际贸易企业</h3>
        <p id="aboutP1">香港沙中國際商貿有限公司是一家专注于沙特阿拉伯优质椰枣产品推广、进口及国际贸易的专业企业。</p>
        <p id="aboutP2">公司因对沙特椰枣产业的深入了解，以及对中沙经贸合作发展的共同愿景而成立，致力于搭建连接沙特优质农业资源与中国及全球消费市场的重要桥梁。</p>
        <p id="aboutP3">公司由沙特知名人士与中国企业家撒哈拉共同发起成立，汇聚中沙双方在国际贸易、市场运营、供应链管理及品牌推广领域的优势资源。</p>
        <p id="aboutP4">依托沙特丰富的椰枣产业基础，以及中国庞大的消费市场和成熟的商业渠道，公司专注于将具有悠久历史和文化价值的沙特椰枣带向更多消费者。</p>
      </div>
      <div class="about-cards">
        <div class="value-card" style="animation-delay:.0s"><span class="icon">🌿</span><h4 id="v1t">品质优先</h4><p id="v1d">坚持从源头选择优质产品，通过严格管理保证产品品质。</p></div>
        <div class="value-card" style="animation-delay:.1s"><span class="icon">🤝</span><h4 id="v2t">诚信合作</h4><p id="v2d">以诚信建立长期关系，与客户和合作伙伴共同成长。</p></div>
        <div class="value-card" style="animation-delay:.2s"><span class="icon">⚡</span><h4 id="v3t">专业服务</h4><p id="v3d">提供专业、高效、可靠的国际贸易服务。</p></div>
        <div class="value-card" style="animation-delay:.3s"><span class="icon">🌏</span><h4 id="v4t">共赢发展</h4><p id="v4d">推动供应商、合作伙伴和客户共同创造价值。</p></div>
      </div>
    </div>

    <div class="mv-grid">
      <div class="mv-card" style="animation-delay:.0s">
        <h3 id="missionTitle">企业使命</h3>
        <ul id="missionList">
          <li>通过专业国际贸易体系，将沙特优质椰枣推广到全球市场</li>
          <li>促进中沙食品贸易合作</li>
          <li>传播沙特农业文化与传统美食价值</li>
          <li>打造具有国际影响力的沙特椰枣品牌</li>
        </ul>
      </div>
      <div class="mv-card" style="animation-delay:.1s">
        <h3 id="visionTitle">企业愿景</h3>
        <p id="visionDesc">成为全球领先的沙特椰枣品牌运营商，我们希望成为：</p>
        <ul id="visionList">
          <li>沙特优质农业资源连接世界的重要平台</li>
          <li>国际消费者信赖的椰枣品牌</li>
          <li>中沙经贸文化交流的重要推动者</li>
        </ul>
      </div>
    </div>
  </section>

  <div class="divider"></div>

  <!-- PRODUCTS -->
  <section id="products">
    <div class="sec-label" id="prodLabel">产品中心</div>
    <div class="sec-title" id="prodTitle">沙特精品椰枣系列</div>
    <p class="sec-desc" id="prodDesc">沙特拥有悠久的椰枣种植历史和丰富的品种资源。香港沙中國際商貿有限公司精选来自沙特优质产区的精品椰枣，为客户提供不同品种、不同定位的产品选择。</p>

    <div class="products-grid">
      <div class="prod-card" style="animation-delay:.0s">
        <img src="images/ajwa-dates.webp" alt="Ajwa 阿吉瓦椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagAjwa">沙特传统珍品</div>
          <h3 id="titleAjwa">Ajwa 阿吉瓦椰枣</h3>
          <div class="sub" id="subAjwa">沙特传统珍贵品种</div>
          <p id="descAjwa">拥有深色外观、柔软果肉和独特风味，在阿拉伯地区具有较高的文化价值。</p>
          <ul class="prod-feats">
            <li id="feat1Ajwa">色泽深沉自然</li><li id="feat2Ajwa">果肉柔软细腻</li><li id="feat3Ajwa">天然甜味浓郁</li><li id="feat4Ajwa">文化价值突出</li>
          </ul>
          <div class="prod-uses" id="useAjwa">适合：高端礼品 · 商务赠礼 · 精品消费</div>
        </div>
      </div>
      <div class="prod-card" style="animation-delay:.08s">
        <img src="images/sukkari-dates.jpg" alt="Sukkari 苏卡里椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagSukkari">黄金椰枣</div>
          <h3 id="titleSukkari">Sukkari 苏卡里椰枣</h3>
          <div class="sub" id="subSukkari">沙特黄金椰枣</div>
          <p id="descSukkari">因金黄色外观和天然甜味而受到广泛欢迎，是沙特家庭常见的优质椰枣品种之一。</p>
          <ul class="prod-feats">
            <li id="feat1Sukkari">金黄色泽</li><li id="feat2Sukkari">甜味自然</li><li id="feat3Sukkari">口感柔滑</li><li id="feat4Sukkari">适合日常食用</li>
          </ul>
          <div class="prod-uses" id="useSukkari">适合：家庭消费 · 健康零食 · 电商市场</div>
        </div>
      </div>
      <div class="prod-card" style="animation-delay:.16s">
        <img src="images/medjool-dates.jpg" alt="Medjool 麦德朱椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagMedjool">国际高端</div>
          <h3 id="titleMedjool">Medjool 麦德朱椰枣</h3>
          <div class="sub" id="subMedjool">国际高端椰枣代表</div>
          <p id="descMedjool">以果型大、果肉丰富、品质优良而闻名，是国际精品椰枣市场的代表品种。</p>
          <ul class="prod-feats">
            <li id="feat1Medjool">果实饱满</li><li id="feat2Medjool">果肉厚实</li><li id="feat3Medjool">风味浓郁</li><li id="feat4Medjool">高端定位</li>
          </ul>
          <div class="prod-uses" id="useMedjool">适合：精品市场 · 酒店供应 · 企业礼品</div>
        </div>
      </div>
      <div class="prod-card" style="animation-delay:.24s">
        <img src="images/safawi-dates.jpg" alt="Safawi 萨法维椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagSafawi">特色品种</div>
          <h3 id="titleSafawi">Safawi 萨法维椰枣</h3>
          <div class="sub" id="subSafawi">沙特特色椰枣品种</div>
          <p id="descSafawi">拥有独特风味和稳定品质，是深受消费者欢迎的特色产品，甜度适中口感极佳。</p>
          <ul class="prod-feats">
            <li id="feat1Safawi">风味独特</li><li id="feat2Safawi">甜度适中</li><li id="feat3Safawi">品质稳定</li>
          </ul>
          <div class="prod-uses" id="useSafawi">适合：礼盒组合 · 精品销售 · 日常消费</div>
        </div>
      </div>
      <div class="prod-card" style="animation-delay:.32s">
        <img src="images/khudri-dates.jpg" alt="Khudri 库德里椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagKhudri">优质批发</div>
          <h3 id="titleKhudri">Khudri 库德里椰枣</h3>
          <div class="sub" id="subKhudri">高性价比优选</div>
          <p id="descKhudri">深棕色外观，性价比出色，常见于批发渠道，是大批量采购的理想选择。</p>
          <ul class="prod-feats">
            <li id="feat1Khudri">深棕色泽</li><li id="feat2Khudri">性价比高</li><li id="feat3Khudri">批量供应</li>
          </ul>
          <div class="prod-uses" id="useKhudri">适合：批发渠道 · 零售市场 · 食品加工</div>
        </div>
      </div>
      <div class="prod-card" style="animation-delay:.40s">
        <img src="images/mabroom-dates.webp" alt="Mabroom 马布鲁姆椰枣" loading="lazy">
        <div class="prod-body">
          <div class="prod-tag" id="tagMabroom">外形独特</div>
          <h3 id="titleMabroom">Mabroom 马布鲁姆椰枣</h3>
          <div class="sub" id="subMabroom">细长型精品椰枣</div>
          <p id="descMabroom">细长红褐色外形独特，识别度极高，是精品礼盒搭配的理想选择。</p>
          <ul class="prod-feats">
            <li id="feat1Mabroom">细长形状</li><li id="feat2Mabroom">红褐色泽</li><li id="feat3Mabroom">高辨识度</li>
          </ul>
          <div class="prod-uses" id="useMabroom">适合：精品礼盒 · 高端零售 · 特色销售</div>
        </div>
      </div>
    </div>

    <!-- GIFT BOX -->
    <div class="gift-card" style="margin-top:24px;">
      <img src="images/gift-collection.jpg" alt="椰枣礼盒" class="gift-img" onerror="this.onerror=null;this.src='';this.style.display='none'">
      <div class="gift-body">
        <h3 id="giftTitle">椰枣礼盒 Gift Collection</h3>
        <p id="giftDesc">沙特文化与高品质礼赠结合，公司提供精品椰枣礼盒方案，让每一份礼物都体现沙特文化特色。</p>
        <ul class="gift-list">
          <li id="gift1">企业商务礼品</li>
          <li id="gift2">节日赠礼</li>
          <li id="gift3">国际交流</li>
          <li id="gift4">高端客户礼品</li>
          <li id="gift5">精品椰枣组合 + 品牌故事介绍 + 高品质包装设计</li>
        </ul>
      </div>
    </div>
  </section>

  <div class="divider"></div>

  <!-- CULTURE -->
  <section id="culture">
    <div class="sec-label" id="cultureLabel">椰枣文化</div>
    <div class="sec-title" id="cultureTitle">沙漠中的生命之果</div>
    <p class="sec-desc" id="cultureDesc">椰枣树是阿拉伯文明的重要象征。在沙特，椰枣不仅是一种食品，更代表着数千年的文化传承与生活智慧。</p>

    <div class="culture-meaning">
      <div class="meaning-item" style="animation-delay:.0s"><span class="icon">🤲</span><span id="m1">热情欢迎</span></div>
      <div class="meaning-item" style="animation-delay:.1s"><span class="icon">👨‍👩‍👧‍👦</span><span id="m2">家庭团聚</span></div>
      <div class="meaning-item" style="animation-delay:.2s"><span class="icon">🕊️</span><span id="m3">友谊分享</span></div>
      <div class="meaning-item" style="animation-delay:.3s"><span class="icon">🌟</span><span id="m4">美好祝福</span></div>
    </div>

    <div class="sec-label" id="regionsLabel">主要产区</div>
    <div class="regions-grid" style="margin-top:16px;margin-bottom:48px;">
      <div class="region-card" style="animation-delay:.0s">
        <h4 id="r1t">麦地那 Medina</h4>
        <div class="variety" id="r1v">代表品种：Ajwa 阿吉瓦椰枣</div>
        <p id="r1d">文化价值突出，品质优良，是沙特最具代表性的椰枣产区之一。</p>
      </div>
      <div class="region-card" style="animation-delay:.1s">
        <h4 id="r2t">卡西姆 Al-Qassim</h4>
        <div class="variety" id="r2v">代表品种：Sukkari 苏卡里椰枣</div>
        <p id="r2d">甜味丰富，市场认可度高，是沙特最大的椰枣产区之一。</p>
      </div>
      <div class="region-card" style="animation-delay:.2s">
        <h4 id="r3t">麦地那周边</h4>
        <div class="variety" id="r3v">代表品种：Medjool · Safawi</div>
        <p id="r3d">气候适宜，品种多样，出产多种高品质精品椰枣。</p>
      </div>
    </div>

    <div class="sec-label" id="growthLabel">椰枣成长过程</div>
    <div class="growth-steps" style="margin-top:16px;">
      <div class="step-card" style="animation-delay:.0s"><span class="step-num">01</span><span class="step-icon">🌱</span><h4 id="st1t">种植</h4><p id="st1d">椰枣树在沙特阳光充足的环境中茁壮成长，吸收沙漠土地的养分。</p></div>
      <div class="step-card" style="animation-delay:.1s"><span class="step-num">02</span><span class="step-icon">🌸</span><h4 id="st2t">授粉</h4><p id="st2d">采用传统经验与现代技术结合，提高果实品质与产量。</p></div>
      <div class="step-card" style="animation-delay:.2s"><span class="step-num">03</span><span class="step-icon">🌞</span><h4 id="st3t">成熟</h4><p id="st3d">经过充足的自然光照与生长，形成椰枣独特的甜味与口感。</p></div>
      <div class="step-card" style="animation-delay:.3s"><span class="step-num">04</span><span class="step-icon">🤲</span><h4 id="st4t">采摘</h4><p id="st4d">人工精选成熟果实，确保每颗椰枣的品质与新鲜度。</p></div>
    </div>

    <div style="margin-top:40px;">
      <img src="images/date-palm-farm.jpg" alt="沙特椰枣种植园" style="width:100%;border-radius:16px;aspect-ratio:16/9;object-fit:cover;border:1px solid var(--card-border);box-shadow:var(--shadow);animation:rise .8s ease both;opacity:0;margin-bottom:16px;">
      <p style="text-align:center;color:var(--muted);font-size:.9rem;animation:rise .8s ease both;opacity:0;" id="farmDesc">沙特椰枣种植园风景 - 沙漠中的绿色生命</p>
    </div>
  </section>

  <div class="divider"></div>

  <!-- SUPPLY CHAIN -->
  <section id="supply">
    <div class="sec-label" id="supplyLabel">供应链体系</div>
    <div class="sec-title" id="supplyTitle">从沙特产地到全球市场</div>
    <p class="sec-desc" id="supplyDesc">香港沙中國際商貿有限公司建立完整供应链体系，确保每一颗椰枣从产地到消费者的全程品质保障。</p>
    <div class="chain-steps">
      <div class="chain-step" style="animation-delay:.0s">
        <div class="chain-num">01</div>
        <h4 id="ch1t">原产地采购</h4>
        <p id="ch1d">深入连接沙特椰枣产区，与优质供应商建立长期稳定的合作关系。</p>
      </div>
      <div class="chain-step" style="animation-delay:.1s">
        <div class="chain-num">02</div>
        <h4 id="ch2t">品质筛选</h4>
        <p id="ch2d">严格检查品种、外观、口感、新鲜程度，确保符合国际标准。</p>
        <ul id="ch2l"><li>品种鉴定</li><li>外观检查</li><li>口感测试</li><li>新鲜度检验</li></ul>
      </div>
      <div class="chain-step" style="animation-delay:.2s">
        <div class="chain-num">03</div>
        <h4 id="ch3t">国际贸易运输</h4>
        <p id="ch3d">通过专业贸易流程，实现安全、高效、合规的跨境运输。</p>
      </div>
      <div class="chain-step" style="animation-delay:.3s">
        <div class="chain-num">04</div>
        <h4 id="ch4t">市场供应</h4>
        <p id="ch4d">服务经销商、电商平台、企业客户及零售渠道，实现高效分销。</p>
        <ul id="ch4l"><li>经销商网络</li><li>电商平台</li><li>企业客户</li><li>零售渠道</li></ul>
      </div>
    </div>
  </section>

  <div class="divider"></div>

  <!-- COOPERATION -->
  <section id="coop">
    <div class="sec-label" id="coopLabel">合作招商</div>
    <div class="sec-title" id="coopTitle">携手合作伙伴，共创市场价值</div>
    <p class="sec-desc" id="coopDesc">香港沙中國際商貿有限公司欢迎全球合作伙伴加入，共同推广沙特精品椰枣。</p>
    <div class="coop-grid">
      <div class="coop-card" style="animation-delay:.0s">
        <span class="icon">🏪</span>
        <h3 id="coop1t">经销代理合作</h3>
        <p id="coop1d">我们欢迎食品贸易企业、地区代理商、电商团队及零售渠道加入合作网络。</p>
        <ul id="coop1l">
          <li>食品贸易企业</li>
          <li>地区代理商</li>
          <li>电商团队</li>
          <li>零售渠道</li>
          <li>产品支持 + 品牌资料 + 市场推广支持</li>
        </ul>
      </div>
      <div class="coop-card" style="animation-delay:.1s">
        <span class="icon">🏢</span>
        <h3 id="coop2t">企业采购合作</h3>
        <p id="coop2d">为企业客户提供定制化礼品和批量采购解决方案，满足商务需求。</p>
        <ul id="coop2l">
          <li>企业礼品定制</li>
          <li>商务礼盒方案</li>
          <li>批量采购服务</li>
          <li>企业客户 · 政商务活动 · 节日礼赠</li>
        </ul>
      </div>
      <div class="coop-card" style="animation-delay:.2s">
        <span class="icon">🌐</span>
        <h3 id="coop3t">国际贸易合作</h3>
        <p id="coop3d">欢迎海外采购商、食品进口企业及品牌运营伙伴共同拓展全球市场。</p>
        <ul id="coop3l">
          <li>海外采购商</li>
          <li>食品进口企业</li>
          <li>品牌运营伙伴</li>
          <li>共同拓展全球市场</li>
        </ul>
      </div>
    </div>
  </section>

  <div class="divider"></div>

  <!-- NEWS -->
  <section id="news">
    <div class="sec-label" id="newsLabel">新闻资讯</div>
    <div class="sec-title" id="newsTitle">分享行业动态与品牌故事</div>
    <div class="news-grid">
      <article class="news-card" style="animation-delay:.0s">
        <img src="images/forum-conference.jpg" alt="2026阿拉伯椰枣国际论坛" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-07 · 行业动态</div>
          <h4 id="n1t">2026 阿拉伯椰枣国际论坛圆满举行</h4>
          <p id="n1d">本届论坛汇聚全球椰枣产业链顶级专家与采购商，沙中国际受邀出席并展示旗下精品椰枣系列，引发广泛关注。</p>
          <span class="news-read" id="n1r">查看详情</span>
        </div>
      </article>
      <article class="news-card" style="animation-delay:.1s">
        <img src="images/ajwa-dates.webp" alt="阿吉瓦椰枣礼盒" style="width:100%;height:190px;object-fit:cover;display:block;" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-06 · 产品资讯</div>
          <h4 id="n2t">新品上架 — 麦地那阿吉瓦椰枣礼盒</h4>
          <p id="n2d">全新设计的阿吉瓦椰枣礼盒正式上市，精选麦地那核心产区果实，适合高端节日馈赠与企业采购。</p>
          <span class="news-read" id="n2r">查看详情</span>
        </div>
      </article>
      <article class="news-card" style="animation-delay:.2s">
        <img src="images/business-partnership.jpg" alt="中沙贸易合作" style="width:100%;height:190px;object-fit:cover;display:block;" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-05 · 企业动态</div>
          <h4 id="n3t">香港沙中国际正式启动中沙贸易合作计划</h4>
          <p id="n3d">公司宣布启动新一轮中沙食品贸易合作计划，深化与沙特优质产区的直采合作，扩大中国市场布局。</p>
          <span class="news-read" id="n3r">查看详情</span>
        </div>
      </article>
      <article class="news-card" style="animation-delay:.3s">
        <img src="images/supply-chain-global.jpg" alt="ISO认证" style="width:100%;height:190px;object-fit:cover;display:block;" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-05 · 认证公告</div>
          <h4 id="n4t">通过 ISO 22000 食品安全管理体系认证</h4>
          <p id="n4d">沙中国际正式获得 ISO 22000 国际食品安全管理体系认证，标志着公司在品质管理上迈上新台阶。</p>
          <span class="news-read" id="n4r">查看详情</span>
        </div>
      </article>
      <article class="news-card" style="animation-delay:.4s">
        <img src="images/dates-varieties.jpg" alt="椰枣种类指南" style="width:100%;height:190px;object-fit:cover;display:block;" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-04 · 椰枣知识</div>
          <h4 id="n5t">沙特六大椰枣品种完整指南</h4>
          <p id="n5d">详细介绍 Ajwa、Sukkari、Medjool、Safawi、Khudri、Mabroom 六大品种的区别、保存方法与食用方式。</p>
          <span class="news-read" id="n5r">查看详情</span>
        </div>
      </article>
      <article class="news-card" style="animation-delay:.5s">
        <img src="images/dates-market.jpg" alt="椰枣产业报告" style="width:100%;height:190px;object-fit:cover;display:block;" loading="lazy">
        <div class="news-body">
          <div class="news-date">2026-03 · 行业动态</div>
          <h4 id="n6t">沙特椰枣产业发展报告：全球出口持续增长</h4>
          <p id="n6d">最新报告显示，沙特椰枣年出口量持续增长，亚洲市场尤其中国需求旺盛，为行业带来重要发展机遇。</p>
          <span class="news-read" id="n6r">查看详情</span>
        </div>
      </article>
    </div>
  </section>

  <div class="divider"></div>

  <!-- CONTACT -->
  <section id="contact">
    <div class="sec-label" id="contactLabel">联系我们</div>
    <div class="sec-title" id="contactTitle">香港沙中國際商貿有限公司</div>
    <div class="contact-wrap">
      <div class="contact-intro">
        <p id="contactDesc">我们期待与全球客户、合作伙伴建立长期合作关系。无论您是：</p>
        <ul id="contactList">
          <li>寻找沙特椰枣供应商</li>
          <li>开展进口食品业务</li>
          <li>寻求代理合作</li>
          <li>进行企业采购</li>
        </ul>
        <p id="contactCta">我们都将为您提供专业服务。</p>
      </div>
      <div class="contact-cards">
        <div class="contact-card">
          <div class="label" id="addrLabel">公司地址</div>
          <p>Office A7, 12/F, Star House<br>34 Ashley Road, Tsim Sha Tsui, Hong Kong<br>
          <span style="color:var(--muted);font-size:.85rem;">香港尖沙咀亞士厘道 34 號 天星大廈 12 樓 A7 辦公室</span></p>
        </div>
        <div class="contact-card">
          <div class="label" id="telLabel">联系电话</div>
          <p>🇸🇦 沙特 Saudi Arabia：<a href="tel:+966538484654">+966 538484654</a><br>
          🇨🇳 中国 China：<a href="tel:+8615595553656">+86 155-9555-3656</a></p>
        </div>
        <div class="contact-card">
          <div class="label" id="emailLabel">电子邮箱</div>
          <p><a href="mailto:ceo@saudi-asia.com">ceo@saudi-asia.com</a></p>
        </div>
      </div>
    </div>
  </section>

</div><!-- /wrap -->

<!-- FOOTER -->
<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-top">
      <div>
        <div class="footer-brand-name" id="footerBrand">香港沙中國際商貿有限公司</div>
        <div class="footer-brand-en">Hong Kong Saudi China International Trading Co., Ltd.</div>
        <div class="footer-tagline" id="footerTagline">
          连接沙特珍品与世界市场<br>
          让每一颗椰枣传递：<em>健康 · 品质 · 文化 · 友谊</em>
        </div>
      </div>
      <div class="footer-col">
        <h4 id="footNav1">网站导航</h4>
        <a href="#home" id="fn1">首页</a>
        <a href="#about" id="fn2">关于我们</a>
        <a href="#products" id="fn3">产品中心</a>
        <a href="#culture" id="fn4">椰枣文化</a>
        <a href="#supply" id="fn5">供应链体系</a>
        <a href="#coop" id="fn6">合作招商</a>
        <a href="#news" id="fn7">新闻资讯</a>
        <a href="#contact" id="fn8">联系我们</a>
      </div>
      <div class="footer-col">
        <h4 id="footContact1">联系信息</h4>
        <a href="mailto:ceo@saudi-asia.com">ceo@saudi-asia.com</a>
        <a href="tel:+966538484654">+966 538484654</a>
        <a href="tel:+8615595553656">+86 155-9555-3656</a>
      </div>
    </div>
    <div class="footer-bottom" id="footerCopy">
      © 2026 Hong Kong Saudi China International Trading Co., Ltd. All Rights Reserved.
    </div>
  </div>
</footer>

<script>
(function(){
  const navLinks = document.querySelectorAll('nav a[data-nav]');
  const sections = ['home','about','products','culture','supply','coop','news','contact'];
  function updateNav(){
    let current='home';
    for(const id of sections){
      const el=document.getElementById(id);
      if(el && window.scrollY >= el.offsetTop - 120) current=id;
    }
    navLinks.forEach(a=>a.classList.toggle('active',a.dataset.nav===current));
  }
  window.addEventListener('scroll',updateNav,{passive:true});

  const T={
    zh:{
      heroBadge:'沙特直供 · 品质认证 · 港企出品',heroTitle:'源自沙特绿洲的<br><em>珍贵椰枣</em>',
      heroSub:'连接沙特优质农业资源与全球市场的国际贸易桥梁',
      heroP1:'香港沙中國際商貿有限公司专注于沙特阿拉伯优质椰枣产品进口、品牌推广及国际贸易。',
      heroP2:'我们依托沙特丰富的椰枣产业资源、香港国际贸易平台优势以及中沙双方合作资源，将具有千年历史文化价值的沙特椰枣带向中国及全球市场。',
      heroQuote:'一颗椰枣，连接沙特土地；<br>一份甜蜜，传递世界友谊。',
      heroCta1:'探索产品',heroCta2:'联系我们',
      s1n:'6+',s1l:'精选椰枣品种',s2n:'20+',s2l:'合作国家与地区',s3n:'500+',s3l:'全球合作客户',s4n:'10+',s4l:'行业经验（年）',s5n:'HK',s5l:'香港注册企业',
      aboutLabel:'关于我们',aboutTitle:'香港沙中國際商貿有限公司',
      aboutH3:'专注沙特椰枣的国际贸易企业',
      aboutP1:'香港沙中國際商貿有限公司是一家专注于沙特阿拉伯优质椰枣产品推广、进口及国际贸易的专业企业。',
      aboutP2:'公司因对沙特椰枣产业的深入了解，以及对中沙经贸合作发展的共同愿景而成立，致力于搭建连接沙特优质农业资源与中国及全球消费市场的重要桥梁。',
      aboutP3:'公司由沙特知名人士与中国企业家撒哈拉共同发起成立，汇聚中沙双方在国际贸易、市场运营、供应链管理及品牌推广领域的优势资源。',
      aboutP4:'依托沙特丰富的椰枣产业基础，以及中国庞大的消费市场和成熟的商业渠道，公司专注于将具有悠久历史和文化价值的沙特椰枣带向更多消费者。',
      v1t:'品质优先',v1d:'坚持从源头选择优质产品，通过严格管理保证产品品质。',
      v2t:'诚信合作',v2d:'以诚信建立长期关系，与客户和合作伙伴共同成长。',
      v3t:'专业服务',v3d:'提供专业、高效、可靠的国际贸易服务。',
      v4t:'共赢发展',v4d:'推动供应商、合作伙伴和客户共同创造价值。',
      missionTitle:'企业使命',visionTitle:'企业愿景',visionDesc:'成为全球领先的沙特椰枣品牌运营商，我们希望成为：',
      prodLabel:'产品中心',prodTitle:'沙特精品椰枣系列',prodDesc:'沙特拥有悠久的椰枣种植历史和丰富的品种资源。香港沙中國際商貿有限公司精选来自沙特优质产区的精品椰枣，为客户提供不同品种、不同定位的产品选择。',
      giftTitle:'椰枣礼盒 Gift Collection',giftDesc:'沙特文化与高品质礼赠结合，公司提供精品椰枣礼盒方案，让每一份礼物都体现沙特文化特色。',
      cultureLabel:'椰枣文化',cultureTitle:'沙漠中的生命之果',cultureDesc:'椰枣树是阿拉伯文明的重要象征。在沙特，椰枣不仅是一种食品，更代表着数千年的文化传承与生活智慧。',
      m1:'热情欢迎',m2:'家庭团聚',m3:'友谊分享',m4:'美好祝福',
      regionsLabel:'主要产区',
      r1t:'麦地那 Medina',r1v:'代表品种：Ajwa 阿吉瓦椰枣',r1d:'文化价值突出，品质优良，是沙特最具代表性的椰枣产区之一。',
      r2t:'卡西姆 Al-Qassim',r2v:'代表品种：Sukkari 苏卡里椰枣',r2d:'甜味丰富，市场认可度高，是沙特最大的椰枣产区之一。',
      r3t:'麦地那周边',r3v:'代表品种：Medjool · Safawi',r3d:'气候适宜，品种多样，出产多种高品质精品椰枣。',
      growthLabel:'椰枣成长过程',
      st1t:'种植',st1d:'椰枣树在沙特阳光充足的环境中茁壮成长，吸收沙漠土地的养分。',
      st2t:'授粉',st2d:'采用传统经验与现代技术结合，提高果实品质与产量。',
      st3t:'成熟',st3d:'经过充足的自然光照与生长，形成椰枣独特的甜味与口感。',
      st4t:'采摘',st4d:'人工精选成熟果实，确保每颗椰枣的品质与新鲜度。',
      supplyLabel:'供应链体系',supplyTitle:'从沙特产地到全球市场',supplyDesc:'香港沙中國際商貿有限公司建立完整供应链体系，确保每一颗椰枣从产地到消费者的全程品质保障。',
      ch1t:'原产地采购',ch1d:'深入连接沙特椰枣产区，与优质供应商建立长期稳定的合作关系。',
      ch2t:'品质筛选',ch2d:'严格检查品种、外观、口感、新鲜程度，确保符合国际标准。',
      ch3t:'国际贸易运输',ch3d:'通过专业贸易流程，实现安全、高效、合规的跨境运输。',
      ch4t:'市场供应',ch4d:'服务经销商、电商平台、企业客户及零售渠道，实现高效分销。',
      coopLabel:'合作招商',coopTitle:'携手合作伙伴，共创市场价值',coopDesc:'香港沙中國際商貿有限公司欢迎全球合作伙伴加入，共同推广沙特精品椰枣。',
      coop1t:'经销代理合作',coop1d:'我们欢迎食品贸易企业、地区代理商、电商团队及零售渠道加入合作网络。',
      coop2t:'企业采购合作',coop2d:'为企业客户提供定制化礼品和批量采购解决方案，满足商务需求。',
      coop3t:'国际贸易合作',coop3d:'欢迎海外采购商、食品进口企业及品牌运营伙伴共同拓展全球市场。',
      newsLabel:'新闻资讯',newsTitle:'分享行业动态与品牌故事',
      n1t:'2026 阿拉伯椰枣国际论坛圆满举行',n1d:'本届论坛汇聚全球椰枣产业链顶级专家与采购商，沙中国际受邀出席并展示旗下精品椰枣系列，引发广泛关注。',n1r:'查看详情',
      n2t:'新品上架 — 麦地那阿吉瓦椰枣礼盒',n2d:'全新设计的阿吉瓦椰枣礼盒正式上市，精选麦地那核心产区果实，适合高端节日馈赠与企业采购。',n2r:'查看详情',
      n3t:'香港沙中国际正式启动中沙贸易合作计划',n3d:'公司宣布启动新一轮中沙食品贸易合作计划，深化与沙特优质产区的直采合作，扩大中国市场布局。',n3r:'查看详情',
      n4t:'通过 ISO 22000 食品安全管理体系认证',n4d:'沙中国际正式获得 ISO 22000 国际食品安全管理体系认证，标志着公司在品质管理上迈上新台阶。',n4r:'查看详情',
      n5t:'沙特六大椰枣品种完整指南',n5d:'详细介绍 Ajwa、Sukkari、Medjool、Safawi、Khudri、Mabroom 六大品种的区别、保存方法与食用方式。',n5r:'查看详情',
      n6t:'沙特椰枣产业发展报告：全球出口持续增长',n6d:'最新报告显示，沙特椰枣年出口量持续增长，亚洲市场尤其中国需求旺盛，为行业带来重要发展机遇。',n6r:'查看详情',
      contactLabel:'联系我们',contactTitle:'香港沙中國際商貿有限公司',
      contactDesc:'我们期待与全球客户、合作伙伴建立长期合作关系。无论您是：',
      contactCta:'我们都将为您提供专业服务。',
      addrLabel:'公司地址',telLabel:'联系电话',emailLabel:'电子邮箱',
      footNav1:'网站导航',footContact1:'联系信息',
      fn1:'首页',fn2:'关于我们',fn3:'产品中心',fn4:'椰枣文化',fn5:'供应链体系',fn6:'合作招商',fn7:'新闻资讯',fn8:'联系我们',
      footerBrand:'香港沙中國際商貿有限公司',
      footerTagline:'连接沙特珍品与世界市场<br>让每一颗椰枣传递：<em>健康 · 品质 · 文化 · 友谊</em>',
      footerCopy:'© 2026 Hong Kong Saudi Asia International Trading Co., Limited. All Rights Reserved.',
      navHome:'首页',navAbout:'关于我们',navProducts:'产品中心',navCulture:'椰枣文化',navSupply:'供应链',navCoop:'合作招商',navNews:'新闻',navContact:'联系我们',
      tagAjwa:'沙特传统珍品',tagSukkari:'黄金椰枣',tagMedjool:'国际高端',tagSafawi:'特色品种',tagKhudri:'优质批发',tagMabroom:'外形独特',
      titleAjwa:'Ajwa 阿吉瓦椰枣',titleSukkari:'Sukkari 苏卡里椰枣',titleMedjool:'Medjool 麦德朱椰枣',titleSafawi:'Safawi 萨法维椰枣',titleKhudri:'Khudri 库德里椰枣',titleMabroom:'Mabroom 马布鲁姆椰枣',
      subAjwa:'沙特传统珍贵品种',subSukkari:'沙特黄金椰枣',subMedjool:'国际高端椰枣代表',subSafawi:'沙特特色椰枣品种',subKhudri:'高性价比优选',subMabroom:'细长型精品椰枣',
      descAjwa:'拥有深色外观、柔软果肉和独特风味，在阿拉伯地区具有较高的文化价值。',descSukkari:'因金黄色外观和天然甜味而受到广泛欢迎，是沙特家庭常见的优质椰枣品种之一。',descMedjool:'以果型大、果肉丰富、品质优良而闻名，是国际精品椰枣市场的代表品种。',descSafawi:'拥有独特风味和稳定品质，是深受消费者欢迎的特色产品，甜度适中口感极佳。',descKhudri:'深棕色外观，性价比出色，常见于批发渠道，是大批量采购的理想选择。',descMabroom:'细长红褐色外形独特，识别度极高，是精品礼盒搭配的理想选择。',
      feat1Ajwa:'色泽深沉自然',feat2Ajwa:'果肉柔软细腻',feat3Ajwa:'天然甜味浓郁',feat4Ajwa:'文化价值突出',
      feat1Sukkari:'金黄色泽',feat2Sukkari:'甜味自然',feat3Sukkari:'口感柔滑',feat4Sukkari:'适合日常食用',
      feat1Medjool:'果实饱满',feat2Medjool:'果肉厚实',feat3Medjool:'风味浓郁',feat4Medjool:'高端定位',
      feat1Safawi:'风味独特',feat2Safawi:'甜度适中',feat3Safawi:'品质稳定',
      feat1Khudri:'深棕色泽',feat2Khudri:'性价比高',feat3Khudri:'批量供应',
      feat1Mabroom:'细长形状',feat2Mabroom:'红褐色泽',feat3Mabroom:'高辨识度',
      useAjwa:'适合：高端礼品 · 商务赠礼 · 精品消费',useSukkari:'适合：家庭消费 · 健康零食 · 电商市场',useMedjool:'适合：精品市场 · 酒店供应 · 企业礼品',useSafawi:'适合：礼盒组合 · 精品销售 · 日常消费',useKhudri:'适合：批发渠道 · 零售市场 · 食品加工',useMabroom:'适合：精品礼盒 · 高端零售 · 特色销售',
      gift1:'企业商务礼品',gift2:'节日赠礼',gift3:'国际交流',gift4:'高端客户礼品',gift5:'精品椰枣组合 + 品牌故事介绍 + 高品质包装设计',
      htmlLang:'zh-CN'
    },
    en:{
      heroBadge:'Saudi Origin · Quality Certified · HK Enterprise',heroTitle:'Precious Dates from<br><em>Saudi Oases</em>',
      heroSub:'International trade bridge connecting Saudi premium agricultural resources to global markets',
      heroP1:'Hong Kong Saudi China International Trading Co., Ltd. specializes in Saudi date import, brand promotion and international trade.',
      heroP2:'Leveraging Saudi Arabia\'s rich date industry resources, Hong Kong\'s international trade platform, and bilateral cooperation resources, we bring Saudi dates with millennia of cultural history to China and the world.',
      heroQuote:'Each date connects the Saudi land;<br>each sweetness carries world friendship.',
      heroCta1:'Explore Products',heroCta2:'Contact Us',
      s1n:'6+',s1l:'Premium Varieties',s2n:'20+',s2l:'Partner Countries',s3n:'500+',s3l:'Global Clients',s4n:'10+',s4l:'Years Experience',s5n:'HK',s5l:'HK Registered',
      aboutLabel:'About Us',aboutTitle:'Hong Kong Saudi China International Trading',
      aboutH3:'Professional Saudi Date International Trading',
      aboutP1:'Hong Kong Saudi China International Trading Co., Ltd. is a professional company specializing in Saudi date promotion, import, and international trade.',
      aboutP2:'Founded on deep understanding of the Saudi date industry and a shared vision for Sino-Saudi trade cooperation, we build a vital bridge connecting Saudi agricultural resources with China and global consumer markets.',
      aboutP3:'Co-founded by prominent Saudi figures and Chinese entrepreneur Sahala, we combine strengths from both sides in international trade, market operations, supply chain management, and brand promotion.',
      aboutP4:'Leveraging Saudi Arabia\'s rich date industry and China\'s vast consumer market, we focus on bringing Saudi dates with profound historical and cultural value to more consumers worldwide.',
      v1t:'Quality First',v1d:'Source-to-consumer quality commitment through strict management.',
      v2t:'Integrity',v2d:'Building long-term relationships through trust with clients and partners.',
      v3t:'Professional',v3d:'Delivering professional, efficient, and reliable international trade services.',
      v4t:'Win-Win',v4d:'Creating shared value for suppliers, partners, and customers.',
      missionTitle:'Our Mission',visionTitle:'Our Vision',visionDesc:'To become the world\'s leading Saudi date brand operator, we aspire to be:',
      prodLabel:'Products',prodTitle:'Premium Saudi Date Collection',prodDesc:'Saudi Arabia has a long history and rich variety of date cultivation. We carefully select premium dates from Saudi Arabia\'s finest growing regions to offer clients diverse choices.',
      giftTitle:'Date Gift Collection',giftDesc:'Combining Saudi culture with premium gifting, we offer custom date gift box solutions that embody Saudi cultural heritage.',
      cultureLabel:'Date Culture',cultureTitle:'The Fruit of Life in the Desert',cultureDesc:'The date palm is an important symbol of Arab civilization. In Saudi Arabia, dates represent more than food — they carry millennia of cultural heritage.',
      m1:'Warm Welcome',m2:'Family Reunion',m3:'Friendship Sharing',m4:'Good Wishes',
      regionsLabel:'Major Growing Regions',
      r1t:'Medina',r1v:'Variety: Ajwa Dates',r1d:'Outstanding cultural value and excellent quality, one of Saudi Arabia\'s most iconic date-growing regions.',
      r2t:'Al-Qassim',r2v:'Variety: Sukkari Dates',r2d:'Rich sweetness, high market recognition — one of Saudi Arabia\'s largest date-producing regions.',
      r3t:'Medina Surroundings',r3v:'Varieties: Medjool · Safawi',r3d:'Favorable climate and diverse varieties, producing numerous high-quality premium dates.',
      growthLabel:'Date Growing Process',
      st1t:'Cultivation',st1d:'Date palms thrive in Saudi Arabia\'s sun-rich environment, drawing nutrients from desert soil.',
      st2t:'Pollination',st2d:'Traditional expertise combined with modern technology to improve fruit quality and yield.',
      st3t:'Ripening',st3d:'Natural growth under abundant sunlight develops the dates\' distinctive sweetness.',
      st4t:'Harvesting',st4d:'Hand-selected ripe fruits ensure consistent quality and freshness.',
      supplyLabel:'Supply Chain',supplyTitle:'From Saudi Origins to Global Markets',supplyDesc:'We have established a complete supply chain ensuring quality from farm to consumer.',
      ch1t:'Origin Sourcing',ch1d:'Directly connected to Saudi date-growing regions with established long-term supplier relationships.',
      ch2t:'Quality Screening',ch2d:'Strict inspection of variety, appearance, taste, and freshness to meet international standards.',
      ch3t:'International Logistics',ch3d:'Professional trade processes ensure safe, efficient, and compliant cross-border transport.',
      ch4t:'Market Distribution',ch4d:'Serving distributors, e-commerce platforms, corporate clients, and retail channels.',
      coopLabel:'Partnership',coopTitle:'Partner With Us to Create Market Value',coopDesc:'We welcome global partners to join us in promoting premium Saudi dates.',
      coop1t:'Distribution & Agency',coop1d:'We welcome food trade companies, regional agents, e-commerce teams, and retail channels.',
      coop2t:'Corporate Procurement',coop2d:'Custom gift solutions and bulk purchase services for corporate clients and business events.',
      coop3t:'International Trade',coop3d:'We welcome overseas buyers, food importers, and brand operators to expand global markets together.',
      newsLabel:'News',newsTitle:'Industry News & Brand Stories',
      n1t:'2026 Arab Dates International Forum Successfully Held',n1d:'The forum brought world-class experts and buyers. Hong Kong Saudi China International was invited to showcase its premium date collections.',n1r:'Read More',
      n2t:'New Launch — Medina Ajwa Dates Gift Box',n2d:'Our newly designed Ajwa gift box features hand-picked fruits from Medina\'s core growing zones, ideal for premium gifting.',n2r:'Read More',
      n3t:'Hong Kong Saudi China International Launches Sino-Saudi Trade Cooperation Program',n3d:'The company announced a new Sino-Saudi food trade cooperation program, deepening direct procurement from Saudi growing regions.',n3r:'Read More',
      n4t:'ISO 22000 Food Safety Certification Achieved',n4d:'Hong Kong Saudi China International officially obtained ISO 22000 certification, marking a milestone in quality and food safety management.',n4r:'Read More',
      n5t:'Complete Guide to Saudi Arabia\'s Six Date Varieties',n5d:'A detailed guide to Ajwa, Sukkari, Medjool, Safawi, Khudri, and Mabroom — differences, storage, and serving suggestions.',n5r:'Read More',
      n6t:'Saudi Date Industry Report: Global Exports Continue Rising',n6d:'The latest report shows Saudi date exports growing steadily, with Asian markets especially China driving strong demand.',n6r:'Read More',
      contactLabel:'Contact Us',contactTitle:'Hong Kong Saudi China International Trading',
      contactDesc:'We look forward to building long-term partnerships with clients and partners worldwide. Whether you are:',
      contactCta:'We provide professional service for all your needs.',
      addrLabel:'Address',telLabel:'Phone',emailLabel:'Email',
      footNav1:'Navigation',footContact1:'Contact Info',
      fn1:'Home',fn2:'About Us',fn3:'Products',fn4:'Date Culture',fn5:'Supply Chain',fn6:'Partnership',fn7:'News',fn8:'Contact',
      footerBrand:'Hong Kong Saudi China International Trading Co., Ltd.',
      footerTagline:'Connecting Saudi Treasures to World Markets<br>Every date carries: <em>Health · Quality · Culture · Friendship</em>',
      footerCopy:'© 2026 Hong Kong Saudi Asia International Trading Co., Limited. All Rights Reserved.',
      navHome:'Home',navAbout:'About',navProducts:'Products',navCulture:'Culture',navSupply:'Supply Chain',navCoop:'Partnership',navNews:'News',navContact:'Contact',
      tagAjwa:'Saudi Heritage',tagSukkari:'Golden Dates',tagMedjool:'Premium Global',tagSafawi:'Specialty',tagKhudri:'Value Quality',tagMabroom:'Unique Shape',
      titleAjwa:'Ajwa Dates',titleSukkari:'Sukkari Dates',titleMedjool:'Medjool Dates',titleSafawi:'Safawi Dates',titleKhudri:'Khudri Dates',titleMabroom:'Mabroom Dates',
      subAjwa:'Saudi Traditional Premium Variety',subSukkari:'Saudi Golden Dates',subMedjool:'International Premium Date Representative',subSafawi:'Saudi Specialty Date Variety',subKhudri:'Excellent Value Option',subMabroom:'Slender Premium Dates',
      descAjwa:'With deep color, soft flesh, and unique flavor, highly valued in Arab regions for its cultural significance.',descSukkari:'Widely welcomed for its golden hue and natural sweetness, one of the premium date varieties found in Saudi households.',descMedjool:'Renowned for its large fruit size, rich flesh, and excellent quality, representing the international premium date market.',descSafawi:'With unique flavor and stable quality, this beloved specialty product offers perfect sweetness and excellent taste.',descKhudri:'With deep brown appearance and outstanding value, commonly found in wholesale channels, ideal for bulk purchasing.',descMabroom:'With distinctive slender reddish-brown shape and high recognition, ideal for premium gift box combinations.',
      feat1Ajwa:'Deep rich color',feat2Ajwa:'Soft, tender flesh',feat3Ajwa:'Naturally sweet',feat4Ajwa:'Cultural significance',
      feat1Sukkari:'Golden hue',feat2Sukkari:'Naturally sweet',feat3Sukkari:'Smooth texture',feat4Sukkari:'Great for daily consumption',
      feat1Medjool:'Plump fruit',feat2Medjool:'Thick flesh',feat3Medjool:'Rich flavor',feat4Medjool:'Premium positioning',
      feat1Safawi:'Unique taste',feat2Safawi:'Balanced sweetness',feat3Safawi:'Stable quality',
      feat1Khudri:'Dark brown',feat2Khudri:'Excellent value',feat3Khudri:'Bulk supply',
      feat1Mabroom:'Slender shape',feat2Mabroom:'Reddish brown',feat3Mabroom:'High recognition',
      useAjwa:'Ideal for: Premium gifts · Business gifting · Premium consumption',useSukkari:'Ideal for: Family consumption · Healthy snacks · E-commerce',useMedjool:'Ideal for: Premium market · Hotel supply · Corporate gifts',useSafawi:'Ideal for: Gift box sets · Premium sales · Daily consumption',useKhudri:'Ideal for: Wholesale channels · Retail market · Food processing',useMabroom:'Ideal for: Premium gift boxes · Luxury retail · Specialty sales',
      gift1:'Corporate gifting',gift2:'Holiday gifts',gift3:'International exchange',gift4:'Premium client gifts',gift5:'Premium date collection + Brand story + Premium packaging',
      htmlLang:'en'
    },
    ar:{
      heroBadge:'مباشر من السعودية · جودة معتمدة · شركة هونغ كونغ',heroTitle:'تمور نفيسة<br><em>من واحات السعودية</em>',
      heroSub:'جسر تجارة دولية يربط الموارد الزراعية السعودية المتميزة بالأسواق العالمية',
      heroP1:'شركة هونغ كونغ سعودي والصين للتجارة الدولية المحدودة متخصصة في استيراد تمور سعودية عالية الجودة وترويج علاماتها التجارية.',
      heroP2:'نعتمد على الموارد الغنية لصناعة التمور السعودية ومنصة هونغ كونغ للتجارة الدولية لإيصال التمور السعودية ذات القيمة الثقافية العريقة إلى الصين والعالم.',
      heroQuote:'كل تمرة تربط الأرض السعودية؛<br>كل حلاوة تنقل صداقة العالم.',
      heroCta1:'استكشف المنتجات',heroCta2:'تواصل معنا',
      s1n:'+6',s1l:'أصناف مختارة',s2n:'+20',s2l:'دول شريكة',s3n:'+500',s3l:'عملاء عالميون',s4n:'+10',s4l:'سنوات خبرة',s5n:'HK',s5l:'شركة مسجلة بهونغ كونغ',
      aboutLabel:'معلومات عنا',aboutTitle:'شركة هونغ كونغ سعودي والصين للتجارة الدولية',
      aboutH3:'شركة متخصصة في التجارة الدولية للتمور السعودية',
      aboutP1:'شركة هونغ كونغ سعودي والصين للتجارة الدولية المحدودة شركة متخصصة في ترويج وتصدير منتجات التمور السعودية عالية الجودة.',
      aboutP2:'تأسست الشركة بفضل الفهم العميق لصناعة التمور السعودية والرؤية المشتركة لتطوير التعاون التجاري بين الصين والسعودية.',
      aboutP3:'تأسست الشركة بمشاركة شخصيات سعودية بارزة ورجل الأعمال الصيني صحراء، وتجمع موارد الطرفين في التجارة الدولية وإدارة سلاسل التوريد.',
      aboutP4:'بالاعتماد على الموارد الغنية لصناعة التمور السعودية والسوق الاستهلاكية الضخمة في الصين، نركز على إيصال التمور السعودية إلى المزيد من المستهلكين.',
      v1t:'الجودة أولاً',v1d:'الالتزام باختيار منتجات عالية الجودة من المصدر.',
      v2t:'النزاهة',v2d:'بناء علاقات طويلة الأمد مع العملاء والشركاء.',
      v3t:'الاحترافية',v3d:'تقديم خدمات تجارية دولية احترافية وموثوقة.',
      v4t:'المنفعة المشتركة',v4d:'خلق قيمة مشتركة للموردين والشركاء والعملاء.',
      missionTitle:'رسالتنا',visionTitle:'رؤيتنا',visionDesc:'لنصبح مشغل العلامة التجارية للتمور السعودية الرائد عالمياً، نطمح إلى:',
      prodLabel:'منتجاتنا',prodTitle:'مجموعة التمور السعودية المميزة',prodDesc:'تمتلك المملكة العربية السعودية تاريخاً طويلاً في زراعة التمور. نختار بعناية أفضل التمور من أجود المناطق المنتجة في السعودية.',
      giftTitle:'صناديق هدايا التمور',giftDesc:'مزج الثقافة السعودية مع الهدايا عالية الجودة، نقدم حلول صناديق تمور مميزة.',
      cultureLabel:'ثقافة التمر',cultureTitle:'ثمرة الحياة في الصحراء',cultureDesc:'نخيل التمر رمز مهم للحضارة العربية. في السعودية، التمر ليس مجرد طعام — بل يحمل إرثاً ثقافياً يمتد لآلاف السنين.',
      m1:'الترحيب الحار',m2:'لمّ الشمل',m3:'تبادل الصداقة',m4:'التمنيات الطيبة',
      regionsLabel:'المناطق المنتجة',
      r1t:'المدينة المنورة',r1v:'الصنف: تمر العجوة',r1d:'قيمة ثقافية بارزة وجودة ممتازة، من أبرز مناطق إنتاج التمور في السعودية.',
      r2t:'القصيم',r2v:'الصنف: تمر السكري',r2d:'غني بالحلاوة وذو تقبل واسع في الأسواق، من أكبر مناطق إنتاج التمور السعودية.',
      r3t:'محيط المدينة',r3v:'الأصناف: مجدول · صفاوي',r3d:'مناخ ملائم وأصناف متنوعة، تنتج أنواعاً متعددة من التمور الفاخرة.',
      growthLabel:'مراحل نمو التمر',
      st1t:'الزراعة',st1d:'تنمو أشجار النخيل في البيئة السعودية الغنية بأشعة الشمس.',
      st2t:'التلقيح',st2d:'الجمع بين الخبرة التقليدية والتقنيات الحديثة لتحسين الجودة.',
      st3t:'النضج',st3d:'النمو الطبيعي تحت الشمس يُكسب التمر نكهته الفريدة.',
      st4t:'الحصاد',st4d:'انتقاء يدوي للثمار الناضجة لضمان الجودة والطازجية.',
      supplyLabel:'سلسلة التوريد',supplyTitle:'من مصادر السعودية إلى الأسواق العالمية',supplyDesc:'أسسنا سلسلة توريد متكاملة تضمن الجودة من المزرعة إلى المستهلك.',
      ch1t:'الشراء من المصدر',ch1d:'ارتباط مباشر بمناطق إنتاج التمور السعودية مع علاقات طويلة الأمد مع الموردين.',
      ch2t:'فحص الجودة',ch2d:'فحص صارم للصنف والمظهر والطعم ودرجة الطازجية.',
      ch3t:'النقل الدولي',ch3d:'عمليات تجارية احترافية لنقل آمن وفعال عبر الحدود.',
      ch4t:'التوزيع',ch4d:'خدمة الموزعين ومنصات التجارة الإلكترونية وعملاء الشركات وقنوات البيع بالتجزئة.',
      coopLabel:'الشراكة والاستثمار',coopTitle:'شركاء النجاح لخلق قيمة سوقية',coopDesc:'نرحب بالشركاء العالميين للانضمام إلينا في ترويج التمور السعودية المميزة.',
      coop1t:'شراكة التوزيع والوكالة',coop1d:'نرحب بشركات تجارة الأغذية والوكلاء الإقليميين وفرق التجارة الإلكترونية وقنوات البيع بالتجزئة.',
      coop2t:'شراكة المشتريات المؤسسية',coop2d:'حلول هدايا مخصصة وخدمات شراء بالجملة للعملاء من الشركات.',
      coop3t:'شراكة التجارة الدولية',coop3d:'نرحب بالمشترين الدوليين ومستوردي الأغذية وشركاء العلامات التجارية.',
      newsLabel:'الأخبار',newsTitle:'أخبار القطاع وقصص العلامة التجارية',
      n1t:'انعقاد منتدى التمور العربية الدولي 2026 بنجاح',n1d:'جمع المنتدى خبراء وعملاء من سلسلة إمداد التمور عالمياً، وشاركت سعودي والصين بعرض مجموعتها الفاخرة.',n1r:'اقرأ المزيد',
      n2t:'إطلاق جديد — صندوق هدايا تمر العجوة المدني',n2d:'صندوق هدايا تمر العجوة الجديد بتصميم أنيق من ثمار منتقاة من مناطق الزراعة الأساسية.',n2r:'اقرأ المزيد',
      n3t:'سعودي والصين تطلق برنامج التعاون التجاري الصيني السعودي',n3d:'الشركة تُعلن عن برنامج تعاون جديد لتعميق الشراء المباشر من مناطق الإنتاج السعودية.',n3r:'اقرأ المزيد',
      n4t:'الحصول على شهادة ISO 22000 لإدارة سلامة الغذاء',n4d:'حصلت سعودي والصين على شهادة ISO 22000 الدولية، إنجاز كبير في إدارة الجودة وسلامة الغذاء.',n4r:'اقرأ المزيد',
      n5t:'الدليل الشامل لستة أصناف التمور السعودية',n5d:'دليل مفصل لأصناف عجوة وسكري ومجدول وصفاوي وخضري ومبروم — الفروق والتخزين وطرق التقديم.',n5r:'اقرأ المزيد',
      n6t:'تقرير صناعة التمور السعودية: نمو مستمر في الصادرات',n6d:'يُظهر أحدث تقرير نمواً مطرداً في صادرات التمور السعودية مع ارتفاع الطلب في أسواق آسيا وخاصة الصين.',n6r:'اقرأ المزيد',
      contactLabel:'تواصل معنا',contactTitle:'شركة هونغ كونغ سعودي والصين للتجارة الدولية',
      contactDesc:'نتطلع إلى بناء شراكات طويلة الأمد مع العملاء والشركاء حول العالم. سواء كنت:',
      contactCta:'نقدم لك خدمة احترافية في جميع الأحوال.',
      addrLabel:'العنوان',telLabel:'الهاتف',emailLabel:'البريد الإلكتروني',
      footNav1:'روابط الموقع',footContact1:'معلومات التواصل',
      fn1:'الرئيسية',fn2:'معلومات عنا',fn3:'منتجاتنا',fn4:'ثقافة التمر',fn5:'سلسلة التوريد',fn6:'الشراكة',fn7:'الأخبار',fn8:'تواصل معنا',
      footerBrand:'شركة هونغ كونغ سعودي والصين للتجارة الدولية',
      footerTagline:'يربط كنوز السعودية بأسواق العالم<br>كل تمرة تحمل: <em>صحة · جودة · ثقافة · صداقة</em>',
      footerCopy:'© 2026 Hong Kong Saudi China International Trading Co., Ltd. All Rights Reserved.',
      navHome:'الرئيسية',navAbout:'معلومات عنا',navProducts:'المنتجات',navCulture:'ثقافة التمر',navSupply:'سلسلة التوريد',navCoop:'الشراكة',navNews:'الأخبار',navContact:'تواصل معنا',
      tagAjwa:'موروث سعودي',tagSukkari:'تمور ذهبية',tagMedjool:'عالمية فاخرة',tagSafawi:'متخصصة',tagKhudri:'جودة اقتصادية',tagMabroom:'شكل فريد',
      titleAjwa:'تمور العجوة',titleSukkari:'تمور السكري',titleMedjool:'تمور المجدول',titleSafawi:'تمور الصفاوي',titleKhudri:'تمور الخضري',titleMabroom:'تمور المبروم',
      subAjwa:'صنف سعودي تقليدي فاخر',subSukkari:'تمور سعودية ذهبية',subMedjool:'ممثل التمور الفاخرة العالمية',subSafawi:'صنف تمر سعودي متخصص',subKhudri:'خيار ممتاز القيمة',subMabroom:'تمور فاخرة رفيعة',
      descAjwa:'بمظهر داكن ولحم ناعم ونكهة فريدة، عالية القيمة الثقافية في المناطق العربية.',descSukkari:'مرحب بها على نطاق واسع لمظهرها الذهبي وحلاوتها الطبيعية، واحدة من أصناف التمور الفاخرة الشائعة في الأسر السعودية.',descMedjool:'معروف بحجم الثمار الكبير واللحم الغني والجودة الممتازة، يمثل سوق التمور الفاخرة الدولي.',descSafawi:'بنكهة فريدة وجودة مستقرة، هذا المنتج المتخصص المحبوب يتمتع بحلاوة مثالية وطعم ممتاز.',descKhudri:'بمظهر بني داكن وقيمة استثنائية، شائع في قنوات الجملة، مثالي للشراء بكميات كبيرة.',descMabroom:'بشكل متميز رفيع بني محمر وتعرف عالية، مثالي لمجموعات صناديق الهدايا الفاخرة.',
      feat1Ajwa:'لون بني داكن',feat2Ajwa:'لحم طري ناعم',feat3Ajwa:'حلاوة طبيعية',feat4Ajwa:'قيمة ثقافية',
      feat1Sukkari:'لون ذهبي',feat2Sukkari:'طعم حلو طبيعي',feat3Sukkari:'ملمس ناعم',feat4Sukkari:'رائع للاستهلاك اليومي',
      feat1Medjool:'الثمار ممتلئة',feat2Medjool:'لحم سميك',feat3Medjool:'نكهة غنية',feat4Medjool:'موضع فاخر',
      feat1Safawi:'طعم فريد',feat2Safawi:'حلاوة متوازنة',feat3Safawi:'جودة مستقرة',
      feat1Khudri:'بني داكن',feat2Khudri:'قيمة ممتازة',feat3Khudri:'إمداد بالجملة',
      feat1Mabroom:'شكل رفيع',feat2Mabroom:'بني محمر',feat3Mabroom:'تعرف عالية',
      useAjwa:'مثالي لـ: الهدايا الفاخرة · هدايا العمل · الاستهلاك الفاخر',useSukkari:'مثالي لـ: الاستهلاك العائلي · الوجبات الخفيفة الصحية · التجارة الإلكترونية',useMedjool:'مثالي لـ: السوق الفاخرة · إمدادات الفنادق · هدايا الشركات',useSafawi:'مثالي لـ: مجموعات صناديق الهدايا · المبيعات الفاخرة · الاستهلاك اليومي',useKhudri:'مثالي لـ: قنوات الجملة · سوق التجزئة · معالجة الأغذية',useMabroom:'مثالي لـ: صناديق هدايا فاخرة · البيع بالتجزئة الفاخرة · المبيعات المتخصصة',
      gift1:'الهدايا الشركات',gift2:'هدايا الإجازات',gift3:'التبادل الدولي',gift4:'هدايا العملاء الفاخرة',gift5:'مجموعة تمور فاخرة + قصة العلامة التجارية + عبوة فاخرة',
      htmlLang:'ar'
    }
  };

  const htmlIds=['heroBadge','heroSub','heroP1','heroP2','heroCta1','heroCta2',
    's1n','s1l','s2n','s2l','s3n','s3l','s4n','s4l','s5n','s5l',
    'aboutLabel','aboutTitle','aboutH3','aboutP1','aboutP2','aboutP3','aboutP4',
    'v1t','v1d','v2t','v2d','v3t','v3d','v4t','v4d',
    'missionTitle','visionTitle','visionDesc',
    'prodLabel','prodTitle','prodDesc',
    'tagAjwa','titleAjwa','subAjwa','descAjwa','feat1Ajwa','feat2Ajwa','feat3Ajwa','feat4Ajwa','useAjwa',
    'tagSukkari','titleSukkari','subSukkari','descSukkari','feat1Sukkari','feat2Sukkari','feat3Sukkari','feat4Sukkari','useSukkari',
    'tagMedjool','titleMedjool','subMedjool','descMedjool','feat1Medjool','feat2Medjool','feat3Medjool','feat4Medjool','useMedjool',
    'tagSafawi','titleSafawi','subSafawi','descSafawi','feat1Safawi','feat2Safawi','feat3Safawi','useSafawi',
    'tagKhudri','titleKhudri','subKhudri','descKhudri','feat1Khudri','feat2Khudri','feat3Khudri','useKhudri',
    'tagMabroom','titleMabroom','subMabroom','descMabroom','feat1Mabroom','feat2Mabroom','feat3Mabroom','useMabroom',
    'giftTitle','giftDesc','gift1','gift2','gift3','gift4','gift5',
    'cultureLabel','cultureTitle','cultureDesc','m1','m2','m3','m4',
    'regionsLabel','r1t','r1v','r1d','r2t','r2v','r2d','r3t','r3v','r3d',
    'growthLabel','st1t','st1d','st2t','st2d','st3t','st3d','st4t','st4d',
    'supplyLabel','supplyTitle','supplyDesc',
    'ch1t','ch1d','ch2t','ch2d','ch3t','ch3d','ch4t','ch4d',
    'coopLabel','coopTitle','coopDesc','coop1t','coop1d','coop2t','coop2d','coop3t','coop3d',
    'newsLabel','newsTitle',
    'n1t','n1d','n1r','n2t','n2d','n2r','n3t','n3d','n3r',
    'n4t','n4d','n4r','n5t','n5d','n5r','n6t','n6d','n6r',
    'contactLabel','contactTitle','contactDesc','contactCta',
    'addrLabel','telLabel','emailLabel',
    'footNav1','footContact1','fn1','fn2','fn3','fn4','fn5','fn6','fn7','fn8',
    'footerCopy'];

  const inlineHtmlIds=['heroTitle','heroQuote','footerTagline','footerBrand'];

  const navKeyMap={'home':'navHome','about':'navAbout','products':'navProducts','culture':'navCulture','supply':'navSupply','coop':'navCoop','news':'navNews','contact':'navContact'};

  function setLanguage(lang){
    const t=T[lang];
    if(!t) return;
    document.documentElement.dataset.lang=lang;
    document.documentElement.lang=t.htmlLang;
    htmlIds.forEach(id=>{
      const el=document.getElementById(id);
      if(el && t[id]!==undefined) el.textContent=t[id];
    });
    inlineHtmlIds.forEach(id=>{
      const el=document.getElementById(id);
      if(el && t[id]!==undefined) el.innerHTML=t[id];
    });
    navLinks.forEach(a=>{
      const key=navKeyMap[a.dataset.nav];
      if(key && t[key]) a.textContent=t[key];
    });
    document.querySelectorAll('[data-lang-btn]').forEach(b=>b.classList.toggle('active',b.dataset.langBtn===lang));
  }

  document.querySelectorAll('[data-lang-btn]').forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.langBtn)));
  setLanguage('zh');

  // 滚动进入动画观察器
  const observerOpts={threshold:.15,rootMargin:'0px 0px -80px 0px'};
  const observer=new IntersectionObserver(entries=>{
    entries.forEach(e=>{
      if(e.isIntersecting){
        e.target.style.animation='none';setTimeout(()=>{e.target.style.animation=''},10);
        observer.unobserve(e.target);
      }
    });
  },observerOpts);
  document.querySelectorAll('.stat-card,.prod-card,.value-card,.mv-card,.region-card,.step-card,.chain-step,.coop-card,.news-card,.contact-card,.gift-card').forEach(el=>observer.observe(el));
})();
</script>
</body>
</html>
"""

with open('/Users/sahala/Desktop/沙中国际椰枣网站/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html generated successfully")
print(f"File size: {len(html)} bytes")
