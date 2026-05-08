# phase-1-1-project-setup.md - 프로젝트 초기 구조 설정

## 목표
MVC 패키지 폴더 구조와 프로젝트 기반 파일을 생성한다.
코드 구현은 하지 않으며, 구조와 설정 파일만 완성한다.

---

## 구현 항목

### 생성할 파일 및 폴더

```
1_ConsoleMVC-yhyeon08.kim-18025928/
├── model/
│   └── __init__.py          # 빈 파일
├── controller/
│   └── __init__.py          # 빈 파일
├── view/
│   └── __init__.py          # 빈 파일
├── tests/
│   └── __init__.py          # 빈 파일
├── requirements.txt
└── .gitignore
```

### `requirements.txt`
```
pytest==8.3.5
```

### `.gitignore`
```
__pycache__/
*.pyc
*.pyo
.pytest_cache/
*.egg-info/
dist/
build/
.venv/
venv/
```

---

## 체크리스트

- [x] model/ 폴더 및 `__init__.py` 생성
- [x] controller/ 폴더 및 `__init__.py` 생성
- [x] view/ 폴더 및 `__init__.py` 생성
- [x] tests/ 폴더 및 `__init__.py` 생성
- [x] `requirements.txt` 작성
- [x] `.gitignore` 작성
- [x] `pytest` 설치 및 실행 확인 (테스트 없음 상태에서 오류 없이 종료)
