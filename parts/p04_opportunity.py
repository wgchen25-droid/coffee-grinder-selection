OPPORTUNITY_HTML = r'''
<!-- ===== SECTION: Opportunity Scoring ===== -->
<section id="opportunity">
<div class="container">
  <h2>📈 产品机会评分与进入策略</h2>
  <p style="margin-bottom:16px;color:var(--gray-600);">评分标准：1-10分，10分为最优。竞争强度与售后风险为反向指标（分值越高越有利）。点击行可查看详细解读。</p>
  <div class="filter-bar">
    <input type="text" id="oppSearch" placeholder="搜索产品方向..." oninput="filterOppTable()">
    <button class="btn btn-outline" onclick="sortOppTable('total')">按总推荐度排序</button>
  </div>
  <div class="table-wrap">
    <table id="oppTable">
      <thead><tr>
        <th onclick="sortOppTable('name')">产品方向</th>
        <th onclick="sortOppTable('demand')">市场需求</th>
        <th onclick="sortOppTable('comp')">竞争强度↓</th>
        <th onclick="sortOppTable('diff')">差异空间</th>
        <th onclick="sortOppTable('supply')">供应链</th>
        <th onclick="sortOppTable('logistics')">物流度</th>
        <th onclick="sortOppTable('risk')">售后风险↓</th>
        <th onclick="sortOppTable('profit')">利润空间</th>
        <th onclick="sortOppTable('brand')">品牌潜力</th>
        <th onclick="sortOppTable('newbie')">新手友好</th>
        <th onclick="sortOppTable('total')">总推荐度</th>
      </tr></thead>
      <tbody id="oppBody"></tbody>
    </table>
  </div>
  <div id="oppDetail" class="card hidden" style="margin-top:16px;border-left:4px solid var(--coffee-500);"></div>
</div>
</section>
'''

OPPORTUNITY_DATA = [
    {"name":"入门级电动锥刀","demand":9,"comp":3,"diff":4,"supply":9,"logistics":7,"risk":6,"profit":4,"brand":5,"newbie":4,"total":"中",
     "detail":"竞争极度激烈，大卖家垄断。供应链成熟但同质化严重，利润微薄，品牌建设困难。不建议新卖家优先进入。"},
    {"name":"高性价比手摇","demand":8,"comp":4,"diff":5,"supply":10,"logistics":9,"risk":8,"profit":5,"brand":5,"newbie":6,"total":"中",
     "detail":"供应链极度成熟，物流轻便。但差异空间有限，已被Timemore和1Zpresso等品牌占据主要份额。适合作为补充SKU。"},
    {"name":"便携式电动磨豆器 ⭐","demand":8,"comp":6,"diff":8,"supply":8,"logistics":9,"risk":6,"profit":7,"brand":8,"newbie":7,"total":"高",
     "detail":"精准切中露营文化和'厌恶手摇但需出行'用户痛点。华南供应链（小微电机+锂电池+CNC刀盘）高度成熟，FBA物流成本极低。新卖家入局低风险切入点。"},
    {"name":"意式入门平刀 (如DF54)","demand":8,"comp":5,"diff":7,"supply":6,"logistics":6,"risk":5,"profit":7,"brand":8,"newbie":4,"total":"中高",
     "detail":"市场需求旺盛但品控要求极高。DF54长期使用暴露的扭矩不足和品控问题说明此方向技术门槛不低。适合有供应链经验的卖家。"},
    {"name":"专属手冲静音平刀 ⭐","demand":7,"comp":7,"diff":9,"supply":6,"logistics":6,"risk":7,"profit":8,"brand":9,"newbie":5,"total":"高",
     "detail":"Fellow Ode爆火证明垂直细分潜力巨大。果断放弃意式、专注手冲+BLDC静音+等离子防静电，对Baratza Encore等老旧竞品降维打击。$150-$250定价区间。"},
    {"name":"高端零残粉单剂量平刀 ⭐⭐","demand":8,"comp":7,"diff":9,"supply":5,"logistics":5,"risk":6,"profit":9,"brand":9,"newbie":3,"total":"极高",
     "detail":"踩中'家庭咖啡馆'消费升级红利。DF64系列火爆但品控差、对刀差、静电严重，留下巨大体验升级空间。64mm刀盘兼容SSP，极客属性极强。$299-$399定价支撑极丰厚毛利。"},
    {"name":"低残粉磨豆器(笼统概念)","demand":7,"comp":4,"diff":5,"supply":7,"logistics":6,"risk":6,"profit":6,"brand":6,"newbie":5,"total":"中",
     "detail":"概念过于笼统，缺乏清晰的产品定义和差异化切入点。需要进一步聚焦到具体的刀盘类型和场景。"},
    {"name":"易清洁磨豆器","demand":6,"comp":5,"diff":6,"supply":7,"logistics":7,"risk":7,"profit":5,"brand":6,"newbie":5,"total":"中",
     "detail":"清洁是加分需求而非购买决策的核心驱动力。作为卖点强化可以，但不建议作为产品主打方向。"},
    {"name":"小户型厨房磨豆器","demand":7,"comp":4,"diff":6,"supply":8,"logistics":8,"risk":7,"profit":5,"brand":6,"newbie":6,"total":"中",
     "detail":"紧凑尺寸有一定市场需求（高度<35cm），但难以形成独立品类心智。适合作为主产品的附加卖点。"},
    {"name":"露营便携手摇","demand":6,"comp":5,"diff":5,"supply":9,"logistics":10,"risk":8,"profit":4,"brand":4,"newbie":7,"total":"低",
     "detail":"已被Timemore C2/C3和1Zpresso等充分覆盖。差异空间小，利润薄。电动便携款更有前景。"},
    {"name":"礼品型套装 (带壶等)","demand":7,"comp":3,"diff":4,"supply":8,"logistics":4,"risk":5,"profit":6,"brand":3,"newbie":6,"total":"低",
     "detail":"物流体积大（带壶等配件），FBA费用高。品牌建设困难，用户复购低。节日季爆发但持续性差。不建议优先。"},
]
