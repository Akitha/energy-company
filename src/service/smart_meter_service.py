from ..repository.smart_meter_repository import (
    smart_meter_repository,
)
from ..repository.price_plan_repository import (
    price_plan_repository,
)


from ..domain.exceptions import MeterAlreadyExistsError, PricePlanNotFoundError

from typing import Any, List


class SmartMeterService:
    async def get_meter_by_identifier(self, meter_id: str):
        return await smart_meter_repository.get_meter_by_identifier(meter_id)

    async def store_meter(self, json: Any):
        # Check duplicate meter
        if await smart_meter_repository.exists(json["meter_id"]):
            raise MeterAlreadyExistsError(json["meter_id"])

        print(json["price_plan_id"])
        # Resolve price plan
        plan = await price_plan_repository.get_by_id(json["price_plan_id"])
        if plan is None:
            raise PricePlanNotFoundError(json["price_plan_id"])

        response = await smart_meter_repository.store_meter(json["meter_id"], json["price_plan_id"])

        return response
