import streamlit as st
from modules.video import process_video

st.set_page_config(page_title="AI Teacher Studio", page_icon="🎓")

st.title("🎓 AI Teacher Studio")
st.caption("AI赋能高校精品微课智能制作平台")

video = st.file_uploader("上传教师课程视频", type=["mp4"])

eye = st.checkbox("👁 AI眼神优化", True)
audio = st.checkbox("🎙 人声增强", True)
subtitle = st.checkbox("📝 自动字幕", True)

if video:
    with open("input/temp.mp4","wb") as f:
        f.write(video.read())

    if st.button("🚀 开始生成"):
        result = process_video("input/temp.mp4", eye, audio, subtitle)
        st.success("处理完成")
        st.video(result)
