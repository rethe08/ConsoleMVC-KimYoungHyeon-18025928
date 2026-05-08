# phase-1-3-controller.md - Controller 구현

## 목표
`SampleController`를 구현하고 단위 테스트로 검증한다.
Controller는 비즈니스 로직만 담당하며, View를 직접 호출하지 않는다.

---

## 구현 항목

### `controller/sample_controller.py`

```python
# SampleController 클래스
# 저장소: 인메모리 dict { id: Sample }
#
# 메서드:
#   add_sample(id, name, avg_production_time, yield_rate, stock)
#     - 중복 ID 시 ValueError
#     - Sample 생성 후 저장소에 추가
#     - 추가된 Sample 반환
#     - stock은 필수 입력 (기본값 없음, 사용자가 직접 지정)
#
#   get_all_samples() -> list[Sample]
#     - 저장된 전체 Sample 목록 반환 (등록 순서 유지)
#
#   search_sample_by_name(keyword: str) -> list[Sample]
#     - name에 keyword가 포함된 Sample 목록 반환 (대소문자 무시)
#     - 결과 없으면 빈 리스트 반환
```

---

## 의존 관계
- `model.sample.Sample` 사용
- View 레이어 import 금지

---

## 단위 테스트 (`tests/test_sample_controller.py`)

| 테스트명 | 검증 내용 |
|---------|----------|
| `test_add_sample_success` | 정상 시료 추가 후 반환값 확인 |
| `test_add_sample_duplicate_id_raises` | 중복 ID 추가 시 ValueError |
| `test_add_sample_invalid_yield_over_one_raises` | yield_rate=1.1 (상한 초과) → ValueError |
| `test_add_sample_invalid_yield_below_zero_raises` | yield_rate=-0.1 (하한 미만) → ValueError |
| `test_get_all_samples_empty` | 초기 상태에서 빈 리스트 반환 |
| `test_get_all_samples_multiple` | 복수 시료 추가 후 len 검증 |
| `test_get_all_samples_order` | 등록 순서대로 반환 (id 순서 assert) |
| `test_search_by_name_found` | 키워드 포함 시료 검색 성공 |
| `test_search_by_name_not_found` | 없는 키워드 → 빈 리스트 반환 |
| `test_search_by_name_case_insensitive` | 대소문자 무관 검색 |

---

## 체크리스트

- [x] `controller/sample_controller.py` SampleController 구현
- [x] `add_sample()` 구현 (중복 ID 예외 포함)
- [x] `get_all_samples()` 구현 (순서 유지)
- [x] `search_sample_by_name()` 구현 (대소문자 무시)
- [x] `tests/test_sample_controller.py` 단위 테스트 10개 작성
- [x] `pytest` 실행 시 10개 전체 PASS
- [x] Controller 내부에서 View import 없음 확인
