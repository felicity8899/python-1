import os
import uvicorn


if __name__ == "__main__":
    cs_name = os.environ.get("CODESPACE_NAME")
    cs_domain = os.environ.get("GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN", "app.github.dev")
    if cs_name:
        print("\n=== PySprint (GitHub Codespaces) ===")
        print(f"URL: https://{cs_name}-8000.{cs_domain}/")
        print("If the browser shows HTTP 404 on API calls, set port 8000 visibility to Public:")
        print(f"  gh codespace ports visibility 8000:public -c {cs_name}")
        print("====================================\n")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
