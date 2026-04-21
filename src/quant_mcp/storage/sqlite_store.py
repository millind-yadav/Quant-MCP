from typing import List, Sequence
from datetime import date

from sqlalchemy import Date, Float, Integer, String, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from quant_mcp.models.prices import PricePoint
from quant_mcp.models.schema import SchemaResponse, TableSchema
from quant_mcp.storage.base import FeatureStore


class Base(DeclarativeBase):
    pass


class Price(Base):
    __tablename__ = "prices"

    symbol: Mapped[str] = mapped_column(String, primary_key=True)
    date: Mapped[date] = mapped_column(Date, primary_key=True)
    open: Mapped[float] = mapped_column(Float, nullable=False)
    high: Mapped[float] = mapped_column(Float, nullable=False)
    low: Mapped[float] = mapped_column(Float, nullable=False)
    close: Mapped[float] = mapped_column(Float, nullable=False)
    volume: Mapped[int] = mapped_column(Integer, nullable=False)


class SQLiteFeatureStore(FeatureStore):
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self.engine = create_async_engine(db_path, echo=False)
        self.async_session = async_sessionmaker(
            self.engine, expire_on_commit=False, class_=AsyncSession
        )

    async def get_prices(
        self, symbol: str, start_date: date, end_date: date
    ) -> List[PricePoint]:
        async with self.async_session() as session:
            stmt = (
                select(Price)
                .where(
                    Price.symbol == symbol,
                    Price.date >= start_date,
                    Price.date <= end_date,
                )
                .order_by(Price.date.asc())
            )
            result = await session.execute(stmt)
            prices: Sequence[Price] = result.scalars().all()
            return [
                PricePoint(
                    date=p.date,
                    open=p.open,
                    high=p.high,
                    low=p.low,
                    close=p.close,
                    volume=p.volume,
                )
                for p in prices
            ]

    async def list_symbols(self) -> List[str]:
        async with self.async_session() as session:
            stmt = select(Price.symbol).distinct().order_by(Price.symbol)
            result = await session.execute(stmt)
            return list(result.scalars().all())

    async def get_schema(self) -> SchemaResponse:
        return SchemaResponse(
            tables=[
                TableSchema(
                    table_name="prices",
                    columns=[
                        "symbol",
                        "date",
                        "open",
                        "high",
                        "low",
                        "close",
                        "volume",
                    ],
                ),
            ],
            version=None,
        )