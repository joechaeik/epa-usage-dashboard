# 🔬 Streamlit Lab Dashboard 설치 및 사용 가이드

## 1. 설치 단계

### 1.1 Python 환경 확인
```bash
python --version  # Python 3.8 이상 필요
```

### 1.2 프로젝트 폴더 생성 및 이동
```bash
mkdir lab-dashboard
cd lab-dashboard
```

### 1.3 가상 환경 생성 (권장)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 1.4 필수 패키지 설치
```bash
pip install -r requirements.txt
```

## 2. 파일 구조

```
lab-dashboard/
├── app.py                    # 메인 Streamlit 앱
├── requirements.txt          # 패키지 목록
└── data/
    └── sample_inventory.xlsx # 테스트용 Excel 파일
```

## 3. 실행 방법

### 3.1 기본 실행
```bash
streamlit run app.py
```

**결과:** 로컬 웹 브라우저에서 http://localhost:8501 자동으로 열림

### 3.2 포트 변경 (8501 이외)
```bash
streamlit run app.py --server.port 8888
```

### 3.3 외부 접근 허용 (팀 공유)
```bash
streamlit run app.py --server.address 0.0.0.0
# 같은 네트워크의 다른 컴퓨터에서 접근 가능: http://<your-ip>:8501
```

## 4. Excel 파일 형식 요구사항

### 4.1 필수 시트
- **입출고이력** (필수)

### 4.2 입출고이력 시트 컬럼 (3행부터 시작)
| 컬럼 | 데이터 타입 | 예시 |
|------|-----------|------|
| 거래일자 | 날짜 (YYYY-MM-DD) | 2025-01-15 |
| 품목코드 | 텍스트 | LAB-001 |
| 품목명 | 텍스트 | 증류수 |
| 거래유형 | 입고 / 출고 | 입고 |
| 수량 | 숫자 | 100 |
| 단위 | 텍스트 | L, mL, g, 개 등 |
| 거래 후 재고 | 숫자 | 150 |

### 4.3 Excel 샘플 구조
```
[1행] 연구실 소모품 입출고이력
[2행] (빈 행)
[3행] 거래일자 | 품목코드 | 품목명 | 거래유형 | 수량 | 단위 | 거래 후 재고 | ...
[4행] 2025-01-10 | LAB-001 | 증류수 | 입고 | 100 | L | 100 | ...
[5행] 2025-01-12 | LAB-001 | 증류수 | 출고 | 30 | L | 70 | ...
...
```

## 5. 주요 기능

### 5.1 필터 및 검색
- **날짜 범위:** 조회 기간 선택
- **품목 선택:** 단일 또는 다중 선택
- **거래 유형:** 입고/출고 필터링

### 5.2 대시보드 탭
1. **통계 카드** - 총 거래건, 입고량, 출고량, 순변화
2. **품목별 입출고 비교** - 막대 그래프
3. **재고 추이** - 선형 차트 (단일 품목) / 막대 그래프 (다중 품목)
4. **시간대별 거래량** - 일일 거래 추이
5. **거래 내역 테이블** - 상세 기록 (정렬 가능)
6. **상세 통계** (접기 가능) - 품목별 통계

### 5.3 차트 기능
- 마우스 호버: 상세 정보 표시
- 드래그: 특정 범위 확대
- 다운로드: 우측 상단 카메라 아이콘으로 이미지 저장

## 6. 트러블슈팅

### 6.1 모듈 찾을 수 없음 에러
```bash
# 패키지 재설치
pip install --upgrade -r requirements.txt
```

### 6.2 Excel 파일 읽기 오류
- 파일이 손상되지 않았는지 확인
- "입출고이력" 시트 이름이 정확한지 확인
- 헤더가 3행(1-indexed)에 위치하는지 확인

### 6.3 특정 환경에서 한글 깨짐
```python
# app.py 상단에 추가
import locale
locale.setlocale(locale.LC_ALL, '')
```

### 6.4 메모리 부족 (대용량 파일)
```bash
# 캐시 초기화
streamlit cache clear
```

## 7. 배포 옵션 (선택사항)

### 7.1 Streamlit Cloud (무료)
1. https://streamlit.io/ 가입
2. GitHub 저장소 연결
3. "Deploy" 버튼 클릭
4. 팀 공유 가능

### 7.2 로컬 서버 (지속 실행)
```bash
# 백그라운드 실행 (Linux/macOS)
nohup streamlit run app.py > dashboard.log 2>&1 &

# 종료
pkill -f "streamlit run"
```

### 7.3 Docker 배포 (고급)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 8. 커스터마이징 팁

### 8.1 색상 변경
`app.py`의 색상 값 수정:
```python
# 다크 테마 기본값
bg_color = "#0f1117"
card_color = "#1a1d27"

# 라이트 테마로 변경
bg_color = "#ffffff"
card_color = "#f0f0f0"
```

### 8.2 차트 유형 변경
```python
# 막대 그래프 → 원형 차트
fig = px.pie(inout_summary, values='qty', names='name', ...)
```

### 8.3 추가 필터 (예: 담당자별)
```python
if '담당자' in df_transactions.columns:
    selected_person = st.sidebar.multiselect("담당자", df_transactions['담당자'].unique())
    df_filtered = df_filtered[df_filtered['담당자'].isin(selected_person)]
```

## 9. 데이터 보안 (로컬 환경)

- 업로드 파일은 Streamlit 메모리에만 저장 (디스크 미저장)
- 앱 종료 시 모든 데이터 소실
- 파일을 로컬에 저장하려면 다운로드 버튼 추가 필요

## 10. 다음 단계

### 10.1 CSV export 추가
```python
csv = display_df.to_csv(index=False)
st.download_button(
    label="📥 거래 내역 다운로드 (CSV)",
    data=csv,
    file_name="transactions.csv",
    mime="text/csv"
)
```

### 10.2 데이터베이스 연동 (장기 운영)
조채익님의 Supabase 계정 활용:
```python
from supabase import create_client
supabase = create_client(url, key)
# 파일 업로드 시 Supabase에 저장
supabase.table('transactions').insert(df_filtered.to_dict('records')).execute()
```

---

**문제가 발생하면 터미널 에러 메시지를 확인하세요.** 🔧
