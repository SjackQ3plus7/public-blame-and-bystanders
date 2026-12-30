"""Synthetic paired trajectories. No I/O and no mutable random stream."""

import hashlib
import json


ROUTES = ("fixed", "rewired", "tree", "pool")
MODES = ("stable", "redraw")
FOUNDERS = ("A0", "B0")


def unit(*key):
    """Reproducible 53-bit draw addressed by its purpose and coordinates."""
    data = json.dumps(key, separators=(",", ":")).encode("ascii")
    bits = int.from_bytes(hashlib.blake2b(data, digest_size=8).digest(), "big")
    return (bits >> 11) / (1 << 53)


def population(c):
    return {f"{g}{i}": g for g in "AB" for i in range(c["per_group"])}


def network(c, people, seed, scene, cycle):
    """Randomize labels on a regular directed graph, preserving in/out degrees."""
    groups = {}
    for g in "AB":
        groups[g] = sorted((p for p in people if people[p] == g),
                           key=lambda p: unit(seed, scene, "network", cycle, p))
    n = c["per_group"]
    graph = {}
    for g, other in [("A", "B"), ("B", "A")]:
        for i, p in enumerate(groups[g]):
            same = [groups[g][(i + j + 1) % n] for j in range(c["same"])]
            cross = [groups[other][(i + j) % n] for j in range(c["cross"])]
            graph[p] = sorted(same + cross)
    return graph


def make_plan(c, seed, scene):
    people = population(c)
    names = sorted(c["profiles"])
    stable, visits = {}, []
    for cycle in range(1, c["rounds"] + 1):
        order = sorted(people, key=lambda p: unit(seed, scene, "arrival", cycle, p))
        graph = network(c, people, seed, scene, cycle)
        if cycle == 1:
            fixed = graph
        for reader in order:
            t = len(visits) + 1
            key = (seed, scene, t, reader)
            draws = {purpose: unit(*key, purpose) for purpose in ("profile", "action", "scope")}
            fresh = names[int(draws["profile"] * len(names))]
            # Couple the first visit, then only vary whether this draw persists.
            if cycle == 1:
                stable[reader] = fresh
            visits.append(dict(t=t, round=cycle, reader=reader, key=key, draws=draws,
                               fresh=fresh, fixed=fixed[reader], rewired=graph[reader]))
    return dict(people=people, stable=stable, visits=visits)


def opening():
    return [
        dict(id="s1", t=0, author="A0", source="seed", parent=None, action="R",
             target_kind="person", target="B0"),
        dict(id="s2", t=0, author="B0", source="seed", parent="s1", action="R",
             target_kind="person", target="A0"),
    ]


def allowed(cutoff, t):
    return cutoff is None or t <= cutoff


def expanded_path(messages, key, probability):
    # A hidden/expired parent leaves a structural placeholder. Its text stays hidden.
    reachable, expanded = set(), []
    parents = {m["parent"] for m in messages}
    for m in messages:
        if m["parent"] is None or m["parent"] in reachable:
            if m["id"] in parents and unit(*key, "expand", m["id"]) < probability:
                reachable.add(m["id"])
                expanded.append(m["id"])
    return expanded


def display(c, plan, visit, route, messages):
    t, reader, key = visit["t"], visit["reader"], visit["key"]
    visible = visit[route] if route in ("fixed", "rewired") else [
        p for p in plan["people"] if p != reader]
    expanded = expanded_path(messages, key, c["expand"]) if route == "tree" else None

    def rank(item):
        return unit(*key, "rank", item)

    eligible = []
    for m in messages:
        if m["author"] not in visible or t - m["t"] > c["lifetime"]:
            continue
        cutoff = c["seed_until"] if m["source"] == "seed" else c["replies_until"]
        if not allowed(cutoff, t):
            continue
        if route == "tree" and m["parent"] is not None and m["parent"] not in expanded:
            continue
        eligible.append(m["id"])
    eligible.sort(key=rank)
    slots = ["topic"] if route == "tree" and eligible else eligible
    entries = sorted(slots + [f"n{i}" for i in range(c["noise"])], key=rank)
    if not entries:
        status, read_id = "empty", None
    elif entries[0].startswith("n"):
        status, read_id = "unrelated", None
    else:
        status, read_id = "read", eligible[0]
        if reader in FOUNDERS and not allowed(c["founders_until"], t):
            status = "read_only"
    return dict(visible_authors=visible, expanded=expanded, eligible=eligible,
                entries=entries, status=status, read_id=read_id)


def choose(probs, u):
    if u < probs[0]:
        return "I"
    return "C" if u < probs[0] + probs[1] else "R"


def reply(c, people, event, parent):
    kind = target = None
    if event["action"] == "R":
        if event["draws"]["scope"] < c["group_probability"]:
            kind, target = "group", people[parent["author"]]
        else:
            kind, target = "person", parent["author"]
    return dict(id=f"m{event['t']}", t=event["t"], author=event["reader"],
                source="reply", parent=parent["id"], action=event["action"],
                target_kind=kind, target=target)


def simulate(c, plan, route, mode):
    events = []
    by_id = {m["id"]: m for m in opening()}
    for v in plan["visits"]:
        reader = v["reader"]
        profile = plan["stable"][reader] if mode == "stable" else v["fresh"]
        show = display(c, plan, v, route, by_id.values())
        parent = by_id.get(show["read_id"])
        event = dict(t=v["t"], round=v["round"], reader=reader,
                     draws=v["draws"], profile=profile, **show,
                     read_author=parent["author"] if parent else None,
                     action=None, created_id=None)
        if show["status"] == "read":
            # Only the current content enters the action rule.
            probs = c["profiles"][profile][parent["action"]]
            event["action"] = choose(probs, v["draws"]["action"])
            if event["action"] != "I":
                new = reply(c, plan["people"], event, parent)
                event["created_id"] = new["id"]
                by_id[new["id"]] = new
        events.append(event)
    return events, list(by_id.values())
