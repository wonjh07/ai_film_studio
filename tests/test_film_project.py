import importlib.util
import json
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "scripts" / "film_project.py"
spec = importlib.util.spec_from_file_location("film_project", MODULE_PATH)
film_project = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(film_project)


def sample_shot_list(count=5):
    return {
        "version": 2,
        "based_on_screenplay_version": 3,
        "scenes": [{
            "scene_id": "S001",
            "shots": [
                {
                    "shot_id": f"S001-SH{i:03d}",
                    "purpose": "test",
                    "shot_size": "WS",
                    "duration_seconds": 2,
                    "start_frame": "start",
                    "end_frame": "end",
                }
                for i in range(1, count + 1)
            ],
        }],
    }


def test_fixed_2x2_pagination():
    shot_list = sample_shot_list(5)
    manifest = film_project.build_storyboard_manifest(shot_list)
    assert manifest["layout"] == "2x2"
    assert len(manifest["pages"]) == 2
    assert all(len(page["panels"]) == 4 for page in manifest["pages"])
    assert manifest["pages"][1]["panels"][1]["status"] == "EMPTY"


def test_manifest_validates():
    shot_list = sample_shot_list(10)
    manifest = film_project.build_storyboard_manifest(shot_list)
    assert film_project.validate_shot_list(shot_list) == []
    assert film_project.validate_storyboard(shot_list, manifest) == []
