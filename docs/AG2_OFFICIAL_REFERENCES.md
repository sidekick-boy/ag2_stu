# AG2 官方资料索引

> 本文件记录 AG2 学习过程中实际查阅的官方文档与源码。每个学习阶段持续追加，保留可追溯链接与版本说明。

## 当前学习基准

- 本地虚拟环境当前版本：**AG2 1.3.4**（用户于 2026-11-27 提供实际命令输出确认）
- 版本验证方式：`python -c "import importlib.metadata; print(importlib.metadata.version('ag2'))"`
- 历史版本输出：2026-11-20 为 `1.3.2`；最新验证输出：2026-11-27 为 `1.3.4`；仓库 requirements.txt 固定为 `ag2[openai,ag-ui]==1.3.4`
- 官方源码链接以下列 AG2 仓库 commit 快照固定，避免 `main` 分支后续变化导致链接内容漂移：
  - 源码快照 commit：`6d2dd8bab8af873ea29ed759cfacb572466d925e`
  - 仓库：https://github.com/ag2ai/ag2
- 注意：固定 commit 的官方源码快照不自动等同于本地安装包的发布 tag。涉及版本敏感行为时，以本地 AG2 1.3.4 环境运行验证为准。

## 阶段：Network Workflow、Context Variables 与条件转移

学习目标：在 Planner → Writer → Reviewer 的中国象棋数字员工流程中，根据 Reviewer 写入的审核状态决定通过、返工或终止。

### 官方源码

| 文件 / API | 用途 | 官方链接 |
|---|---|---|
| `workflow_helpers.py`：`set_context()`、`delete_context()` | 用公开辅助函数更新或删除 Workflow 共享上下文；封装底层事件格式 | https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/ag2/network/workflow_helpers.py |
| `envelope.py`：`EV_CONTEXT_SET` | 定义上下文更新事件名称 | https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/ag2/network/envelope.py |
| `client/inject.py`：`ChannelInject` | 定义注入当前 Channel 的类型别名 | https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/ag2/network/client/inject.py |
| `adapters/workflow.py` | Workflow Adapter 对上下文事件进行 fold，并根据状态解析后续转移 | https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/ag2/network/adapters/workflow.py |

### 官方使用文档

- Workflow Adapter、TransitionGraph、ContextEquals、转移优先级、状态持续性与终止机制：
  https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/website/docs/user-guide/network/workflow.mdx
- Context Variables 使用指南：
  https://github.com/ag2ai/ag2/blob/6d2dd8bab8af873ea29ed759cfacb572466d925e/website/docs/user-guide/network/context_variables.mdx

### 本阶段需要掌握的 API（不要求先读透底层源码）

- `ChannelInject`：在 Tool 参数中声明，由 AG2 注入当前 Channel。
- `set_context(channel, key, value)`：更新 Workflow 共享上下文。
- `delete_context(channel, key)`：删除共享上下文中的键。
- `ContextEquals(key, value)`：条件转移读取共享上下文并匹配指定值。
- `EV_CONTEXT_SET`：认识其为底层上下文更新事件即可；入门实操优先使用 `set_context()`，不直接手工发送事件。

### 本阶段进度（截至 2026-11-20）

- [x] 本地虚拟环境版本确认：AG2 1.3.2。
- [x] 在本地 AG2 1.3.2 安装目录搜索到 `EV_CONTEXT_SET` 和 `ChannelInject` 等符号。
- [x] 查阅上述官方源码及 Workflow 文档。
- [x] 明确采用公开辅助 API 优先的教学策略：先理解用途和用法，必要时再深入实现细节。
- [ ] 用户亲自编写 Reviewer 审核状态更新 Tool。
- [ ] 验证 `set_context()` 写入的状态可被 Workflow 条件读取。
- [ ] 配置 `ContextEquals` 条件转移。
- [ ] 实现 Writer → Reviewer → 通过 / 返工 Writer 的循环。
- [ ] 验证返工计数、状态重置、转移优先级和 `max_turns` 保护。
- [ ] 在中国象棋项目场景中完成端到端运行测试。

## 维护约定

1. 每个重要学习阶段都记录官方文档、源码文件链接和适用版本信息。
2. 源码链接优先固定到具体 commit；若引用官方文档站点，也可同时记录文档 URL。
3. 明确区分“查阅过资料”“理解概念”“代码已实现”“运行已验证”，不得混写。
4. 官方主干代码与本地安装版本可能存在差异；版本敏感 API 必须在项目虚拟环境中核实。
5. 用户以逐步实践为主，助手负责检索官方资料并维护本索引；不要求用户为每个 API 自行翻找源码。


## 阶段：AG2 1.3.4 版本升级与 Reviewer 审核工具

### 版本来源与核验

- PyPI AG2 1.3.4 发布页面（发布于 2026-11-22）：https://pypi.org/project/ag2/1.3.4/
- 官方 AG2 源码 tag：`v1.3.4`
- 官方源码仓库：https://github.com/ag2ai/ag2

### 已核对的 1.3.4 官方源码与文档

| 文件 / API | 核验结果 | 官方链接 |
|---|---|---|
| `ag2/network/workflow_helpers.py`：`set_context()`、`delete_context()` | 1.3.4 tag 中仍提供这两个 Workflow helper；`set_context` 通过 `EV_CONTEXT_SET` 写入共享状态 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/workflow_helpers.py |
| `ag2/network/client/inject.py`：`ChannelInject` | 1.3.4 tag 中仍定义为注入当前 Channel 的 Annotated 类型别名，默认值为 None | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/inject.py |
| Context Variables 文档 | 1.3.4 文档确认 `WorkflowState.context_vars`、`EV_CONTEXT_SET` 和 `ContextEquals(key=..., value=...)` 的关系 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/context_variables.mdx |
| `pyproject.toml` | 官方 tag 的包版本为 1.3.4，Python 要求为 >=3.11 | https://github.com/ag2ai/ag2/blob/v1.3.4/pyproject.toml |

### 当前升级与学习状态（2026-11-27）

- [x] 仓库 `requirements.txt` 已由用户提交并固定为 `ag2[openai,ag-ui]==1.3.4`。
- [x] 已通过 GitHub 提交 diff 确认 `tools/reviewer_tools.py` 已提交。
- [x] 已查阅 AG2 官方 `v1.3.4` tag 中的 `ChannelInject` 和 `set_context()` 实现；这些 API 在该 tag 中仍存在。
- [x] 用户已完成本地虚拟环境升级，并于 2026-11-27 提供命令 `python -c "import importlib.metadata; print(importlib.metadata.version('ag2'))"` 的实际输出 `1.3.4`。
- [ ] 尚未运行项目导入检查和 Reviewer 工具检查。
- [ ] Reviewer 工具尚未在真实 Workflow 中验证 Channel 注入和 Context 更新。

升级时应在项目原有 `.venv` 中执行 `python -m pip install -r requirements.txt`，随后核对实际版本；不要仅凭 requirements.txt 的固定值认定运行环境已升级。


### 当前进度补充（2026-11-27）

- [x] 用户正确理解 `ChannelInject` 的职责：AG2 在适用的 Workflow 工具执行上下文中注入当前 Channel；该参数不是由大模型填写的业务工具参数。
- [x] 已重新检查 GitHub 项目目录与入口代码：`tools/reviewer_tools.py` 已存在；`agents/` 中目前有 Coordinator、Planner、Writer；`workflows/first_multi_agent.py` 当前为空；`main.py` 仍通过 `coordinator.ask()` 运行原有 Agent-as-Tool 协作，并未启动 Network Workflow。
- [ ] 下一步先做 Reviewer 工具模块导入检查：`python -c "from tools.reviewer_tools import submit_review; print(submit_review)"`。
- [ ] 导入成功后，再逐步建立最小 Network Workflow 入口；只有在 Workflow 工具执行环境中验证 Channel 注入，不能用普通独立函数调用代替。
- [ ] 继续验证 `set_context()` 写入的 `review_status` / `review_feedback`，再配置 `ContextEquals` 条件转移与返工闭环。


### Reviewer 工具导入检查（2026-11-27）

- [x] 用户在 AG2 1.3.4 虚拟环境执行 `python -c "from tools.reviewer_tools import submit_review; print(submit_review)"`，成功输出 `ag2.tools.final.function_tool.FunctionTool` 对象，无导入异常。
- [x] 用户正确理解工具调用参数边界：大模型提供 `review_status` 与 `review_feedback`；`channel: ChannelInject` 由 AG2 在 Workflow 工具执行上下文注入。
- [ ] 该导入检查仅验证模块加载和 `@tool` 包装，不代表 Channel 注入、`set_context()` 或条件转移已运行验证。


## 阶段：AG2 1.3.4 Hub 注册与 Workflow Channel 初始化验证（2026-12-04）

### 本阶段查阅的官方源码

| 文件 / API | 本阶段核对内容 | 官方 v1.3.4 链接 |
|---|---|---|
| `ag2/network/hub/core.py`：`Hub.open()`、`Hub.register()` | Hub 创建与 Agent 注册；`register` 为异步调用，调用处必须使用 `await` | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/hub/core.py |
| `ag2/network/client/agent_client.py`：`AgentClient.open()` | 注册后得到 AgentClient；通过 `open(type="workflow", target=..., knobs=...)` 创建 Channel | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/agent_client.py |
| `ag2/network/client/channel.py`：`Channel.send()`、`Channel.close()`、`Channel.is_terminal()` | Channel 消息发送、关闭及终止状态检查；后续端到端运行需据此设计等待与清理 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/channel.py |
| `ag2/network/transitions.py`：`TransitionGraph`、`Transition`、`FromSpeaker`、`ContextEquals`、`AgentTarget`、`TerminateTarget` | Workflow 图、发言者条件、Context 条件及目标定义 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/transitions.py |
| Network Workflow 使用文档 | Workflow Channel 与 TransitionGraph 的配置和执行模型 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/workflow.mdx |
| Feedback Loop 示例 | 官方审核/反馈循环模式参考 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/pattern_cookbook/feedback_loop.mdx |

### 关键 API 与 Python 异步调用要点

- `Hub.open(...)` 本身是异步操作，调用时使用 `await`。
- `await hub.register(agent)` 返回注册后的 AgentClient；不能省略 `await`，否则变量拿到的是 coroutine，而不是具有 `agent_id` 的客户端对象。
- `AgentClient.open(...)` 是异步操作，返回 Channel。
- `Channel.send(...)` 与 `Channel.close(...)` 是异步操作；`Channel.is_terminal()` 用于检查 Channel 是否处于终止状态。
- Workflow 图通过 `graph.to_dict()` 放入 `knobs={"graph": ...}`，并在打开 Workflow Channel 时指定参与者。

### 用户运行验证记录

- [x] 用户在本地 AG2 1.3.4 环境运行 `main_review_workflow.py`，成功注册 WorkflowStarter、Writer、Reviewer 三个 Agent。
- [x] 成功获得三个 AgentClient 的 `agent_id`。
- [x] 成功创建 Workflow Channel，输出 `ChannelState.ACTIVE`。
- [x] 程序正常退出，退出代码为 0；用户确认已提交修正后的代码。
- [x] 本轮定位并修复了 `Hub.register()` 调用遗漏 `await` 的问题。

**验证边界：** 本次入口在创建 Channel 后主动关闭它，仅完成初始化检查。尚未执行 `Channel.send()`，因此不能据此确认 Agent 消息处理、ChannelInject、Context 更新、条件转移或返工闭环成功。

**下一步：** 研究并实现安全的 Workflow 执行等待/终止检测，再发送真实任务，依次验证 Writer → Reviewer、REJECTED 返工和 APPROVED 终止。

## 阶段：AG2 1.3.4 Network Workflow 首次真实执行（2026-12-04）

### 本次执行涉及的官方资料

| 文件 / API | 本次学习用途 | 官方 v1.3.4 链接 |
|---|---|---|
| `ag2/network/client/channel.py`：`Channel.send()` | 向 Workflow Channel 发送实际任务消息 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/channel.py |
| `ag2/network/client/channel.py`：Channel 事件与生命周期 | 结合 Channel 结束事件观察 Workflow 终止 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/channel.py |
| `ag2/network/client/agent_client.py`：事件接收相关 API | 在发送任务前准备接收队列并等待终止事件 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/client/agent_client.py |
| `ag2/network/workflow_helpers.py`：`set_context()` | Reviewer 工具更新共享审核状态 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/workflow_helpers.py |
| Network Workflow 文档 | 对照真实执行中的 Agent 路由与终止行为 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/workflow.mdx |
| Feedback Loop 示例 | 后续验证拒绝、返工和再次审核 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/pattern_cookbook/feedback_loop.mdx |

### 用户运行验证记录

- [x] Workflow Channel 已收到真实的中国象棋数字员工系统需求说明任务。
- [x] Writer 已实际生成结构化需求说明书。
- [x] Reviewer 已调用 `submit_review` 并输出 `APPROVED` 审核结论。
- [x] Workflow 以 `review_approved` 原因正常结束。
- [x] 用户程序退出代码为 0，WAL 执行记录成功打印。
- [x] 本次验证确认 APPROVED 成功路径真实运行，不再仅停留于 Hub 注册和 Channel 初始化。

### 尚未验证的边界

- [ ] REJECTED 后是否真实返回 Writer。
- [ ] Writer 返工后是否再次进入 Reviewer。
- [ ] 多轮审核时是否正确重置旧的 `review_status` / `review_feedback`。
- [ ] 返工次数限制与 `max_turns` 是否按预期协同。
- [ ] 是否已将本次本地运行版 `main_review_workflow.py` 提交到 GitHub；当前仓库版本仍是初始化检查版，需用户提交后再核对。

**下一步：** 先同步用户本地已验证的入口代码到仓库，再设计一轮可控的 REJECTED 返工测试。


## 阶段：AG2 1.3.4 Network Workflow 失败与返工机制（资料已查阅，运行待验证）

### 本次按固定 tag 查阅的官方资料

| 文件 / API | 核验内容 | 官方 v1.3.4 链接 |
|---|---|---|
| `ag2/network/transitions.py`：`Transition`、`TransitionGraph`、`FromSpeaker`、`ContextEquals` | `Transition.priority` 数值越小越先检查；相同优先级按列表顺序检查；`ContextEquals.evaluate()` 读取 `state.context_vars.get(key)` | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/transitions.py |
| `ag2/network/adapters/workflow.py`：`WorkflowAdapter.fold()`、`_select()`、`on_accepted()` | Context 更新进入 WorkflowState；实质消息折叠后根据图选择下一位 Agent；达到 `max_turns` 时以 `max_turns` 关闭 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/adapters/workflow.py |
| `ag2/network/workflow_helpers.py`：`set_context()`、`delete_context()` | helper 发送 `EV_CONTEXT_SET`，更新 Workflow 共享上下文 | https://github.com/ag2ai/ag2/blob/v1.3.4/ag2/network/workflow_helpers.py |
| Workflow 文档 | 第一条匹配的 Transition 决定下一位发言者；Context 条件、转移顺序和终止路径 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/workflow.mdx |
| Feedback Loop 示例 | Writer/Reviewer 交替、审核反馈、批准标记与 `max_turns` 安全上限 | https://github.com/ag2ai/ag2/blob/v1.3.4/website/docs/user-guide/network/pattern_cookbook/feedback_loop.mdx |

### 本次关键机制结论

- `ContextEquals` 是状态条件，不是一次性触发器；状态持续存在时，后续每次转移判断仍可能匹配。
- 同优先级规则按 Transition 列表顺序判断，第一个匹配项胜出。
- 当前学习项目的 `workflows/first_multi_agent.py` 中，`FromSpeaker(writer.agent_id)` 排在 `ContextEquals(REJECTED)` 前面。因此 Reviewer 拒绝后进入 Writer；Writer 完成返工时，Writer 发言规则先匹配并重新交给 Reviewer，不会被旧 REJECTED 状态抢先路由。
- `set_context()` 更新的状态不会自动清除；后续多轮扩展时，应根据状态生命周期设计覆盖或删除策略。
- `max_turns=10` 是 Workflow 的轮数保护，不等同于“允许返工 10 次”；它限制的是整个 Workflow 的实质 Agent 轮次。
- 上述结论来自 AG2 官方 v1.3.4 tag 源码与文档查阅；当前仅代表机制核对完成，不代表本项目 REJECTED 返工已运行验证。

### 本阶段实践状态

- [x] 查阅 AG2 v1.3.4 的 TransitionGraph / ContextEquals 源码。
- [x] 查阅 WorkflowAdapter 的 fold 与转移处理逻辑。
- [x] 核对官方 Feedback Loop 示例及 max_turns 终止保护。
- [x] 对照当前项目图，确认现有 Transition 顺序对 Writer 返工路径的影响。
- [ ] 用户亲自设置一次可控审核缺陷，触发真实 REJECTED。
- [ ] 验证 REJECTED 后 Writer 收到审核意见并完成返工。
- [ ] 验证返工结果再次进入 Reviewer，并最终 APPROVED 终止。
- [ ] 检查 WAL 中的事件顺序和 Context 更新记录。
- [ ] 根据运行结果更新 AG2_PROJECT_CONTEXT.md。
