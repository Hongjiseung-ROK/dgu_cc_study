# Materials Project Data Mining

Materials Project API(`mp_api`)를 활용하여 재료과학 데이터를 마이닝하는 프로젝트입니다.

## 프로젝트 구조

```
ML_CC/
├── data-mining.ipynb       # 메인 Jupyter 노트북 (데이터 마이닝 실습)
├── query_nacl_thermo.py    # Na-Cl 계열 열역학 데이터 조회 스크립트
├── environment.yml         # Conda 환경 설정 파일
├── .env                    # API 키 (gitignore됨, 직접 생성 필요)
└── structure.vasp          # 추출된 구조 파일 예시 (mp-149, Si)
```

## 노트북 내용 (`data-mining.ipynb`)

| 섹션 | 내용 |
|------|------|
| 1. API 설정 | API 키 등록 및 연결 |
| 2. Field 확인 | Materials Project에서 조회 가능한 필드 목록 확인 |
| 3. 데이터 불러오기 | 특정 `mp-id`의 구조 및 조성 조회 (예: Si, mp-149) |
| 4. Band structure | 밴드 구조 시각화 |
| 5. 데이터마이닝 | Si-O 계열 재료의 band gap vs 조성 플롯 |

## 시작 방법

### 1. 환경 설정

```bash
conda env update -f environment.yml
conda activate base
```

### 2. API 키 설정

[Materials Project](https://materialsproject.org)에 로그인 후 API 키를 발급받아 `.env` 파일을 생성합니다.

```bash
echo "MP_API_KEY=your_api_key_here" > .env
```

### 3. JupyterLab 실행

```bash
conda activate base
jupyter lab data-mining.ipynb
```

### 4. 스크립트 실행 (선택)

```bash
python query_nacl_thermo.py
```

## 주요 라이브러리

- `mp-api` — Materials Project REST API 클라이언트
- `pymatgen` — 재료 구조 분석 및 변환
- `ase` — 원자 시뮬레이션 환경 (구조 시각화)
- `matplotlib` — 데이터 시각화
- `python-dotenv` — 환경 변수 관리
