---
name: workflow
description: 一键启动完整代码工作流：生成 → 审查 → 测试 → 文档 → 优化
---

## 代码工作流

按照以下流程处理用户输入的需求：

### 阶段1：代码生成 — code-gen (DeepSeek-V4)
- 理解需求并生成初始实现
- 选择合适的架构和设计模式
- 输出：完整的功能代码

### 阶段2：代码审查 — code-review (GLM-5.1)
- 审查生成的代码质量和安全性
- 检查潜在问题和改进空间
- 输出：审查报告（Critical / Warning / Suggestion）

### 阶段3：测试生成 — code-test (DeepSeek-V4)
- 为核心逻辑生成测试用例
- 覆盖 happy path、边界条件、错误状态
- 输出：测试文件和运行结果

### 阶段4：文档生成 — code-docs (DeepSeek-V4)
- 添加 docstring 和类型注解
- 生成 API 参考和 README 更新
- 输出：完善的项目文档

### 阶段5：优化建议 — code-optimize (GLM-5.1)
- 分析性能瓶颈
- 提出优化建议和重构方案
- 输出：优化报告和实施建议

## 使用示例

**用户输入**:
> 创建一个用户认证模块，支持JWT登录和注册

**工作流输出**:
1. code-gen → 生成 auth 模块代码（JWT实现、注册/登录API、密码哈希）
2. code-review → 审查并修复安全漏洞
3. code-test → 生成登录/注册/令牌刷新测试用例
4. code-docs → 生成API文档和README
5. code-optimize → 优化数据库查询和缓存策略
