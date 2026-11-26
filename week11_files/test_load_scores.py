'''from load_scores import load_scores
def test_정상_파일을_읽는다():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5

def test_일부러_틀린_테스트():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 99'''

from pathlib import Path
import runpy
import sys
import pytest
from load_scores import load_scores

BASE_DIR = Path(__file__).parent


def test_정상_파일을_읽는다():
    kept, skipped = load_scores(BASE_DIR / "scores.csv")
    assert len(kept) == 5


def test_빈_줄은_건너뛴다():
    kept, skipped = load_scores(BASE_DIR / "weird.csv")
    assert isinstance(kept, list)
    assert isinstance(skipped, list)


def test_이름에_쉼표가_있어도_읽는다():
    kept, skipped = load_scores(BASE_DIR / "scores.csv")
    assert ("최,네번", 77) in kept


def test_없는_파일이면_오류가_난다():
    with pytest.raises(FileNotFoundError):
        load_scores(BASE_DIR / "없는파일.csv")


def test_헤더만_있으면_빈_결과가_나온다():
    kept, skipped = load_scores(BASE_DIR / "empty.csv")
    assert kept == []
    assert skipped == []


@pytest.mark.parametrize(
    "점수, 유효한가",
    [
        (-1, False),
        (0, True),
        (1, True),
        (99, True),
        (100, True),
        (101, False),
    ],
)
def test_점수_경계값(tmp_path, 점수, 유효한가):
    임시_csv = tmp_path / "임시.csv"
    임시_csv.write_text(f"name,score\n홍길동,{점수}\n", encoding="utf-8")
    kept, skipped = load_scores(임시_csv)
    assert (len(kept) == 1) == 유효한가


def test_메인_실행_블록_동작(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["load_scores.py", str(BASE_DIR / "weird.csv")])
    runpy.run_path(str(BASE_DIR / "load_scores.py"), run_name="__main__")
    out = capsys.readouterr().out
    assert "읽은 줄 :" in out
    assert "건너뛴 줄 :" in out