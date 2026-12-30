#!/usr/bin/env python3
"""静态校验 skill-shelf 仓库结构、frontmatter、换行、相对链接与第三方登记。"""

from __future__ import annotations

import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    print("错误：缺少 PyYAML，请先安装（例如 pip install pyyaml）。", file=sys.stderr)
    sys.exit(1)

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL_DIRS = ("antigravity", "codex", "claude-code", "zcode")
MAX_DESC_LEN = 1024
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def strip_fenced_code(text: str) -> str:
    """移除围栏代码块，避免将示例代码误判为 Markdown 链接。"""
    lines = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def parse_frontmatter(path: pathlib.Path, errors: list[str]) -> dict | None:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:
        errors.append(f"{path.relative_to(REPO_ROOT)}：读取失败（{exc}）")
        return None

    if not text.startswith("---\n"):
        errors.append(f"{path.relative_to(REPO_ROOT)}：缺少以 '---' 开头的 YAML 头部")
        return None

    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        # 兼容头部后直接到文件结尾的情况
        if text.endswith("\n---"):
            raw_yaml = text[4:-4]
        else:
            errors.append(f"{path.relative_to(REPO_ROOT)}：YAML 头部未正确闭合")
            return None
    else:
        raw_yaml = parts[0][4:]

    try:
        data = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        errors.append(f"{path.relative_to(REPO_ROOT)}：YAML 解析失败（{exc}）")
        return None

    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(REPO_ROOT)}：YAML 头部必须是键值映射")
        return None

    return data


def validate_tool_dirs(errors: list[str]) -> int:
    skill_count = 0
    for tool in TOOL_DIRS:
        tdir = REPO_ROOT / tool
        if not tdir.is_dir():
            errors.append(f"缺少工具目录：{tool}/")
            continue

        subdirs = sorted(p for p in tdir.iterdir() if p.is_dir())
        if not subdirs:
            errors.append(f"工具目录下未找到任何 skill 子目录：{tool}/")
            continue

        for sdir in subdirs:
            skill_count += 1
            rel_sdir = sdir.relative_to(REPO_ROOT)
            skill_md = sdir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"{rel_sdir}：缺少 SKILL.md")
                continue

            meta = parse_frontmatter(skill_md, errors)
            if meta is None:
                continue

            name = meta.get("name")
            if name != sdir.name:
                errors.append(
                    f"{rel_sdir}/SKILL.md：name 字段（{name!r}）与目录名（{sdir.name!r}）不一致"
                )

            desc = meta.get("description")
            if not isinstance(desc, str) or not desc.strip():
                errors.append(f"{rel_sdir}/SKILL.md：description 必须为非空字符串")
            elif len(desc) > MAX_DESC_LEN:
                errors.append(
                    f"{rel_sdir}/SKILL.md：description 长度为 {len(desc)}，超过上限 {MAX_DESC_LEN}"
                )

            if tool in ("antigravity", "claude-code", "zcode"):
                if meta.get("disable-model-invocation") is not True:
                    errors.append(
                        f"{rel_sdir}/SKILL.md：必须设置 disable-model-invocation: true"
                    )
            else:
                if "disable-model-invocation" in meta:
                    errors.append(
                        f"{rel_sdir}/SKILL.md：Codex 版不得设置 disable-model-invocation"
                    )
                openai_yaml = sdir / "agents" / "openai.yaml"
                if not openai_yaml.is_file():
                    errors.append(f"{rel_sdir}：缺少 agents/openai.yaml")
                else:
                    try:
                        oy_data = yaml.safe_load(openai_yaml.read_text(encoding="utf-8"))
                    except yaml.YAMLError as exc:
                        errors.append(
                            f"{rel_sdir}/agents/openai.yaml：YAML 解析失败（{exc}）"
                        )
                    else:
                        policy = oy_data.get("policy") if isinstance(oy_data, dict) else None
                        if not isinstance(policy, dict) or policy.get("allow_implicit_invocation") is not False:
                            errors.append(
                                f"{rel_sdir}/agents/openai.yaml：必须设置 policy.allow_implicit_invocation: false"
                            )

            if (sdir / "UPSTREAM.md").is_file() and not (sdir / "LICENSE").is_file():
                errors.append(f"{rel_sdir}：存在 UPSTREAM.md，但缺少 LICENSE")

    return skill_count


def validate_line_endings(errors: list[str]) -> int:
    checked = 0
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(REPO_ROOT).parts
        if ".git" in rel_parts or "third-party" in rel_parts:
            continue
        checked += 1
        if b"\r" in path.read_bytes():
            errors.append(f"{path.relative_to(REPO_ROOT)}：包含 CR（\\r）换行符，应使用 LF")
    return checked


def validate_markdown_links(errors: list[str]) -> int:
    checked = 0
    tp_readme = REPO_ROOT / "third-party" / "README.md"
    for md in sorted(REPO_ROOT.rglob("*.md")):
        rel_parts = md.relative_to(REPO_ROOT).parts
        if ".git" in rel_parts:
            continue
        if "third-party" in rel_parts and md != tp_readme:
            continue

        content = strip_fenced_code(md.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(content):
            href = match.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_part = href.split("#", 1)[0]
            if not target_part:
                continue
            checked += 1
            resolved = (md.parent / target_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"{md.relative_to(REPO_ROOT)}：相对链接目标不存在（{href}）"
                )
    return checked


def validate_third_party_registry(errors: list[str]) -> int:
    tp_dir = REPO_ROOT / "third-party"
    tp_readme = tp_dir / "README.md"
    if not tp_dir.is_dir():
        errors.append("缺少目录：third-party/")
        return 0
    if not tp_readme.is_file():
        errors.append("缺少文件：third-party/README.md")
        return 0

    readme_text = tp_readme.read_text(encoding="utf-8")
    subdirs = sorted(p.name for p in tp_dir.iterdir() if p.is_dir())
    for name in subdirs:
        if name not in readme_text:
            errors.append(
                f"third-party/README.md：未登记第三方目录 {name}/"
            )
    return len(subdirs)


def main() -> int:
    errors: list[str] = []
    skill_count = validate_tool_dirs(errors)
    file_count = validate_line_endings(errors)
    link_count = validate_markdown_links(errors)
    tp_count = validate_third_party_registry(errors)

    if errors:
        print(f"校验失败，共发现 {len(errors)} 项问题：", file=sys.stderr)
        for item in errors:
            print(f"- {item}", file=sys.stderr)
        return 1

    print(
        f"校验通过：共检查 {skill_count} 个 skill、{file_count} 个文件的换行、"
        f"{link_count} 个相对链接、{tp_count} 个第三方副本登记。"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
