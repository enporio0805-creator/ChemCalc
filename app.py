import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(page_title="ChemCalc", page_icon=":smiley:", layout="wide")
st.title("ChemCalc")
st.subheader("化学計算機")
st.write("使いたい計算を選んでください")
menu = st.selectbox("計算メニュー", ["モル濃度の計算", "希釈計算", "分子量の計算", "収率計算","モル計算", "実験データ分析"])
st.write("選択された計算メニュー:", menu)

if menu == "モル濃度の計算":
    st.header("モル濃度計算")
    mol = st.number_input("物質量 (mol)",min_value=0.0)
    volume = st.number_input("体積 (L)",min_value=0.0)
    if volume > 0:
        concentration = mol / volume
        st.success(f"モル濃度:{concentration:.4f} mol/L")

if menu == "希釈計算":
    st.header("希釈計算")
    c1 = st.number_input("初濃度 (C1, mol/L)",min_value=0.0)
    v1 = st.number_input("初体積 (V1, L)",min_value=0.0)
    v2 = st.number_input("最終体積 (V2, L)",min_value=0.0)
    if v2 > 0:
        c2 = (c1 * v1) / v2
        st.success(f"最終濃度 C2: {c2:.4f} mol/L")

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

if menu == "収率計算":
    st.header("収率計算")
    actual= st.number_input("実際の生成物量 (g)",min_value=0.0)
    theoretical= st.number_input("理論的生成物量 (g)",min_value=0.0)
    if theoretical > 0:
        yield_rate = (actual / theoretical) * 100
        st.success(f"収率: {yield_rate:.2f}%")

if menu == "モル計算":
    st.header("モル計算")
    mass = st.number_input("質量 (g)",min_value=0.0)
    molecular_weight = st.number_input("分子量 (g/mol)",min_value=0.0)
    if molecular_weight > 0:
        moles = mass / molecular_weight
        st.success(f"物質量: {moles:.4f} mol")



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
            
    



