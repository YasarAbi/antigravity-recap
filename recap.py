#!/usr/bin/env python3
"""
AntiGravity Recap — 2026 Year in Review Generator (EN / TR)
100% local, zero external dependencies. Parses ~/.gemini/antigravity
to generate a bespoke, interactive, shareable year-in-review web app.
"""

import argparse
import base64
import datetime as dt
import glob
import json
import math
import mimetypes
import os
import platform
import re
import shutil
import sqlite3
import sys
import tempfile
import webbrowser
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote

VERSION = "1.0.0"

# Turkish + English stopwords & code-noise tokens for prompt DNA analysis
STOPWORDS = {
    # Turkish common words
    "bir", "ve", "bu", "da", "de", "için", "ile", "mi", "mı", "mu", "mü",
    "ama", "fakat", "ancak", "gibi", "daha", "çok", "cok", "en", "ne", "ya",
    "veya", "ki", "şu", "su", "o", "ben", "sen", "biz", "siz", "onlar",
    "bana", "sana", "bunu", "şunu", "onu", "buna", "olarak", "olan", "var",
    "yok", "değil", "degil", "hem", "her", "hiç", "hic", "tüm", "tum",
    "bütün", "butun", "kadar", "sonra", "önce", "once", "şimdi", "simdi",
    "burada", "şurada", "orada", "nasıl", "nasil", "neden", "niye", "hangi",
    "şey", "sey", "biraz", "artık", "artik", "zaten", "sadece", "bile",
    "olsun", "olur", "oldu", "oluyor", "olacak", "yap", "yapalım", "yapalim",
    "et", "eder", "edelim", "göre", "gore", "diye", "üzere", "uzere",
    "beni", "seni", "bizi", "sizi", "kendi", "aynı", "ayni", "yeni", "eski",
    "böyle", "boyle", "şöyle", "soyle", "öyle", "oyle", "yani", "mesela",
    "falan", "filan", "işte", "iste", "bak", "bakalım", "bakalim", "lazım",
    "lazim", "gerek", "gerekiyor", "lazım", "tam", "hala", "hâlâ", "yine",
    "tekrar", "geri", "ileri", "üst", "alt", "içinde", "icinde", "dışında",
    "üzerinde", "bunun", "şunun", "onun", "bunlar", "bunları", "bize",
    "size", "mı", "misin", "musun", "ederim", "istiyorum", "isterim",
    "yapabilir", "olabilir", "ver", "al", "gel", "git", "kullan", "ekle",
    "çıkar", "değiştir", "degistir", "kontrol", "lütfen", "lutfen",
    "benim", "senin", "onun", "bizim", "sizin", "şekilde", "sekilde",
    "başka", "baska", "mısın", "misin", "musun", "müsün", "eğer", "eger",
    "zaman", "peki", "evet", "hayır", "hayir", "son", "biri", "diğer",
    "diger", "bunları", "bunlar", "onları", "onlar", "kısaca", "kisaca",
    "ayrıca", "ayrica", "çünkü", "cunku", "falan", "filan", "olduğu",
    "oldugu", "olan", "olup", "etti", "ediyor", "yapıyor", "yapiyor",
    "demek", "bence", "sence", "galiba", "sanırım", "sanirim", "belki",
    "hemen", "direkt", "doğru", "dogru", "yanlış", "yanlis", "fazla",
    "az", "hiçbir", "hicbir", "herhangi", "şuanda", "şuan", "suan",
    # English common words
    "the", "and", "for", "that", "this", "with", "you", "your", "are", "was",
    "were", "have", "has", "had", "not", "but", "what", "all", "can", "from",
    "they", "will", "one", "out", "about", "who", "get", "which", "when",
    "make", "like", "time", "just", "know", "take", "into", "year", "some",
    "could", "them", "see", "other", "than", "then", "now", "look", "only",
    "come", "its", "over", "think", "also", "back", "after", "use", "two",
    "how", "our", "work", "first", "well", "way", "even", "new", "want",
    "because", "any", "these", "give", "day", "most", "should", "need",
    "please", "help", "let", "fix", "add", "update", "create", "check",
    "change", "file", "code", "run", "error", "using", "there", "here",
    "would", "does", "did", "don", "doesn", "can", "isn", "aren", "wasn",
    "been", "being", "more", "very", "much", "still", "where", "why",
    "same", "each", "both", "such", "own", "through", "before", "between",
    "under", "while", "without", "again", "already", "always", "never",
    # Technical / prompt noise
    "http", "https", "www", "com", "org", "net", "localhost", "file", "path",
    "user", "request", "true", "false", "null", "none", "undefined", "const",
    "var", "function", "return", "import", "export", "class", "def", "self",
    "json", "html", "css", "tsx", "jsx", "png", "jpg", "svg", "pdf", "txt",
    "src", "app", "api", "url", "div", "span", "width", "height", "style",
    "users", "desktop", "documents", "downloads", "appdata", "gemini",
    "antigravity", "windows", "system", "line", "lines", "output", "input",
    "data", "type", "name", "value", "string", "number", "boolean", "object",
    "array", "index", "item", "items", "list", "dict", "key", "keys",
    "stdout", "stderr", "exit", "status", "warning", "info", "debug", "trace",
}

TURKISH_MARKERS = re.compile(
    r"[çğıöşüÇĞİÖŞÜ]|\b(bir|ve|için|ama|çok|nasıl|nedir|yapalım|hocam|reyiz|kanka|abi|tamam|merhaba|selam|lütfen|olsun|gibi|olarak|şimdi|burada|bunu|değil|evet|hayır|harika|süper|eyvallah|sağol|teşekkür)\b",
    re.IGNORECASE,
)

POLITE_WORDS = re.compile(
    r"\b(please|thanks|thank you|thx|appreciate|lütfen|lutfen|teşekkür|tesekkur|sağol|sagol|eyvallah|eline sağlık|eline saglik|harikasın|harikasin|kralsın|kralsin)\b",
    re.IGNORECASE,
)

ENERGY_WORDS = re.compile(
    r"\b(reyiz|reis|kral|hocam|abi|kanka|bro|dude|legend|awesome|amazing|epic|süper|super|harika|mükemmel|mukemmel|efsane|şahane|sahane|bomba|ateş|ates|ahahaha|hahaha|lol|lmao|wtf|omg|haydi|hadi|bas|patlat|uçur|ucur)\b",
    re.IGNORECASE,
)


def default_antigravity_dir() -> Path:
    """Resolve the default ~/.gemini/antigravity directory cross-platform."""
    env_override = os.environ.get("ANTIGRAVITY_DIR")
    if env_override:
        return Path(env_override).expanduser()
    return Path.home() / ".gemini" / "antigravity"


def local_tz() -> dt.tzinfo:
    return dt.datetime.now().astimezone().tzinfo or dt.timezone.utc


def parse_iso_dt(raw: str | None) -> dt.datetime | None:
    if not raw or not isinstance(raw, str):
        return None
    s = raw.strip()
    if not s or s.startswith("0001-01-01"):
        return None
    # Normalize space separator and fractional seconds > 6 digits
    s = s.replace(" ", "T")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    # Truncate nanoseconds to microseconds (Python <3.11 / strict ISO safety)
    s = re.sub(r"(\.\d{6})\d+", r"\1", s)
    try:
        parsed = dt.datetime.fromisoformat(s)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(local_tz())
    except Exception:
        return None


def prettify_model_name(raw: str) -> str:
    """Convert internal model slugs to clean human-readable display names."""
    if not raw:
        return "Unknown"
    s = raw.strip().lower()
    # Strip trailing effort/tier suffixes
    s = re.sub(r"-(tiered-)?(minimal|low|medium|high|max|fast|default)$", "", s)
    s = re.sub(r"-agy$", "", s)
    # Handle version decimals like 5-5 -> 5.5, 2-5 -> 2.5, 3-5 -> 3.5
    s = re.sub(r"(\d)-(\d)", r"\1.\2", s)

    special = {
        "gemini-flash-worker": "Gemini Flash Worker",
        "gemini-pro-orchestrator-neon": "Gemini Pro Orchestrator",
        "gemini-pro-orchestrator": "Gemini Pro Orchestrator",
    }
    if s in special:
        return special[s]

    parts = [p for p in s.split("-") if p]
    out = []
    for p in parts:
        if p in ("gpt", "ai", "pro", "flash", "mini", "nano"):
            out.append(p.upper() if p in ("gpt", "ai") else p.capitalize())
        elif re.match(r"^\d+(\.\d+)?$", p):
            out.append(p)
        else:
            out.append(p.capitalize())
    return " ".join(out)


def prettify_tool_name(raw: str) -> str:
    """Consolidate synonymous Antigravity tool names into clean display buckets."""
    aliases = {
        "run_command": "run_command",
        "read_file": "read_file",
        "view_file": "read_file",
        "view_file_outline": "read_file",
        "view_code_item": "read_file",
        "edit_file": "edit_file",
        "replace_file_content": "edit_file",
        "multi_replace_file_content": "edit_file",
        "write_file": "write_file",
        "write_to_file": "write_file",
        "call_mcp_tool": "call_mcp_tool",
        "search_web": "search_web",
        "grep_search": "grep_search",
        "find_by_name": "find_by_name",
        "list_dir": "list_dir",
        "webview_browser": "browser",
        "browser_subagent": "browser",
        "generate_image": "generate_image",
        "invoke_subagent": "invoke_subagent",
        "manage_task": "manage_task",
        "schedule": "schedule",
    }
    return aliases.get(raw, raw)


def normalize_workspace(raw_uri_json: str) -> str | None:
    if not raw_uri_json:
        return None
    try:
        arr = json.loads(raw_uri_json)
        if not arr or not isinstance(arr, list):
            return None
        uri = unquote(str(arr[0])).replace("\\", "/").rstrip("/")
        if not uri:
            return None
        name = uri.split("/")[-1].strip()
        if not name or name.lower() in ("scratch", "tmp", "temp", "desktop", "home"):
            return None
        return name
    except Exception:
        return None


def decode_pbtxt_string(raw: str) -> str:
    """Decode protobuf text-format string escapes (octal UTF-8 bytes & standard escapes)."""
    out = bytearray()
    i = 0
    n = len(raw)
    simple = {
        "n": 10, "r": 13, "t": 9, "\\": 92, '"': 34, "'": 39,
    }
    while i < n:
        ch = raw[i]
        if ch == "\\" and i + 1 < n:
            nxt = raw[i + 1]
            if nxt in "01234567":
                oct_digits = raw[i + 1 : i + 4]
                m = re.match(r"[0-7]{1,3}", oct_digits)
                if m:
                    out.append(int(m.group(0), 8) & 0xFF)
                    i += 1 + len(m.group(0))
                    continue
            if nxt == "x" and i + 3 < n:
                try:
                    out.append(int(raw[i + 2 : i + 4], 16))
                    i += 4
                    continue
                except ValueError:
                    pass
            if nxt in simple:
                out.append(simple[nxt])
                i += 2
                continue
        out.extend(ch.encode("utf-8"))
        i += 1
    return out.decode("utf-8", errors="replace").strip()


def load_annotation_titles(base_dir: Path) -> dict[str, str]:
    """Read human-friendly titles from annotations/*.pbtxt."""
    titles: dict[str, str] = {}
    ann_dir = base_dir / "annotations"
    if not ann_dir.is_dir():
        return titles
    pattern = re.compile(r'title:\s*"((?:\\.|[^"\\])*)"')
    for fp in ann_dir.glob("*.pbtxt"):
        try:
            text = fp.read_text(encoding="utf-8", errors="replace")
            m = pattern.search(text)
            if m:
                t = decode_pbtxt_string(m.group(1))
                if t:
                    titles[fp.stem] = t
        except Exception:
            continue
    return titles


def open_sqlite_readonly(db_path: Path) -> tuple[sqlite3.Connection, Path | None]:
    """Open SQLite DB safely even if Antigravity holds an active WAL lock."""
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=5)
        con.execute("SELECT 1 FROM conversation_summaries LIMIT 1")
        return con, None
    except Exception:
        # Copy DB + WAL/SHM to a temporary directory if locked
        tmp_dir = Path(tempfile.mkdtemp(prefix="ag_recap_"))
        dst = tmp_dir / db_path.name
        shutil.copy2(db_path, dst)
        for suffix in ("-wal", "-shm"):
            side = Path(str(db_path) + suffix)
            if side.exists():
                try:
                    shutil.copy2(side, Path(str(dst) + suffix))
                except Exception:
                    pass
        con = sqlite3.connect(str(dst))
        return con, tmp_dir


def extract_user_text(content: str) -> str:
    """Strip <USER_REQUEST> and system wrappers to recover raw human prompt."""
    if not content:
        return ""
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", content, re.DOTALL)
    text = m.group(1) if m else content
    # Remove fenced code blocks so code identifiers don't pollute word frequency
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    # Remove URLs and Windows/Unix file paths
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[A-Za-z]:\\[^\s]+", " ", text)
    text = re.sub(r"(?:/[\w.\-]+){2,}", " ", text)
    return text.strip()


def compute_archetype(stats: dict) -> dict:
    """Derive a bespoke 2026 AntiGravity persona & 5 trait scores (0-100)."""
    hour_dist = stats["temporal"]["hourly_steps"]
    total_h = sum(hour_dist) or 1
    night_share = sum(hour_dist[22:24] + hour_dist[0:5]) / total_h
    morning_share = sum(hour_dist[5:12]) / total_h

    tools = {t["name"]: t["count"] for t in stats["arsenal"]["top_tools"]}
    cmd_count = tools.get("run_command", 0)
    edit_count = tools.get("edit_file", 0) + tools.get("write_file", 0)
    mcp_count = tools.get("call_mcp_tool", 0)
    total_tools = sum(tools.values()) or 1

    projects_count = stats["overview"]["unique_projects"]
    total_steps = stats["overview"]["total_steps"]
    total_convs = stats["overview"]["total_conversations"] or 1
    avg_steps = total_steps / total_convs
    subagents = stats["overview"]["subagent_runs"]
    total_tokens = stats["tokens"]["total_tokens"]

    # Trait scores (0..100)
    velocity = min(100, int(round(math.log1p(total_steps) / math.log1p(120000) * 100)))
    depth = min(100, int(round(min(avg_steps / 450.0, 1.0) * 100)))
    nocturnal = min(100, int(round(min(night_share / 0.45, 1.0) * 100)))
    polymath = min(100, int(round(min(projects_count / 25.0, 1.0) * 100)))
    orchestration = min(100, int(round(min((subagents * 3 + mcp_count * 0.25 + cmd_count * 0.02) / 160.0, 1.0) * 100)))

    # Select primary archetype
    if night_share >= 0.30 and projects_count >= 12:
        code = "midnight_polymath"
    elif cmd_count / total_tools >= 0.35:
        code = "terminal_commander"
    elif subagents >= 20 or mcp_count >= 200:
        code = "orbital_orchestrator"
    elif avg_steps >= 350 or total_tokens >= 1_000_000_000:
        code = "deep_space_architect"
    elif morning_share >= 0.35:
        code = "dawn_sprinter"
    else:
        code = "zero_g_builder"

    return {
        "code": code,
        "traits": {
            "velocity": max(24, velocity),
            "depth": max(24, depth),
            "nocturnal": max(15, nocturnal),
            "polymath": max(20, polymath),
            "orchestration": max(22, orchestration),
        },
        "night_share_pct": round(night_share * 100, 1),
        "morning_share_pct": round(morning_share * 100, 1),
    }


def analyze_antigravity(base_dir: Path, year: int, username: str | None = None) -> dict:
    db_path = base_dir / "conversation_summaries.db"
    if not db_path.exists():
        raise FileNotFoundError(
            f"Could not find Antigravity database at: {db_path}\n"
            f"Tip: Pass --data-dir /path/to/.gemini/antigravity or use --demo to preview."
        )

    annotation_titles = load_annotation_titles(base_dir)
    con, tmp_dir = open_sqlite_readonly(db_path)
    try:
        cur = con.cursor()
        rows = cur.execute(
            """
            SELECT conversation_id, title, preview, step_count, last_modified_time,
                   workspace_uris, status, agent_name, nesting_depth, last_user_input_time
            FROM conversation_summaries
            """
        ).fetchall()
    finally:
        con.close()
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)

    # Filter to target year (using local timezone conversion)
    year_convs = []
    for row in rows:
        cid, title, preview, step_count, lmt, ws_uris, status, agent_name, depth, luit = row
        dt_mod = parse_iso_dt(lmt)
        dt_user = parse_iso_dt(luit)
        ref_dt = dt_mod or dt_user
        if not ref_dt or ref_dt.year != year:
            continue
        clean_title = (
            annotation_titles.get(cid)
            or (title or "").strip()
            or (preview or "").strip()
            or "Untitled Mission"
        )
        ws_name = normalize_workspace(ws_uris)
        year_convs.append({
            "id": cid,
            "title": clean_title,
            "steps": int(step_count or 0),
            "modified_at": ref_dt,
            "workspace": ws_name,
            "agent_name": (agent_name or "").strip(),
            "depth": int(depth or 0),
        })

    if not year_convs:
        raise ValueError(f"No Antigravity conversations found for year {year} in {base_dir}.")

    year_conv_ids = {c["id"] for c in year_convs}
    root_convs = [c for c in year_convs if c["depth"] == 0]
    subagent_convs = [c for c in year_convs if c["depth"] > 0]

    # Aggregates
    total_steps = sum(c["steps"] for c in year_convs)
    monthly_convs = [0] * 12
    monthly_steps = [0] * 12
    weekday_steps = [0] * 7  # 0=Mon .. 6=Sun
    hourly_steps = [0] * 24
    daily_steps: Counter[str] = Counter()
    daily_convs: Counter[str] = Counter()

    ws_steps: Counter[str] = Counter()
    ws_convs: Counter[str] = Counter()
    subagent_types: Counter[str] = Counter()

    for c in year_convs:
        m_idx = c["modified_at"].month - 1
        monthly_convs[m_idx] += 1
        monthly_steps[m_idx] += c["steps"]
        day_key = c["modified_at"].strftime("%Y-%m-%d")
        daily_convs[day_key] += 1
        if c["workspace"]:
            ws_steps[c["workspace"]] += c["steps"]
            ws_convs[c["workspace"]] += 1
        if c["depth"] > 0 and c["agent_name"]:
            subagent_types[c["agent_name"]] += 1

    # Deep transcript analysis
    transcript_count = 0
    total_input_tokens = 0
    total_cache_tokens = 0
    total_output_tokens = 0
    total_thinking_chars = 0
    total_user_prompts = 0
    total_user_chars = 0
    tr_prompts = 0
    en_prompts = 0
    polite_hits = 0
    energy_hits = 0
    exclamation_count = 0
    question_count = 0

    model_calls: Counter[str] = Counter()
    tool_calls: Counter[str] = Counter()
    word_freq: Counter[str] = Counter()
    bigram_freq: Counter[str] = Counter()
    session_durations_min: list[tuple[float, dict]] = []
    hourly_events_found = False

    brain_dir = base_dir / "brain"
    for c in year_convs:
        cid = c["id"]
        tp = brain_dir / cid / ".system_generated" / "logs" / "transcript.jsonl"
        if not tp.exists():
            # Fallback contribution to weekday/hour/day from conversation summary timestamp
            d_key = c["modified_at"].strftime("%Y-%m-%d")
            daily_steps[d_key] += c["steps"]
            weekday_steps[c["modified_at"].weekday()] += c["steps"]
            hourly_steps[c["modified_at"].hour] += c["steps"]
            continue

        transcript_count += 1
        step_timestamps: list[dt.datetime] = []
        step_events_in_year = 0

        try:
            with tp.open("r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except Exception:
                        continue

                    ts = parse_iso_dt(obj.get("created_at"))
                    if ts and ts.year == year:
                        hourly_events_found = True
                        step_events_in_year += 1
                        hourly_steps[ts.hour] += 1
                        weekday_steps[ts.weekday()] += 1
                        daily_steps[ts.strftime("%Y-%m-%d")] += 1
                        step_timestamps.append(ts)

                    total_input_tokens += int(obj.get("input_tokens") or 0)
                    total_cache_tokens += int(obj.get("cache_read_tokens") or 0)
                    total_output_tokens += int(obj.get("output_tokens") or 0)

                    thinking = obj.get("thinking")
                    if isinstance(thinking, str):
                        total_thinking_chars += len(thinking)

                    model_raw = obj.get("model")
                    if model_raw:
                        model_calls[prettify_model_name(str(model_raw))] += 1

                    for tc in obj.get("tool_calls") or []:
                        if isinstance(tc, dict) and tc.get("name"):
                            tool_calls[prettify_tool_name(str(tc["name"]))] += 1

                    if obj.get("type") == "USER_INPUT" and c["depth"] == 0:
                        raw_content = obj.get("content") or ""
                        user_text = extract_user_text(raw_content)
                        if user_text:
                            total_user_prompts += 1
                            total_user_chars += len(user_text)
                            exclamation_count += user_text.count("!")
                            question_count += user_text.count("?")
                            if TURKISH_MARKERS.search(user_text):
                                tr_prompts += 1
                            else:
                                en_prompts += 1
                            if POLITE_WORDS.search(user_text):
                                polite_hits += 1
                            if ENERGY_WORDS.search(user_text):
                                energy_hits += 1

                            tokens = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{3,22}", user_text.lower())
                            clean_tokens = [w for w in tokens if w not in STOPWORDS and not w.isdigit()]
                            for w in clean_tokens:
                                word_freq[w] += 1
                            for a, b in zip(clean_tokens, clean_tokens[1:]):
                                if a != b:
                                    bigram_freq[f"{a} {b}"] += 1
        except Exception:
            pass

        # If transcript had few parsed timestamps, ensure day still has conversation presence
        if step_events_in_year == 0:
            d_key = c["modified_at"].strftime("%Y-%m-%d")
            daily_steps[d_key] += c["steps"]
            weekday_steps[c["modified_at"].weekday()] += c["steps"]
            hourly_steps[c["modified_at"].hour] += c["steps"]

        if len(step_timestamps) >= 2 and c["depth"] == 0:
            step_timestamps.sort()
            active_sec = 0.0
            for prev_t, cur_t in zip(step_timestamps, step_timestamps[1:]):
                gap = (cur_t - prev_t).total_seconds()
                if 0 < gap <= 1800:  # Count active stretches with gaps <= 30 min
                    active_sec += gap
            dur_min = active_sec / 60.0
            if dur_min >= 2.0:
                session_durations_min.append((dur_min, c))

    # Count 2026 brain artifacts (markdown + images)
    md_artifacts = 0
    img_artifacts = 0
    for cid in year_conv_ids:
        cdir = brain_dir / cid
        if not cdir.is_dir():
            continue
        for item in cdir.rglob("*"):
            if ".system_generated" in item.parts or not item.is_file():
                continue
            ext = item.suffix.lower()
            if ext == ".md":
                md_artifacts += 1
            elif ext in (".png", ".jpg", ".jpeg", ".webp", ".gif"):
                img_artifacts += 1

    # Installed MCP servers & plugins
    mcp_servers = []
    mcp_dir = base_dir / "mcp"
    if mcp_dir.is_dir():
        mcp_servers = sorted([p.name for p in mcp_dir.iterdir() if p.is_dir()])

    # Active days & longest streak
    active_dates = sorted(set(daily_steps.keys()) | set(daily_convs.keys()))
    longest_streak = 0
    cur_streak = 0
    prev_date: dt.date | None = None
    streak_start = streak_end = None
    best_streak_start = best_streak_end = None

    for ds in active_dates:
        d = dt.date.fromisoformat(ds)
        if prev_date and (d - prev_date).days == 1:
            cur_streak += 1
        else:
            cur_streak = 1
            streak_start = ds
        streak_end = ds
        if cur_streak > longest_streak:
            longest_streak = cur_streak
            best_streak_start = streak_start
            best_streak_end = streak_end
        prev_date = d

    # Busiest day & busiest month & peak hour
    busiest_day_str, busiest_day_steps = daily_steps.most_common(1)[0] if daily_steps else ("", 0)
    busiest_month_idx = max(range(12), key=lambda i: monthly_steps[i])
    peak_hour = max(range(24), key=lambda i: hourly_steps[i])
    busiest_weekday = max(range(7), key=lambda i: weekday_steps[i])

    # Hall of fame highlights
    sorted_by_steps = sorted(root_convs, key=lambda x: x["steps"], reverse=True)
    boss_fight = sorted_by_steps[0] if sorted_by_steps else year_convs[0]
    sorted_by_time = sorted(root_convs, key=lambda x: x["modified_at"])
    first_mission = sorted_by_time[0] if sorted_by_time else year_convs[0]
    latest_mission = sorted_by_time[-1] if sorted_by_time else year_convs[-1]

    longest_marathon = None
    if session_durations_min:
        dur_min, m_conv = max(session_durations_min, key=lambda x: x[0])
        longest_marathon = {
            "title": m_conv["title"],
            "workspace": m_conv["workspace"] or "Freeform",
            "minutes": round(dur_min),
            "steps": m_conv["steps"],
            "date": m_conv["modified_at"].strftime("%Y-%m-%d"),
        }

    # Memorable titles (top 6 distinct root missions by steps, clean length)
    memorable_missions = []
    seen_titles = set()
    for c in sorted_by_steps:
        t = c["title"].strip()
        if not t or t.lower() in seen_titles or t == "Untitled Mission":
            continue
        seen_titles.add(t.lower())
        memorable_missions.append({
            "title": t[:72],
            "workspace": c["workspace"] or "Freeform",
            "steps": c["steps"],
            "date": c["modified_at"].strftime("%Y-%m-%d"),
        })
        if len(memorable_missions) >= 6:
            break

    # Token calculations
    total_tokens = total_input_tokens + total_cache_tokens + total_output_tokens
    prompt_total_tokens = total_input_tokens + total_cache_tokens
    cache_hit_rate = round((total_cache_tokens / prompt_total_tokens) * 100, 1) if prompt_total_tokens > 0 else 0.0
    # Fun comparisons: ~4 chars/token, average novel ~85,000 words (~115k tokens)
    novels_equivalent = round(total_output_tokens / 115000.0, 1) if total_output_tokens else 0.0
    thinking_words = int(total_thinking_chars / 5.5)

    # Top projects list
    total_ws_steps = sum(ws_steps.values()) or 1
    top_projects = [
        {
            "name": name,
            "steps": steps,
            "conversations": ws_convs[name],
            "share_pct": round(steps / total_ws_steps * 100, 1),
        }
        for name, steps in ws_steps.most_common(10)
    ]

    # Top tools & models
    top_tools = [{"name": k, "count": v} for k, v in tool_calls.most_common(10)]
    top_models = [{"name": k, "count": v} for k, v in model_calls.most_common(8)]

    # Top signature words (merge high-signal words)
    top_words = [{"word": w, "count": cnt} for w, cnt in word_freq.most_common(14)]
    prompt_total_lang = (tr_prompts + en_prompts) or 1

    # Detect display handle
    display_user = username or os.environ.get("USERNAME") or os.environ.get("USER") or "Explorer"

    stats = {
        "meta": {
            "version": VERSION,
            "year": year,
            "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "timezone": str(local_tz()),
            "username": display_user,
            "is_demo": False,
            "transcript_coverage": {
                "parsed": transcript_count,
                "total": len(year_convs),
            },
        },
        "overview": {
            "total_conversations": len(year_convs),
            "root_conversations": len(root_convs),
            "subagent_runs": len(subagent_convs),
            "total_steps": total_steps,
            "avg_steps_per_conv": round(total_steps / max(len(root_convs), 1), 1),
            "unique_projects": len(ws_steps),
            "active_days": len(active_dates),
            "md_artifacts": md_artifacts,
            "img_artifacts": img_artifacts,
            "total_prompts": total_user_prompts,
            "avg_prompt_chars": round(total_user_chars / max(total_user_prompts, 1)),
        },
        "tokens": {
            "input_tokens": total_input_tokens,
            "cache_read_tokens": total_cache_tokens,
            "output_tokens": total_output_tokens,
            "total_tokens": total_tokens,
            "cache_hit_rate": cache_hit_rate,
            "novels_equivalent": novels_equivalent,
            "thinking_words": thinking_words,
        },
        "projects": {
            "top": top_projects,
            "total_count": len(ws_steps),
        },
        "temporal": {
            "monthly_convs": monthly_convs,
            "monthly_steps": monthly_steps,
            "hourly_steps": hourly_steps,
            "weekday_steps": weekday_steps,
            "daily_heatmap": dict(daily_steps),
            "busiest_day": {"date": busiest_day_str, "steps": busiest_day_steps},
            "busiest_month": {
                "month": busiest_month_idx + 1,
                "steps": monthly_steps[busiest_month_idx],
                "conversations": monthly_convs[busiest_month_idx],
            },
            "peak_hour": peak_hour,
            "busiest_weekday": busiest_weekday,
            "longest_streak": {
                "days": longest_streak,
                "start": best_streak_start,
                "end": best_streak_end,
            },
        },
        "arsenal": {
            "top_tools": top_tools,
            "total_tool_calls": sum(tool_calls.values()),
            "commands_run": tool_calls.get("run_command", 0),
            "files_read": tool_calls.get("read_file", 0),
            "files_edited": tool_calls.get("edit_file", 0),
            "files_written": tool_calls.get("write_file", 0),
            "mcp_calls": tool_calls.get("call_mcp_tool", 0),
            "web_searches": tool_calls.get("search_web", 0),
            "mcp_servers": mcp_servers,
            "subagent_breakdown": [{"name": k, "count": v} for k, v in subagent_types.most_common(8)],
        },
        "models": {
            "top": top_models,
            "total_turns": sum(model_calls.values()),
        },
        "voice": {
            "tr_prompts": tr_prompts,
            "en_prompts": en_prompts,
            "tr_pct": round(tr_prompts / prompt_total_lang * 100, 1),
            "en_pct": round(en_prompts / prompt_total_lang * 100, 1),
            "polite_pct": round(polite_hits / max(total_user_prompts, 1) * 100, 1),
            "energy_pct": round(energy_hits / max(total_user_prompts, 1) * 100, 1),
            "exclamations": exclamation_count,
            "questions": question_count,
            "top_words": top_words,
        },
        "highlights": {
            "boss_fight": {
                "title": boss_fight["title"][:80],
                "workspace": boss_fight["workspace"] or "Freeform",
                "steps": boss_fight["steps"],
                "date": boss_fight["modified_at"].strftime("%Y-%m-%d"),
            },
            "longest_marathon": longest_marathon,
            "first_mission": {
                "title": first_mission["title"][:80],
                "workspace": first_mission["workspace"] or "Freeform",
                "date": first_mission["modified_at"].strftime("%Y-%m-%d"),
            },
            "latest_mission": {
                "title": latest_mission["title"][:80],
                "workspace": latest_mission["workspace"] or "Freeform",
                "date": latest_mission["modified_at"].strftime("%Y-%m-%d"),
            },
            "memorable": memorable_missions,
        },
    }

    stats["archetype"] = compute_archetype(stats)
    return stats


def build_demo_stats(year: int = 2026) -> dict:
    """Rich synthetic sample dataset for --demo & GitHub Pages preview."""
    demo_heatmap = {}
    start_day = dt.date(year, 1, 1)
    for offset in range(358):
        d = start_day + dt.timedelta(days=offset)
        # Deterministic realistic coding cadence with sprints
        seed = (offset * 37 + d.month * 13) % 100
        if seed > 42:
            intensity = ((offset * 19 + d.day * 7) % 1400) + 120
            if d.month in (3, 4, 11):
                intensity = int(intensity * 1.45)
            demo_heatmap[d.isoformat()] = intensity

    stats = {
        "meta": {
            "version": VERSION,
            "year": year,
            "generated_at": f"{year}-12-28T23:42:00+03:00",
            "timezone": "UTC+03:00",
            "username": "OrbitalDev",
            "is_demo": True,
            "transcript_coverage": {"parsed": 148, "total": 186},
        },
        "overview": {
            "total_conversations": 186,
            "root_conversations": 158,
            "subagent_runs": 28,
            "total_steps": 54820,
            "avg_steps_per_conv": 347.0,
            "unique_projects": 19,
            "active_days": 142,
            "md_artifacts": 312,
            "img_artifacts": 428,
            "total_prompts": 1190,
            "avg_prompt_chars": 164,
        },
        "tokens": {
            "input_tokens": 118_400_000,
            "cache_read_tokens": 962_100_000,
            "output_tokens": 6_840_000,
            "total_tokens": 1_087_340_000,
            "cache_hit_rate": 89.0,
            "novels_equivalent": 59.5,
            "thinking_words": 482_000,
        },
        "projects": {
            "total_count": 19,
            "top": [
                {"name": "orbital-studio", "steps": 14820, "conversations": 36, "share_pct": 29.4},
                {"name": "pulse-commerce", "steps": 9410, "conversations": 24, "share_pct": 18.7},
                {"name": "nebula-cli", "steps": 7120, "conversations": 19, "share_pct": 14.1},
                {"name": "synth-engine", "steps": 5840, "conversations": 14, "share_pct": 11.6},
                {"name": "atlas-docs", "steps": 4210, "conversations": 12, "share_pct": 8.4},
                {"name": "drift-shaders", "steps": 3180, "conversations": 9, "share_pct": 6.3},
                {"name": "vector-vault", "steps": 2490, "conversations": 8, "share_pct": 4.9},
                {"name": "prompt-bench", "steps": 1920, "conversations": 6, "share_pct": 3.8},
            ],
        },
        "temporal": {
            "monthly_convs": [14, 11, 18, 21, 12, 9, 8, 13, 17, 19, 29, 15],
            "monthly_steps": [4100, 3200, 5600, 6800, 3400, 2100, 1900, 3900, 5100, 5900, 8420, 4400],
            "hourly_steps": [3420, 2810, 1920, 940, 380, 190, 210, 450, 980, 1640, 2290, 2610, 2180, 2490, 3120, 3580, 3210, 2740, 2390, 2860, 3410, 4120, 4690, 4210],
            "weekday_steps": [7420, 8610, 8140, 9280, 7890, 6920, 6560],
            "daily_heatmap": demo_heatmap,
            "busiest_day": {"date": f"{year}-11-14", "steps": 2140},
            "busiest_month": {"month": 11, "steps": 8420, "conversations": 29},
            "peak_hour": 22,
            "busiest_weekday": 3,
            "longest_streak": {"days": 19, "start": f"{year}-10-28", "end": f"{year}-11-15"},
        },
        "arsenal": {
            "top_tools": [
                {"name": "run_command", "count": 3420},
                {"name": "read_file", "count": 2690},
                {"name": "edit_file", "count": 1840},
                {"name": "write_file", "count": 920},
                {"name": "call_mcp_tool", "count": 380},
                {"name": "manage_task", "count": 290},
                {"name": "search_web", "count": 175},
                {"name": "browser", "count": 64},
            ],
            "total_tool_calls": 9779,
            "commands_run": 3420,
            "files_read": 2690,
            "files_edited": 1840,
            "files_written": 920,
            "mcp_calls": 380,
            "web_searches": 175,
            "mcp_servers": ["cloudflare", "supabase_mcp", "netlify", "notion-mcp-server", "github"],
            "subagent_breakdown": [
                {"name": "image-generator", "count": 19},
                {"name": "browser", "count": 9},
            ],
        },
        "models": {
            "total_turns": 2980,
            "top": [
                {"name": "Gemini 4 Hydrogen", "count": 1520},
                {"name": "Gemini 4 Neon", "count": 780},
                {"name": "Gemini Flash Worker", "count": 340},
                {"name": "Gemini Pro Orchestrator", "count": 210},
                {"name": "Claude Sonnet 5.5", "count": 130},
            ],
        },
        "voice": {
            "tr_prompts": 738,
            "en_prompts": 452,
            "tr_pct": 62.0,
            "en_pct": 38.0,
            "polite_pct": 24.5,
            "energy_pct": 31.2,
            "exclamations": 412,
            "questions": 286,
            "top_words": [
                {"word": "reyiz", "count": 84},
                {"word": "deploy", "count": 71},
                {"word": "tasarım", "count": 63},
                {"word": "api", "count": 58},
                {"word": "hızlı", "count": 51},
                {"word": "minimal", "count": 46},
                {"word": "bug", "count": 44},
                {"word": "efsane", "count": 39},
                {"word": "test", "count": 37},
                {"word": "component", "count": 34},
            ],
        },
        "highlights": {
            "boss_fight": {
                "title": "Zero-Downtime Edge Migration & Real-Time Canvas Engine",
                "workspace": "orbital-studio",
                "steps": 1940,
                "date": f"{year}-11-14",
            },
            "longest_marathon": {
                "title": "Realtime Shader Pipeline Refactor",
                "workspace": "drift-shaders",
                "minutes": 342,
                "steps": 1410,
                "date": f"{year}-04-19",
            },
            "first_mission": {
                "title": "Bootstrapping Orbital Architecture",
                "workspace": "orbital-studio",
                "date": f"{year}-01-04",
            },
            "latest_mission": {
                "title": "2026 AntiGravity Recap Launch",
                "workspace": "antigravity-recap",
                "date": f"{year}-12-28",
            },
            "memorable": [
                {"title": "Zero-Downtime Edge Migration & Real-Time Canvas Engine", "workspace": "orbital-studio", "steps": 1940, "date": f"{year}-11-14"},
                {"title": "Autonomous Checkout Flow & Stripe Webhooks", "workspace": "pulse-commerce", "steps": 1520, "date": f"{year}-03-22"},
                {"title": "Realtime Shader Pipeline Refactor", "workspace": "drift-shaders", "steps": 1410, "date": f"{year}-04-19"},
                {"title": "Cross-Platform CLI Telemetry Engine", "workspace": "nebula-cli", "steps": 1180, "date": f"{year}-10-08"},
            ],
        },
    }
    stats["archetype"] = compute_archetype(stats)
    return stats


def render_html(
    template_path: Path,
    stats: dict,
    default_lang: str = "tr",
    music_data_uri: str | None = None,
    default_theme: str = "liquid",
) -> str:
    tpl = template_path.read_text(encoding="utf-8")
    # Escape </script> safely inside embedded JSON
    payload = json.dumps(stats, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("__RECAP_DATA_JSON__", payload)
    html = html.replace("__DEFAULT_LANG__", json.dumps(default_lang))
    html = html.replace("__MUSIC_DATA_URI__", json.dumps(music_data_uri or ""))
    html = html.replace("__DEFAULT_THEME__", json.dumps(default_theme))
    return html


def load_music_data_uri(music_path: Path | None) -> str | None:
    if not music_path:
        return None
    p = music_path.expanduser()
    if not p.exists():
        raise FileNotFoundError(f"Music file not found: {p}")
    mime, _ = mimetypes.guess_type(str(p))
    if not mime:
        mime = "audio/mpeg"
    encoded = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def print_terminal_summary(stats: dict, lang: str, out_html: Path):
    ov = stats["overview"]
    tk = stats["tokens"]
    tp = stats["temporal"]
    top_proj = stats["projects"]["top"][0]["name"] if stats["projects"]["top"] else "-"

    def fmt_num(n: int) -> str:
        if n >= 1_000_000_000:
            return f"{n / 1_000_000_000:.2f}B"
        if n >= 1_000_000:
            return f"{n / 1_000_000:.1f}M"
        if n >= 1_000:
            return f"{n / 1_000:.1f}K"
        return str(n)

    bar = "=" * 62
    print(f"\n{bar}")
    if lang == "tr":
        print(f"  ANTIGRAVITY RECAP {stats['meta']['year']}  //  {stats['meta']['username']}")
        print(bar)
        print(f"  Sohbetler          : {ov['total_conversations']:,} ({ov['root_conversations']} ana + {ov['subagent_runs']} subagent)")
        print(f"  Toplam Ajan Adimi  : {ov['total_steps']:,}")
        print(f"  Islenen Token      : {fmt_num(tk['total_tokens'])} (Cache Verimi: %{tk['cache_hit_rate']})")
        print(f"  Zirve Proje        : {top_proj} ({ov['unique_projects']} benzersiz proje)")
        print(f"  En Aktif Saat      : {tp['peak_hour']:02d}:00  |  En Uzun Seri: {tp['longest_streak']['days']} gun")
        print(f"  Arketip            : {stats['archetype']['code'].replace('_', ' ').upper()}")
        print(bar)
        print(f"  Olusturulan Rapor  : {out_html}")
    else:
        print(f"  ANTIGRAVITY RECAP {stats['meta']['year']}  //  {stats['meta']['username']}")
        print(bar)
        print(f"  Conversations      : {ov['total_conversations']:,} ({ov['root_conversations']} main + {ov['subagent_runs']} subagents)")
        print(f"  Total Agent Steps  : {ov['total_steps']:,}")
        print(f"  Tokens Processed   : {fmt_num(tk['total_tokens'])} (Cache Efficiency: {tk['cache_hit_rate']}%)")
        print(f"  Top Project        : {top_proj} ({ov['unique_projects']} unique projects)")
        print(f"  Peak Coding Hour   : {tp['peak_hour']:02d}:00  |  Longest Streak: {tp['longest_streak']['days']} days")
        print(f"  Archetype          : {stats['archetype']['code'].replace('_', ' ').upper()}")
        print(bar)
        print(f"  Generated Report   : {out_html}")
    print(f"{bar}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate your local, bilingual (EN/TR) AntiGravity Year in Review."
    )
    parser.add_argument("--year", type=int, default=2026, help="Target year (default: 2026)")
    parser.add_argument("--lang", choices=["tr", "en"], default="tr", help="Initial UI language (default: tr)")
    parser.add_argument("--theme", choices=["liquid", "thermal"], default="liquid", help="Initial visual theme: liquid (Apple Liquid Glass) or thermal (Spotify Topographic)")
    parser.add_argument("--data-dir", type=Path, default=None, help="Path to ~/.gemini/antigravity")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (default: ./output)")
    parser.add_argument("--name", type=str, default=None, help="Display name/handle on your recap")
    parser.add_argument("--music", type=Path, default=None, help="Custom local MP3/WAV/OGG track (defaults to bundled running_toward_the_sun.mp3)")
    parser.add_argument("--no-music", action="store_true", help="Disable bundled default soundtrack (use built-in ambient synth instead)")
    parser.add_argument("--demo", action="store_true", help="Generate with demo data instead of local history")
    parser.add_argument("--no-open", action="store_true", help="Do not automatically open the HTML in browser")
    parser.add_argument("--build-docs", action="store_true", help="Also build docs/index.html with demo data for GitHub Pages")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    template_path = repo_root / "template" / "recap_template.html"
    if not template_path.exists():
        print(f"[ERROR] Missing template file: {template_path}", file=sys.stderr)
        sys.exit(1)

    if args.demo:
        stats = build_demo_stats(args.year)
        if args.name:
            stats["meta"]["username"] = args.name
    else:
        data_dir = args.data_dir.expanduser() if args.data_dir else default_antigravity_dir()
        stats = analyze_antigravity(data_dir, args.year, username=args.name)

    out_dir = args.out_dir if args.out_dir else (repo_root / "output")
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"recap-{args.year}.json"
    html_path = out_dir / f"recap-{args.year}.html"

    default_track = repo_root / "docs" / "running_toward_the_sun.mp3"
    if args.no_music:
        music_uri = None
    elif args.music:
        music_uri = load_music_data_uri(args.music)
    elif default_track.exists():
        music_uri = load_music_data_uri(default_track)
    else:
        music_uri = None

    json_path.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    html_content = render_html(
        template_path,
        stats,
        default_lang=args.lang,
        music_data_uri=music_uri,
        default_theme=args.theme,
    )
    html_path.write_text(html_content, encoding="utf-8")

    if args.build_docs:
        docs_dir = repo_root / "docs"
        docs_dir.mkdir(parents=True, exist_ok=True)
        demo_stats = build_demo_stats(args.year)
        docs_music = "./running_toward_the_sun.mp3" if default_track.exists() else ""
        docs_html = render_html(
            template_path,
            demo_stats,
            default_lang="en",
            music_data_uri=docs_music,
            default_theme="liquid",
        )
        (docs_dir / "index.html").write_text(docs_html, encoding="utf-8")
        print(f"  Built GitHub Pages demo -> {docs_dir / 'index.html'}")

    print_terminal_summary(stats, args.lang, html_path)

    if not args.no_open:
        try:
            webbrowser.open(html_path.resolve().as_uri())
        except Exception:
            pass


if __name__ == "__main__":
    main()
