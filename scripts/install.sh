#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

usage() {
  cat <<'EOF'
用法：
  scripts/install.sh [--link] [--force] <antigravity|codex|claude-code|zcode> [skill ...]

参数：
  --link    用软链接安装（git pull 后直接生效）；默认复制文件夹
  --force   目标已存在时，先把旧目录备份到状态目录再覆盖
  -h, --help  显示这条帮助信息

说明：
  不写 skill 名称时，会安装该工具目录下所有包含 SKILL.md 的子目录。

示例：
  ./scripts/install.sh antigravity
  ./scripts/install.sh codex reframe
  ./scripts/install.sh --link claude-code
  ./scripts/install.sh --force antigravity reframe sharpen
EOF
}

USE_LINK=false
FORCE=false
ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --link)
      USE_LINK=true
      shift
      ;;
    --force)
      FORCE=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      while [[ $# -gt 0 ]]; do
        ARGS+=("$1")
        shift
      done
      ;;
    -*)
      echo "错误：不认识的参数 $1" >&2
      usage >&2
      exit 1
      ;;
    *)
      ARGS+=("$1")
      shift
      ;;
  esac
done

if [[ ${#ARGS[@]} -lt 1 ]]; then
  echo "错误：请指定要安装到的工具名（antigravity、codex、claude-code 或 zcode）。" >&2
  usage >&2
  exit 1
fi

TOOL="${ARGS[0]}"
case "$TOOL" in
  antigravity)
    TARGET_DIR="$HOME/.gemini/config/skills"
    ;;
  codex)
    TARGET_DIR="${CODEX_HOME:-$HOME/.codex}/skills"
    ;;
  claude-code)
    TARGET_DIR="$HOME/.claude/skills"
    ;;
  zcode)
    TARGET_DIR="$HOME/.zcode/skills"
    ;;
  *)
    echo "错误：不支持的工具 '$TOOL'。可选：antigravity、codex、claude-code、zcode。" >&2
    exit 1
    ;;
esac

TOOL_SRC_DIR="$REPO_ROOT/$TOOL"
if [[ ! -d "$TOOL_SRC_DIR" ]]; then
  echo "错误：找不到源目录 $TOOL_SRC_DIR" >&2
  exit 1
fi

SKILLS=()
if [[ ${#ARGS[@]} -gt 1 ]]; then
  for ((i = 1; i < ${#ARGS[@]}; i++)); do
    SKILLS+=("${ARGS[$i]}")
  done
else
  shopt -s nullglob
  for d in "$TOOL_SRC_DIR"/*/; do
    if [[ -f "${d}SKILL.md" ]]; then
      SKILLS+=("$(basename "$d")")
    fi
  done
  shopt -u nullglob
fi

if [[ ${#SKILLS[@]} -eq 0 ]]; then
  echo "错误：$TOOL_SRC_DIR 下没有找到任何包含 SKILL.md 的目录。" >&2
  exit 1
fi

# 先检查所有要装的 skill，有任何问题就提前退出，不做部分安装
for name in "${SKILLS[@]}"; do
  src="$TOOL_SRC_DIR/$name"
  if [[ ! -d "$src" || ! -f "$src/SKILL.md" ]]; then
    echo "错误：源目录无效或缺少 SKILL.md：$src" >&2
    exit 1
  fi
  dest="$TARGET_DIR/$name"
  if [[ -e "$dest" || -L "$dest" ]]; then
    if [[ "$FORCE" != true ]]; then
      echo "错误：目标已存在：$dest（如需备份并覆盖，请加上 --force）" >&2
      exit 1
    fi
  fi
done

mkdir -p "$TARGET_DIR"
STATE_BASE="${XDG_STATE_HOME:-$HOME/.local/state}/skill-shelf/backups/$TOOL"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"

for name in "${SKILLS[@]}"; do
  src="$TOOL_SRC_DIR/$name"
  dest="$TARGET_DIR/$name"

  if [[ -e "$dest" || -L "$dest" ]]; then
    mkdir -p "$STATE_BASE"
    backup_path="$STATE_BASE/${name}-${TIMESTAMP}"
    idx=1
    while [[ -e "$backup_path" || -L "$backup_path" ]]; do
      backup_path="$STATE_BASE/${name}-${TIMESTAMP}-${idx}"
      idx=$((idx + 1))
    done
    mv "$dest" "$backup_path"
    echo "已备份旧版本：$backup_path"
  fi

  if [[ "$USE_LINK" == true ]]; then
    ln -s "$src" "$dest"
  else
    cp -R "$src" "$dest"
  fi

  echo "已安装：$name -> $dest"
done
