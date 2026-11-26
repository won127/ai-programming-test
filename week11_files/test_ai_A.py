import pytest

from load_scores import load_scores


def _write_csv(path, content):
    path.write_bytes(content.encode("utf-8-sig"))
    return path


def test_유효한_점수와_이름을_읽는다(tmp_path):
    csv_path = _write_csv(
        tmp_path / "scores.csv",
        "name,score\n"
        "홍길동,88\n"
        "  김하나  ,  75  \n"
        "홍길동,92\n",
    )

    kept, skipped = load_scores(csv_path)

    assert kept == [("홍길동", 88), ("김하나", 75), ("홍길동", 92)]
    assert skipped == []


@pytest.mark.parametrize(
    ("content", "expected"),
    [
        ("name,score\n", ([], [])),
        ("", ([], [])),
    ],
)
def test_헤더만_있거나_빈_파일이면_빈_결과를_돌려준다(
    tmp_path, content, expected
):
    csv_path = _write_csv(tmp_path / "empty.csv", content)

    assert load_scores(csv_path) == expected


def test_빈_줄은_기록하지_않고_잘못된_행은_사유와_함께_기록한다(tmp_path):
    csv_path = _write_csv(
        tmp_path / "invalid.csv",
        "name,score\n"
        "\n"
        "열하나만\n"
        "열,두개,초과\n"
        "   ,90\n"
        "빈점수,   \n"
        "문자점수,결석\n"
        "소수점,88.5\n"
        "음수,-1\n"
        "초과,101\n"
        " 정상 , 80 \n",
    )

    kept, skipped = load_scores(csv_path)

    assert kept == [("정상", 80)]
    assert skipped == [
        (3, "열하나만", "열 개수가 2가 아님"),
        (4, "열,두개,초과", "열 개수가 2가 아님"),
        (5, "   ,90", "이름이 비어 있음"),
        (6, "빈점수,   ", "점수가 비어 있음"),
        (7, "문자점수,결석", "점수가 정수가 아님"),
        (8, "소수점,88.5", "점수가 정수가 아님"),
        (9, "음수,-1", "점수가 0~100 밖"),
        (10, "초과,101", "점수가 0~100 밖"),
    ]


@pytest.mark.parametrize(
    ("score", "is_valid"),
    [
        (-1, False),
        (0, True),
        (1, True),
        (99, True),
        (100, True),
        (101, False),
    ],
)
def test_점수_범위의_경계값을_검증한다(tmp_path, score, is_valid):
    csv_path = _write_csv(
        tmp_path / "boundary.csv",
        f"name,score\n학생,{score}\n",
    )

    kept, skipped = load_scores(csv_path)

    if is_valid:
        assert kept == [("학생", score)]
        assert skipped == []
    else:
        assert kept == []
        assert skipped == [(2, f"학생,{score}", "점수가 0~100 밖")]


def test_쉼표가_포함된_이름을_읽는다(tmp_path):
    csv_path = _write_csv(
        tmp_path / "quoted.csv",
        'name,score\n"최,네번",77\n',
    )

    kept, skipped = load_scores(csv_path)

    assert kept == [("최,네번", 77)]
    assert skipped == []


def test_파일이_없으면_filenotfounderror를_그대로_발생시킨다(tmp_path):
    missing_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_scores(missing_path)