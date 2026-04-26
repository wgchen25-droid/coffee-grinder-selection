#!/usr/bin/env python3
"""Build coffee-grinder-selection.html from parts."""
import json, sys, os

# Change to script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Import all parts
sys.path.insert(0, 'parts')
from p01_nav import NAV_HTML
from p02_overview import OVERVIEW_HTML
from p03_recommendation import RECOMMENDATION_HTML
from p04_opportunity import OPPORTUNITY_HTML, OPPORTUNITY_DATA
from p05_types import TYPES_HTML
from p06_needs import NEEDS_HTML
from p07_params import PARAMS_HTML, PARAMS_DATA
from p08_components import COMPONENTS_HTML, COMPONENTS_DATA
from p09_competitors import COMPETITORS_HTML, COMPETITORS_DATA
from p10_productdef import PRODUCT_DEF_HTML
from p11_selling import SELLING_POINTS_HTML
from p12_risks import RISKS_HTML
from p13_supplier import SUPPLIER_HTML
from p14_testing import TESTING_HTML
from p15_compliance import COMPLIANCE_HTML
from p16_javascript import JAVASCRIPT_HTML

# Read original markdown
with open('咖啡磨豆器选品深度研究.md', 'r', encoding='utf-8') as f:
    raw_md = f.read()

# Escape for HTML
raw_escaped = raw_md.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

# CSS head
HEAD = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>咖啡磨豆器选品决策报告</title>
<meta name="description" content="面向新卖家的咖啡磨豆器产品方向判断、竞品拆解、参数筛选与供应链避坑决策工具">
<style>
:root {
  --coffee-900:#1a0e0a;--coffee-800:#2c1810;--coffee-700:#3e2218;--coffee-600:#5c3a28;
  --coffee-500:#7a5240;--coffee-400:#a07860;--coffee-300:#c4a882;--coffee-200:#dcc8a0;
  --coffee-100:#f0e6d2;--coffee-50:#faf6ee;--cream:#fdf8f0;
  --green-500:#2d8a4e;--green-100:#e6f4ea;--blue-500:#2563eb;--blue-100:#dbeafe;
  --red-500:#dc2626;--red-100:#fee2e2;--orange-500:#ea580c;--orange-100:#fff7ed;
  --yellow-500:#ca8a04;
  --gray-50:#fafafa;--gray-100:#f5f5f5;--gray-200:#e5e5e5;--gray-300:#d4d4d4;
  --gray-400:#a3a3a3;--gray-500:#737373;--gray-600:#525252;--gray-700:#404040;--gray-800:#262626;
  --shadow-sm:0 1px 2px rgba(0,0,0,.06);--shadow-md:0 4px 12px rgba(0,0,0,.08);
  --shadow-lg:0 8px 24px rgba(0,0,0,.12);--radius:12px;--radius-sm:8px;--transition:.25s ease;
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;font-size:16px;}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans SC",sans-serif;background:var(--cream);color:var(--coffee-800);line-height:1.7;min-height:100vh;}
.container{max-width:1280px;margin:0 auto;padding:0 24px;}
section{padding:48px 0;border-bottom:1px solid var(--coffee-200);}
section:last-of-type{border-bottom:none;}
h1{font-size:2.2rem;font-weight:800;color:var(--coffee-900);}
h2{font-size:1.5rem;font-weight:700;color:var(--coffee-800);margin-bottom:20px;padding-bottom:10px;border-bottom:3px solid var(--coffee-300);display:inline-block;}
h3{font-size:1.15rem;font-weight:600;color:var(--coffee-700);margin:16px 0 8px;}
p,li{color:var(--gray-700);}
a{color:var(--blue-500);text-decoration:none;}
.top-nav{position:sticky;top:0;z-index:100;background:rgba(26,14,10,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--coffee-600);overflow:hidden;}
.nav-inner{display:flex;align-items:center;overflow-x:auto;white-space:nowrap;}
.nav-inner a{color:var(--coffee-200);font-size:.82rem;padding:14px 16px;transition:var(--transition);flex-shrink:0;border-bottom:2px solid transparent;}
.nav-inner a:hover{color:#fff;background:var(--coffee-700);border-bottom-color:var(--coffee-300);}
.nav-search-wrap{margin-left:auto;padding:8px 12px;flex-shrink:0;}
.nav-search{background:var(--coffee-700);border:1px solid var(--coffee-500);border-radius:20px;color:#fff;padding:6px 14px;font-size:.82rem;width:180px;outline:none;}
.nav-search::placeholder{color:var(--coffee-400);}
.nav-search:focus{border-color:var(--coffee-300);width:240px;}
.card{background:#fff;border-radius:var(--radius);padding:24px;box-shadow:var(--shadow-md);border:1px solid var(--gray-200);transition:var(--transition);}
.card:hover{box-shadow:var(--shadow-lg);transform:translateY(-2px);}
.card-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;}
.card-grid-3{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:20px;}
.summary-card{text-align:center;}
.summary-card .label{font-size:.78rem;text-transform:uppercase;letter-spacing:1px;color:var(--gray-500);margin-bottom:6px;}
.summary-card .value{font-size:1.15rem;font-weight:700;color:var(--coffee-800);}
.tag{display:inline-block;padding:3px 10px;border-radius:20px;font-size:.75rem;font-weight:600;margin:2px 4px 2px 0;}
.tag-green{background:var(--green-100);color:var(--green-500);}
.tag-blue{background:var(--blue-100);color:var(--blue-500);}
.tag-red{background:var(--red-100);color:var(--red-500);}
.tag-orange{background:var(--orange-100);color:var(--orange-500);}
.tag-gray{background:var(--gray-100);color:var(--gray-600);}
.table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:var(--radius);border:1px solid var(--gray-200);}
table{width:100%;border-collapse:collapse;font-size:.88rem;background:#fff;}
th{background:var(--coffee-800);color:var(--coffee-100);padding:12px 14px;text-align:left;font-weight:600;position:sticky;top:0;cursor:pointer;white-space:nowrap;}
th:hover{background:var(--coffee-700);}
td{padding:10px 14px;border-bottom:1px solid var(--gray-100);vertical-align:top;}
tr:hover td{background:var(--coffee-50);}
.filter-bar{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:16px;align-items:center;}
.filter-bar input,.filter-bar select{padding:8px 14px;border:1px solid var(--gray-300);border-radius:var(--radius-sm);font-size:.85rem;background:#fff;}
.filter-bar input:focus,.filter-bar select:focus{outline:none;border-color:var(--coffee-400);}
.checklist-item{display:flex;align-items:flex-start;gap:12px;padding:12px 16px;border-bottom:1px solid var(--gray-100);}
.checklist-item:last-child{border-bottom:none;}
.checklist-item input[type=checkbox]{width:20px;height:20px;accent-color:var(--coffee-600);flex-shrink:0;margin-top:2px;}
.progress-bar{height:8px;background:var(--gray-200);border-radius:4px;overflow:hidden;margin:12px 0;}
.progress-fill{height:100%;background:linear-gradient(90deg,var(--coffee-500),var(--green-500));border-radius:4px;transition:width .4s ease;}
.progress-text{font-size:.85rem;color:var(--gray-500);margin-bottom:4px;}
.risk-card{background:#fff;border-left:4px solid var(--red-500);border-radius:var(--radius-sm);padding:16px 20px;margin-bottom:12px;box-shadow:var(--shadow-sm);}
.risk-card .risk-title{font-weight:700;color:var(--red-500);margin-bottom:4px;font-size:.95rem;}
.risk-card p{font-size:.88rem;}
.alert{padding:16px 20px;border-radius:var(--radius-sm);margin:16px 0;font-size:.9rem;border:1px solid;}
.alert-warn{background:#fffbeb;border-color:#fbbf24;color:#92400e;}
.alert-danger{background:var(--red-100);border-color:#fca5a5;color:#991b1b;}
.alert-info{background:var(--blue-100);border-color:#93c5fd;color:#1e40af;}
.alert-ok{background:var(--green-100);border-color:#86efac;color:#166534;}
details{margin:12px 0;}
details>summary{cursor:pointer;font-weight:600;padding:14px 20px;background:var(--coffee-100);border-radius:var(--radius-sm);list-style:none;display:flex;align-items:center;gap:8px;transition:var(--transition);}
details>summary:hover{background:var(--coffee-200);}
details>summary::before{content:"▶";font-size:.7rem;transition:transform .2s;}
details[open]>summary::before{transform:rotate(90deg);}
details>.details-body{padding:16px 20px;background:#fff;border:1px solid var(--gray-200);border-radius:0 0 var(--radius-sm) var(--radius-sm);}
.btn{display:inline-flex;align-items:center;gap:6px;padding:10px 20px;border-radius:var(--radius-sm);font-size:.88rem;font-weight:600;border:none;cursor:pointer;transition:var(--transition);}
.btn-primary{background:var(--coffee-700);color:#fff;}
.btn-primary:hover{background:var(--coffee-600);}
.btn-outline{background:transparent;color:var(--coffee-700);border:2px solid var(--coffee-300);}
.btn-outline:hover{background:var(--coffee-100);}
.hero{background:linear-gradient(135deg,var(--coffee-900) 0%,var(--coffee-700) 50%,var(--coffee-600) 100%);color:#fff;padding:60px 0 48px;text-align:center;}
.hero h1{color:#fff;font-size:2.5rem;margin-bottom:12px;}
.hero .subtitle{color:var(--coffee-200);font-size:1.05rem;max-width:700px;margin:0 auto;line-height:1.8;}
.verdict-box{background:linear-gradient(135deg,var(--coffee-100),var(--cream));border:2px solid var(--coffee-300);border-radius:var(--radius);padding:32px;text-align:center;margin:24px 0;}
.verdict-box .verdict-label{font-size:.8rem;text-transform:uppercase;letter-spacing:2px;color:var(--coffee-500);}
.verdict-box .verdict-text{font-size:1.3rem;font-weight:700;color:var(--coffee-800);margin:12px 0;}
.sp-card{background:#fff;border-radius:var(--radius);padding:20px;border:1px solid var(--gray-200);}
.sp-card h4{color:var(--coffee-700);margin-bottom:8px;}
.sp-badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;}
.sp-badge{font-size:.72rem;padding:2px 8px;border-radius:10px;}
.sp-yes{background:var(--green-100);color:var(--green-500);}
.sp-no{background:var(--gray-100);color:var(--gray-500);}
.hidden{display:none!important;}
#rawReportContent pre{white-space:pre-wrap;word-break:break-word;font-size:.82rem;line-height:1.6;background:var(--gray-50);padding:20px;border-radius:var(--radius-sm);border:1px solid var(--gray-200);max-height:none;}
@media(max-width:768px){
  .hero h1{font-size:1.6rem;}.hero .subtitle{font-size:.9rem;}h2{font-size:1.25rem;}
  .container{padding:0 16px;}section{padding:32px 0;}
  .card-grid,.card-grid-3{grid-template-columns:1fr;}
  .nav-search{width:120px;}.nav-search:focus{width:160px;}
  .nav-inner a{padding:12px 10px;font-size:.75rem;}
}
@media print{.top-nav,.nav-search-wrap,.btn{display:none;}section{break-inside:avoid;}}
</style>
</head>
<body>
'''

# Raw report section
RAW_REPORT_HTML = f'''
<!-- ===== SECTION: Raw Report ===== -->
<section id="raw-report">
<div class="container">
  <h2>📄 原始研究报告全文</h2>
  <p style="margin-bottom:12px;color:var(--gray-600);">完整保留原始Markdown研究报告内容，点击展开查看。</p>
  <button class="btn btn-outline" id="rawToggleBtn" onclick="toggleRawReport()">展开原始报告</button>
  <div id="rawReportContent" class="hidden" style="margin-top:16px;">
    <pre>{raw_escaped}</pre>
  </div>
</div>
</section>
'''

FOOTER = '''
<footer style="background:var(--coffee-900);color:var(--coffee-300);padding:32px 0;text-align:center;font-size:0.82rem;">
<div class="container">
  <p>咖啡磨豆器选品决策报告 · 基于全球市场深度研究</p>
  <p style="margin-top:6px;color:var(--coffee-500);">数据来源：Dataintelo · Reddit · Amazon · YouTube 权威评测 · 供应链实地调研</p>
</div>
</footer>
</body></html>
'''

# Inject data into JavaScript
js = JAVASCRIPT_HTML
js = js.replace('OPP_DATA_PLACEHOLDER', json.dumps(OPPORTUNITY_DATA, ensure_ascii=False))
js = js.replace('PARAM_DATA_PLACEHOLDER', json.dumps(PARAMS_DATA, ensure_ascii=False))
js = js.replace('COMP_DATA_PLACEHOLDER', json.dumps(COMPONENTS_DATA, ensure_ascii=False))
js = js.replace('COMPETITOR_DATA_PLACEHOLDER', json.dumps(COMPETITORS_DATA, ensure_ascii=False))

# Assemble
html = HEAD + NAV_HTML + OVERVIEW_HTML + RECOMMENDATION_HTML + OPPORTUNITY_HTML + TYPES_HTML + NEEDS_HTML + PARAMS_HTML + COMPONENTS_HTML + COMPETITORS_HTML + PRODUCT_DEF_HTML + SELLING_POINTS_HTML + RISKS_HTML + SUPPLIER_HTML + TESTING_HTML + COMPLIANCE_HTML + RAW_REPORT_HTML + js + FOOTER

# Write
outpath = 'index.html'
with open(outpath, 'w', encoding='utf-8') as f:
    f.write(html)

size_kb = os.path.getsize(outpath) / 1024
print(f"✅ Built {outpath} ({size_kb:.0f} KB)")
