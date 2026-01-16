import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import platform

# 1. 한글 폰트 설정 (그래프 깨짐 방지)
from matplotlib import font_manager, rc

# 운영체제별 폰트 설정
if platform.system() == 'Windows':
    font_path = "c:/Windows/Fonts/malgun.ttf"
    font_name = font_manager.FontProperties(fname=font_path).get_name()
    rc('font', family=font_name)
elif platform.system() == 'Darwin': # Mac
    rc('font', family='AppleGothic')
else: # Linux/Streamlit Cloud
    rc('font', family='NanumGothic')

plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

st.title("📊 국세청 근로소득 데이터 분석기")

# 데이터 불러오기
file_path = "국세청_근로소득 백분위(천분위) 자료_20241231.csv"

try:
    # 2. 인코딩 설정 추가 (cp949는 한국 엑셀 파일 표준입니다)
    df = pd.read_csv(file_path, encoding='cp949')
    st.success("✅ 데이터를 성공적으로 불러왔습니다!")

    # 데이터 미리 보기
    st.subheader("📝 데이터 확인하기")
    st.dataframe(df.head())

    # 데이터 분석 그래프 그리기
    st.subheader("📉 항목별 분포 그래프")

    # 숫자형 데이터만 필터링 (그래프 분석 대상 자동 선별)
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
    
    if numeric_columns:
        selected_col = st.selectbox("분석할 항목을 선택하세요 :", numeric_columns)

        # 그래프 그리기
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(df[selected_col], ax=ax, color="#cc00ff", kde=True)

        ax.set_title(f"[{selected_col}] 분포 확인")
        ax.set_xlabel(selected_col)
        ax.set_ylabel("빈도수")

        st.pyplot(fig)
    else:
        st.warning("분석할 수 있는 숫자형 데이터가 없습니다.")

except FileNotFoundError:
    st.error(f"❌ '{file_path}' 파일을 찾을 수 없습니다. 파일명을 확인해 주세요.")
except UnicodeDecodeError:
    # UTF-8 에러 시 재시도 안내
    st.error("❌ 파일의 인코딩이 맞지 않습니다. 'cp949' 또는 'euc-kr'을 시도해 보세요.")
except Exception as e:
    st.error(f"❌ 에러가 발생했습니다: {e}")