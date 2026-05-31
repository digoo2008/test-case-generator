# Coverage Dimension Checklist

For each functional module, systematically scan every dimension. Not every combination applies — skip irrelevant ones — but consciously check all of them to avoid blind spots.

---

## 1. 功能正确性 (Functional Correctness)

**正向 (Positive)**:
- [ ] 所有合法的输入组合是否都返回正确结果？
- [ ] 核心业务流程是否能完整走通（端到端）？
- [ ] 计算逻辑是否正确（金额、数量、日期、公式）？
- [ ] 权限控制是否正确（不同角色看到不同功能/数据）？
- [ ] 数据校验规则是否正确执行（格式、范围、必填）？

**反向 (Negative)**:
- [ ] 非法输入是否被正确拦截并有提示？
- [ ] 越权操作是否被阻止（普通用户访问管理功能）？
- [ ] 重复提交是否被阻止（幂等性）？
- [ ] 违反业务规则的操作是否被阻止？

**异常 (Exception)**:
- [ ] 必填字段为空时的行为？
- [ ] 输入超出系统处理范围（如超长文本、超大数字）？
- [ ] 依赖的下游服务不可用时的降级行为？

---

## 2. UI & UX (用户界面与体验)

**正向 (Positive)**:
- [ ] 页面布局是否符合设计稿（像素级）？
- [ ] 所有按钮/链接/输入框是否正确渲染且可交互？
- [ ] 表单提交后是否有明确的成功反馈（Toast/弹窗/跳转）？
- [ ] 键盘导航是否正常（Tab、Enter、Esc）？
- [ ] 响应式布局：不同分辨率下布局是否正常？
- [ ] 文本截断、溢出、换行是否正常？
- [ ] Loading 状态是否显示（骨架屏、进度条、旋转图标）？
- [ ] 空状态是否有友好提示（"暂无数据" + 引导操作）？

**反向 (Negative)**:
- [ ] 错误提示是否清晰、友好、可操作？
- [ ] 用户触发不可逆操作时是否有二次确认？
- [ ] 表单校验失败后，已填写的数据是否保留（不丢失）？

**异常 (Exception)**:
- [ ] 页面长时间无响应时是否有超时提示？
- [ ] 弱网环境下页面是否给出加载状态而非白屏？
- [ ] 浏览器后退/前进按钮行为是否正确？
- [ ] 多标签页同时打开同一页面时的行为？

---

## 3. 接口与数据交互 (Interface & Data)

**正向 (Positive)**:
- [ ] API 请求格式（Header、Body、Query）是否正确？
- [ ] API 响应数据结构是否与约定一致？
- [ ] 数据库 Create/Read/Update/Delete 操作是否正确？
- [ ] 数据关联是否正确（外键、级联）？
- [ ] 文件上传/下载功能是否正确？
- [ ] 分页、排序、筛选查询是否正确？

**反向 (Negative)**:
- [ ] 发送错误格式的请求体时 API 是否返回 400？
- [ ] 请求缺少必填参数时是否返回明确错误？
- [ ] 使用过期/无效 token 时是否返回 401？
- [ ] 请求不存在的资源时是否返回 404？
- [ ] 数据库写入失败时是否正确回滚？

**异常 (Exception)**:
- [ ] API 超时时的处理？
- [ ] API 返回非预期数据结构时的容错？
- [ ] 数据库连接断开时的重连和报错？
- [ ] 并发写入同一数据时的数据一致性？
- [ ] 大数据量查询时的性能和分页？

---

## 4. 异常与容错 (Exception & Fault Tolerance)

**正向**: （通常合并到功能正确性中）

**反向**: （通常合并到其他维度的反向测试中）

**异常 (Exception)**:
- [ ] 网络断开/恢复时系统的行为？
- [ ] 服务器返回 500 时的前端展示？
- [ ] 第三方服务超时/不可用时的处理？
- [ ] 数据库死锁时的重试机制？
- [ ] 消息队列消费失败时的重试/死信？
- [ ] 磁盘空间不足时的写入操作？
- [ ] 内存溢出时系统是否优雅降级而非崩溃？
- [ ] 定时任务执行失败时的告警和重试？
- [ ] 事务失败时的回滚是否完整？

---

## 5. 安全性 (Security)

**正向 (Positive)**:
- [ ] 登录认证流程是否正确（密码加密传输/存储）？
- [ ] 会话管理是否正确（过期、刷新、单点登录/踢出）？
- [ ] 敏感数据是否加密存储/传输？
- [ ] 权限粒度是否正确（页面级、按钮级、数据级）？

**反向 (Negative)**:
- [ ] SQL 注入：在输入框输入 `' OR '1'='1' --`
- [ ] XSS：在输入框输入 `<script>alert(1)</script>`
- [ ] CSRF：跨站请求是否被阻止？
- [ ] 越权：修改 URL 参数中的 ID 访问他人数据？
- [ ] 暴力破解：密码输入是否有次数限制/验证码？
- [ ] 文件上传：是否限制类型/大小？能否上传 .php/.jsp？
- [ ] 路径遍历：文件路径参数包含 `../../etc/passwd`

**异常 (Exception)**:
- [ ] 会话超时后再操作是否要求重新登录？
- [ ] 异常登录检测（异地、新设备、异常时间）？
- [ ] 敏感操作（支付、修改密码）是否需要二次验证？

---

## 6. 性能与压力 (Performance & Stress)

**正向 (Positive)**:
- [ ] 正常负载下页面加载时间是否 < 3 秒？
- [ ] 正常负载下 API 响应时间是否 < 500ms？
- [ ] 首页/高频页面的首屏渲染时间？
- [ ] 大数据列表的分页加载是否流畅？

**反向**: （通常不适用 — 性能测试都是正向或异常视角）

**异常 (Exception)**:
- [ ] 并发用户数达到峰值的 2 倍时的系统表现？
- [ ] 数据库单表数据量达到 100万/1000万时的查询性能？
- [ ] 文件上传达到最大限制时的内存/CPU 使用？
- [ ] 长时间运行（24h+）是否有内存泄漏？
- [ ] 缓存失效/穿透时数据库是否能承受？
- [ ] 限流是否正确触发？限流后的提示是否友好？

---

## 7. 兼容性 (Compatibility)

**正向 (Positive)**:
- [ ] 主流浏览器兼容性（Chrome/Firefox/Edge/Safari 最近2个大版本）？
- [ ] 移动端浏览器兼容性（iOS Safari / Android Chrome）？
- [ ] 不同操作系统兼容性（Windows/macOS/Linux）？
- [ ] 不同屏幕分辨率（1920x1080, 1366x768, 2560x1440, 375x667）？
- [ ] API 向后兼容：新增字段不影响老客户端？
- [ ] 数据库迁移脚本可重复执行（幂等）？

**反向 (Negative)**:
- [ ] 老版本客户端调用新版本 API 是否优雅降级？
- [ ] 不支持的浏览器访问时是否有明确提示？

**异常 (Exception)**:
- [ ] 浏览器禁用了 Cookie/JS/LocalStorage 时的降级？
- [ ] 浏览器安装了广告拦截插件时的影响？
- [ ] 系统时间不正确（如时区错误、时间倒退）时的影响？

---

## Usage During Test Design

When designing test cases for a module:

1. Read through every dimension and sub-checklist
2. For each that applies, write at least one test case
3. If a dimension has zero applicable checks for a module, skip it — don't force it
4. A login page typically touches: 功能正确性、UI/UX、接口、异常、安全性
5. A reporting dashboard typically touches: 功能正确性、UI/UX、接口、性能、兼容性
6. A payment module typically touches: ALL seven dimensions
