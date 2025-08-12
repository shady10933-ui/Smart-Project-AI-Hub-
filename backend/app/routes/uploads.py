from fastapi import APIRouter, File, UploadFile, Form
from pathlib import Path
from ..ai.quality_check import analyze_image

router = APIRouter()
UPLOAD_DIR = Path('uploads')
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post('/image')
async def upload_image(file: UploadFile = File(...), project_id: str = Form(...)):
    dest = UPLOAD_DIR / file.filename
    with dest.open('wb') as f:
        f.write(await file.read())
    issues = analyze_image(str(dest))
    return {'status':'ok','filename': file.filename, 'issues': issues}
