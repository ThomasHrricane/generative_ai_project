# Generative AI Project

A structured template for building robust AI applications with maintainable code.

## 适用场景 (Use Cases)

### 🤖 LLM 应用开发
- **智能客服 / 聊天机器人** — 多轮对话管理，上下文维护
- **内容生成系统** — 文章撰写、营销文案、代码生成
- **文档问答 / RAG 系统** — 结合 `embeddings/` 目录存储向量
- **自动化邮件回复** — 模板化响应配合个性化生成

### ⚙️ AI Agent / 工作流自动化
- **多步骤任务编排** — 使用 `PromptChain` 实现复杂流程
- **AI 辅助决策系统** — 链式推理与验证
- **自动化数据分析报告** — 数据→洞察→报告全流程

### 📝 Prompt 工程研发
- **Few-shot 提示词优化** — 系统化管理示例
- **A/B 测试提示策略** — Notebook 快速实验对比
- **企业级 Prompt 管理** — YAML 配置版本化控制

### 🔬 多模型对比与评测
- **GPT vs Claude 效果对比** — 统一接口快速切换
- **参数调优实验** — temperature, max_tokens 等
- **成本与性能分析** — Token 计数精确控制

## 典型项目示例

| 项目类型 | 核心组件 | 说明 |
|---------|---------|------|
| 企业知识库问答 | `embeddings/` + `cache.py` | RAG 架构，向量检索 |
| 内容审核/摘要 API | `handlers/` + `rate_limiter.py` | 生产级微服务 |
| AI 写作助手 | `PromptChain` | 大纲→草稿→润色流程 |
| 研究实验平台 | `notebooks/` | Prompt 实验与结果记录 |

## 模版特性

| 特性 | 价值 |
|------|------|
| 多 LLM 支持 | `GPTClient` + `ClaudeClient` 可快速切换供应商 |
| Rate Limiter | 避免 API 限流，适合生产环境 |
| 缓存机制 | 减少重复调用，节省成本 |
| 重试逻辑 | `@retry_with_backoff` 增强稳定性 |
| Token 计数 | 精确控制上下文长度，防止超限 |
| Notebook 支持 | 适合快速实验和迭代 |

## Project Structure

```
generative_ai_project/
├── config/                 # Configuration files
├── src/                    # Source code
│   ├── llm/               # LLM client implementations
│   ├── prompt_engineering/ # Prompt templates and chains
│   ├── utils/             # Utility functions
│   └── handlers/          # Request/response handlers
├── data/                   # Data storage
│   ├── cache/             # Cached responses
│   ├── prompts/           # Prompt templates
│   ├── outputs/           # Generated outputs
│   └── embeddings/        # Vector embeddings
├── examples/              # Example scripts
└── notebooks/             # Jupyter notebooks
```

## Getting Started

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Configure your API keys in `config/`
4. Review examples in `examples/`
5. Start with notebooks for experimentation

## Development

- Follow the modular structure
- Write comprehensive docstrings
- Use version control for prompts
- Keep dependencies minimal
- Monitor API usage and costs

## Core Files

- `requirements.txt` - Python dependencies
- `setup.py` - Package configuration
- `Dockerfile` - Container configuration
