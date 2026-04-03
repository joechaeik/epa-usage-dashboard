"""
Streamlit Lab Dashboard용 샘플 Excel 파일 생성 스크립트
이 스크립트를 실행하면 테스트용 입출고이력 파일이 생성됩니다.
"""

import pandas as pd
from datetime import datetime, timedelta
import random

def create_sample_inventory_file(filename="sample_inventory.xlsx"):
    """샘플 입출고이력 Excel 파일 생성"""
    
    # 샘플 데이터 설정
    items = [
        {"code": "LAB-001", "name": "증류수", "unit": "L"},
        {"code": "LAB-002", "name": "에탄올", "unit": "mL"},
        {"code": "LAB-003", "name": "NaCl 용액", "unit": "mL"},
        {"code": "LAB-004", "name": "피펫팁 (10µL)", "unit": "상자"},
        {"code": "LAB-005", "name": "시험관", "unit": "개"},
    ]
    
    # 거래 데이터 생성
    transactions = []
    start_date = datetime(2024, 11, 1)
    transaction_id = 1
    
    # 초기 재고
    current_stock = {item['code']: random.randint(50, 200) for item in items}
    
    for day_offset in range(90):  # 약 3개월
        date = start_date + timedelta(days=day_offset)
        
        # 하루에 0~3개의 거래 발생
        num_transactions = random.randint(0, 3)
        
        for _ in range(num_transactions):
            item = random.choice(items)
            code = item['code']
            
            # 거래유형 결정 (70% 출고, 30% 입고)
            trans_type = "출고" if random.random() < 0.7 else "입고"
            
            # 수량 결정
            if trans_type == "출고":
                qty = random.randint(5, 30)
            else:
                qty = random.randint(30, 100)
            
            # 재고 변화
            if trans_type == "출고":
                current_stock[code] = max(0, current_stock[code] - qty)
            else:
                current_stock[code] += qty
            
            transactions.append({
                '일련번호': f"TRX-{transaction_id:05d}",
                '거래일자': date.strftime("%Y-%m-%d"),
                '품목코드': code,
                '품목명': item['name'],
                '거래유형': trans_type,
                '수량': qty,
                '단위': item['unit'],
                '거래 전 재고': current_stock[code] + (qty if trans_type == "출고" else -qty),
                '거래 후 재고': current_stock[code],
                '담당자': random.choice(['김철수', '이영희', '박민준']),
                '승인자': random.choice(['홍길동', '천기원']),
                '비고': ""
            })
            transaction_id += 1
    
    # DataFrame 생성
    df_transactions = pd.DataFrame(transactions)
    
    # 물품목록 시트 생성 (선택사항)
    df_items = pd.DataFrame([
        {
            '품목코드': item['code'],
            '품목명': item['name'],
            '단위': item['unit'],
            '현재재고': current_stock[item['code']],
            '최소재고': 30,
            '상태': '정상' if current_stock[item['code']] >= 30 else '부족'
        }
        for item in items
    ])
    
    # Excel 파일로 저장
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        # 제목 행 추가를 위해 먼저 빈 행 2개 작성
        df_empty = pd.DataFrame([["연구실 소모품 입출고이력"], [""]])
        df_empty.to_excel(writer, sheet_name='입출고이력', index=False, header=False)
        
        # 실제 데이터는 3행부터 작성
        df_transactions.to_excel(
            writer,
            sheet_name='입출고이력',
            startrow=2,
            index=False
        )
        
        # 물품목록 시트
        df_items.to_excel(
            writer,
            sheet_name='물품목록',
            index=False
        )
    
    print(f"✅ 샘플 파일 생성 완료: {filename}")
    print(f"   - 거래건수: {len(transactions)}건")
    print(f"   - 품목 종류: {len(items)}개")
    print(f"   - 기간: {start_date.strftime('%Y-%m-%d')} ~ {(start_date + timedelta(days=89)).strftime('%Y-%m-%d')}")
    print(f"\n💡 사용 방법:")
    print(f"   1. streamlit run app.py 실행")
    print(f"   2. 웹에서 '{filename}' 파일 업로드")

if __name__ == "__main__":
    create_sample_inventory_file("sample_inventory.xlsx")
