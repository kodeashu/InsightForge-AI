import os
os.environ.setdefault("SKIP_SAMPLE_INDEX", "true")
os.environ.setdefault("DISABLE_CROSS_ENCODER", "true")
import gradio as gr
from backend.app.main import app as fastapi_app

demo = gr.Interface(fn=lambda x: "InsightForge API running. Frontend: https://insightforge-ai.pages.dev", inputs="text", outputs="text", title="InsightForge AI API")
app = gr.mount_gradio_app(fastapi_app, demo, path="/gradio")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
