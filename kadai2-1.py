import streamlit as st
import pandas as pd
from PIL import Image, ImageDraw

# 1. データを保持するための設定（session_state）
# ボタンを押すたびに画面が再読み込みされるため、データを記憶させておきます
if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=["count", "evaluation"])

# テスト用の仮画像を生成する関数
# ※手元に画像ファイルがある場合は、Image.open("red.png") などに置き換えてください
def create_dummy_image(color):
    img = Image.new("RGB", (200, 200), "white")
    draw = ImageDraw.Draw(img)
    draw.ellipse((20, 20, 180, 180), fill=color, outline="black", width=3)
    return img

img_red = create_dummy_image("red")
img_green = create_dummy_image("green")

# 2. 画面を3つの列（col1, col2, col3）に分割
col1, col2, col3 = st.columns(3)

# --- 左の列（col1）：図1ボタンと赤い画像 ---
with col1:
    if st.button("図1"):
        count_num = len(st.session_state.df) + 1
        new_row = pd.DataFrame({"count": [f"{count_num}回目"], "evaluation": ["red"]})
        st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
    
    st.image(img_red, caption="赤い画像")

# --- 真ん中の列（col2）：図2ボタンと緑の画像 ---
with col2:
    if st.button("図2"):
        count_num = len(st.session_state.df) + 1
        new_row = pd.DataFrame({"count": [f"{count_num}回目"], "evaluation": ["green"]})
        st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
        
    st.image(img_green, caption="緑の画像")

# --- 右の列（col3）：結果の表（df）とダウンロードボタン ---
with col3:
    # 表を表示（indexを非表示にするため hide_index=True を指定）
    st.dataframe(st.session_state.df, hide_index=True)

    # 後半の課題：10回以上評価したらCSVダウンロードボタンを表示
    if len(st.session_state.df) >= 10:
        csv = st.session_state.df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="CSVをダウンロード",
            data=csv,
            file_name="evaluation_result.csv",
            mime="text/csv",
        )