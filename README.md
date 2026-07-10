# AI Teacher Studio v6.0

AI赋能高校精品微课智能制作平台。

功能架构：
- AI Eye Contact（眼神优化接口）
- 人脸关键点检测
- 视频处理
- 自动字幕接口
- 音频增强接口

## 运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 技术路线

Video -> Face Mesh -> Gaze Correction -> Audio Enhancement -> Subtitle -> Output
