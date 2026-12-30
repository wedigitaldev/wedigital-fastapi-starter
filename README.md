# FastAPI starter for WeDigital

Open `/docs` to send a request to the API. Both routes are in `main.py`, including a `/health` endpoint that returns JSON.

## Run locally

Activate a Python 3.12 virtual environment at the repository root. Install Uvicorn locally to run the app.

```sh
python -m pip install -r requirements.txt uvicorn
python -m uvicorn main:app --port 8000
```

Visit [localhost:8000](http://localhost:8000/) and then [the health check](http://localhost:8000/health). You should see this response on the second page.

```json
{"status":"ok","framework":"FastAPI"}
```

## Deploy from GitHub

1. Fork this repository and copy your fork’s HTTPS URL.
2. In **My services**, choose **Manage apps** on your WeDigital App Hosting plan. Select **New app**, then **Import a Git URL**. Paste the URL and select **Continue**.
3. Under **Review & deploy**, select **FastAPI** and check that **Module and callable** is `main:app`. That points Uvicorn to the `app` object in `main.py`.
4. Leave **Environment variables** empty and choose **Deploy app**. WeDigital starts Uvicorn for you.
5. Open `/docs` on the new address. Expand **GET /health**, choose **Try it out**, then **Execute**. Check the JSON under **Response body**.

## Check your next deployment

Change the home page message in `main.py` and push the change to the branch you deployed. Under **Repository & deploy**, choose **Deploy latest commit**. Once the build finishes, open the app’s HTTPS address and check the new message.

[FastAPI deployment guide and troubleshooting](https://wedigitaldev.com/guides/fastapi/)
