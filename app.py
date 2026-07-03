import streamlit as st
import urllib.parse

st.set_page_config(page_title="Perfume Diagnostic", page_icon="✨")

st.title("✨ 香水診断 Webアプリ")
st.write("あなたの性格や好みから、ぴったりの香りの系統と具体的な香水を提案します。")

# データベースの定義
rec_db = {
    "citrus": {"name": "シトラス", "item": "ジョーマローン ライムバジル＆マンダリン", "desc": "清潔感あふれるクリアな香り。"},
    "aromatic": {"name": "アロマティック", "item": "ロクシタン セドラ", "desc": "自然体で知的な印象を与えるハーブの香り。"},
    "floral": {"name": "フローラル", "item": "ミスディオール ブルーミングブーケ", "desc": "多幸感に満ちたエレガントな花の香り。"},
    "woody": {"name": "ウッディ", "item": "メゾンマルジェラ レイジーサンデーモーニング", "desc": "落ち着いた大人の包容力を感じさせる香り。"},
    "fougere": {"name": "フゼア", "item": "シャネル エゴイスト プラチナム", "desc": "伝統的で凛とした強さを持つ品格ある香り。"},
    "chypre": {"name": "シプレ", "item": "ディオール グリ ディオール", "desc": "洗練された都会的な神秘性を纏う香り。"},
    "oriental": {"name": "オリエンタル", "item": "イヴ・サンローラン リブレ", "desc": "魅惑的で官能的なバニラとスパイスの香り。"}
}

# ユーザー入力
with st.sidebar:
    st.header("診断クエスチョン")
    q1 = st.radio("Q1. 与えたい印象は？", ["清潔感", "華やか", "誠実・知的", "個性的・ミステリアス"])
    q2 = st.radio("Q2. ファッションスタイルは？", ["カジュアル", "上品・エレガント", "フォーマル", "モード"])
    q3 = st.radio("Q3. 好きなニュアンスは？", ["さっぱり", "甘い", "渋い"])

# 簡易ロジック
if st.button("診断する"):
    # 診断結果の決定（デモ用簡易ロジック）
    if q1 == "清潔感": result_key = "citrus"
    elif q1 == "華やか": result_key = "floral"
    elif q1 == "誠実・知的": result_key = "fougere" if q2 == "フォーマル" else "woody"
    else: result_key = "chypre" if q3 == "渋い" else "oriental"
    
    res = rec_db[result_key]
    
    st.success(f"あなたのタイプは： **{res['name']}**")
    st.info(res['desc'])
    
    st.subheader("おすすめの香水")
    st.markdown(f"### {res['item']}")
    
    query = urllib.parse.quote(res['item'])
    st.link_button("Googleで検索", f"https://www.google.com/search?q={query}+購入")
