from fastapi import APIRouter, Depends, HTTPException, status
from ..service.smart_meter_service import SmartMeterService
from ..domain.exceptions import MeterAlreadyExistsError,PricePlanNotFoundError


router = APIRouter(prefix="/smart-meter", tags=["smart-meter"])


def _service() -> SmartMeterService:
    # Simple dependency so we can override in tests later
    return SmartMeterService()


@router.get("/by-meter-identifier/{smart_meter_id}")
async def get_by_meter_identifier(smart_meter_id: str, service: SmartMeterService = Depends(_service)):
    response = await service.get_meter_by_identifier(smart_meter_id)
    if response is None:
        return {"error": "Smart meter not found. Please enter a valid smart meter identifier."}

    return response


@router.post("/store", status_code=status.HTTP_201_CREATED)
async def store_readings(payload: dict, service: SmartMeterService = Depends(_service)):
    try:
        await service.store_meter(payload)
        return {"success": "Added smart meter."}
    except KeyError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except MeterAlreadyExistsError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except PricePlanNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
