from adventure.engine import play, validate
from adventure.story import STORY


def run(inputs):
    it = iter(inputs)
    out = []
    ending = play(ask=lambda _: next(it), say=out.append)
    return ending, "\n".join(out)


def test_story_is_consistent():
    assert validate(STORY) == []


def test_happy_path_reaches_merged():
    ending, _ = run(["1", "1", "1", "1", "1"])  # issue -> fork -> pr -> merged
    assert ending == "merged"


def test_sloppy_path_still_merges_after_split():
    ending, text = run(["1", "1", "2", "1", "1"])  # issue, fork, push to main, split, merge
    assert ending == "merged"
    assert "split it up" in text


def test_bad_input_is_reprompted():
    ending, text = run(["x", "9", "1", "1", "1", "1", "1"])
    assert ending == "merged"
    assert "Pick a number" in text
