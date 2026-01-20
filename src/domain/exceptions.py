class MeterAlreadyExistsError(Exception):
    pass

class PricePlanNotFoundError(Exception):
    pass

class SmartMeterNotFoundError(Exception):
    def __init__(self, meter_id: str):
        self.meter_id = meter_id

    def __str__(self):
        return f"Smart meter not found: {self.meter_id}"