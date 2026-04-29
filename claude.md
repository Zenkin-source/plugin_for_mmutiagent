# 代码工作流插件（Code Workflow Plugin）

## 项目概述
基于Claude Code插件架构，创建一个多模型协同的代码开发工作流插件，覆盖代码生成、审查、测试、优化、文档全流程。

## 技术栈
- **模型支持**: DeepSeek-V4（生成型任务）、GLM-5.1（分析型任务）
- **模型路由**: 按任务类型自动分配合适模型
- **插件架构**: Claude Code 标准插件规范

## 项目结构

```
plugin-code-workflow/
├── .claude-plugin/
│   └── plugin.json               # 插件清单
├── skills/                        # 核心skills
│   ├── code-gen/                  # 代码生成skill (DeepSeek-V4)
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── patterns.md
│   │   │   └── lang-python.md
│   │   └── scripts/
│   │       ├── scaffold.py
│   │       └── model-router.py
│   ├── code-review/               # 代码审查skill (GLM-5.1)
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── security-rules.md
│   │   │   └── performance-rules.md
│   │   └── scripts/
│   │       └── lint-runner.py
│   ├── code-test/                 # 测试生成skill (DeepSeek-V4)
│   │   ├── SKILL.md
│   │   └── scripts/
│   │       ├── gen-tests.py
│   │       └── run-tests.py
│   ├── code-optimize/             # 性能优化skill (GLM-5.1)
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── optimization-guide.md
│   └── code-docs/                 # 文档生成skill (DeepSeek-V4)
│       ├── SKILL.md
│       └── references/
│           └── doc-standards.md
├── hooks/
│   ├── hooks.json                 # 自动化hook配置
│   └── scripts/
│       ├── pre-write-check.sh
│       ├── post-write-lint.sh
│       └── session-init.sh
├── commands/
│   └── workflow.md               # /workflow 一键命令
├── .mcp.json
├── README.md
└── claude.md
```

## 多模型路由策略

| 任务类型 | 使用模型 | 说明 |
|----------|----------|------|
| 代码生成（gen/test/docs） | DeepSeek-V4 | 强推理能力，适合复杂逻辑 |
| 代码审查 & 优化（review/optimize） | GLM-5.1 | 强模式识别，适合分析任务 |
| 简单模板任务 | GLM-4.6v | 轻量快速 |

## 5个核心skill

### 1. code-gen（代码生成）
- 理解需求 → 选设计模式 → 搭脚手架 → 生成实现 → 加类型注解
- triggers: "create", "generate", "build", "scaffold", "write"

### 2. code-review（代码审查）
- 读代码 → 安全/性能检查 → 运行lint → 输出分级报告
- triggers: "review", "audit", "check", "inspect", "analyze"

### 3. code-test（测试生成）
- 分析代码 → 生成测试用例 → 运行测试 → 输出覆盖率
- triggers: "test", "add tests", "generate test cases"

### 4. code-optimize（性能优化）
- 分析瓶颈 → 生成优化方案 → 重构代码 → 验证效果
- triggers: "optimize", "speed up", "improve performance"

### 5. code-docs（文档生成）
- 提取接口 → 生成文档 → 格式化输出 → 多格式支持
- triggers: "document", "add docs", "generate documentation"

## 自动化hooks

| Hook事件 | 触发条件 | 行为 |
|----------|----------|------|
| PreToolUse | Write/Edit前 | 检查文件合法性 |
| PostToolUse | Write后 | 自动lint |
| SessionStart | 会话启动 | 初始化项目上下文 |

## 快速命令
- `/workflow` — 一键启动完整工作流：生成→审查→测试→文档→优化

## 实施步骤

1. 创建 `.claude-plugin/plugin.json` 插件清单
2. 搭建5个skill目录及SKILL.md
3. 配置 `hooks/hooks.json` 及脚本
4. 创建 `commands/workflow.md`
5. 实现 `scripts/model-router.py` 模型路由
6. 编写各skill的references参考资料
7. 验证插件配置完整性

## 验证方法
1. `plugin.json` 格式和路径正确性
2. 每个SKILL.md的frontmatter完整性
3. hooks.json脚本可执行
4. 模型路由覆盖所有task类型
5. Claude Code中加载插件并测试 `/workflow`

## 扩展
- 语言支持：优先Python/TypeScript，模块化扩展
- 工具集成：按优先级分阶段接入（Prettier → PyTest → ESLint → Docker → ...）