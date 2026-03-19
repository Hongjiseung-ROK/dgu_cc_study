# ML_CC — Materials Science Data Mining

재료과학 데이터 마이닝 실습 프로젝트입니다.
매주 하나의 주제를 다루며, 각 폴더에 실습 코드와 설명이 포함되어 있습니다.

## 주차별 구성

| 폴더 | 주제 |
|------|------|
| [`week2_materials_project_api/`](./week2_materials_project_api/) | Materials Project API를 활용한 재료 데이터 마이닝 |

## 공통 환경 설정

각 주차 폴더 내의 `environment.yml`을 사용하거나, 공통 패키지를 아래와 같이 설치합니다.

```bash
conda create -n mlcc python=3.12
conda activate mlcc
pip install mp-api pymatgen ase python-dotenv jupyterlab matplotlib
```

## API 키 설정

Materials Project API를 사용하려면 `.env` 파일이 필요합니다.
[materialsproject.org](https://materialsproject.org)에서 계정 생성 후 API 키를 발급받으세요.

```bash
echo "MP_API_KEY=your_api_key_here" > .env
```
