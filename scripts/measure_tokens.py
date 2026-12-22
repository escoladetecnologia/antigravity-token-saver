import json
import sys
from pathlib import Path

BRAIN_DIR = Path.home() / ".gemini" / "antigravity" / "brain"


def analyze_transcript(path: Path) -> dict:
    models = set()
    user_turns = 0
    model_steps = 0
    tool_calls = 0
    input_tokens = 0
    cache_read_tokens = 0
    output_tokens = 0

    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue

            etype = entry.get("type")
            if etype == "USER_INPUT":
                user_turns += 1
            elif etype == "PLANNER_RESPONSE":
                model_steps += 1
                if entry.get("model"):
                    models.add(entry["model"])
                input_tokens += int(entry.get("input_tokens") or 0)
                cache_read_tokens += int(entry.get("cache_read_tokens") or 0)
                output_tokens += int(entry.get("output_tokens") or 0)
                tool_calls += len(entry.get("tool_calls") or [])

    uncached_input = max(0, input_tokens - cache_read_tokens)
    return {
        "conversation_id": path.parents[2].name,
        "models": sorted(models),
        "user_turns": user_turns,
        "model_steps": model_steps,
        "tool_calls": tool_calls,
        "input_tokens": input_tokens,
        "cache_read_tokens": cache_read_tokens,
        "uncached_input_tokens": uncached_input,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
    }


def main() -> None:
    args = sys.argv[1:]
    if args and Path(args[0]).is_file():
        paths = [Path(args[0])]
    elif args:
        paths = []
        for cid in args:
            p = BRAIN_DIR / cid / ".system_generated" / "logs" / "transcript.jsonl"
            if p.is_file():
                paths.append(p)
    else:
        candidates = list(BRAIN_DIR.glob("*/.system_generated/logs/transcript.jsonl"))
        candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
        paths = candidates[:10]

    results = [analyze_transcript(p) for p in paths]
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
