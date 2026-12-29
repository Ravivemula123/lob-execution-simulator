"""Time-Weighted Average Price (TWAP) execution strategy."""

from typing import List


def generate_twap_schedule(total_quantity: int, num_slices: int) -> List[int]:
    """Split a parent order evenly across time slices.

    Any remainder from integer division is distributed (+1) across the
    earliest slices so the sum always equals total_quantity.
    """
    if total_quantity <= 0:
        raise ValueError("total_quantity must be greater than 0")
    if num_slices <= 0:
        raise ValueError("num_slices must be greater than 0")

    base_size, remainder = divmod(total_quantity, num_slices)
    return [
        base_size + (1 if i < remainder else 0)
        for i in range(num_slices)
    ]
