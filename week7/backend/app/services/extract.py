import re

ACTION_PREFIXES = ("todo:", "action:", "fixme:", "follow-up:")
ACTION_VERBS = ("need to", "needs to", "should", "must", "remember to")
CHECKBOX_PATTERN = re.compile(r"^\[[ xX]\]\s*(.+)$")
NUMBERED_LIST_PATTERN = re.compile(r"^\d+[.)]\s+(.+)$")


def _normalize_line(line: str) -> str:
    stripped = line.strip()
    if stripped.startswith("- "):
        return stripped[2:].strip()
    return stripped


def _is_actionable(normalized: str, lower: str) -> bool:
    if lower.startswith(ACTION_PREFIXES):
        return True
    if normalized.endswith("!"):
        return True
    if CHECKBOX_PATTERN.match(normalized):
        return True
    if NUMBERED_LIST_PATTERN.match(normalized):
        return True
    if any(verb in lower for verb in ACTION_VERBS):
        return True
    return False


def _extract_description(line: str) -> str:
    checkbox_match = CHECKBOX_PATTERN.match(line)
    if checkbox_match:
        return checkbox_match.group(1).strip()

    numbered_match = NUMBERED_LIST_PATTERN.match(line)
    if numbered_match:
        return numbered_match.group(1).strip()

    return line


def extract_action_items(text: str) -> list[str]:
    lines = [_normalize_line(line) for line in text.splitlines() if line.strip()]
    results: list[str] = []
    seen: set[str] = set()

    for line in lines:
        lower = line.lower()
        if not _is_actionable(line, lower):
            continue

        description = _extract_description(line)
        key = description.lower()
        if key in seen:
            continue
        seen.add(key)
        results.append(description)

    return results
