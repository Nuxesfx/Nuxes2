
import os
import secrets
from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(
    title="NEXUS API",
    description="Demo-only trading assistant backend",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://nuxesfx.github.io"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-Nexus-Api-Key"],
)

class TradeSignal(BaseModel):
    model_config = ConfigDict(extra="forbid")

    signal_id: str = Field(min_length=1, max_length=100)
    symbol: Literal["EURUSD", "GBPUSD", "XAUUSD", "BTCUSD"]
    direction: Literal["BUY", "SELL"]
    timeframe: Literal["M15"]
    strategy_mode: Literal["TREND", "RANGE", "BREAKOUT"]
    entry_price: float = Field(gt=0)
    stop_loss: float = Field(gt=0)
    take_profit: float = Field(gt=0)
    confidence: float = Field(ge=0, le=100)
    created_at_utc: datetime
    expires_at_utc: datetime
    rationale: str = Field(min_length=1, max_length=1000)


def authenticate(api_key: str | None):
    expected_key = os.getenv("NEXUS_API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=503,
            detail="API authentication is not configured"
        )

    if not api_key or not secrets.compare_digest(
        api_key, expected_key
    ):
        raise HTTPException(
            status_code=401,
            detail="Authentication failed"
        )


@app.get("/")
def home():
    return {
        "project": "NEXUS",
        "status": "DEVELOPMENT",
        "environment": "DEMO_ONLY",
        "trading_enabled": False
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/api/v1/status")
def system_status():
    return {
        "project": "NEXUS",
        "environment": "DEMO_ONLY",
        "system_state": "DEVELOPMENT",
        "market_data": "NOT_CONNECTED",
        "strategy_engine": "NOT_RUNNING",
        "risk_engine": "NOT_RUNNING",
        "mt5_connection": "NOT_CONNECTED",
        "automated_trading_enabled": False,
        "emergency_stop": True
    }


@app.post("/api/v1/signals/validate")
def validate_signal(
    signal: TradeSignal,
    x_nexus_api_key: str | None = Header(default=None)
):
    authenticate(x_nexus_api_key)

    now = datetime.now(timezone.utc)

    if signal.created_at_utc.tzinfo is None:
        raise HTTPException(
            status_code=400,
            detail="Creation time must include a timezone"
        )

    if signal.expires_at_utc.tzinfo is None:
        raise HTTPException(
            status_code=400,
            detail="Expiry time must include a timezone"
        )

    if signal.expires_at_utc <= now:
        raise HTTPException(
            status_code=422,
            detail="Signal has expired"
        )

    if signal.created_at_utc > now:
        raise HTTPException(
            status_code=422,
            detail="Signal creation time is in the future"
        )

    if signal.expires_at_utc <= signal.created_at_utc:
        raise HTTPException(
            status_code=422,
            detail="Invalid signal expiry"
        )

    entry = signal.entry_price
    stop = signal.stop_loss
    target = signal.take_profit

    if signal.direction == "BUY":
        valid_prices = stop < entry < target
    else:
        valid_prices = target < entry < stop

    if not valid_prices:
        raise HTTPException(
            status_code=422,
            detail="Invalid entry, stop-loss or take-profit order"
        )

    risk = abs(entry - stop)
    reward = abs(target - entry)
    reward_risk = reward / risk

    if reward_risk < 1.5:
        raise HTTPException(
            status_code=422,
            detail="Reward-to-risk is below 1.5"
        )

    return {
        "signal_id": signal.signal_id,
        "validation": "PASSED",
        "reward_to_risk": round(reward_risk, 2),
        "execution": "NOT_AUTHORIZED",
        "environment": "DEMO_ONLY",
        "message": "Basic validation only. Independent risk approval and MT5 checks are still required."
    }
