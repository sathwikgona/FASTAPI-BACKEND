
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html

app = FastAPI(docs_url=None)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://react-deployment-khaki.vercel.app",
        "https://react-deployment-kjlc0uwbt-sathwikgona.vercel.app",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "FastAPI backend is running successfully"
    }

@app.get("/about")
def about():
    return {
        "message": "Welcome to my FastAPI application"
    }

@app.get("/docs", include_in_schema=False)
def custom_docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="FastAPI Documentation",
        swagger_js_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css"
    )
