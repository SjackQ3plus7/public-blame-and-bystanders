"""Two-person opening, bystander responses, and scene-local paired draws."""

from functools import cache, partial
import json
from pathlib import Path
import sys
from types import FunctionType

ROOT = Path(__file__).resolve().parent
SIM = ROOT.parent / "阶段一-反复互动" / "sim"
sys.path.insert(0, str(SIM))
import model

SEED, N = 720281, 1024
ROUTES = ("fixed", "tree", "pool")
RULES = ("text", "talk", "quiet")
plan = model.make_plan


def config(**changes):
    c = json.loads((SIM / "example.json").read_text(encoding="utf-8-sig"))
    c.update(scenes=N, rounds=10, founders_until=0, seed_until=8,
             lifetime=16, replies_until=None)
    c.update(changes)
    return c


def response(probs, u, hit, rule):
    raw = model.choose(probs, u)
    if hit and rule != "text":
        upper = probs[0] + probs[1] if rule == "talk" else probs[0]
        if upper-.15 <= u < upper:
            return raw, "R"
    return raw, raw


def _play(c, plan, route, scope, rule, *, display):
    if scope not in ("P", "G") or rule not in RULES:
        raise ValueError((scope, rule))
    posts = {m["id"]: m for m in model.opening()}
    if scope == "G":
        posts["s2"].update(target_kind="group", target="A")
    events = {}
    for v in plan["visits"]:
        reader, profile = v["reader"], v["fresh"]
        show = display(c, plan, v, route, posts.values())
        show["visible_authors"] = list(show["visible_authors"])
        parent = posts.get(show["read_id"])
        e = dict(t=v["t"], round=v["round"], reader=reader, profile=profile,
                 draws=v["draws"].copy(), **show, read_author=parent["author"] if parent else None,
                 hit=False, raw=None, action=None, created_id=None)
        if show["status"] == "read":
            e["hit"] = parent["action"] == "R" and (
                (parent["target_kind"] == "person" and parent["target"] == reader) or
                (parent["target_kind"] == "group" and parent["target"] == plan["people"][reader]))
            probs = c["profiles"][profile][parent["action"]]
            e["raw"], e["action"] = response(probs, e["draws"]["action"], e["hit"], rule)
            if e["action"] != "I":
                m = model.reply(c, plan["people"], e, parent)
                e["created_id"] = m["id"]
                posts[m["id"]] = m
        events[e["t"]] = e
    return events, posts


def play(c, plan, route, scope, rule):
    return _play(c, plan, route, scope, rule, display=model.display)


def scene_player():
    """Create one private rank/expand cache. Discard this callable after the scene."""
    local = dict(vars(model), unit=cache(model.unit))
    local["expanded_path"] = FunctionType(model.expanded_path.__code__, local.copy())
    display = FunctionType(model.display.__code__, local)
    return partial(_play, display=display)
