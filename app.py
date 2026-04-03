import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# ═══════════════════════════════════════════════════════════════
# 다국어 사전 정의
# ═══════════════════════════════════════════════════════════════

TRANSLATIONS = {
    'ko': {
        # 페이지 제목
        'page_title': '연구실 소모품 관리 대시보드',
        'page_icon': '🔬',
        
        # 헤더
        'main_title': '🔬 연구실 소모품 관리 대시보드',
        
        # 사이드바
        'upload_header': '📁 파일 업로드',
        'upload_label': '입출고이력 Excel 파일 선택',
        'upload_help': "'입출고이력' 시트가 포함된 Excel 파일",
        
        # 필터
        'filter_header': '⚙️ 필터 설정',
        'date_label': '📅 날짜 범위',
        'item_label': '📦 품목 선택',
        'type_label': '거래 유형',
        
        # 통계 카드
        'total_transactions': '📊 총 거래건',
        'total_inflow': '📈 총 입고량',
        'total_outflow': '📉 총 출고량',
        'net_change': '⚖️ 순변화',
        
        # 차트 제목
        'chart1_title': '📊 품목별 입출고 비교',
        'chart2_title': '📈 재고 현황',
        'chart3_title': '📅 시간대별 거래량 추이',
        
        # 테이블
        'table_header': '📋 거래 내역 (상세)',
        'stats_header': '📊 상세 통계',
        'item_count': '품목 종류',
        'avg_qty': '평균 거래량',
        'period': '조회 기간',
        'days': '일',
        'item_stats_header': '#### 품목별 통계',
        'total_qty': '총수량',
        'transaction_count': '거래건',
        
        # 레이블
        'item': '품목',
        'qty': '수량',
        'date': '날짜',
        'type': '거래유형',
        'stock': '현재 재고',
        'current_stock': '현재 재고',
        
        # 메시지
        'no_data': '표시할 데이터가 없습니다.',
        'select_items': '품목을 5개 이하로 선택하면 재고 차트가 표시됩니다.',
        'upload_info': '📤 왼쪽 사이드바에서 Excel 파일을 업로드하세요.',
        'error_columns': '❌ 필수 컬럼이 없습니다. 다음을 확인하세요:',
        'error_cols_list': '- 거래일자, 품목명, 수량, 거래유형',
        'error_file': '❌ 파일 처리 중 오류 발생:',
        'error_hint': '💡 Excel 파일이 올바른 형식인지 확인하세요.',
        'warning_no_data': '⚠️ 표시할 데이터가 없습니다.',
        
        # 푸터
        'footer_text': '🔬 연구실 소모품 관리 대시보드 | 마지막 업데이트:',
        'last_update': '마지막 업데이트:',
    },
    'en': {
        # 페이지 제목
        'page_title': 'Lab Consumables Dashboard',
        'page_icon': '🔬',
        
        # 헤더
        'main_title': '🔬 Laboratory Consumables Management Dashboard',
        
        # 사이드바
        'upload_header': '📁 File Upload',
        'upload_label': 'Select Inflow/Outflow History Excel File',
        'upload_help': 'Excel file with "입출고이력" (Transaction History) sheet',
        
        # 필터
        'filter_header': '⚙️ Filter Settings',
        'date_label': '📅 Date Range',
        'item_label': '📦 Select Items',
        'type_label': 'Transaction Type',
        
        # 통계 카드
        'total_transactions': '📊 Total Transactions',
        'total_inflow': '📈 Total Inflow',
        'total_outflow': '📉 Total Outflow',
        'net_change': '⚖️ Net Change',
        
        # 차트 제목
        'chart1_title': '📊 Item-wise Inflow vs Outflow',
        'chart2_title': '📈 Stock Status',
        'chart3_title': '📅 Daily Transaction Trend',
        
        # 테이블
        'table_header': '📋 Transaction Details',
        'stats_header': '📊 Detailed Statistics',
        'item_count': 'Number of Items',
        'avg_qty': 'Average Quantity',
        'period': 'Query Period',
        'days': 'days',
        'item_stats_header': '#### Item-wise Statistics',
        'total_qty': 'Total Qty',
        'transaction_count': 'Transactions',
        
        # 레이블
        'item': 'Item',
        'qty': 'Quantity',
        'date': 'Date',
        'type': 'Type',
        'stock': 'Current Stock',
        'current_stock': 'Current Stock',
        
        # 메시지
        'no_data': 'No data to display.',
        'select_items': 'Select 5 or fewer items to view the stock chart.',
        'upload_info': '📤 Upload an Excel file from the left sidebar.',
        'error_columns': '❌ Required columns are missing. Check the following:',
        'error_cols_list': '- Date, Item Name, Quantity, Transaction Type',
        'error_file': '❌ Error processing file:',
        'error_hint': '💡 Verify that the Excel file is in the correct format.',
        'warning_no_data': '⚠️ No data to display.',
        
        # 푸터
        'footer_text': '🔬 Laboratory Consumables Dashboard | Last Update:',
        'last_update': 'Last Update:',
    }
}

# ═══════════════════════════════════════════════════════════════
# Session State 초기화
# ═══════════════════════════════════════════════════════════════

if 'language' not in st.session_state:
    st.session_state.language = 'ko'

def get_text(key):
    """다국어 텍스트 반환"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

# ═══════════════════════════════════════════════════════════════
# 페이지 설정
# ═══════════════════════════════════════════════════════════════

st.set_page_config(
    page_title=get_text('page_title'),
    page_icon=get_text('page_icon'),
    layout="wide",
    initial_sidebar_state="expanded"
)

# 커스텀 CSS
st.markdown("""
<style>
    .stMetric {
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid rgba(128, 128, 128, 0.3);
    }
    .stMetric label {
        font-size: 14px !important;
    }
    .lang-button {
        padding: 8px 16px;
        border-radius: 4px;
        border: 1px solid rgba(128, 128, 128, 0.4);
        cursor: pointer;
        font-weight: bold;
    }
    .lang-button.active {
        background-color: #6c5ce7;
        border-color: #6c5ce7;
        color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# 언어 선택 버튼 (우측 상단)
# ═══════════════════════════════════════════════════════════════

col_title, col_lang = st.columns([0.85, 0.15])

with col_title:
    st.title(get_text('main_title'))

with col_lang:
    st.markdown("**Language / 언어**")
    col_ko, col_en = st.columns(2)
    
    with col_ko:
        if st.button(
            "🇰🇷 KOR",
            key="lang_ko",
            use_container_width=True,
            help="한국어로 변경"
        ):
            st.session_state.language = 'ko'
            st.rerun()
    
    with col_en:
        if st.button(
            "🇺🇸 ENG",
            key="lang_en",
            use_container_width=True,
            help="Change to English"
        ):
            st.session_state.language = 'en'
            st.rerun()

# 현재 언어 표시
col_blank, col_current = st.columns([0.92, 0.08])
with col_current:
    lang_display = "한국어" if st.session_state.language == 'ko' else "English"
    st.caption(f"📍 {lang_display}")

st.divider()

# ═══════════════════════════════════════════════════════════════
# 사이드바: 파일 업로드
# ═══════════════════════════════════════════════════════════════

with st.sidebar:
    st.header(get_text('upload_header'))
    uploaded_file = st.file_uploader(
        get_text('upload_label'),
        type=['xlsx', 'xls'],
        help=get_text('upload_help')
    )

# ═══════════════════════════════════════════════════════════════
# 파일 업로드 확인
# ═══════════════════════════════════════════════════════════════

if uploaded_file is not None:
    try:
        # Excel 읽기 - 실제 헤더는 3행(0-indexed row 2)
        df = pd.read_excel(uploaded_file, sheet_name='입출고이력', header=2)
        
        # 컬럼명 정리 (공백 제거)
        df.columns = df.columns.str.strip()
        
        # 컬럼 매핑 (유연한 컬럼명 대응)
        date_col = next((col for col in df.columns 
                        if '거래일자' in str(col) or '날짜' in str(col)), None)
        item_col = next((col for col in df.columns if '품목명' in str(col)), None)
        if item_col is None:
            item_col = next((col for col in df.columns
                            if '품목' in str(col) and '코드' not in str(col)), None)
        qty_col = next((col for col in df.columns 
                       if '수량' in str(col)), None)
        type_col = next((col for col in df.columns 
                        if '거래유형' in str(col) or '유형' in str(col)), None)
        
        if not all([date_col, item_col, qty_col, type_col]):
            st.error(get_text('error_columns'))
            st.error(get_text('error_cols_list'))
            st.stop()
        
        # 데이터 타입 변환
        df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        df[qty_col] = pd.to_numeric(df[qty_col], errors='coerce')
        
        # 결손값 제거
        df = df.dropna(subset=[date_col, item_col, type_col, qty_col])
        
        # ─────────────────────────────────────────
        # 사이드바: 필터 설정
        # ─────────────────────────────────────────
        
        st.sidebar.divider()
        st.sidebar.header(get_text('filter_header'))
        
        # 날짜 범위 필터
        min_date = df[date_col].min().date()
        max_date = df[date_col].max().date()
        
        date_range = st.sidebar.date_input(
            get_text('date_label'),
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
        
        # 필터 적용
        if len(date_range) == 2:
            df_filtered = df[
                (df[date_col].dt.date >= date_range[0]) & 
                (df[date_col].dt.date <= date_range[1])
            ].copy()
        else:
            df_filtered = df.copy()
        
        # 품목 필터
        items = sorted(df_filtered[item_col].unique().tolist())
        selected_item = st.sidebar.multiselect(
            get_text('item_label'),
            items,
            default=items[:min(3, len(items))]
        )
        
        if selected_item:
            df_filtered = df_filtered[df_filtered[item_col].isin(selected_item)]
        
        # 거래유형 필터
        types = sorted(df_filtered[type_col].unique().tolist())
        selected_types = st.sidebar.multiselect(
            get_text('type_label'),
            types,
            default=types
        )
        df_filtered = df_filtered[df_filtered[type_col].isin(selected_types)]
        
        # ─────────────────────────────────────────
        # 메인 대시보드
        # ─────────────────────────────────────────
        
        st.divider()
        
        # 통계 카드
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_transactions = len(df_filtered)
            st.metric(
                label=get_text('total_transactions'),
                value=f"{total_transactions:,}"
            )
        
        with col2:
            inflow_qty = df_filtered[
                df_filtered[type_col].str.contains('입고|inflow', na=False, case=False)
            ][qty_col].sum()
            st.metric(
                label=get_text('total_inflow'),
                value=f"{inflow_qty:,.0f}"
            )
        
        with col3:
            outflow_qty = df_filtered[
                df_filtered[type_col].str.contains('출고|outflow', na=False, case=False)
            ][qty_col].sum()
            st.metric(
                label=get_text('total_outflow'),
                value=f"{outflow_qty:,.0f}"
            )
        
        with col4:
            net_change = inflow_qty - outflow_qty
            st.metric(
                label=get_text('net_change'),
                value=f"{net_change:+,.0f}"
            )
        
        st.divider()
        
        # ─────────────────────────────────────────
        # 차트 1, 2: 2열 레이아웃
        # ─────────────────────────────────────────
        
        col1, col2 = st.columns(2)
        
        # 차트 1: 품목별 입출고 비교
        with col1:
            st.subheader(get_text('chart1_title'))
            
            chart_data = df_filtered.groupby([item_col, type_col])[qty_col].sum().reset_index()
            
            if len(chart_data) > 0:
                fig = px.bar(
                    chart_data,
                    x=item_col,
                    y=qty_col,
                    color=type_col,
                    barmode='group',
                    color_discrete_map={'입고': '#00b894', '출고': '#ff6b6b'},
                    labels={qty_col: get_text('qty'), item_col: get_text('item')},
                    height=400
                )
                fig.update_layout(
                    template="plotly",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Arial, sans-serif", size=13),
                    hovermode='x unified',
                    xaxis=dict(
                        showgrid=True,
                        gridwidth=1,
                        gridcolor='rgba(128,128,128,0.3)',
                    ),
                    yaxis=dict(
                        showgrid=True,
                        gridwidth=1,
                        gridcolor='rgba(128,128,128,0.3)',
                    ),
                    legend=dict(
                        font=dict(size=12),
                        bgcolor='rgba(0,0,0,0)'
                    ),
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning(get_text('no_data'))
        
        # 차트 2: 재고 추이 또는 현황
        with col2:
            st.subheader(get_text('chart2_title'))
            
            # 마지막 재고 컬럼 찾기
            stock_col = next((col for col in df.columns 
                            if '재고' in str(col)), None)
            
            if stock_col and len(selected_item) <= 5:
                # 선택된 품목별 마지막 재고
                final_stock = df_filtered.groupby(item_col)[stock_col].last().reset_index()
                final_stock = final_stock.sort_values(stock_col, ascending=False)
                
                fig = px.bar(
                    final_stock,
                    x=item_col,
                    y=stock_col,
                    color=stock_col,
                    color_continuous_scale='RdYlGn',
                    labels={item_col: get_text('item'), stock_col: get_text('current_stock')},
                    height=400
                )
                fig.update_layout(
                    template="plotly",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Arial, sans-serif", size=13),
                    hovermode='x',
                    xaxis=dict(
                        showgrid=True,
                        gridwidth=1,
                        gridcolor='rgba(128,128,128,0.3)',
                    ),
                    yaxis=dict(
                        showgrid=True,
                        gridwidth=1,
                        gridcolor='rgba(128,128,128,0.3)',
                    ),
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info(get_text('select_items'))
        
        st.divider()
        
        # ─────────────────────────────────────────
        # 차트 3: 시간대별 거래량
        # ─────────────────────────────────────────
        
        st.subheader(get_text('chart3_title'))
        
        daily_data = df_filtered.groupby([date_col, type_col])[qty_col].sum().reset_index()
        
        fig = px.bar(
            daily_data,
            x=date_col,
            y=qty_col,
            color=type_col,
            barmode='group',
            color_discrete_map={'입고': '#00b894', '출고': '#ff6b6b'},
            labels={date_col: get_text('date'), qty_col: get_text('qty'), type_col: get_text('type')},
            height=350
        )
        fig.update_layout(
            template="plotly",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Arial, sans-serif", size=13),
            hovermode='x unified',
            xaxis=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(128,128,128,0.3)',
            ),
            yaxis=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(128,128,128,0.3)',
            ),
            legend=dict(
                font=dict(size=12),
                bgcolor='rgba(0,0,0,0)'
            ),
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # ─────────────────────────────────────────
        # 상세 거래 내역 테이블
        # ─────────────────────────────────────────
        
        st.subheader(get_text('table_header'))
        
        # 표시할 컬럼 선택
        display_cols = [date_col, item_col, type_col, qty_col]
        stock_col = next((col for col in df.columns if '재고' in str(col)), None)
        if stock_col:
            display_cols.append(stock_col)
        
        display_df = df_filtered[display_cols].copy()
        display_df = display_df.sort_values(date_col, ascending=False)
        display_df = display_df.reset_index(drop=True)
        
        # 테이블 스타일 적용
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=400
        )
        
        # ─────────────────────────────────────────
        # 상세 통계 (접기 가능)
        # ─────────────────────────────────────────
        
        with st.expander(get_text('stats_header'), expanded=False):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(get_text('item_count'), len(df_filtered[item_col].unique()))
            
            with col2:
                avg_qty = df_filtered[qty_col].mean()
                st.metric(get_text('avg_qty'), f"{avg_qty:.1f}")
            
            with col3:
                days_span = (df_filtered[date_col].max() - df_filtered[date_col].min()).days
                st.metric(get_text('period'), f"{days_span} {get_text('days')}")
            
            st.markdown(get_text('item_stats_header'))
            item_stats = df_filtered.groupby(item_col).agg({
                qty_col: ['sum', 'count']
            }).round(2)
            item_stats.columns = [get_text('total_qty'), get_text('transaction_count')]
            st.dataframe(item_stats, use_container_width=True)
        
        # ─────────────────────────────────────────
        # 푸터
        # ─────────────────────────────────────────
        
        st.divider()
        st.markdown("""
            <div style="text-align: center; color: #8b8fa3; font-size: 0.85rem;">
            """ + get_text('footer_text') + """ """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """
            </div>
        """, unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"{get_text('error_file')} {str(e)}")
        st.info(get_text('error_hint'))
else:
    st.info(get_text('upload_info'))
