NEEDS_HTML = r'''
<!-- ===== SECTION: User Needs ===== -->
<section id="needs">
<div class="container">
  <h2>👥 用户需求与购买因素</h2>
  <div class="card-grid-3" style="margin-top:8px;">
    <div class="card" style="border-top:4px solid var(--red-500);">
      <h3>🔴 核心刚需 — 直接影响购买决策与差评</h3>
      <div style="margin-top:12px;">
        <p style="margin:8px 0;"><strong>研磨均匀度与细粉率(Fines)</strong></p>
        <p style="font-size:0.85rem;">刀盘同心度不佳→粉大小不一→细粉过多过萃发苦 / 粗粉通道效应。劣质磨豆机被退货的首要原因。</p>
        <p style="margin:12px 0 8px;"><strong>粗细调节精度</strong></p>
        <p style="font-size:0.85rem;">意式用户生死攸关指标。需无级调节(Stepless)或步距<15μm微步进。无法达意式极细度或跑刻度→直接差评。</p>
        <p style="margin:12px 0 8px;"><strong>残粉问题(Retention)</strong></p>
        <p style="font-size:0.85rem;">必须区分"一致性残粉"与"交换残粉"。真实痛点：前一天陈旧残粉混入今日新鲜豆破坏风味。中高端硬性门槛：交换残粉<0.1g。</p>
        <p style="margin:12px 0 8px;"><strong>场景适配性</strong></p>
        <p style="font-size:0.85rem;">产品必须能覆盖目标用户的全部冲煮场景（手冲/意式/法压等），否则将因"磨不够细"或"磨太细"导致退货。</p>
        <p style="margin:12px 0 8px;"><strong>清洁与耐用性</strong></p>
        <p style="font-size:0.85rem;">咖啡油脂长期堆积→酸败异味→退货与卫生投诉。免工具快拆且不改变对刀零点是关键。</p>
      </div>
    </div>
    <div class="card" style="border-top:4px solid var(--orange-500);">
      <h3>🟡 加分需求 — 显著提升转化率与品牌溢价</h3>
      <div style="margin-top:12px;">
        <p style="margin:8px 0;"><strong>静电飞粉控制</strong></p>
        <p style="font-size:0.85rem;">近年最受关注加分项。内置等离子发生器(Ionizer)或物理防静电设计。极大改善"工作流"体验。</p>
        <p style="margin:12px 0 8px;"><strong>噪音与发热控制</strong></p>
        <p style="font-size:0.85rem;">清晨高频刺耳噪音→家庭抱怨。高转速发热→油脂香气挥发。解法：大扭矩低转速/BLDC无刷电机。</p>
        <p style="margin:12px 0 8px;"><strong>堵粉问题(Choking)</strong></p>
        <p style="font-size:0.85rem;">极细研磨容易堵塞粉道。垂直粉道+极短下粉路径=高转化卖点。</p>
        <p style="margin:12px 0 8px;"><strong>免工具快拆刀盘</strong></p>
        <p style="font-size:0.85rem;">大幅降低清洁难度，解决咖啡油脂堆积异味痛点。</p>
      </div>
    </div>
    <div class="card" style="border-top:4px solid var(--gray-400);">
      <h3>⚪ 次要需求 — 不应过度投入研发成本</h3>
      <div style="margin-top:12px;">
        <p style="margin:8px 0;"><strong>外观质感</strong></p>
        <p style="font-size:0.85rem;">影响第一印象，但发烧友更看重内部机械结构。</p>
        <p style="margin:12px 0 8px;"><strong>便携性（家用机）</strong></p>
        <p style="font-size:0.85rem;">仅对露营款是刚需，对家用机是伪需求。</p>
        <p style="margin:12px 0 8px;"><strong>过多档位数量</strong></p>
        <p style="font-size:0.85rem;">标称100+档但实际螺距极大=文字游戏。资深用户视为噱头。</p>
        <p style="margin:12px 0 8px;"><strong>智能屏幕/物联网</strong></p>
        <p style="font-size:0.85rem;">复杂电子元器件增加故障率。被视为鸡肋。</p>
        <p style="margin:12px 0 8px;"><strong>超长耐用性营销</strong></p>
        <p style="font-size:0.85rem;">普通家用极难几年内磨损硬化钢刀盘，无需过度神化。</p>
      </div>
    </div>
  </div>
  <h3 style="margin-top:24px;">用户付费意愿分析</h3>
  <div class="card-grid" style="margin-top:8px;">
    <div class="card" style="border-left:4px solid var(--green-500);">
      <h3 style="color:var(--green-500);">💰 愿意多付钱的功能</h3>
      <ul style="padding-left:20px;font-size:0.88rem;margin-top:8px;">
        <li>真正起作用的等离子防静电(Ionizer)</li>
        <li>0.1g内残粉的直落粉道+高品质气吹</li>
        <li>无刷静音电机(BLDC)</li>
        <li>兼容第三方SSP刀盘的通用卡槽</li>
        <li>免工具快拆且不丢零点的清洁结构</li>
      </ul>
    </div>
    <div class="card" style="border-left:4px solid var(--red-500);">
      <h3 style="color:var(--red-500);">🚫 觉得是鸡肋的功能</h3>
      <ul style="padding-left:20px;font-size:0.88rem;margin-top:8px;">
        <li>不准的内置电子秤（极易受震动干扰）</li>
        <li>华而不实的LED彩色屏幕（徒增成本易坏）</li>
        <li>不稳定且功能匮乏的手机App互联</li>
        <li>"100+档位"但实际螺距极大的文字游戏</li>
      </ul>
    </div>
  </div>
</div>
</section>
'''
