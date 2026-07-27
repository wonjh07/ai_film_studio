#!/usr/bin/env python3
"""Deterministic utilities for AI Film Studio projects.

Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

SCENE_RE = re.compile(r"^S\d{3}$")
SHOT_RE = re.compile(r"^(S\d{3})-SH\d{3}$")
BOARD_RE = re.compile(r"^(S\d{3})-BD\d{3}$")


def read_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"File not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def command_init(args: argparse.Namespace) -> int:
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    state = {
        "project": {
            "id": args.project_id,
            "title": args.title,
            "format": "short film",
            "language": args.language,
            "target_runtime_seconds": args.runtime,
            "aspect_ratio": args.aspect_ratio,
            "storyboard_layout": "2x2",
            "directing_mode": "directed",
        },
        "current_phase": "IDEA",
        "locks": {
            "creative_intent": False,
            "story": False,
            "screenplay": False,
            "shot_list": False,
            "asset_bible": False,
            "storyboard": False,
        },
        "versions": {
            "story_bible": 0,
            "screenplay": 0,
            "shot_list": 0,
            "asset_registry": 0,
            "storyboard": 0,
        },
        "assumptions": [
            "형식은 short film로 가정함.",
            "연출 모드는 directed로 가정함.",
        ],
        "unresolved_items": [],
        "outdated_outputs": [],
    }
    write_json(out / "project-state.json", state)
    print(out / "project-state.json")
    return 0


def iter_shots(shot_list: dict[str, Any]):
    for scene in shot_list.get("scenes", []):
        scene_id = scene.get("scene_id")
        for shot in scene.get("shots", []):
            yield scene_id, shot


def build_storyboard_manifest(shot_list: dict[str, Any]) -> dict[str, Any]:
    pages: list[dict[str, Any]] = []
    for scene in shot_list.get("scenes", []):
        scene_id = scene.get("scene_id")
        shots = scene.get("shots", [])
        if not isinstance(scene_id, str) or not SCENE_RE.match(scene_id):
            raise ValueError(f"Invalid scene_id: {scene_id!r}")
        if not shots:
            continue
        page_count = math.ceil(len(shots) / 4)
        for page_index in range(page_count):
            chunk = shots[page_index * 4:(page_index + 1) * 4]
            panels = []
            for panel_index in range(1, 5):
                if panel_index <= len(chunk):
                    shot_id = chunk[panel_index - 1].get("shot_id")
                    panels.append({
                        "panel_index": panel_index,
                        "shot_id": shot_id,
                        "status": "PLANNED",
                    })
                else:
                    panels.append({
                        "panel_index": panel_index,
                        "shot_id": None,
                        "status": "EMPTY",
                    })
            pages.append({
                "board_id": f"{scene_id}-BD{page_index + 1:03d}",
                "scene_id": scene_id,
                "layout": "2x2",
                "panels": panels,
            })
    return {
        "version": 1,
        "based_on_shot_list_version": shot_list.get("version", 1),
        "layout": "2x2",
        "panels_per_page": 4,
        "pages": pages,
    }


def command_build_storyboard(args: argparse.Namespace) -> int:
    shot_list = read_json(Path(args.shot_list))
    manifest = build_storyboard_manifest(shot_list)
    write_json(Path(args.output), manifest)
    print(args.output)
    return 0


def validate_shot_list(shot_list: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for scene_id, shot in iter_shots(shot_list):
        if not isinstance(scene_id, str) or not SCENE_RE.match(scene_id):
            errors.append(f"Invalid scene ID: {scene_id!r}")
            continue
        shot_id = shot.get("shot_id")
        match = SHOT_RE.match(shot_id or "")
        if not match:
            errors.append(f"Invalid shot ID: {shot_id!r}")
            continue
        if match.group(1) != scene_id:
            errors.append(f"Shot {shot_id} belongs to {match.group(1)}, not {scene_id}")
        if shot_id in seen:
            errors.append(f"Duplicate shot ID: {shot_id}")
        seen.add(shot_id)
        duration = shot.get("duration_seconds")
        if not isinstance(duration, (int, float)) or duration <= 0:
            errors.append(f"Shot {shot_id} has invalid duration_seconds: {duration!r}")
    if not seen:
        errors.append("Shot list contains no shots")
    return errors


def validate_storyboard(shot_list: dict[str, Any], storyboard: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if storyboard.get("layout") != "2x2":
        errors.append("Storyboard layout must be 2x2")
    if storyboard.get("panels_per_page") != 4:
        errors.append("panels_per_page must be 4")

    expected = [shot.get("shot_id") for _, shot in iter_shots(shot_list)]
    assigned: list[str] = []
    seen_boards: set[str] = set()

    for page in storyboard.get("pages", []):
        board_id = page.get("board_id")
        scene_id = page.get("scene_id")
        if not BOARD_RE.match(board_id or ""):
            errors.append(f"Invalid board ID: {board_id!r}")
        elif board_id in seen_boards:
            errors.append(f"Duplicate board ID: {board_id}")
        seen_boards.add(board_id)
        if page.get("layout", "2x2") != "2x2":
            errors.append(f"Board {board_id} layout must be 2x2")
        panels = page.get("panels", [])
        if len(panels) != 4:
            errors.append(f"Board {board_id} must contain exactly 4 panels")
            continue
        for expected_index, panel in enumerate(panels, start=1):
            if panel.get("panel_index") != expected_index:
                errors.append(f"Board {board_id} panel order is invalid at position {expected_index}")
            shot_id = panel.get("shot_id")
            status = panel.get("status")
            if shot_id is None:
                if status != "EMPTY":
                    errors.append(f"Board {board_id} empty panel {expected_index} must have status EMPTY")
            else:
                if status == "EMPTY":
                    errors.append(f"Board {board_id} panel {expected_index} has a shot but status EMPTY")
                if not str(shot_id).startswith(str(scene_id) + "-"):
                    errors.append(f"Board {board_id} contains cross-scene shot {shot_id}")
                assigned.append(shot_id)

    missing = [sid for sid in expected if sid not in assigned]
    duplicates = sorted({sid for sid in assigned if assigned.count(sid) > 1})
    extras = [sid for sid in assigned if sid not in expected]
    if missing:
        errors.append("Missing storyboard shots: " + ", ".join(missing))
    if duplicates:
        errors.append("Duplicate storyboard shots: " + ", ".join(duplicates))
    if extras:
        errors.append("Unknown storyboard shots: " + ", ".join(extras))
    if assigned != expected:
        errors.append("Storyboard shot order does not match the shot list")
    return errors


def command_validate(args: argparse.Namespace) -> int:
    shot_list = read_json(Path(args.shot_list))
    errors = validate_shot_list(shot_list)
    if args.storyboard:
        storyboard = read_json(Path(args.storyboard))
        errors.extend(validate_storyboard(shot_list, storyboard))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Create a minimal project-state.json")
    p_init.add_argument("--title", required=True)
    p_init.add_argument("--output", required=True)
    p_init.add_argument("--project-id", default="FILM-001")
    p_init.add_argument("--runtime", type=float, default=90)
    p_init.add_argument("--language", default="Korean")
    p_init.add_argument("--aspect-ratio", default="16:9")
    p_init.set_defaults(func=command_init)

    p_board = sub.add_parser("build-storyboard", help="Paginate shots into fixed 2x2 storyboard pages")
    p_board.add_argument("--shot-list", required=True)
    p_board.add_argument("--output", required=True)
    p_board.set_defaults(func=command_build_storyboard)

    p_validate = sub.add_parser("validate", help="Validate shot IDs and fixed 2x2 storyboard assignment")
    p_validate.add_argument("--shot-list", required=True)
    p_validate.add_argument("--storyboard")
    p_validate.set_defaults(func=command_validate)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
