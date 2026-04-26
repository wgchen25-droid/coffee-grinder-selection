COMPETITORS_HTML = r'''
<!-- ===== SECTION: Competitors ===== -->
<section id="competitors">
<div class="container">
  <h2>🏅 竞品深度研究</h2>
  <p style="margin-bottom:12px;color:var(--gray-600);">深入剖析14款市场代表性产品，洞察成功逻辑、发掘痛点并指导避坑。</p>
  <div class="filter-bar">
    <input type="text" id="compSearchInput" placeholder="搜索竞品名称..." oninput="filterCompetitors()">
    <select id="compRefFilter" onchange="filterCompetitors()">
      <option value="">借鉴价值</option>
      <option value="极高">适合借鉴</option>
      <option value="有条件">有条件借鉴</option>
      <option value="不建议">不建议模仿</option>
    </select>
    <select id="compPriceFilter" onchange="filterCompetitors()">
      <option value="">价格带</option>
      <option value="low">< $100</option>
      <option value="mid">$100-$250</option>
      <option value="high">$250-$500</option>
      <option value="ultra">$500+</option>
    </select>
  </div>
  <div id="compCards" class="card-grid-3"></div>
</div>
</section>
'''

COMPETITORS_DATA = [
    {"name":"Baratza Encore","position":"经典家用入门级全能磨豆机","price":"~$150","priceRange":"mid",
     "burr":"40mm不锈钢锥刀，40档阶梯式","target":"新手/预算有限手冲用户",
     "pros":"皮实耐用、客服出色、维修配件极易购买",
     "cons":"高频刺耳塑料共振噪音、细粉多导致手冲苦涩、完全无法研磨意式（ESP版刻度漂移）",
     "learn":"学习其易于拆解维修的模块化理念","avoid":"落后的塑料齿轮减速箱容易扫齿","ref":"有条件",
     "logic":"多年口碑积累的信任壁垒，但产品力已落后时代"},
    {"name":"Fellow Opus","position":"兼顾意式手冲的高颜值入门机","price":"~$195","priceRange":"mid",
     "burr":"40mm六星锥刀，内外双重调节环","target":"追求颜值的入门用户",
     "pros":"工业设计极佳、声音相对安静",
     "cons":"残粉量极大(1-3g)、微调反人类（需拆料斗+数学计算）、防静电需频繁清理否则完全失效",
     "learn":"外观设计和品牌营销极佳","avoid":"内部粉道和微调工程设计绝对要避免","ref":"有条件",
     "logic":"品牌溢价+设计驱动，但工程能力不足"},
    {"name":"Fellow Ode Gen 2","position":"专注手冲的中高端家用平刀机","price":"~$345","priceRange":"high",
     "burr":"64mm平刀，自动停机，等离子防静电针","target":"手冲/滴滤专属用户",
     "pros":"Gen2解决初代静电和磨不细痛点、工作流极其优雅顺畅",
     "cons":"豆仓坡度不够，大颗粒浅烘豆下落不畅需手拍","learn":"等离子防静电、磁吸粉杯交互、果断舍弃意式的定位","avoid":"豆仓坡度设计","ref":"极高",
     "logic":"教科书级别的垂直细分产品定义"},
    {"name":"Timemore Chestnut/Sculptor","position":"C2/C3极致性价比入门手摇；Sculptor发烧友平刀电动","price":"$30-$400","priceRange":"mid",
     "burr":"Chestnut:不锈钢锥刀; Sculptor:专利涡轮平刀","target":"入门手摇/发烧友",
     "pros":"C2/C3铝合金+不锈钢磨芯降维打击Hario; Sculptor无刷电机极致风味",
     "cons":"Sculptor预售发货极慢、早期批次按键手感不佳","learn":"全金属机身高级感、Kickstarter众筹策略","avoid":"过慢的发货节奏","ref":"极高",
     "logic":"供应链成本优势+众筹营销打法"},
    {"name":"1Zpresso K-Ultra/ZP6","position":"手摇旗舰性能产品","price":"$150-$250","priceRange":"mid",
     "burr":"高精度CNC不锈钢/钛镀层锥刀","target":"追求极致风味的发烧友",
     "pros":"ZP6手冲茶感极致、K-Ultra全能性和交互手感无可挑剔、磁吸粉杯",
     "cons":"体积较大、重量过重不适合便携","learn":"外部调节环段落感(Click)和磁吸交互体验","avoid":"过大过重的体积","ref":"极高",
     "logic":"极致CNC金属加工+精密调节体验建立溢价"},
    {"name":"Comandante C40","position":"手冲赛事信仰级手摇","price":"$250+","priceRange":"high",
     "burr":"高氮钢刀盘","target":"手冲赛事选手/信仰用户",
     "pros":"德国制造信仰、研磨分布极佳",
     "cons":"价格昂贵、底部内部调节不便、品牌因专利诉讼引发反感","learn":"高氮钢材质硬化工艺","avoid":"老旧的产品形态和底部调节","ref":"有条件",
     "logic":"产地信仰+赛事背书，性价比已被中国供应链超越"},
    {"name":"Hario Skerton","position":"曾经的新手入门标配","price":"<$40","priceRange":"low",
     "burr":"陶瓷锥刀，玻璃底罐","target":"极度预算敏感新手",
     "pros":"价格极低","cons":"研磨极耗时、中轴无固定晃动严重、粗细极度不均（巨石+细粉）",
     "learn":"无","avoid":"陶瓷芯无轴承固定产品绝对不要开发","ref":"不建议",
     "logic":"时代眼泪，技术路线已完全淘汰"},
    {"name":"Breville Smart Grinder Pro","position":"家庭一体化咖啡体验","price":"~$200","priceRange":"mid",
     "burr":"锥刀，数字屏幕按时间定量出粉","target":"搭配Breville意式机的家庭用户",
     "pros":"界面友好、操作直观、杯量预设丰富","cons":"残粉严重、细粉偏多、浅烘硬豆电机卡死、定时随豆量减少变不准",
     "learn":"UI交互界面优秀","avoid":"作为单品磨豆机核心竞争力不足","ref":"有条件",
     "logic":"生态绑定（与同品牌咖啡机配套）"},
    {"name":"OXO Brew Conical","position":"追求一键出粉的日常美式/法压用户","price":"~$100","priceRange":"mid",
     "burr":"锥刀，一体化电子秤(GBW)","target":"日常美式滴滤/法压壶用户",
     "pros":"按克重研磨方便","cons":"防静电极差满台面粉末、细粉超标不适合手冲","learn":"按重量研磨(GBW)概念吸引力","avoid":"GBW称重模块抗震要求极高","ref":"有条件",
     "logic":"便利性取胜但品质不足"},
    {"name":"KitchenAid/Cuisinart Burr","position":"传统美系小家电","price":"$50-$100","priceRange":"low",
     "burr":"Cuisinart:假平刀(铁疙瘩); KitchenAid:落后锥刀","target":"品牌忠诚的美国家庭",
     "pros":"品牌知名度","cons":"Cuisinart噪音如喷气机起飞、极易因难吃和噪音退货、研磨素质落后","learn":"壳子和品牌logo以外无借鉴意义","avoid":"全部内部结构","ref":"不建议",
     "logic":"品牌惯性，无产品力"},
    {"name":"Varia VS3","position":"单剂量意式/手冲全能高颜值锥刀","price":"~$300","priceRange":"high",
     "burr":"38mm锥刀，航空铝一体压铸","target":"追求颜值的Prosumer",
     "pros":"航空铝压铸机身极美、Gen2全金属齿轮箱","cons":"Gen1塑料齿轮大面积损坏、38mm锥刀磨意式近40秒","learn":"金属质感与工业设计契合家居的视觉差异化","avoid":"38mm小刀盘导致研磨过慢","ref":"有条件",
     "logic":"视觉差异化成功但核心性能有妥协"},
    {"name":"DF64 (Turin/G-Iota)","position":"64mm平刀单剂量性价比之王","price":"$350-$400","priceRange":"high",
     "burr":"64mm平刀，支持更换SSP刀盘，附带气吹","target":"追求高性价比的发烧友",
     "pros":"极低价格提供高水准风味解析度","cons":"品控极不稳定(抽盲盒)、出厂对刀极差需自行Shimming、电源键位置反人类、字体排版丑",
     "learn":"64mm平刀生态+SSP可换刀盘极具吸引力","avoid":"品控、对刀和静电痛点","ref":"极高",
     "logic":"精准切中'高端平刀价格虚高'痛点，大力出奇迹"},
    {"name":"Kingrinder(汉匠)K6等","position":"1Zpresso平替手摇","price":"~$100","priceRange":"mid",
     "burr":"外部调节，不锈钢锥刀","target":"高性价比手摇用户",
     "pros":"$100提供外部调节和优异研磨素质","cons":"整体重量过大、握持感略显粗笨","learn":"极致性价比策略","avoid":"过大过重的手感","ref":"有条件",
     "logic":"平替策略有效但品牌天花板低"},
]
