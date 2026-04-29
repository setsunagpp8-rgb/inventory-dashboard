# 재고 관리 대시보드 (Inventory Dashboard)

Streamlit 기반의 재고 관리 웹 대시보드입니다.

## 주요 기능
- 일일 재고 현황 표시
- 입고 / 출고 데이터 관리 및 조회
- 재고 회전율 계산
- 차트를 통한 시각화

## 프로젝트 구조
```bash
inventory-dashboard/
├── app.py
├── requirements.txt
├── README.md
└── data/
    ├── daily_inventory.csv
    └── transactions.csv
```

## 실행 방법
1. 가상환경 생성 및 활성화
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
```

2. 패키지 설치
```bash
pip install -r requirements.txt
```

3. 대시보드 실행
```bash
streamlit run app.py
```

4. 브라우저에서 확인
- 기본 URL: `http://localhost:8501`

## 샘플 데이터 설명
- `data/daily_inventory.csv`: 날짜별/품목별 재고 수량
- `data/transactions.csv`: 날짜별 입고/출고 트랜잭션
