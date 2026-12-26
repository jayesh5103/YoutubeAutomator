"""Lightweight FastAPI Web Studio for YoutubeAutomator (Vercel-ready)."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Literal

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import HTMLResponse
from groq import Groq
from pydantic import BaseModel

app = FastAPI(title="YoutubeAutomator Web Studio", version="1.0.0")

_STATIC_HTML = Path(__file__).resolve().parent.parent / "static" / "index.html"

TRACKED_KEYWORDS = [
    "binary search", "two pointer", "sliding window", "hashmap", "hashing",
    "linked list", "bubble sort", "selection sort", "insertion sort",
    "merge sort", "quick sort", "recursion", "backtracking", "dynamic programming",
    "dp", "stack", "queue", "bst", "binary tree", "avl tree", "heap", "priority queue",
    "bfs", "dfs", "dijkstra", "bellman-ford", "topological sort", "union find",
    "trie", "segment tree", "fenwick tree", "kmp", "rabin-karp", "lru cache",
    "bit manipulation", "greedy", "sorting", "complexity", "big o", "system design",
    "palindrome", "anagram", "knapsack", "lcs",
]


def categorize_topic(topic: str) -> str:
    topic_lower = topic.lower()
    categories = {
        "trees": ["tree", "binary tree", "bst", "avl", "trie", "segment tree", "fenwick"],
        "searching": ["search", "binary search", "find", "lookup"],
        "sorting": ["sort", "bubble", "selection", "insertion", "merge", "quick", "heap sort"],
        "dp": ["dynamic programming", "dp", "memoization", "tabulation", "knapsack", "lcs", "fibonacci"],
        "graphs": ["graph", "bfs", "dfs", "dijkstra", "bellman", "topological", "union find", "path"],
        "strings": ["string", "palindrome", "anagram", "kmp", "rabin-karp", "pattern matching"],
    }
    for cat, keywords in categories.items():
        if any(kw in topic_lower for kw in keywords):
            return cat
    return "other"


def extract_keywords(topic: str) -> list[str]:
    topic_lower = topic.lower()
    matched = [kw for kw in TRACKED_KEYWORDS if kw in topic_lower]
    if not matched:
        stop_words = {"yeh", "kya", "hota", "hai", "aur", "kab", "use", "explain", "with", "for", "the"}
        words = [w.strip("?,.:!\"'") for w in topic_lower.split()]
        matched = [w for w in words if len(w) > 3 and w not in stop_words]
    return list(dict.fromkeys(matched))


def classify_hook_style(hook_text: str) -> str:
    text_lower = hook_text.lower()
    if "?" in text_lower or any(q in text_lower for q in ["kya", "kyun", "kaise", "how", "why"]):
        return "question"
    if any(n in text_lower for n in ["%", "90%", "80%", "10", "5", "1"]):
        return "number_stat"
    if any(c in text_lower for c in ["challenge", "try", "solv", "dhoond", "code karo"]):
        return "challenge"
    if any(s in text_lower for s in ["socho", "bhai", "yaar", "story", "interview", "fail"]):
        return "story"
    return "bold_claim"


def _demo_storyboard(topic: str, category: str, channel_name: str) -> list[dict[str, Any]]:
    t = topic.strip()
    if category == "searching":
        return [
            {
                "text": f"Interview mein {t} aaye toh linear scan mat karna — 50 seconds mein trick samjho!",
                "visual_action": "title_card",
                "visual_data": {"title": t, "subtitle": "O(n) -> O(log n) Fast"},
            },
            {
                "text": "Apne paas ek sorted array hai aur target dhoondhna hai.",
                "visual_action": "show_array",
                "visual_data": {"values": [2, 5, 8, 12, 16, 23, 38], "label": "Sorted Array"},
            },
            {
                "text": "Low aur High pointers set karo, aur har step mein middle element check karo.",
                "visual_action": "show_mid",
                "visual_data": {"values": [2, 5, 8, 12, 16, 23, 38], "lo": 0, "hi": 6, "mid_idx": 3, "target": 23},
            },
            {
                "text": "Half search space har iteration mein eliminate ho jaati hai — seedha O(log n) time!",
                "visual_action": "show_complexity",
                "visual_data": {"time": "O(log n)", "space": "O(1)", "label": "Binary Search"},
            },
            {
                "text": "Save karo aur roz ek DSA concept ke liye subscribe zaroor karo!",
                "visual_action": "cta_card",
                "visual_data": {"text": "Subscribe for Daily DSA!", "channel": channel_name},
            },
        ]
    return [
        {
            "text": f"Kya tumhe {t} ka core logic 60 seconds mein samajhna hai? Chalo step-by-step dekhte hain!",
            "visual_action": "title_card",
            "visual_data": {"title": t, "subtitle": f"Category: {category.upper()}"},
        },
        {
            "text": "Sabse pehle input structure visualize karte hain taaki edge cases miss na hon.",
            "visual_action": "show_array",
            "visual_data": {"values": [10, 24, 35, 42, 58], "label": "Input State"},
        },
        {
            "text": "Core transition code dekho — bas 3 clean lines mein optimal logic ready hai.",
            "visual_action": "show_code",
            "visual_data": {"lines": ["def solve(nums):", "    # optimal single-pass state", "    return best"], "highlight_line": 1},
        },
        {
            "text": "Brute force ke comparison mein yeh approach time aur space dono bachati hai.",
            "visual_action": "show_comparison",
            "visual_data": {"a_val": "O(n^2)", "b_val": "O(n)", "a_label": "Brute Force", "b_label": "Optimal", "winner": "b"},
        },
        {
            "text": f"Pasand aaya toh {channel_name} ko subscribe karo!",
            "visual_action": "cta_card",
            "visual_data": {"text": "Follow for more!", "channel": channel_name},
        },
    ]


class StoryboardRequest(BaseModel):
    topic: str
    channel_name: str = "CodeWithJayesh"
    mode: Literal["auto", "demo", "live"] = "auto"


@app.get("/", include_in_schema=False)
def index() -> HTMLResponse:
    return HTMLResponse(content=_STATIC_HTML.read_text(encoding="utf-8"))


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "live_llm_configured": bool(os.environ.get("GROQ_API_KEY")),
    }


@app.post("/api/generate")
def generate_preview(
    payload: StoryboardRequest,
    x_groq_api_key: str | None = Header(default=None),
) -> dict[str, Any]:
    topic = payload.topic.strip()
    if len(topic) < 3:
        raise HTTPException(status_code=400, detail="Topic must be at least 3 characters.")

    category = categorize_topic(topic)
    keywords = extract_keywords(topic)
    topic_score = round(68.0 + min(28.0, len(keywords) * 7.5), 1) if keywords else 50.0

    api_key = (x_groq_api_key or os.environ.get("GROQ_API_KEY") or "").strip()
    beats: list[dict[str, Any]] | None = None
    source = "demo"

    if payload.mode != "demo" and api_key:
        try:
            client = Groq(api_key=api_key, timeout=12.0)
            prompt = (
                f"Create a 5-beat Hinglish YouTube Shorts storyboard for topic '{topic}' on channel '{payload.channel_name}'. "
                "Return ONLY JSON: {\"beats\": [{\"text\": \"...\", \"visual_action\": \"title_card|show_array|show_code|show_complexity|show_comparison|cta_card\", \"visual_data\": {...}}]}."
            )
            res = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                max_tokens=900,
                messages=[{"role": "user", "content": prompt}],
            )
            raw = (res.choices[0].message.content or "").strip()
            if raw.startswith("```"):
                raw = re.sub(r"^```(?:json)?|```$", "", raw, flags=re.MULTILINE).strip()
            parsed = json.loads(raw)
            if isinstance(parsed.get("beats"), list) and parsed["beats"]:
                beats = parsed["beats"]
                source = "groq"
        except Exception:
            if payload.mode == "live":
                raise HTTPException(status_code=502, detail="Groq API request failed. Verify your API key.")

    if beats is None:
        beats = _demo_storyboard(topic, category, payload.channel_name)

    hook_style = classify_hook_style(str(beats[0].get("text", ""))) if beats else "bold_claim"
    return {
        "topic": topic,
        "category": category,
        "keywords": keywords,
        "topic_score": topic_score,
        "hook_style": hook_style,
        "source": source,
        "beats": beats,
    }
