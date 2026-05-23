# LikeC4 MCP 分析与治理

## MCP 连接配置

LikeC4 MCP Server 提供 18 个工具用于程序化查询架构模型。

### 启动方式

```bash
# 默认端口 33335
bash scripts/likec4_mcp.sh

# 指定端口
bash scripts/likec4_mcp.sh 1234
```

启动后 MCP 会以 HTTP 模式运行在 `http://127.0.0.1:<port>/mcp`。

### Cowork 配置

在 Cowork 的 Settings → MCP Servers 中添加：

```json
{
  "likec4": {
    "type": "streamableHttp",
    "url": "http://127.0.0.1:33335/mcp"
  }
}
```

## 可用的 MCP 工具

| 工具 | 用途 |
|------|------|
| `read-project-summary` | 项目全貌（元素数量、标签、视图列表） |
| `search-element` | 按 ID/标题/类型/标签搜索 |
| `read-element` | 读取单个元素完整信息（含关系、视图） |
| `read-view` | 读取视图定义（节点和边） |
| `find-relationships` | 查找两元素间的直接/间接关系 |
| `query-graph` | 查询层级（父子兄弟）和单跳关系 |
| `query-incomers-graph` | 递归查所有上游依赖 |
| `query-outgoers-graph` | 递归查所有下游消费者 |
| `query-by-metadata` | 按元数据搜索 |
| `query-by-tags` | 标签过滤（allOf/anyOf/noneOf） |
| `find-relationship-paths` | BFS 发现多跳关系路径 |
| `subgraph-summary` | 子图摘要 |
| `element-diff` | 两个元素的差异对比 |

## 典型分析场景

### 僵尸能力检测

```bash
# 通过 MCP 工具查询：哪些 capability 没有被任何 function_point 引用？
```

### 影响分析

```
"某能力变更前，先查 query-outgoers-graph 看所有下游消费者"
```

### 完整性校验

```
"read-view 对比所有 view，检查是否每个 capability_domain 都有对应视图"
```
