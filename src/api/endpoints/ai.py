from fastapi import APIRouter, File, UploadFile, Form

from src.core.dependencies import SessionDep
from src.schemas.shift import ShiftCreate
from src.services.ai_service import ai_service

router = APIRouter(
    prefix='/ai',
)

@router.post("/recognize-schedule")
async def recognize_schedule_view(
    staff_name: str = Form(...),
    file: UploadFile = File(...),
):
    image_bytes = await file.read()
    result = await ai_service.recognize_schedule(image_bytes, staff_name)

    return {"result": result}
