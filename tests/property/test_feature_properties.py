from hypothesis import given, strategies as st
from quant_mcp.models.prices import PricePoint

@given(st.dates(), st.floats(min_value=1.0, max_value=1000.0))
def test_price_point_creation(random_date, random_price):
    p = PricePoint(
        date=random_date,
        open=random_price,
        high=random_price,
        low=random_price,
        close=random_price,
        volume=1000
    )
    assert p.open == random_price
