# phase-1-4-view.md - View 구현

## 목표
`ConsoleView`를 구현하고 단위 테스트로 검증한다.
View는 콘솔 입출력만 담당하며, 비즈니스 로직을 포함하지 않는다.

---

## 구현 항목

### `view/console_view.py`

```python
# ConsoleView 클래스
# 역할: 콘솔 입출력 전담 (비즈니스 로직 금지)
#
# 메서드:
#   show_menu() -> None
#     - 메뉴 항목 출력
#       [1] 시료 등록
#       [2] 시료 목록 조회
#       [3] 시료 검색
#       [0] 종료
#
#   show_sample_list(samples: list[Sample]) -> None
#     - 시료 목록 테이블 출력
#     - 컬럼: ID | 이름 | 평균생산시간(min/ea) | 수율 | 재고
#     - 목록이 비어있으면 "등록된 시료가 없습니다." 출력
#
#   show_message(msg: str) -> None
#     - 단순 메시지 1줄 출력
#
#   input_sample_data() -> dict
#     - 시료 등록에 필요한 입력값 수집
#     - 반환: {"id": str, "name": str,
#              "avg_production_time": float, "yield_rate": float,
#              "stock": int}
#
#   get_user_choice() -> str
#     - "선택 > " 프롬프트 출력 후 입력값 반환
#
#   input_search_keyword() -> str
#     - 검색 키워드 입력받아 반환
```

---

## 의존 관계
- `model.sample.Sample` 타입 참조만 허용 (비즈니스 로직 사용 금지)
- Controller import 금지

---

## 단위 테스트 (`tests/test_console_view.py`)

| 테스트명 | 검증 내용 |
|---------|----------|
| `test_show_menu_contains_options` | 출력에 [1],[2],[3],[0] 포함 확인 |
| `test_show_sample_list_empty` | 빈 리스트 → "등록된 시료가 없습니다." 출력 |
| `test_show_sample_list_with_data` | 시료 데이터 → ID·이름 출력 확인 |
| `test_show_message` | 전달한 문자열 그대로 출력 확인 |

> 위 4개 테스트는 **출력 메서드 전용** 테스트이다.
> 입력 메서드(`input_sample_data`, `get_user_choice`, `input_search_keyword`)는
> 표준입력에 의존하므로 단위 테스트 대상에서 제외하며,
> phase-1-5의 수동 통합 시나리오에서 검증한다.

---

## 체크리스트

- [x] `view/console_view.py` ConsoleView 구현
- [x] `show_menu()` 구현
- [x] `show_sample_list()` 구현 (빈 목록 처리 포함)
- [x] `show_message()` 구현
- [x] `input_sample_data()` 구현
- [x] `get_user_choice()` 구현
- [x] `input_search_keyword()` 구현
- [x] `tests/test_console_view.py` 단위 테스트 4개 작성
- [x] `pytest` 실행 시 4개 전체 PASS
- [x] View 내부에서 Controller import 없음 확인
