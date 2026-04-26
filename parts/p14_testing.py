TESTING_HTML = r'''
<!-- ===== SECTION: Sample Testing ===== -->
<section id="testing">
<div class="container">
  <h2>🧪 样品测试清单</h2>
  <p style="margin-bottom:12px;color:var(--gray-600);">对3-5家供应商工程样品进行极限暴力测试。</p>
  <div style="margin-bottom:12px;">
    <div class="progress-text" id="testProgressText">测试完成度: 0 / 5</div>
    <div class="progress-bar" style="width:300px;"><div class="progress-fill" id="testProgressFill" style="width:0%;"></div></div>
  </div>
  <div class="card" id="testChecklist">
    <div class="checklist-item">
      <input type="checkbox" onchange="updateTestProgress()">
      <div>
        <strong>1. 拆机内检</strong>
        <p style="font-size:0.85rem;color:var(--gray-600);margin-top:4px;"><strong>方法：</strong>亲手拆解上刀盘座。观察轴承旷量、金属切削毛刺、PCBA三防漆、内部走线。</p>
        <p style="font-size:0.85rem;color:var(--gray-500);"><strong>目标：</strong>轴承无旷量、无毛刺、PCBA涂三防漆、走线整洁。不合格直接淘汰。</p>
      </div>
    </div>
    <div class="checklist-item">
      <input type="checkbox" onchange="updateTestProgress()">
      <div>
        <strong>2. 同心度墨水测试</strong>
        <p style="font-size:0.85rem;color:var(--gray-600);margin-top:4px;"><strong>方法：</strong>刀盘边缘涂干板笔墨水→调至金属摩擦零点→空转5秒→拆开检查墨水是否被均匀磨掉。</p>
        <p style="font-size:0.85rem;color:var(--gray-500);"><strong>目标：</strong>墨水均匀磨掉。只磨掉一小块=刀盘严重偏心→直接淘汰该供应商。</p>
      </div>
    </div>
    <div class="checklist-item">
      <input type="checkbox" onchange="updateTestProgress()">
      <div>
        <strong>3. 残粉与静电测试</strong>
        <p style="font-size:0.85rem;color:var(--gray-600);margin-top:4px;"><strong>方法：</strong>清空机器→称取18.0g法式深烘焙极干燥咖啡豆→研磨→观察出粉顺畅度和飞粉→称量出粉重量→气吹测试。</p>
        <p style="font-size:0.85rem;color:var(--gray-500);"><strong>目标：</strong>出粉如瀑布顺滑、周围无飞粉。出粉≥17.5g（残粉<0.5g），气吹后残粉<0.1g。不合格淘汰。</p>
      </div>
    </div>
    <div class="checklist-item">
      <input type="checkbox" onchange="updateTestProgress()">
      <div>
        <strong>4. 细粉率筛粉测试</strong>
        <p style="font-size:0.85rem;color:var(--gray-600);margin-top:4px;"><strong>方法：</strong>调至标准手冲粗细→使用Kruve筛粉器筛分10g粉末→测试低于400μm细粉占比。</p>
        <p style="font-size:0.85rem;color:var(--gray-500);"><strong>目标：</strong>优秀平刀细粉率严格控制在10%以下。</p>
      </div>
    </div>
    <div class="checklist-item">
      <input type="checkbox" onchange="updateTestProgress()">
      <div>
        <strong>5. 极限扭矩与发热测试</strong>
        <p style="font-size:0.85rem;color:var(--gray-600);margin-top:4px;"><strong>方法：</strong>调至意式极细→连续研磨1kg极浅烘焙高海拔埃塞俄比亚豆（直接整包倒入）→监测电机卡死/外壳温度/热保护。</p>
        <p style="font-size:0.85rem;color:var(--gray-500);"><strong>目标：</strong>电机不卡死、外壳<60°C、热保护正常触发、冷却后正常重启。</p>
      </div>
    </div>
  </div>
</div>
</section>
'''
