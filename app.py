import streamlit as st

st.title("Streamlit 简易 Web 应用")
st.write("这是部署到 Streamlit Community Cloud 的作业")

name = st.text_input("请输入你的名字")
if name:
    st.success(f"你好，{name}！")

num = st.slider("选一个数字", 0, 100)
st.write(f"你选择的数字：{num}")
