# Code Workflow Plugin

多模型协同的 Claude Code 代码开发工作流插件。覆盖代码生成、审查、测试、优化、文档全流程，不同阶段由最合适的模型驱动。

## 特性

- **5个聚焦skill** — 代码生成 / 审查 / 测试 / 优化 / 文档，各司其职
- **多模型协同** — DeepSeek-V4 负责生成型任务，GLM-5.1 负责分析型任务
- **自动化hooks** — 写前检查、写后 lint、会话初始化自动触发
- **一键工作流** — `/workflow` 命令启动完整开发流程

## 插件结构

```
plugin-code-workflow/
├── .claude-plugin/plugin.json   # 插件清单
├── skills/
│   ├── code-gen/                # 代码生成 (DeepSeek-V4)
│   │   ├── SKILL.md
│   │   ├── scripts/model-router.py
│   │   ├── scripts/scaffold.py
│   │   └── references/
│   ├── code-review/             # 代码审查 (GLM-5.1)
│   │   ├── SKILL.md
│   │   ├── scripts/lint-runner.py
│   │   └── references/
│   ├── code-test/               # 测试生成 (DeepSeek-V4)
│   │   ├── SKILL.md
│   │   └── scripts/
│   ├── code-optimize/           # 性能优化 (GLM-5.1)
│   │   ├── SKILL.md
│   │   └── references/
│   └── code-docs/               # 文档生成 (DeepSeek-V4)
│       ├── SKILL.md
│       └── references/
├── hooks/
│   ├── hooks.json               # 自动化hook配置
│   └── scripts/
├── commands/
│   └── workflow.md              # /workflow 命令
├── .mcp.json
└── claude.md
```

## 安装

### 方式一：直接加载（开发模式）

```bash
# 克隆到本地
git clone https://github.com/your-username/plugin-code-workflow.git
cd plugin-code-workflow

# 在 Claude Code 中使用
claude
# 插件会自动加载（位于当前目录）
```

### 方式二：安装到插件市场

```bash
# 复制到插件市场目录
cp -r plugin-code-workflow ~/.claude/plugins/marketplaces/custom/plugins/
```

## 使用

### 自动触发

各 skill 会自动根据你的需求描述激活：

| 你说 | 触发skill | 使用模型 |
|------|-----------|----------|
| "创建一个 REST API" | code-gen | DeepSeek-V4 |
| "审查这段代码的安全性" | code-review | GLM-5.1 |
| "为此函数添加测试" | code-test | DeepSeek-V4 |
| "优化这个查询性能" | code-optimize | GLM-5.1 |
| "生成 API 文档" | code-docs | DeepSeek-V4 |

### 一键工作流

```
/workflow 创建一个用户认证模块，支持JWT登录和注册
```

将自动执行：**生成 → 审查 → 测试 → 文档 → 优化**

### 单独调用

```
/skill code-gen 创建一个FastAPI CRUD API
/skill code-review 检查这个模块的安全问题
/skill code-test 为auth模块添加测试
```

## 模型路由策略

| 任务类型 | 使用模型 | 说明 |
|----------|----------|------|
| 代码生成 | DeepSeek-V4 | 强推理能力，适合复杂逻辑 |
| 代码审查 | GLM-5.1 | 强模式识别，适合分析 |
| 测试生成 | DeepSeek-V4 | 逻辑生成型任务 |
| 性能优化 | GLM-5.1 | 分析检测型任务 |
| 文档生成 | DeepSeek-V4 | 结构化文本生成 |
| 简单任务 | GLM-4.6v | 轻量快速 |

## 依赖

- **Claude Code** — 需要 Claude Code CLI 环境
- **Python 3.8+** — 部分脚本依赖 Python
- **Node.js** — JavaScript/TypeScript 项目支持

## 开发

```bash
# 验证插件配置
claude plugin validate

# 运行 Python 脚本测试
python3 skills/code-gen/scripts/model-router.py generation high
python3 skills/code-gen/scripts/scaffold.py my-project python cli
```

## 扩展

- **添加新语言支持** — 在对应 skill 的 references/ 中添加语言参考文档
- **添加新工具集成** — 按优先级：Prettier → PyTest → ESLint → Docker
- **自定义 hooks** — 编辑 hooks/hooks.json 添加新触发事件

## 许可证

MIT
