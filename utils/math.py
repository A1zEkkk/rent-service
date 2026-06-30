from decimal import Decimal
from datetime import date

def calculate_cluster_price(cpu_limit_points, storage, ram_limit_mb: int, end_rent: date) -> Decimal:
    cpu_limit_points = Decimal(cpu_limit_points)
    storage = Decimal(storage/1000)
    ram_limit_mb = Decimal(ram_limit_mb)
    count_days = (end_rent - date.today()).days
    return Decimal(Decimal(0.07)*(cpu_limit_points + ram_limit_mb) * storage * count_days)

