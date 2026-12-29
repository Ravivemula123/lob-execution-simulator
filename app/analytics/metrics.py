"""Execution quality and slippage metrics."""

from typing import Sequence, Tuple


def average_fill_price(fills: Sequence[Tuple[float, int]]) -> float:
    """Compute volume-weighted average execution price from (price, qty) fills."""
    total_qty = sum(qty for _, qty in fills)
    if total_qty <= 0:
        raise ValueError("total filled quantity must be greater than 0")
    total_notional = sum(price * qty for price, qty in fills)
    return total_notional / total_qty


def slippage_bps(avg_fill: float, arrival_price: float, side: str) -> float:
    """Calculate execution slippage in basis points (positive = worse fill).

    Args:
        avg_fill: Volume-weighted average fill price.
        arrival_price: Benchmark midpoint price when the order arrived.
        side: 'buy' or 'sell'.
    """
    if arrival_price <= 0:
        raise ValueError("arrival_price must be greater than 0")
    side_lower = side.lower()
    if side_lower == "buy":
        return ((avg_fill - arrival_price) / arrival_price) * 10_000.0
    if side_lower == "sell":
        return ((arrival_price - avg_fill) / arrival_price) * 10_000.0
    raise ValueError("side must be 'buy' or 'sell'")
