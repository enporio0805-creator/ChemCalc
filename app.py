import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from supabase import create_client
supabase=create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
st.set_page_config(page_title="ChemCalc", page_icon=":smiley:", layout="wide")

if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    st.title("ChemCalc ログイン")

    tab1, tab2 = st.tabs(["ログイン", "新規登録"])

    with tab1:
        email = st.text_input("メールアドレス", key="login_email")
        password = st.text_input("パスワード", type="password", key="login_password")

        if st.button("ログイン"):
            try:
                result = supabase.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })
                st.session_state.user = result.user
                st.session_state.access_token = result.session.access_token
                st.session_state.refresh_token = result.session.refresh_token
                supabase.postgrest.auth(st.session_state.access_token)
                st.success("ログイン成功！")
                st.rerun()
            except Exception as e:
                st.error(f"ログインできませんでした: {repr(e)}")

    with tab2:
        new_email = st.text_input("メールアドレス", key="signup_email")
        new_password = st.text_input("パスワード（6文字以上）", type="password", key="signup_password")

        if st.button("新規登録"):
            try:
                result = supabase.auth.sign_up({
                    "email": new_email,
                    "password": new_password
                })
                st.success("登録しました！メール認証が必要な場合は、届いたメールを確認してね。")
            except Exception as e:
                st.error(f"登録できませんでした: {repr(e)}")

    st.stop()

else:
    st.sidebar.write(f"ログイン中: {st.session_state.user.email}")
    if st.sidebar.button("ログアウト"):
        supabase.auth.sign_out()
        st.session_state.user = None
        st.rerun()

if "history" not in st.session_state:
    st.session_state.history = []
st.title("ChemCalc")
st.subheader("化学計算機")
st.write("使いたい計算を選んでください")
menu = st.selectbox("計算メニュー", ["モル濃度の計算", "希釈計算", "分子量の計算", "収率計算","モル計算", "実験データ分析"])
st.write("選択された計算メニュー:", menu)

if menu == "モル濃度の計算":
    st.header("モル濃度計算")
    mol = st.number_input("物質量 (mol)", min_value=0.0)
    volume = st.number_input("体積 (L)", min_value=0.0)

    if volume > 0:
        concentration = mol / volume
        st.success(f"モル濃度:{concentration:.4f} mol/L")

        if st.button("履歴に保存"):
            supabase.postgrest.auth(st.session_state.access_token)
            supabase.table("calculation_history").insert({
                "user_id": st.session_state.user.id,
                "calculation_type": "モル濃度計算",
                "result": f"{concentration:.4f} mol/L"
            }).execute()

            st.success("履歴をクラウドに保存しました！")

    st.success("履歴をクラウドに保存しました！") 

if menu == "希釈計算":
    st.header("希釈計算")
    c1 = st.number_input("初濃度 (C1, mol/L)", min_value=0.0)
    v1 = st.number_input("初体積 (V1, L)", min_value=0.0)
    v2 = st.number_input("最終体積 (V2, L)", min_value=0.0)

    if v2 > 0:
        c2 = (c1 * v1) / v2
        st.success(f"最終濃度 C2: {c2:.4f} mol/L")

        if st.button("履歴に保存"):
            supabase.postgrest.auth(st.session_state.access_token)
            supabase.table("calculation_history").insert({
                "user_id": st.session_state.user.id,
                "calculation_type": "希釈計算",
                "result": f"最終濃度 C2: {c2:.4f} mol/L"
            }).execute()

            st.success("履歴をクラウドに保存しました！")

if menu == "分子量の計算":
    st.header("分子量計算")
    atomic_weights = {
        'H': 1.008,
        'C': 12.01,
        'N': 14.007,
        'O': 15.999,}
    st.write("元素記号と個数を入力してください。例: H2O -> H:2, O:1")
    total=0
    for element,weight in atomic_weights.items():
        count = st.number_input(f"{element}の個数", min_value=0, step=1)
        total += weight * count
    st.success(f"分子量: {total:.3f} g/mol")
    if st.button("履歴に保存"):
        supabase.postgrest.auth(st.session_state.access_token)
        supabase.table("calculation_history").insert({
            "user_id": st.session_state.user.id,
            "calculation_type": "分子量計算",
            "result": f"分子量: {total:.3f} g/mol"
        }).execute()
        st.success("履歴をクラウドに保存しました！")

if menu == "収率計算":
    st.header("収率計算")
    actual = st.number_input("実際の生成物量 (g)", min_value=0.0)
    theoretical = st.number_input("理論的生成物量 (g)", min_value=0.0)

    if theoretical > 0:
        yield_rate = (actual / theoretical) * 100
        st.success(f"収率: {yield_rate:.2f}%")

        if st.button("履歴に保存"):
            supabase.postgrest.auth(st.session_state.access_token)
            supabase.table("calculation_history").insert({
                "user_id": st.session_state.user.id,
                "calculation_type": "収率計算",
                "result": f"収率: {yield_rate:.2f}%"
            }).execute()

            st.success("履歴をクラウドに保存しました！")

st.success("履歴をクラウドに保存しました！")

if menu == "モル計算":
    st.header("モル計算")
    mass = st.number_input("質量 (g)",min_value=0.0)
    molecular_weight = st.number_input("分子量 (g/mol)",min_value=0.0)
    if molecular_weight > 0:
        moles = mass / molecular_weight
        st.success(f"物質量: {moles:.4f} mol")
        if st.button("履歴に保存"):
            supabase.postgrest.auth(st.session_state.access_token)
            supabase.table("calculation_history").insert({
                "user_id": st.session_state.user.id,
                "calculation_type": "モル計算",
                "result": f"物質量: {moles:.4f} mol"
            }).execute()
            st.success("履歴をクラウドに保存しました！")



if menu == "実験データ分析":
    st.header("実験データ分析")
    uploaded_file = st.file_uploader("CSVファイルをアップロードしてください", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("読み込んだデータ")
        st.dataframe(df)
        columns = st.selectbox("グラフ化する列を選択してください", df.select_dtypes(include="number").columns)
        data = df[columns].dropna()
        if len(data) >= 2:
            st.success(f"平均値: {data.mean():.4f}")
            st.write(f"標準偏差: {data.std():.4f}")
            st.write(f"最大値: {data.max():.4f}")
            st.write(f"最小値: {data.min():.4f}")
            st.subheader("測定データのグラフ")
            st.line_chart(data)
        else:
            st.warning("データが不足しています。少なくとも2つのデータポイントが必要です。")

st.divider()
st.header("履歴")  
supabase.postgrest.auth(st.session_state.access_token)
if st.button("履歴を全部消す"):
    supabase.table("calculation_history") \
        .delete() \
        .eq("user_id", st.session_state.user.id) \
        .execute()

    st.success("履歴を全部削除しました！")
    st.rerun()


history_result = supabase.table("calculation_history") \
    .select("*") \
    .eq("user_id", st.session_state.user.id) \
    .order("created_at", desc=True) \
    .execute()

history = history_result.data

if history:
    for i, item in enumerate(history):
        col1, col2 = st.columns([5, 1])

        with col1:
            st.write(item["calculation_type"])
            st.write(item["result"])

        with col2:
            if st.button("削除", key=f"delete_{item['id']}"):
                supabase.postgrest.auth(st.session_state.access_token)
                supabase.table("calculation_history") \
                    .delete() \
                    .eq("id", item["id"]) \
                    .eq("user_id", st.session_state.user.id) \
                    .execute()

                st.success("履歴から削除しました！")
                st.rerun()
else:
    st.info("履歴はありません。")
    



