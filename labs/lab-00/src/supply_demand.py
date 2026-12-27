"""Synthetic scaffold utility; no restricted data access or model claims."""


def demand_per_available_courier(pending_orders, available_couriers):
    """Return a simple count ratio; no available couriers means undefined (None)."""
    for value in (pending_orders, available_couriers):
        if type(value) is not int or value < 0:
            raise ValueError("Counts must be nonnegative integers")
    return pending_orders / available_couriers if available_couriers else None
