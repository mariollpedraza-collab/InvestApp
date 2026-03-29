
from fastapi import APIRouter
from ai.model import predict_signal
from ai.simulation import monte_carlo

router = APIRouter()

@router.get("/predict/{ticker}")
def predict(ticker: str):
    return predict_signal(ticker)

@router.get("/simulate")
def simulate():
    return monte_carlo()
