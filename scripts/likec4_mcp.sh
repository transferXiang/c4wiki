#!/usr/bin/env bash
# LikeC4 MCP Server 启动脚本
# 用法: bash scripts/likec4_mcp.sh [port]
# 默认端口: 33335

set -euo pipefail

cd "$(dirname "$0")/.."

PORT="${1:-33335}"

echo "==============================================="
echo "  LikeC4 MCP Server"
echo "  项目: $(basename "$(pwd)")"
echo "  端口: $PORT"
echo "  模型: likec4/dfs-capability-landscape.c4"
echo "==============================================="

if ! command -v npx &> /dev/null; then
  echo "错误: npx 未安装。请先安装 Node.js。"
  exit 1
fi

echo "正在启动 LikeC4 MCP Server..."
npx -y likec4 mcp --http --port "$PORT"

# Cowork MCP 配置 (添加到 Settings → MCP Servers):
# {
#   "likec4": {
#     "type": "streamableHttp",
#     "url": "http://127.0.0.1:33335/mcp"
#   }
# }
