# 元素 / 弹层稳定后再操作

适用：点击后**异步展开**的 UI——日期面板、下拉菜单、对话框、Teleport 浮层、表格翻页后的新页格。  
症状：上一步日志「成功」，下一步立刻 `ElementNotFoundError`、点错格、年月读不到、确定按钮无效；或「只等 visible 一次就点」仍失败。

与 [ready-signals.md](ready-signals.md) 的关系：层 3 业务就绪解决「页面有没有业务区」；本文解决「**子组件已挂载但内部状态尚未可交互**」。

## 核心协议

```text
打开动作（click / hover / focus）
→ 等容器 visible（timeout + poll）
→ 等业务子信号可读（年月、选项列表、行数、enabled）
→ 连续 N 次 poll 子信号一致（默认 N=2）→ 稳态
→ 再执行下一步（选日 / 点菜单项 / 点确定）
→ 动作后回读输入框或面板关闭等业务后置
```

禁止：

- `find_one` 命中一次就认为面板就绪；
- 用固定 `sleep(1)` 代替「可见 + 子信号 + 连续稳态」；
- 打开弹层与复杂动作挤在同一步 CONFIG 里且中间无 wait / 无引擎内 poll。

## 连续稳态（consecutive stable reads）

在 `deadline = now + timeout` 内循环，`poll` 间隔（建议 **0.3～0.5s**）：

1. 容器存在且 `_element_is_visible`（或 DrissionPage `states.is_displayed`）。
2. 读取**业务子信号**（见下表）；任一次读失败则 **stable_count 归零**。
3. 子信号与上一轮相同 → `stable_count += 1`；否则归零并更新「上一轮」。
4. `stable_count >= stable_reads_required`（默认 **2**）→ 通过，进入后续点击。
5. 超时 → 失败，分类为「弹层未就绪 / 子信号未稳定」，附最后一次读到的证据。

伪代码（引擎 / 脚本通用）：

```python
stable_required = 2
stable_count = 0
previous_signal = None
deadline = monotonic() + timeout
while monotonic() < deadline:
    cancel_check()
    if not panel_visible():
        stable_count = 0
        sleep(poll)
        continue
    signal = read_business_signal()  # 如 (year, month) 或 option_count
    if signal is None:
        stable_count = 0
        sleep(poll)
        continue
    if signal == previous_signal:
        stable_count += 1
    else:
        stable_count = 1
        previous_signal = signal
    if stable_count >= stable_required:
        break
    sleep(poll)
else:
    fail("panel not stable")
```

**子信号**按控件选（探针/live 定，不要猜）：

| UI 类型 | 建议子信号 |
| --- | --- |
| 日历 / 日期面板 | 面板 body visible + **年/月文案可读**（如 `.gmd-calendar-year-select` 文本含 `\d{4}`） |
| 下拉 / Teleport 菜单 | 菜单容器 visible + **目标项** visible 且文本精确匹配 |
| 对话框表格 | 对话框 visible + **表头或首行** visible；翻页后等 **行数或单元格文本变化** |
| 异步列表刷新 | 列表容器 visible + **过滤后行数**或「共 N 条」与预期一致 |

## CONFIG 层写法（flow runner / JSON 步骤）

推荐 **拆步**，与引擎内 poll 二选一或叠加（打开步 verify 弱、中间 wait 强）：

1. **打开步 + 后置 verify**（点击输入框打开日历）  
   - `verify_locator` = 面板容器  
   - `verify_state` = `visible`  
   - `verify_attempts` ≥ **6～8**，`verify_poll` **0.35**（不是单次 0.2）

2. **独立 wait 步**（打开与选日之间）  
   - 等**子信号节点** visible，例如年选择器：  
     `wait` + `locator=…calendar-year-select` + `state=visible` + `poll=0.35` + `retry=3`

3. **复合动作**（选日、翻月、点确定）  
   - 放在引擎动作内实现「稳态 + 目标格轮询 + 确定 visible 再点 + 输入框回读」；  
   - 参考 IPM `calendar_select_date`：`wait_panel_ready`（双读年月）、`find_date_cell` 轮询、`confirm` 可见后再点。

4. **禁止**仅依赖 `wait` 一次 `visible` 后立即 `calendar_select_date` / 点菜单，而无子信号或连续稳态。

## 动作后置（仍属稳定协议）

| 动作 | 后置 |
| --- | --- |
| 选日历日 + 确定 | 输入框 `value` 前缀匹配目标日期；面板 **gone** 或不可见 |
| 点下拉项 | 选中标签/关闭层；必要时回读关联字段 |
| 翻月箭头 | **年月子信号变化**（与上一读不同），否则不点下一格 |

## 失败分类

| 现象 | 处理 |
| --- | --- |
| 面板 visible 但年月一直 None | 加长 timeout 前先查 scope/iframe；仍失败则子信号 locator 错 |
| 稳态超时 | 是否动画/遮罩；是否点开了错误实例（页内两个 calendar） |
| 目标格找不到 | 先确认年月已切到目标月，再轮询 `td[title=…]` |
| 确定点了但值未回读 | 确定按钮是否可见/enabled；是否需 `confirm_by_js`（站点 live 定） |

## 验收

- **9222**：从打开步继续，不重启浏览器；日志中打开步与选日步之间应有 wait 或选日步 `duration_ms` 明显大于单次 `find_one`。
- 回读字段与 UI 一致；失败保留面板 HTML 片段或截图。

## 与其它文档

| 文档 | 分工 |
| --- | --- |
| 本文 | 弹层/子控件「可见 ≠ 可点」时的连续稳态 poll |
| [probe-stabilize.md](probe-stabilize.md) | 探针定子信号、空态 vs 就绪 |
| [step-contract.md](step-contract.md) | 单步 wait→locate→action→postcondition |
| [retry-cancel-poll.md](retry-cancel-poll.md) | timeout/poll/retry 与失败分类 |
| `sites/gd-zbtb/` **SOP-M** | 监管网 `gmd-calendar` 合同签署时间示例 |
