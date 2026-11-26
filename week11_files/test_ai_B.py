import pytest

from load_scores import load_scores


def _write_csv(path, content):
    path.write_bytes(content.encode("utf-8-sig"))
    return path


def test_유효한_이름과_점수_목록을_반환한다(tmp_path):
    csv_path = _write_csv(
        tmp_path / "scores.csv",
        "name,score\n"
        "김하나,88\n"
        "  이두리  ,  75  \n"
        '"최,네번",100\n'
        "김하나,91\n",
    )

    kept, skipped = load_scores(csv_path)

    assert kept == [
        ("김하나", 88),
        ("이두리", 75),
        ("최,네번", 100),
        ("김하나", 91),
    ]
    assert skipped == []


@pytest.mark.parametrize("content", ["", "name,score\n"])
def test_빈_파일이나_헤더만_있는_파일은_빈_결과를_반환한다(
    tmp_path, content
):
    csv_path = _write_csv(tmp_path / "empty.csv", content)

    assert load_scores(csv_path) == ([], [])


def test_잘못된_행을_건너뛰고_줄번호와_사유를_기록한다(tmp_path):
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
        "정상,80\n",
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
    ]


@pytest.mark.parametrize(
    ("score", "expected_kept", "expected_skipped"),
    [
        (-1, [], [(2, "학생,-1", "점수가 0~100 밖")]),
        (0, [("학생", 0)], []),
        (1, [("학생", 1)], []),
        (99, [("학생", 99)], []),
        (100, [("학생", 100)], []),
        (101, [], [(2, "학생,101", "점수가 0~100 밖")]),
    ],
)
def test_점수_범위의_경계값을_검증한다(
    tmp_path, score, expected_kept, expected_skipped
):
    csv_path = _write_csv(
        tmp_path / "boundary.csv",
        f"name,score\n학생,{score}\n",
    )

    assert load_scores(csv_path) == (expected_kept, expected_skipped)


def test_존재하지_않는_파일은_filenotfounderror를_발생시킨다(tmp_path):
    missing_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_scores(missing_path)