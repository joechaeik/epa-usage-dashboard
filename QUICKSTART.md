# ⚡ Streamlit Lab Dashboard 빠른 시작 (5분)

## 🚀 초급 사용자용 3단계 가이드

### Step 1: 패키지 설치 (1분)

터미널/명령 프롬프트에서:

```bash
# Windows
pip install streamlit pandas openpyxl plotly

# macOS / Linux
pip3 install streamlit pandas openpyxl plotly
```

**설치 확인:**
```bash
streamlit --version
```

---

### Step 2: 샘플 데이터 생성 (1분)

**옵션 A: 자동 생성**
```bash
python create_sample_data.py
```

→ `sample_inventory.xlsx` 파일 자동 생성

**옵션 B: 직접 Excel 파일 작성**
- 기존 입출고 Excel 파일 사용 가능
- 필수: "입출고이력" 시트명 + 3행부터 데이터 시작

---

### Step 3: 대시보드 실행 (1분)

```bash
streamlit run app.py
```

**결과:** 자동으로 브라우저 열림 (http://localhost:8501)

---

## 📊 대시보드 사용하기

### 파일 업로드
1. 화면 왼쪽 상단 "📤 입출고이력 Excel 파일 업로드" 클릭
2. `sample_inventory.xlsx` 또는 자신의 파일 선택
3. 자동으로 대시보드 생성

### 필터 (왼쪽 사이드바)
- **📅 날짜 범위**: 조회 기간 선택
- **📦 품목 선택**: 보고 싶은 품목만 선택 (선택 안 하면 전체)
- **거래 유형**: 입고/출고 선택

### 화면 구성
| 영역 | 설명 |
|------|------|
| 상단 4개 카드 | 총 거래건, 입고량, 출고량, 순변화 |
| 왼쪽 차트 | 품목별 입출고 비교 (막대 그래프) |
| 오른쪽 차트 | 재고 추이 (선형 또는 막대) |
| 아래 차트 | 일일 거래량 추이 |
| 아래 테이블 | 모든 거래 기록 (클릭으로 정렬 가능) |

---

## ❓ 자주 묻는 질문

### Q1: "ModuleNotFoundError: No module named 'streamlit'"
**A:** 설치 재확인
```bash
pip install streamlit --upgrade
```

### Q2: 파일을 업로드했는데 데이터가 안 나와요
**A:** 확인사항:
- Excel 파일에 "입출고이력" 시트 있는지 확인
- 3행부터 데이터 시작하는지 확인
- 필수 컬럼: 거래일자, 품목명, 거래유형, 수량, 거래 후 재고

### Q3: 차트를 이미지로 저장하고 싶어요
**A:** 차트 우상단의 카메라 아이콘 클릭 → "Download plot as png"

### Q4: 여러 팀원과 공유하고 싶어요
**A:** 
- **로컬 공유**: `streamlit run app.py --server.address 0.0.0.0`
- **온라인 공유 (권장)**: [Streamlit Cloud](https://streamlit.io/cloud) 무료 배포

### Q5: 포트를 바꾸고 싶어요 (8501 이외)
**A:** 
```bash
streamlit run app.py --server.port 8888
# 브라우저: http://localhost:8888
```

---

## 🎯 실제 사용 흐름

```
1. 매월 입출고 Excel 업데이트
   ↓
2. streamlit run app.py 실행
   ↓
3. 최신 파일 업로드
   ↓
4. 필터로 분석 (날짜, 품목)
   ↓
5. 차트 이미지 다운로드
   ↓
6. 보고서 또는 블로그 첨부
```

---

## 🔧 나중에 추가할 수 있는 기능

```python
# 1. CSV 다운로드 추가
csv = df_filtered.to_csv(index=False)
st.download_button("📥 CSV 다운로드", csv, "data.csv", "text/csv")

# 2. 특정 품목만 자동 알림
if current_stock[item] < min_stock:
    st.warning(f"⚠️ {item} 재고 부족!")

# 3. 월별/주별 집계
df_filtered['week'] = df_filtered['date'].dt.isocalendar().week
weekly_data = df_filtered.groupby('week')['qty'].sum()
```

---

## 📚 다음 단계

### 중급: Supabase 연동 (데이터 저장)
```python
from supabase import create_client
supabase = create_client(url, key)
# 매번 파일을 업로드하지 않고 데이터베이스에서 직접 읽기
```

### 고급: 자동화 (Claude Code + MCP)
- PPT 보고서 자동 생성
- 이메일로 일일 리포트 발송
- 재고 부족 시 자동 알림

---

## 💬 문제 해결

**터미널에 빨간 에러가 나왔을 때:**
1. 에러 메시지 전체 복사
2. `streamlit run app.py`의 `--logger.level=debug` 옵션 추가
3. 로그 메시지 확인

```bash
streamlit run app.py --logger.level=debug
```

---

**준비 완료! 이제 시작하세요.** 🚀

문제가 있으면 STREAMLIT_GUIDE.md 를 참고하세요.
