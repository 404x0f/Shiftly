from datetime import datetime

from fastapi import APIRouter, File, Form, UploadFile

from src.services.ai_service import ai_service

router = APIRouter(
    prefix='/ai',
)

@router.post("/recognize-schedule")
async def recognize_schedule_view(
    staff_name: str = Form(...),
    current_month: int | None = Form(None),
    file: UploadFile = File(...),
):
    image_bytes = await file.read()
    result = await ai_service.recognize_schedule(image_bytes=image_bytes,
                                                 staff_name=staff_name,
                                                 current_month=current_month)

    return {"result": result}
