# 🔬 연구실 소모품 관리 대시보드

EPA(Environmental Protection Agency) 실험실 소모품의 입출고 이력을 시각화하는 Streamlit 기반 대시보드입니다.

**[한국어](#한국어) | [English](#english)**

---

## 한국어

### 주요 기능

- **Excel 파일 업로드**: 기존 입출고 이력 Excel 파일을 그대로 사용
- **실시간 필터링**: 날짜 범위, 품목, 거래 유형별 필터
- **시각화 차트**:
  - 품목별 입출고 비교 (막대 그래프)
  - 현재 재고 현황
  - 일별 거래량 추이
- **상세 거래 내역 테이블**: 정렬 및 검색 지원
- **한국어 / 영어 전환** 지원

### 요구사항

- Python 3.8 이상
- 패키지: `streamlit`, `pandas`, `openpyxl`, `plotly`, `numpy`

### 설치 및 실행

```bash
# 1. 저장소 클론
git clone https://github.com/joechaeik/epa-usage-dashboard.git
cd epa-usage-dashboard

# 2. 패키지 설치
pip install -r requirements.txt

# 3. 샘플 데이터 생성 (선택)
python create_sample_data.py

# 4. 대시보드 실행
streamlit run app.py
```

브라우저에서 `http://localhost:8501` 접속

### Excel 파일 형식

| 조건 | 내용 |
|------|------|
| 시트명 | `입출고이력` |
| 데이터 시작 행 | 3행 (헤더 포함 기준) |
| 필수 컬럼 | 거래일자, 품목명, 거래유형, 수량 |
| 선택 컬럼 | 거래 후 재고 (재고 차트에 사용) |

### 화면 구성

```
┌─────────────────────────────────────────┐
│  총 거래건  │  입고량  │  출고량  │  순변화  │
├──────────────────┬──────────────────────┤
│  품목별 입출고   │     재고 현황         │
├─────────────────────────────────────────┤
│          일별 거래량 추이                │
├─────────────────────────────────────────┤
│          상세 거래 내역 테이블           │
└─────────────────────────────────────────┘
```

---

## English

### Features

- **Excel File Upload**: Use existing inflow/outflow history Excel files directly
- **Real-time Filtering**: Filter by date range, item, and transaction type
- **Visualization Charts**:
  - Item-wise inflow vs. outflow comparison (bar chart)
  - Current stock status
  - Daily transaction trend
- **Detailed Transaction Table**: Supports sorting and search
- **Korean / English language toggle**

### Requirements

- Python 3.8+
- Packages: `streamlit`, `pandas`, `openpyxl`, `plotly`, `numpy`

### Installation & Usage

```bash
# 1. Clone the repository
git clone https://github.com/joechaeik/epa-usage-dashboard.git
cd epa-usage-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate sample data (optional)
python create_sample_data.py

# 4. Run the dashboard
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

### Excel File Format

| Requirement | Detail |
|-------------|--------|
| Sheet name | `입출고이력` |
| Data start row | Row 3 (including header) |
| Required columns | Date, Item Name, Transaction Type, Quantity |
| Optional column | Post-transaction Stock (used for stock chart) |

---

## Tech Stack

| Component | Library |
|-----------|---------|
| Web framework | [Streamlit](https://streamlit.io) |
| Data processing | [pandas](https://pandas.pydata.org) |
| Visualization | [Plotly](https://plotly.com) |
| Excel support | [openpyxl](https://openpyxl.readthedocs.io) |

---

## License

For internal research lab use. Not for commercial distribution.
