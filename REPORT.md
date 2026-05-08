# AI Action Report

**작성일:** 2026-05-08
**기준 문서:** PRD.md, docs/plan.md, docs/phase-1-5-main.md
**대상 작업:** Sub-phase 1-5 — main.py MVC 연결 진입점 구현

---

## 1. 요청 작업 및 요구사항 정리

- **기능 요구사항**:
  - [1] 시료 등록: `view.input_sample_data()` → `controller.add_sample(**data)` → `view.show_message()`
  - [2] 시료 목록 조회: `controller.get_all_samples()` → `view.show_sample_list()`
  - [3] 시료 검색: `view.input_search_keyword()` → `controller.search_sample_by_name()` → `view.show_sample_list()`
  - [0] 종료: `view.show_message("종료합니다.")` 후 루프 탈출
  - 그 외: `view.show_message("잘못된 입력입니다.")`
- **동작 규칙**:
  - main.py는 Controller·View를 연결하는 글루 코드만 담당 (비즈니스 로직 직접 구현 금지)
  - 등록 실패(ValueError) 발생 시 에러 메시지 출력 후 메뉴 복귀
- **비기능 요구사항**:
  - MVC 역할 분리 원칙 준수
  - 기존 21개 단위 테스트 회귀 PASS 유지

---

## 2. 의도 및 해석

- `view.input_sample_data()` 반환 dict의 키가 `controller.add_sample()` 파라미터명과 일치하므로 `**data` 언패킹으로 위임. main.py에서 개별 필드 추출 없이 중간 조작 없는 위임 가능.
- ValueError 처리: 명세에 명시적 기술 없으나 중복 ID·유효성 검증 실패 시 사용자에게 피드백이 필요하므로 try/except 블록 추가. View를 통해 출력하여 MVC 역할 분리 원칙 준수.
- 종료 처리: `sys.exit()` 대신 `break` 사용 — 함수가 정상 반환되도록 하여 테스트 환경에서도 프로세스 종료 없이 동작.
- 성공 메시지: 명세에 문자열 미지정 → `f"시료 '{sample.name}' 이(가) 등록되었습니다."` 채택.

---

## 3. 변경 내용 요약

- **신규**: `main.py` — MVC 글루 코드 진입점. `main()` 함수와 `if __name__ == "__main__": main()` 가드 포함.
- **수정**: `docs/phase-1-5-main.md` — 체크리스트 8개 항목 전체 `[ ]` → `[x]` 업데이트.

---

## 4. 핵심 코드 요약

```python
# main.py:7-8 — MVC 레이어 import만 허용, 비즈니스 로직 import 없음
from controller.sample_controller import SampleController
from view.console_view import ConsoleView
```

```python
# main.py:20-27 — 시료 등록: dict 언패킹 + ValueError 포착
if choice == "1":
    data = view.input_sample_data()
    try:
        sample = controller.add_sample(**data)
        view.show_message(f"시료 '{sample.name}' 이(가) 등록되었습니다.")
    except ValueError as e:
        view.show_message(f"등록 실패: {e}")
```

```python
# main.py:40-46 — 종료 및 잘못된 입력 처리
elif choice == "0":
    view.show_message("종료합니다.")
    break
else:
    view.show_message("잘못된 입력입니다.")
```

---

## 5. 요청사항 충족 체크리스트

| 항목 | 출처 | 상태 | 근거 |
|------|------|------|------|
| main.py 구현 (메뉴 루프 + MVC 연결) | phase-1-5-main.md | ✅ | main.py:11-50 |
| 메뉴 [1] 시료 등록 | phase-1-5-main.md | ✅ | main.py:20-27 |
| 메뉴 [2] 시료 목록 조회 | phase-1-5-main.md | ✅ | main.py:29-32 |
| 메뉴 [3] 시료 검색 | phase-1-5-main.md | ✅ | main.py:34-38 |
| 메뉴 [0] 종료 | phase-1-5-main.md | ✅ | main.py:40-43 |
| 잘못된 입력 처리 | phase-1-5-main.md | ✅ | main.py:45-46 |
| 전체 단위 테스트 21개 PASS | phase-1-5-main.md | ✅ | pytest 21 passed |
| MVC 역할 분리 원칙 | phase-1-mvc-skeleton.md | ✅ | import 구조 확인 |

---

## 6. 변경 파일 목록

| 파일 | 상태 | +추가 | -삭제 | 비고 |
|------|------|-------|-------|------|
| main.py | NEW | 51 | 0 | MVC 진입점 |
| docs/phase-1-5-main.md | MOD | 8 | 8 | 체크리스트 [x] 업데이트 |
| docs/phase-1-mvc-skeleton.md | MOD | 1 | 1 | 1-5 상태 완료 업데이트 |
| docs/plan.md | MOD | 1 | 1 | Phase 1 상태 완료 업데이트 |
| REPORT.md | NEW | 84 | 0 | 본 문서 |

**합계:** 5 files changed, +145 / -10
