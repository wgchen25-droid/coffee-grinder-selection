SUPPLIER_HTML = r'''
<!-- ===== SECTION: Supplier Checklist ===== -->
<section id="supplier">
<div class="container">
  <h2>🏭 供应商筛选 Checklist</h2>
  <p style="margin-bottom:12px;color:var(--gray-600);">核心供应链集中在华南（电机与五金加工）和长三角。必须从源头锁死品质。</p>
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:12px;">
    <div>
      <div class="progress-text" id="supplierProgressText">完成进度: 0 / 12</div>
      <div class="progress-bar" style="width:300px;"><div class="progress-fill" id="supplierProgressFill" style="width:0%;"></div></div>
    </div>
    <button class="btn btn-primary" onclick="copySupplierQuestions()">📋 复制供应商提问清单</button>
  </div>
  <div class="card" id="supplierChecklist">
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>1. 刀盘来源</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"贵司核心刀盘是自己开模CNC车洗，还是从外部刀盘大厂（如Italmill）拿货？淬火硬度(HRC)标准是多少？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>2. 主轴装配公差</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"主轴组件装配公差如何控制？径向跳动标准能否控制在0.02mm(2丝)以内？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>3. 齿轮箱材质</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"传动减速齿轮箱是全金属还是混用工程塑料？遇坚硬未熟豆或石子时，是否有过载离合打滑保护？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>4. 等离子发生器寿命</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"防静电等离子发生器寿命是多久？探针位置是否经过深烘焙出油豆实际验证？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>5. 代工经验</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"贵厂是否有为欧美知名家电品牌（如Breville、Delonghi或Fellow）代工的经验记录？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>6. 食品接触面材质认证</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"所有食品接触面（刀盘、内腔、接粉杯）材质必须100%通过FDA/LFGB重金属析出与食品安全检测，提供SGS/TUV报告。"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>7. 噪音限值</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"大货空转噪音均值不得高于封样样品的3dB限值。"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>8. 包装跌落测试</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"包装必须通过ISTA 3A标准长途跌落与振动测试，确保主轴与刀盘不发生偏斜。"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>9. 退货责任</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"核心零部件（电机/刀盘）导致的批量性退货(>3%)，供应商须承担退货损失与FBA仓储费。"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>10. CNC车间自主性</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"是否具备自主精密五金CNC车间？外包五金极易导致公差失控。"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>11. 声学/计量设备</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"是否具备声学消音实验室和三坐标测量仪？"</span></div></div>
    <div class="checklist-item"><input type="checkbox" onchange="updateSupplierProgress()"><div><strong>12. 封样与验货流程</strong><br><span style="font-size:0.85rem;color:var(--gray-600);">"大货生产前是否执行严格封样？是否接受第三方拆机验货？"</span></div></div>
  </div>
</div>
</section>
'''
