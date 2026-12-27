
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html

app = FastAPI(docs_url=None)

@app.get("/", include_in_schema=True)
def home():
    return {"message": "FastAPI backend is running successfully"}

@app.get("/about", include_in_schema=True)
def about():
    return {"message": "Welcome to my FastAPI application"}

@app.get("/docs", include_in_schema=False)
def custom_docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="FastAPI Documentation",
        swagger_js_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css"
    )
