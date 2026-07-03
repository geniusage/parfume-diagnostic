import streamlit as st
import urllib.parse
import random

st.set_page_config(page_title="Ultimate Perfume Hybrid Pro Max", page_icon="💎", layout="wide")

# --- 拡張版ハイブリッドデータベース ---
# price: 1(<10k), 2(10k-25k), 3(>25k)
# design: 'minimal', 'classic', 'elegant', 'modern'
perfume_db = {
    "citrus": {
        "active": [
            {"name": "ジョーマローン ライムバジル＆マンダリン", "desc": "エネルギー全開のあなたに。弾ける柑橘とハーブの刺激。", "price": 2, "design": "minimal"},
            {"name": "SHIRO サボン", "desc": "親しみやすく清潔感あふれる、日常に溶け込む香り。", "price": 1, "design": "minimal"},
            {"name": "トムフォード ネロリ・ポルトフィーノ", "desc": "イタリアの避暑地を彷彿とさせる贅沢なシトラス。", "price": 3, "design": "modern"}
        ],
        "calm": [
            {"name": "エルメス ナイルの庭", "desc": "冷静で知的なあなたに。水辺の瑞々しさを感じさせる洗練。", "price": 2, "design": "classic"},
            {"name": "ディプティック オイエド", "desc": "柚子のような爽やかさとフランボワーズの微かな甘み。", "price": 2, "design": "classic"},
            {"name": "AUX PARADIS #04 Savon", "desc": "軽やかで誰にでも愛される、石鹸のような清潔感。", "price": 1, "design": "minimal"}
        ]
    },
    "floral": {
        "romantic": [
            {"name": "ミスディオール ブルーミングブーケ", "desc": "優しく多幸感あふれる王道のピオニー＆ローズ。", "price": 2, "design": "elegant"},
            {"name": "ジルスチュアート ホワイトフローラル", "desc": "純白の花々に包まれたような、幸福感溢れる甘さ。", "price": 1, "design": "elegant"},
            {"name": "パルファン・ドゥ・マルリー デリナ", "desc": "究極の華やかさと甘さを持つラグジュアリーフローラル。", "price": 3, "design": "elegant"}
        ],
        "independent": [
            {"name": "シャネル N°5 ロー", "desc": "自立した凛とした女性にふさわしい現代の傑作。", "price": 2, "design": "classic"},
            {"name": "バイレード ブランシュ", "desc": "究極の純粋さを表現した、現代的で清潔な香り。", "price": 3, "design": "minimal"},
            {"name": "ZARA ヌードブーケ", "desc": "トレンドを意識した、軽やかで都会的なフローラル。", "price": 1, "design": "modern"}
        ]
    },
    "woody": {
        "minimalist": [
            {"name": "マルジェラ レイジーサンデーモーニング", "desc": "飾らない美しさ。清潔感のあるウッドとムスク。", "price": 2, "design": "minimal"},
            {"name": "イソップ タシット", "desc": "ユズとバジルが織りなす、現代的で知的なウッド。", "price": 2, "design": "minimal"},
            {"name": "無印良品 インテリアフレグランス(ウッド)", "desc": "日常に寄り添う、落ち着いた木の温もり。", "price": 1, "design": "minimal"}
        ],
        "profound": [
            {"name": "ル ラボ サンタル33", "desc": "深い思考と中毒性。スモーキーなサンダルウッド。", "price": 3, "design": "minimal"},
            {"name": "トムフォード ウード・ウッド", "desc": "エキゾチックで重厚な、究極のラグジュアリーウッド。", "price": 3, "design": "modern"},
            {"name": "ディプティック テンポ", "desc": "パチュリをベースにした、洗練された大人のウッド。", "price": 2, "design": "classic"}
        ]
    }
}

st.title("💎 究極のハイブリッド香水診断 Pro Max")
st.write("香り、性格、予算、ボトルのデザインまで。あなたのこだわりを全て分析します。")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🗝️ フル・カスタマイズ・プロファイリング")
    q1 = st.selectbox("1. 理想の印象は？", ["清潔感があり快活", "優雅でロマンティック", "冷静で思慮深い", "情熱的で自信に満ちている"])
    q2 = st.radio("2. 好みの香りのニュアンスは？", ["瑞々しく軽やか", "甘く柔らかい", "ドライでスモーキー"])
    
    st.markdown("--- ")
    st.subheader("💰 予算とライフスタイル")
    budget_str = st.select_slider("3. 予算の目安は？", options=["カジュアル(〜1万円)", "スタンダード(1〜2.5万円)", "ラグジュアリー(2.5万円〜)"])
    budget_map = {"カジュアル(〜1万円)": 1, "スタンダード(1〜2.5万円)": 2, "ラグジュアリー(2.5万円〜)": 3}
    
    st.markdown("--- ")
    st.subheader("🎨 ビジュアルの好み")
    design_str = st.radio("4. 好きなボトルデザインの傾向は？", ["ミニマル・シンプル", "クラシック・伝統的", "エレガント・華やか"])
    design_map = {"ミニマル・シンプル": "minimal", "クラシック・伝統的": "classic", "エレガント・華やか": "elegant"}

with col2:
    st.image("https://images.unsplash.com/photo-1594035910387-fea47794261f?w=400", use_container_width=True)

if st.button("最終鑑定を実行"):
    st.balloons()
    category = "floral"
    if "清潔" in q1: category = "citrus"
    elif "思慮深い" in q1: category = "woody"
    
    trait = "romantic"
    if q2 == "瑞々しく軽やか": trait = "active" if category == "citrus" else "minimalist"
    elif q2 == "ドライでスモーキー": trait = "profound"

    candidates = perfume_db.get(category, perfume_db["floral"]).get(trait, [])
    
    if candidates:
        target_price = budget_map[budget_str]
        target_design = design_map[design_str]
        
        # スコアリング: 予算とデザインの両面から最適なものを選択
        def score_perfume(p):
            p_score = abs(p['price'] - target_price)
            d_score = 0 if p['design'] == target_design else 1
            return p_score + d_score
            
        best_match = min(candidates, key=score_perfume)

        st.markdown("--- ")
        res_c1, res_c2 = st.columns([1, 1])
        with res_c1:
            st.success(f"### 究極の1本：{best_match['name']}")
            st.write(f"**Family:** {category.capitalize()} | **Style:** {trait.capitalize()}")
            st.write(best_match['desc'])
        with res_c2:
            query = urllib.parse.quote(best_match['name'])
            st.link_button("🛒 Googleで購入検索", f"https://www.google.com/search?q={query}+購入")
            st.link_button("📖 Fragranticaレビュー", f"https://www.google.com/search?q={query}+Fragrantica")
