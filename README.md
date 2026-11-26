# 성적 데이터 로더 및 테스트 실험(11주차 실습)



## ① 무엇을 하나요 (What)

성적 CSV 파일을 읽어 유효한 점수 데이터만 걸러내고, 단위 테스트 및 커버리지 검증을 수행합니다.



## ② 왜 만들었나요 (Why)          ★ AI는 이 칸을 못 씁니다

실제 성적 파일에는 빈 줄, 열 개수 불일치, 빈 이름/점수, 숫자가 아닌 점수, 0~100 밖 점수, 존재하지 않는 파일 같은 예외 상황이 섞여 있어 그대로 읽으면 오류가 나거나 잘못된 값이 들어갈 수 있기 때문입니다. 또한 AI가 생성한 테스트 코드가 실제 명세와 버그 검증 기준을 얼마나 충족하는지 비교하기 위해 만들었습니다.


## ③ 어떻게 쓰나요 (How)



```bash
# 설치
pip install pytest pytest-cov
# 실행
cd week11_files
python load_scores.py
```

## ④ 어떻게 테스트하나요



```bash
cd week11_files
pytest test_load_scores.py --cov=load_scores --cov-report=term-missing
pytest test_ai_A.py --cov=load_scores --cov-report=term-missing
pytest test_ai_B.py --cov=load_scores --cov-report=term-missing
pytest test_ai_bug.py
```

```
collected 12 items

test_load_scores.py ............                                         [100%]

======================== 12 passed in 0.29s =========================
```

## ⑤ 파일 구성



| week11_files/load_scores.py | 성적 데이터를 불러오고 검증하는 핵심 모듈 |
| week11_files/test_load_scores.py | 직접 작성한 성적 로더 단위 테스트 (12 items, 커버리지 100%) |
| week11_files/test_ai_A.py | 코드 제공 프롬프트로 생성한 테스트 (12 items passed, 커버리지 80%) |
| week11_files/test_ai_B.py | 명세 제공 프롬프트로 생성한 테스트 (11 items passed, 커버리지 80%) |
| week11_files/test_ai_bug.py | 함정/버그 검증용 테스트 (6 passed, 3 failed) |
| week11_files/bug3_logic.py | 최댓값 탐색 등 실험용 로직 파일 |

## ⑥ 만든 사람 · AI를 어디에 썼는지


- 만든 사람 : 박원준 (2026100031)
- AI를 쓴 곳 : AI 실험 테스트(test_ai_A.py, test_ai_B.py, test_ai_bug.py) 생성, pytest-cov 실행 및 결과 정리, 비교표 및 README 초안 구성
- 내가 직접 판단한 것 : 각 테스트 실행 결과와 커버리지 수치 확인, 비교표 기준(테스트 개수, 통과 여부, 예외·경계값, 버그 굳힘 여부) 검증 및 최종 반영 내용 확정

## 라이선스

MIT License (LICENSE 파일 참고)
