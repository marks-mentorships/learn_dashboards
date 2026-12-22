"""What `learn_engine lint` does not check: built pages, hints, drawings and the size of the quizzes.

One stage: uv run pytest tests/engine/test_course_files.py -k stage2
"""

import re
from pathlib import Path

import pytest
import yaml
from learn_engine.quiz import load_topic

from build_lessons import render

ROOT = Path(__file__).resolve().parents[2]
ITEMS = [item for stage in yaml.safe_load((ROOT / "curriculum.yaml").read_text())["stages"] for item in stage["items"]]
LESSONS = [item for item in ITEMS if item["type"] == "lesson"]
EXERCISES = [item for item in ITEMS if item["type"] == "exercise"]
QUIZZES = [item["quiz"] for item in ITEMS if item.get("quiz")]
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def read(rel):
    path = ROOT / rel
    assert path.is_file(), f"missing {rel}"
    return path.read_text(encoding="utf-8")


def item_id(item):
    return f"{Path(item.get('file') or item['exercise']).parent.name}-{item['id']}"


@pytest.mark.parametrize("item", LESSONS, ids=item_id)
def test_lesson(item):
    source = Path(item["file"]).with_suffix(".md")
    text = read(source)
    assert read(item["file"]) == render(ROOT / source), f"{item['file']} is out of date: rebuild it"
    images = IMAGE.findall(text)
    assert images, f"{source} has no drawing"
    for alt, src in images:
        assert alt.strip(), f"{src} has no alt text"
        image = (ROOT / source.parent / src).resolve()
        assert image.is_file(), f"image not found: {src}"
        drawing = ROOT / "drawings/src" / image.relative_to(ROOT / "images").with_suffix(".js")
        assert drawing.is_file(), f"missing {drawing.relative_to(ROOT)}"


@pytest.mark.parametrize("item", EXERCISES, ids=item_id)
def test_exercise(item):
    assert read(item["exercise"]) == read(item["original"]), "exercise and original differ"
    assert re.findall(r"^## (.+)$", read(item["hints"]), re.M) == ["Hint 1", "Hint 2", "Hint 3"]


@pytest.mark.parametrize("rel", QUIZZES)
def test_quiz(rel):
    read(rel)
    questions = load_topic(ROOT / rel).questions
    stage_items = {item["id"] for item in ITEMS if item_id(item).startswith(Path(rel).stem + "-")}
    assert len(questions) == 8
    for q in questions:
        assert len(q.options) == 4 or set(q.options.values()) == {"True", "False"}, f"{q.id}: needs four options"
        assert q.explanation, f"{q.id}: no explanation"
        assert q.related_item in stage_items, f"{q.id}: related_item is not an item of this stage"
    assert len({q.answer for q in questions}) > 1, "vary the letter of the right answer"
