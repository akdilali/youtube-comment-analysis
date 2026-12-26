import pandas as pd

from processing import Process


def comment(text, author="a", cid="1", votes="0", time="now"):
    return {"cid": cid, "text": text, "time": time, "author": author, "votes": votes}


def test_remove_not_str_keeps_only_letters_and_spaces():
    assert Process().remove_not_str("Great video!!! 10/10 :)") == "great video  "


def test_remove_not_str_lowercases():
    assert Process().remove_not_str("HeLLo") == "hello"


def test_comments_length():
    df = Process().comments_length([comment("abc"), comment("hello world")])
    assert list(df["length"]) == [3, 11]


def test_count_words_fast_counts_repeats():
    df = pd.DataFrame({"text": ["good good video ", "good video "]})
    counts = dict(Process().count_words_fast(df).values.tolist())
    assert counts["good"] == 3
    assert counts["video"] == 2


def test_count_words_fast_returns_at_most_ten_words():
    words = " ".join(f"w{chr(97 + i)}" for i in range(15))
    df = pd.DataFrame({"text": [words]})
    assert len(Process().count_words_fast(df)) == 10


def test_processing_cleans_text_and_drops_stop_words():
    df = Process().processing([comment("This is a GREAT video, 100%!", author="ali")])
    assert list(df.columns) == ["cid", "text", "time", "author", "votes"]
    assert df.loc[0, "text"] == "great video"
    assert df.loc[0, "author"] == "ali"
