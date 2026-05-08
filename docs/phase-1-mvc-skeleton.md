# phase-1-mvc-skeleton.md - MVC 스켈레톤 코드 (개요)

## 개요
- 목적: Model / Controller / View 패키지 구조와 역할 분리 검증
- 폴더: `1_ConsoleMVC-yhyeon08.kim-18025928/`
- 데이터: 인메모리 (영속성 없음)
- 도메인: 반도체 시료(Sample) 기반 콘솔 앱

---

## Sub-Phase 목록

| Sub-Phase | 이름 | 세부 문서 | 상태 |
|-----------|------|-----------|------|
| 1-1 | 프로젝트 초기 구조 설정 | phase-1-1-project-setup.md | 미착수 |
| 1-2 | Model 구현 | phase-1-2-model.md | 미착수 |
| 1-3 | Controller 구현 | phase-1-3-controller.md | 미착수 |
| 1-4 | View 구현 | phase-1-4-view.md | 미착수 |
| 1-5 | main.py 통합 | phase-1-5-main.md | 미착수 |

---

## 최종 디렉토리 구조 (전체 완성 시)

```
1_ConsoleMVC-yhyeon08.kim-18025928/
├── model/
│   ├── __init__.py
│   └── sample.py
├── controller/
│   ├── __init__.py
│   └── sample_controller.py
├── view/
│   ├── __init__.py
│   └── console_view.py
├── tests/
│   ├── __init__.py
│   ├── test_sample_model.py
│   ├── test_sample_controller.py
│   └── test_console_view.py
├── docs/
│   ├── phase-1-mvc-skeleton.md  (본 파일)
│   ├── phase-1-1-project-setup.md
│   ├── phase-1-2-model.md
│   ├── phase-1-3-controller.md
│   ├── phase-1-4-view.md
│   └── phase-1-5-main.md
├── main.py
├── requirements.txt
└── .gitignore
```

---

## MVC 역할 분리 원칙
- Model: 데이터 구조 및 유효성 검증만 담당
- Controller: 비즈니스 로직만 담당, View 직접 호출 금지
- View: 입출력만 담당, 비즈니스 로직 포함 금지
- main.py: Controller와 View를 연결하는 진입점
