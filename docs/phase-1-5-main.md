# phase-1-5-main.md - main.py 통합

## 목표
Controller와 View를 연결하는 `main.py`를 구현하여
MVC 전체 흐름이 동작하는 콘솔 앱을 완성한다.

---

## 구현 항목

### `main.py`

```python
# 진입점 및 메뉴 루프
#
# 흐름:
#   1. SampleController, ConsoleView 인스턴스 생성
#   2. 메뉴 루프 시작
#      - view.show_menu() 호출
#      - view.get_user_choice() 로 입력 수신
#      - 선택에 따라 controller 메서드 호출 후 결과를 view로 출력
#      - "0" 입력 시 루프 종료
#
# 메뉴 동작:
#   [1] 시료 등록
#       - view.input_sample_data() → controller.add_sample() → view.show_message()
#   [2] 시료 목록 조회
#       - controller.get_all_samples() → view.show_sample_list()
#   [3] 시료 검색
#       - view.input_search_keyword() → controller.search_sample_by_name()
#         → view.show_sample_list()
#   [0] 종료
#       - view.show_message("종료합니다.") 후 루프 탈출
#   그 외
#       - view.show_message("잘못된 입력입니다.")
```

---

## MVC 역할 분리 최종 확인

| 레이어 | 허용 | 금지 |
|--------|------|------|
| Model | 데이터 구조, 유효성 검증 | Controller·View import |
| Controller | Model 사용, 비즈니스 로직 | View import |
| View | 입출력, Model 타입 참조 | Controller import, 비즈니스 로직 |
| main.py | Controller·View 연결 | 비즈니스 로직 직접 구현 |

---

## 통합 확인 시나리오 (수동 실행 체크리스트)
> main.py는 표준입력을 사용하므로 자동화 테스트 대상이 아님. 아래는 수동 실행으로 확인한다.
> 수동 검증 완료 후 phase-1-5-main.md 체크리스트의 해당 항목을 [x] 로 표시한다.

1. 앱 실행 → 메뉴 출력 확인
2. `[1]` 선택 → 시료 등록 (stock 포함 입력) → 성공 메시지 확인
3. `[2]` 선택 → 등록한 시료 목록 출력 확인
4. `[3]` 선택 → 키워드 검색 → 결과 출력 확인
5. `[0]` 선택 → 종료 메시지 후 종료 확인
6. 잘못된 입력 → 오류 메시지 출력 후 메뉴 재출력 확인

---

## 체크리스트

- [ ] `main.py` 구현 (메뉴 루프 + MVC 연결)
- [ ] 메뉴 [1] 시료 등록 동작 확인
- [ ] 메뉴 [2] 시료 목록 조회 동작 확인
- [ ] 메뉴 [3] 시료 검색 동작 확인
- [ ] 메뉴 [0] 종료 동작 확인
- [ ] 잘못된 입력 처리 확인
- [ ] 전체 단위 테스트 (7 + 10 + 4 = 21개) PASS 확인
- [ ] MVC 역할 분리 원칙 최종 확인
