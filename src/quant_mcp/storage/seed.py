import asyncio
import os
from datetime import datetime, timedelta
import yfinance as yf
from quant_mcp.storage.sqlite_store import Price, Base
from quant_mcp.config import get_settings
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.dialects.sqlite import insert

SYMBOLS = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA", "JPM", "SPY", "QQQ"]

async def seed_database() -> None:
    """"Seed SQLite database with yfinance data."""
    settings = get_settings()
    db_url = settings.database_url
    
    if db_url.startswith("sqlite+aiosqlite:///"):
        path = db_url.split("///")[-1]
        db_dir = os.path.dirname(path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
            
    engine = create_async_engine(db_url, echo=False)
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
    end_date = datetime.now()
    start_date = end_date - timedelta(days=5 * 365)
    
    df = yf.download(
        tickers=SYMBOLS,
        start=start_date.strftime("%Y-%m-%d"),
        end=end_date.strftime("%Y-%m-%d"),
        group_by="ticker",
    )
    
    for symbol in SYMBOLS:
        symbol_df = df[symbol].dropna(how="all")
        if symbol_df.empty:
            continue
            
        rows_to_insert = []
        for index, row in symbol_df.iterrows():
            dt = index.to_pydatetime()
            if dt.tzinfo is not None:
                dt = dt.replace(tzinfo=None)
                
            rows_to_insert.append({
                "symbol": symbol,
                "date": dt.date(),
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": int(float(row["Volume"])),
            })
            
        if not rows_to_insert:
            continue
            
        stmt = insert(Price).values(rows_to_insert)
        stmt = stmt.on_conflict_do_update(
            index_elements=["symbol", "date"],
            set_={
                "open": stmt.excluded.open,
                "high": stmt.excluded.high,
                "low": stmt.excluded.low,
                "close": stmt.excluded.close,
                "volume": stmt.excluded.volume,
            }
        )
        
        async with engine.begin() as conn:
            await conn.execute(stmt)
            
        print(f"Seeded {len(rows_to_insert)} rows for {symbol}")

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(seed_database())
