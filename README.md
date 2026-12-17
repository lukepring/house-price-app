# House Price App

By Luke Pring (A00012218)

A FastAPI web service that predicts California house prices from census
features, packaged with Docker. The model is trained on the scikit-learn
California housing dataset. Version 1 uses a RandomForestRegressor and
version 2 uses a GradientBoostingRegressor.

## Project structure

```
house-price-app/
├── app/
│   ├── __init__.py
│   ├── main.py          FastAPI app: GET /, GET /health, POST /predict
│   ├── schemas.py       Pydantic validation for the request body
│   ├── model.pkl        Trained model (created by train.py)
│   └── static/
│       └── index.html   Simple web form, defaults to Berkeley, CA
├── train.py             Trains the model and saves app/model.pkl
├── requirements.txt
├── Dockerfile           Multi-stage build, runs as a non-root user
├── docker-compose.yml   Container name house-price-api, with health check
└── .dockerignore
```

## Run locally without Docker

```
pip install -r requirements.txt
python train.py
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Then open http://localhost:8000 for the web form, http://localhost:8000/docs
for the Swagger UI and http://localhost:8000/health for the health check.

## Train the v2 model

```
python train.py --model gradient-boosting
```

This retrains with GradientBoostingRegressor and overwrites app/model.pkl.
Running `python train.py` with no argument trains the v1 RandomForest model.

## Build and run with Docker

```
docker compose up -d --build
docker ps
docker exec house-price-api whoami
```

The whoami output should be `appuser`, showing the container does not run
as root.

## Publish v1 to Docker Hub

```
docker build -t lukepringuni/house-price-app:v1 .
docker login
docker push lukepringuni/house-price-app:v1
```

## Publish v2 (Gradient Boosting)

```
docker build --build-arg MODEL=gradient-boosting -t lukepringuni/house-price-app:v2 .
docker push lukepringuni/house-price-app:v2
```

## Deploy to Render

1. Go to the Render dashboard, New + then Web Service.
2. Choose "Deploy an existing image from a registry".
3. Enter the image URL: docker.io/lukepringuni/house-price-app:v1
4. Select the Free instance tier.
5. Click Deploy Web Service. The container listens on the PORT Render gives it, and on 8000 locally.
6. To update to v2 later, change the image URL to the :v2 tag and redeploy.

## API

- GET /health returns {"status": "ok"}
- POST /predict takes JSON features (med_inc, house_age, ave_rooms,
  ave_bedrms, population, ave_occup, latitude, longitude) and returns
  {"predicted_price": ...}. Values are validated in app/schemas.py, so
  invalid values such as a negative house_age return HTTP 422.
