"""
Nature Guru Creations — 12-month studio universe generator.
Single source of truth for graph, relational seed, and memory patterns.
"""

from __future__ import annotations

import random
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

random.seed(42)

STUDIO_NAME = "Nature Guru Creations"
ANCHOR = datetime(2026, 6, 28, 12, 0, tzinfo=timezone.utc)
YEAR_START = ANCHOR - timedelta(days=365)

CLIENTS = [
    ("client_studio_pictures", "Studio Pictures"),
    ("client_streamvault", "StreamVault Media"),
    ("client_aurora", "Aurora Films"),
    ("client_titan", "Titan Games"),
    ("client_orion", "Orion Streaming"),
    ("client_monsoon", "Monsoon Pictures"),
]

PROJECTS = [
    {
        "id": "project_film_x",
        "name": "Film X — Hero Sequence",
        "client_id": "client_studio_pictures",
        "client_name": "Studio Pictures",
        "status": "active",
        "deadline": "2026-07-02",
        "risk_level": "high",
        "started": YEAR_START + timedelta(days=180),
        "shots": [101, 102, 105, 108, 112, 115, 120],
        "sequence": "Hero Sequence",
    },
    {
        "id": "project_neon_drift",
        "name": "Neon Drift — Car Chase",
        "client_id": "client_streamvault",
        "client_name": "StreamVault Media",
        "status": "active",
        "deadline": "2026-08-15",
        "risk_level": "medium",
        "started": YEAR_START + timedelta(days=90),
        "shots": [201, 205, 210, 215, 220],
        "sequence": "Chase Act 2",
    },
    {
        "id": "project_last_monsoon",
        "name": "The Last Monsoon — Rain FX",
        "client_id": "client_monsoon",
        "client_name": "Monsoon Pictures",
        "status": "completed",
        "deadline": "2025-09-30",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=30),
        "shots": [301, 305, 310, 312],
        "sequence": "Monsoon Finale",
    },
    {
        "id": "project_orion_s2",
        "name": "Orion Series S2 — Episode 3",
        "client_id": "client_orion",
        "client_name": "Orion Streaming",
        "status": "active",
        "deadline": "2026-09-01",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=120),
        "shots": [401, 405, 410, 415, 420, 425],
        "sequence": "Ep3 VFX",
    },
    {
        "id": "project_crimson_peak",
        "name": "Crimson Peak — Dragon Creature",
        "client_id": "client_aurora",
        "client_name": "Aurora Films",
        "status": "completed",
        "deadline": "2025-11-20",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=60),
        "shots": [501, 505, 510, 515],
        "sequence": "Dragon Battle",
    },
    {
        "id": "project_skyline",
        "name": "Skyline Rewind — City Destruction",
        "client_id": "client_studio_pictures",
        "client_name": "Studio Pictures",
        "status": "archived",
        "deadline": "2025-12-15",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=45),
        "shots": [601, 605, 610],
        "sequence": "Destruction Beat",
    },
    {
        "id": "project_echoes_mars",
        "name": "Echoes of Mars — Environment",
        "client_id": "client_aurora",
        "client_name": "Aurora Films",
        "status": "active",
        "deadline": "2026-07-20",
        "risk_level": "high",
        "started": YEAR_START + timedelta(days=200),
        "shots": [701, 705, 710, 715, 720],
        "sequence": "Mars Surface",
    },
    {
        "id": "project_titan_cinematic",
        "name": "Titan Games — Launch Cinematic",
        "client_id": "client_titan",
        "client_name": "Titan Games",
        "status": "on_hold",
        "deadline": "2026-10-01",
        "risk_level": "medium",
        "started": YEAR_START + timedelta(days=250),
        "shots": [801, 805],
        "sequence": "Launch Trailer",
    },
    {
        "id": "project_midnight_express",
        "name": "Midnight Express — Train Sequence",
        "client_id": "client_streamvault",
        "client_name": "StreamVault Media",
        "status": "delivered",
        "deadline": "2026-03-01",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=150),
        "shots": [901, 905, 910, 915],
        "sequence": "Train Roof Fight",
    },
    {
        "id": "project_silent_waters",
        "name": "Silent Waters — Underwater",
        "client_id": "client_monsoon",
        "client_name": "Monsoon Pictures",
        "status": "active",
        "deadline": "2026-08-30",
        "risk_level": "low",
        "started": YEAR_START + timedelta(days=220),
        "shots": [1001, 1005, 1010],
        "sequence": "Deep Dive",
    },
]

ARTISTS = [
    ("artist_a", "Raj Kapoor", "cloth_sim", "offline", 0.0),
    ("artist_b", "Maya Chen", "lighting", "online", 0.4),
    ("artist_c", "Dev Patel", "compositing", "online", 0.6),
    ("artist_d", "Anita Rao", "modeling", "online", 0.7),
    ("artist_e", "Carlos Mendez", "rigging", "online", 0.5),
    ("artist_f", "Yuki Tanaka", "animation", "offline", 0.0),
    ("artist_g", "Sarah O'Brien", "fx", "online", 0.8),
    ("artist_h", "Priya Nair", "grooming", "online", 0.55),
    ("artist_i", "Marcus Webb", "lookdev", "online", 0.65),
    ("artist_j", "Lin Wei", "texturing", "online", 0.75),
    ("artist_k", "Omar Hassan", "lighting", "online", 0.3),
    ("artist_l", "Elena Volkov", "compositing", "online", 0.9),
    ("artist_m", "James Holt", "muscle_sim", "online", 0.45),
    ("artist_n", "Fatima Ali", "cloth_modeling", "online", 0.5),
    ("artist_o", "Tom Berg", "fx", "offline", 0.0),
    ("artist_p", "Sofia Reyes", "animation", "online", 0.6),
    ("artist_q", "Kenji Yamamoto", "hair_sim", "online", 0.7),
    ("artist_r", "Amara Singh", "concept", "online", 0.4),
]

RENDER_NODES = [
    ("node_a", "Render Node A — Bangalore", "power_alert", 8),
    ("node_b", "Render Node B — Bangalore", "healthy", 8),
    ("node_c", "Render Node C — Remote", "healthy", 4),
    ("node_d", "Render Node D — Client VPN", "maintenance", 4),
]

MEMORY_PATTERN_DEFS = [
    ("cloth_clipping", "cape clipping through armor cloth simulation interpenetration collision", "Adjust Houdini collision tolerance +0.02 and run low-res test sim", 0.92, "project_last_monsoon_shot_305"),
    ("lighting_flat", "lighting too flat key light insufficient contrast dull", "Increase key light intensity 15% and add subtle rim light", 0.88, "project_orion_s2_shot_410"),
    ("render_failure", "render failed power fluctuation node crash overnight", "Route render job to secondary GPU node with stable power", 0.95, "project_skyline_shot_605"),
    ("hair_sim", "hair simulation exploding groom instability flickering", "Reduce substeps, increase constraint iterations on groom guide curves", 0.86, "project_crimson_peak_shot_510"),
    ("texture_resolution", "texture resolution too low visible pixelation close-up", "Re-export UDIM tiles at 4K and rebake displacement maps", 0.91, "project_neon_drift_shot_210"),
    ("roto_edge", "roto edge soft matte spill green screen", "Expand matte edge 2px, apply light wrap in comp", 0.84, "project_midnight_express_shot_905"),
    ("fx_density", "fx smoke density too heavy obscures character", "Reduce voxel size multiplier and adjust buoyancy rate", 0.89, "project_echoes_mars_shot_715"),
    ("missing_plates", "missing camera plate client delivery delayed", "Escalate to client producer, assign temp hold comp with slate", 0.79, "project_film_x_shot_108"),
    ("color_grade", "color grade too warm skin tones pushed red", "Apply show LUT v3 and rebalance midtones in ACEScg", 0.87, "project_silent_waters_shot_1005"),
    ("motion_blur", "motion blur stuttering double exposure animation", "Increase shutter angle to 180, verify motion vectors cache", 0.90, "project_neon_drift_shot_220"),
    ("muscle_sim", "muscle simulation jiggle overshoot character run", "Stiffen muscle constraint stiffness by 12%", 0.85, "project_film_x_shot_102"),
    ("lookdev_spec", "lookdev specular too hot blown highlights metal", "Reduce specular intensity and increase roughness on hero shader", 0.88, "project_orion_s2_shot_420"),
    ("cache_version", "wrong cache version loaded downstream outdated alembic", "Invalidate downstream caches and bump version metadata on graph", 0.93, "project_film_x_shot_112"),
    ("comp_edge", "comp edge fringing chromatic aberration plate mismatch", "Apply edge blur 0.5px and match grain from reference plate", 0.86, "project_crimson_peak_shot_505"),
    ("fx_timing", "fx explosion timing off two frames early", "Slide simulation start frame +2 and re-cache", 0.91, "project_skyline_shot_610"),
]

QC_TEMPLATES: dict[str, list[str]] = {
    "cloth_clipping": [
        "Cloth simulation on the hero cape is clipping through the armor in shot {shot}.",
        "Interpenetration on shoulder pad — cloth passes through metal in shot {shot}.",
        "Cape collision needs fix — visible penetration at frame 1087 shot {shot}.",
    ],
    "lighting_flat": [
        "Lighting feels too flat on the hero in shot {shot} — needs more contrast.",
        "Key light not reading — shot {shot} looks dull compared to grade reference.",
        "Shot {shot} — rim light missing, character separates poorly from background.",
    ],
    "render_failure": [
        "Render failed overnight on shot {shot} — node crashed mid-sequence.",
        "Power fluctuation killed render queue for shot {shot}.",
        "Shot {shot} render at 45% — farm node dropped connection.",
    ],
    "hair_sim": [
        "Hair groom unstable on creature shot {shot} — flickering guides.",
        "Shot {shot} — hair simulation exploding at frame 220.",
    ],
    "texture_resolution": [
        "Texture looking soft on close-up in shot {shot} — needs higher res.",
        "Visible pixelation on hero asset in shot {shot}.",
    ],
    "roto_edge": [
        "Roto edge too soft on shot {shot} — green spill visible.",
        "Matte line needs cleanup shot {shot}.",
    ],
    "fx_density": [
        "Smoke too dense in shot {shot} — can't read character.",
        "FX element overpowering plate in shot {shot}.",
    ],
    "missing_plates": [
        "Still waiting on client plate for shot {shot} — blocking comp.",
        "Missing reference photography for shot {shot}.",
    ],
    "color_grade": [
        "Grade too warm on shot {shot} — skin tones off.",
        "Color not matching approved still for shot {shot}.",
    ],
    "motion_blur": [
        "Motion blur stuttering on fast action in shot {shot}.",
        "Double-image on sword swing shot {shot}.",
    ],
    "muscle_sim": [
        "Muscle jiggle excessive on run cycle shot {shot}.",
        "Secondary motion too bouncy shot {shot}.",
    ],
    "lookdev_spec": [
        "Specular blown on metal surface shot {shot}.",
        "Hero shader too glossy in shot {shot}.",
    ],
    "cache_version": [
        "Downstream using stale cache on shot {shot} — rig was updated.",
        "Wrong alembic version in lighting for shot {shot}.",
    ],
    "comp_edge": [
        "Edge fringing visible on composite shot {shot}.",
        "Chromatic aberration on plate merge shot {shot}.",
    ],
    "fx_timing": [
        "Explosion triggers 2 frames early shot {shot}.",
        "FX sync off against animation in shot {shot}.",
    ],
}

NBA_TEMPLATES: dict[str, list[dict]] = {
    "cloth_clipping": [
        {"action": "Adjust Houdini collision tolerance (+0.02) and run low-res test sim", "owner": "Pipeline (automated)", "action_type": "execute_script", "confidence": 0.94},
        {"action": "Reassign sim review to backup cloth artist if primary offline", "owner": "Coordinator", "action_type": "assign", "confidence": 0.82},
    ],
    "lighting_flat": [
        {"action": "Increase key light 15% and add rim — re-render lighting pass", "owner": "Maya Chen", "action_type": "assign", "confidence": 0.87},
    ],
    "render_failure": [
        {"action": "Route render to Render Node B — avoid power alert on Node A", "owner": "IT (automated)", "action_type": "route_render", "confidence": 0.91},
        {"action": "Restart failed frames 1001-1200 from last good checkpoint", "owner": "Pipeline", "action_type": "execute_script", "confidence": 0.88},
    ],
    "default": [
        {"action": "Escalate QC note to VFX supervisor for manual review", "owner": "Supervisor", "action_type": "escalate", "confidence": 0.75},
    ],
}

FILM_X_SLIP_CHAIN = [
    ("client_change_request", "Shot", "shot_105", "Client requested hero armor geometry change", {"change": "Armor plate update"}),
    ("rig_updated", "Asset", "asset_rig", "HeroRig updated v11 → v12", {"from_version": "v11", "to_version": "v12"}),
    ("animation_rework", "Asset", "asset_anim", "Animation rework started — 16 hours logged", {"hours": 16}),
    ("cache_invalidated", "Asset", "asset_cloth", "Cloth sim cache invalidated — shots 105, 108, 112 affected", {"shots": ["105", "108", "112"]}),
    ("lighting_blocked", "Asset", "asset_light", "Lighting blocked pending approved cloth sim", {"blocked_by": "asset_cloth"}),
    ("render_failed", "RenderNode", "node_a", "Render failed on Node A — power fluctuation", {"frames_lost": 200}),
    ("delivery_missed", "Milestone", "milestone_film_x", "Film X delivery missed by 2 days", {"slippage_days": 2}),
]


def _uid() -> str:
    return str(uuid.uuid4())


def build_studio_graph() -> dict[str, list]:
    nodes: list[dict] = []
    edges: list[dict] = []

    for cid, cname in CLIENTS:
        nodes.append({"id": cid, "label": "Client", "name": cname})

    for proj in PROJECTS:
        nodes.append({
            "id": proj["id"],
            "label": "Project",
            "name": proj["name"],
            "status": proj["status"],
            "risk_level": proj["risk_level"],
            "deadline": proj["deadline"],
        })
        edges.append({"source": proj["id"], "target": proj["client_id"], "type": "BILLED_TO"})

        seq_id = f"seq_{proj['id'].replace('project_', '')}"
        nodes.append({"id": seq_id, "label": "Sequence", "name": proj["sequence"]})
        edges.append({"source": proj["id"], "target": seq_id, "type": "HAS_SEQUENCE"})

        for shot_num in proj["shots"]:
            sid = f"shot_{shot_num}"
            status = "in_progress"
            if proj["id"] == "project_film_x" and shot_num in (108, 112):
                status = "blocked"
            elif proj["status"] == "completed":
                status = "approved"
            elif proj["status"] == "archived":
                status = "delivered"
            nodes.append({
                "id": sid,
                "label": "Shot",
                "name": f"Shot {shot_num}",
                "status": status,
                "project_id": proj["id"],
                "frame_range": f"{1000 + shot_num}-{1100 + shot_num}",
            })
            edges.append({"source": seq_id, "target": sid, "type": "CONTAINS_SHOT"})

    # Film X detailed pipeline (demo chain)
    film_assets = [
        ("asset_rig", "HeroRig_v12", "rigging", "artist_e"),
        ("asset_anim", "HeroAnim_v8", "animation", "artist_f"),
        ("asset_cloth", "CapeClothSim_v3", "cloth_sim", "artist_a"),
        ("asset_light", "Lighting_Key_v2", "lighting", "artist_b"),
        ("asset_comp", "Comp_Final_v1", "compositing", "artist_c"),
    ]
    for aid, name, dept, artist in film_assets:
        nodes.append({"id": aid, "label": "Asset", "name": name, "department": dept})
    chain = ["shot_105", "asset_rig", "asset_anim", "asset_cloth", "asset_light", "asset_comp"]
    edges.append({"source": "shot_105", "target": "asset_rig", "type": "USES_ASSET"})
    for i in range(1, len(chain) - 1):
        etype = "DEPENDS_ON" if i == 1 else "PASSES_CACHE_TO"
        edges.append({"source": chain[i], "target": chain[i + 1], "type": etype})
    for aid, _, _, artist in film_assets:
        edges.append({"source": aid, "target": artist, "type": "ASSIGNED_TO"})

    nodes.append({"id": "milestone_film_x", "label": "Milestone", "name": "Film X Client Delivery", "due_in_hours": 48})
    edges.append({"source": "shot_105", "target": "milestone_film_x", "type": "IMPACTS_DELIVERY"})

    for shot_num in (108, 112):
        edges.append({"source": f"shot_{shot_num}", "target": "asset_cloth", "type": "BLOCKED_BY"})

    for aid, aname, dept, status, capacity in ARTISTS:
        nodes.append({
            "id": aid,
            "label": "Artist",
            "name": aname,
            "department": dept,
            "status": status,
            "capacity": capacity,
        })

    for nid, name, status, gpus in RENDER_NODES:
        nodes.append({"id": nid, "label": "RenderNode", "name": name, "status": status, "gpus": gpus})

    edges.append({"source": "node_a", "target": "asset_cloth", "type": "PROCESSES"})
    edges.append({"source": "node_b", "target": "asset_light", "type": "PROCESSES"})
    edges.append({"source": "node_c", "target": "asset_comp", "type": "PROCESSES"})

    # Cross-project artist assignments (sample)
    for i, proj in enumerate(PROJECTS[:6]):
        if proj["shots"]:
            sid = f"shot_{proj['shots'][0]}"
            artist = ARTISTS[i % len(ARTISTS)][0]
            edges.append({"source": sid, "target": artist, "type": "ASSIGNED_TO"})

    return {"nodes": nodes, "edges": edges}


def get_studio_graph() -> dict[str, list]:
    return build_studio_graph()


def get_memory_pattern_catalog() -> list[dict]:
    catalog = []
    for issue_type, issue_text, resolution, rate, ref in MEMORY_PATTERN_DEFS:
        catalog.append({
            "issue_type": issue_type,
            "issue_text": issue_text,
            "resolution": resolution,
            "success_rate": rate,
            "project_ref": ref,
        })
    return catalog


def _random_ts(start: datetime, end: datetime) -> datetime:
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))


def generate_relational_seed() -> dict[str, Any]:
    """Generate ~1 year of projects, interactions, NBAs, events, memory patterns."""
    graph = get_studio_graph()

    projects = []
    for p in PROJECTS:
        projects.append({
            "id": p["id"],
            "name": p["name"],
            "client_name": p["client_name"],
            "status": p["status"],
            "deadline": p["deadline"],
            "risk_level": p["risk_level"],
            "created_at": p["started"],
        })

    memory_patterns = []
    for issue_type, issue_text, resolution, rate, ref in MEMORY_PATTERN_DEFS:
        successes = random.randint(5, 28)
        failures = random.randint(0, max(1, successes // 8))
        memory_patterns.append({
            "id": _uid(),
            "issue_type": issue_type,
            "issue_text": issue_text,
            "resolution": resolution,
            "success_count": successes,
            "failure_count": failures,
            "last_used": _random_ts(ANCHOR - timedelta(days=90), ANCHOR),
        })

    interactions: list[dict] = []
    nbas: list[dict] = []
    events: list[dict] = []

    # Film X delivery slip chain (June 2026)
    slip_start = ANCHOR - timedelta(days=14)
    prev_id = None
    for i, (etype, etype_label, eid, summary, payload) in enumerate(FILM_X_SLIP_CHAIN):
        ts = slip_start + timedelta(days=i * 2)
        eid_full = _uid()
        events.append({
            "id": eid_full,
            "event_type": etype,
            "entity_type": etype_label,
            "entity_id": eid,
            "caused_by": prev_id,
            "actor": "system" if etype != "client_change_request" else "client",
            "summary": summary,
            "payload": {**payload, "project_id": "project_film_x"},
            "timestamp": ts,
        })
        prev_id = eid_full

    # Project lifecycle events
    for proj in PROJECTS:
        events.append({
            "id": _uid(),
            "event_type": "project_kickoff",
            "entity_type": "Project",
            "entity_id": proj["id"],
            "caused_by": None,
            "actor": "coordinator",
            "summary": f"Project kickoff: {proj['name']}",
            "payload": {"client": proj["client_name"], "project_id": proj["id"]},
            "timestamp": proj["started"],
        })
        if proj["status"] == "completed":
            events.append({
                "id": _uid(),
                "event_type": "project_delivered",
                "entity_type": "Project",
                "entity_id": proj["id"],
                "caused_by": None,
                "actor": "supervisor",
                "summary": f"Final delivery approved: {proj['name']}",
                "payload": {"project_id": proj["id"]},
                "timestamp": proj["started"] + timedelta(days=random.randint(60, 120)),
            })

    # Historical QC interactions + NBAs (~140 over the year)
    issue_types = list(QC_TEMPLATES.keys())
    active_projects = [p for p in PROJECTS if p["status"] in ("active", "delivered", "completed")]

    for _ in range(145):
        proj = random.choice(active_projects)
        shot_num = random.choice(proj["shots"])
        issue = random.choice(issue_types)
        template = random.choice(QC_TEMPLATES[issue])
        text = template.format(shot=shot_num)
        ts = _random_ts(proj["started"], ANCHOR - timedelta(hours=2))

        interaction_id = _uid()
        interactions.append({
            "id": interaction_id,
            "project_id": proj["id"],
            "shot_id": str(shot_num),
            "source": random.choice(["qc_portal", "client_email", "supervisor_review", "dailies"]),
            "text": text,
            "intent": issue,
            "created_at": ts,
        })

        templates = NBA_TEMPLATES.get(issue, NBA_TEMPLATES["default"])
        recs = []
        for rank, t in enumerate(templates[: random.randint(1, 2)], 1):
            recs.append({
                "rank": rank,
                **t,
                "priority": "high" if t["confidence"] > 0.85 else "medium",
                "evidence": [
                    {"type": "interaction", "ref": interaction_id[:8], "excerpt": text[:100]},
                    {"type": "similar_case", "ref": f"{proj['id']}_shot_{shot_num}", "excerpt": issue, "similarity": round(random.uniform(0.75, 0.96), 2)},
                    {"type": "graph_path", "ref": f"shot_{shot_num}", "excerpt": f"Downstream deps for shot {shot_num}"},
                ],
            })

        hitl = random.choices(["approved", "approved", "approved", "rejected", "pending"], weights=[50, 30, 10, 5, 5])[0]
        nba_id = _uid()
        confidence = round(sum(r["confidence"] for r in recs) / len(recs), 2)
        resolved = ts + timedelta(hours=random.randint(1, 48)) if hitl != "pending" else None

        nbas.append({
            "id": nba_id,
            "interaction_id": interaction_id,
            "project_id": proj["id"],
            "recommendations": recs,
            "evidence": {"breakdown": {"graph_impact_certainty": 0.95, "semantic_match_score": 0.88, "historical_success_rate": 0.90}},
            "confidence": confidence,
            "hitl_status": hitl,
            "hitl_reason": "Approved per supervisor review" if hitl == "approved" else ("Needs revision" if hitl == "rejected" else None),
            "outcome": {"status": hitl} if hitl != "pending" else None,
            "blast_radius": {"nodes": graph["nodes"][:12], "edges": graph["edges"][:10]},
            "agent_logs": [f"[Planner] Historical NBA for shot {shot_num}", f"[Context] Intent: {issue}"],
            "created_at": ts + timedelta(minutes=2),
            "resolved_at": resolved,
        })

        events.append({
            "id": _uid(),
            "event_type": "interaction_received",
            "entity_type": "Interaction",
            "entity_id": interaction_id,
            "caused_by": None,
            "actor": "client",
            "summary": f"QC feedback: Shot {shot_num} — {issue.replace('_', ' ')}",
            "payload": {"project_id": proj["id"], "shot_id": str(shot_num), "issue_type": issue},
            "timestamp": ts,
        })
        events.append({
            "id": _uid(),
            "event_type": "nba_generated",
            "entity_type": "NBADecision",
            "entity_id": nba_id,
            "caused_by": None,
            "actor": "planner",
            "summary": f"Generated {len(recs)} NBA(s) for Shot {shot_num}",
            "payload": {"confidence": confidence, "project_id": proj["id"]},
            "timestamp": ts + timedelta(minutes=2),
        })
        if hitl == "approved":
            events.append({
                "id": _uid(),
                "event_type": "nba_approved",
                "entity_type": "NBADecision",
                "entity_id": nba_id,
                "caused_by": None,
                "actor": "supervisor",
                "summary": f"Supervisor approved actions for Shot {shot_num}",
                "payload": {"project_id": proj["id"]},
                "timestamp": resolved,
            })
        elif hitl == "rejected":
            events.append({
                "id": _uid(),
                "event_type": "nba_rejected",
                "entity_type": "NBADecision",
                "entity_id": nba_id,
                "caused_by": None,
                "actor": "supervisor",
                "summary": f"Supervisor rejected actions for Shot {shot_num}",
                "payload": {"project_id": proj["id"]},
                "timestamp": resolved,
            })

    # Render / infra events sprinkled through year
    for _ in range(35):
        node = random.choice(RENDER_NODES)[0]
        events.append({
            "id": _uid(),
            "event_type": random.choice(["render_completed", "render_failed", "node_maintenance", "power_alert"]),
            "entity_type": "RenderNode",
            "entity_id": node,
            "caused_by": None,
            "actor": "system",
            "summary": f"Infrastructure event on {node}",
            "payload": {"node": node},
            "timestamp": _random_ts(YEAR_START, ANCHOR),
        })

    # Sort events by timestamp
    events.sort(key=lambda e: e["timestamp"])
    interactions.sort(key=lambda i: i["created_at"], reverse=True)
    nbas.sort(key=lambda n: n["created_at"], reverse=True)

    # One pending NBA for Film X shot 105 (live demo — don't duplicate if random missed)
    demo_exists = any(n["hitl_status"] == "pending" and n["project_id"] == "project_film_x" for n in nbas)
    if not demo_exists:
        demo_int = _uid()
        demo_text = QC_TEMPLATES["cloth_clipping"][0].format(shot=105) + " Lighting feels too flat."
        demo_ts = ANCHOR - timedelta(minutes=30)
        interactions.insert(0, {
            "id": demo_int,
            "project_id": "project_film_x",
            "shot_id": "105",
            "source": "qc_portal",
            "text": demo_text,
            "intent": "remediation_cloth",
            "created_at": demo_ts,
        })
        demo_nba = _uid()
        nbas.insert(0, {
            "id": demo_nba,
            "interaction_id": demo_int,
            "project_id": "project_film_x",
            "recommendations": [
                {**NBA_TEMPLATES["cloth_clipping"][0], "rank": 1, "priority": "critical", "evidence": [
                    {"type": "interaction", "ref": "qc_note", "excerpt": demo_text[:120]},
                    {"type": "similar_case", "ref": "project_last_monsoon_shot_305", "similarity": 0.91},
                    {"type": "graph_path", "ref": "shot_105_chain", "excerpt": "Shot 105 → ClothSim → Lighting → Comp"},
                ]},
                {**NBA_TEMPLATES["lighting_flat"][0], "rank": 2, "priority": "high", "evidence": [
                    {"type": "interaction", "ref": "qc_note", "excerpt": "Lighting too flat"},
                    {"type": "attendance", "ref": "artist_b", "excerpt": "Maya Chen online at 40% capacity"},
                ]},
                {**NBA_TEMPLATES["render_failure"][0], "rank": 3, "priority": "high", "evidence": [
                    {"type": "infrastructure", "ref": "node_a", "excerpt": "Power fluctuation on Render Node A"},
                ]},
            ],
            "evidence": {"breakdown": {"graph_impact_certainty": 0.98, "semantic_match_score": 0.91, "historical_success_rate": 0.92}},
            "confidence": 0.91,
            "hitl_status": "pending",
            "hitl_reason": None,
            "outcome": None,
            "blast_radius": get_studio_graph(),
            "agent_logs": [
                "[Planner] LangGraph workflow started",
                "[Context] Parsed intent: remediation_cloth",
                "[Dependency] 5 downstream nodes affected",
                "[Risk] Cloth artist offline; deadline in 48h",
                "[Recommend] Generated 3 ranked action(s)",
            ],
            "created_at": demo_ts + timedelta(minutes=1),
            "resolved_at": None,
        })

    return {
        "studio_name": STUDIO_NAME,
        "projects": projects,
        "memory_patterns": memory_patterns,
        "interactions": interactions,
        "nbas": nbas,
        "events": events,
        "graph": get_studio_graph(),
        "stats": {
            "total_projects": len(projects),
            "active_projects": sum(1 for p in projects if p["status"] == "active"),
            "total_interactions": len(interactions),
            "total_nbas": len(nbas),
            "approved_nbas": sum(1 for n in nbas if n["hitl_status"] == "approved"),
            "pending_nbas": sum(1 for n in nbas if n["hitl_status"] == "pending"),
            "total_events": len(events),
            "memory_patterns": len(memory_patterns),
            "graph_nodes": len(get_studio_graph()["nodes"]),
            "data_from": YEAR_START.isoformat(),
            "data_to": ANCHOR.isoformat(),
        },
    }
