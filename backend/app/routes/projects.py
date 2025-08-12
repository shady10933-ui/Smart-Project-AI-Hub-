from fastapi import APIRouter
router = APIRouter()

@router.get('/{project_id}/overview')
async def overview(project_id: str):
    # Sample static response for demo
    return {'project_id': project_id, 'progress': 42, 'estimated_cost': 125000, 'issues_count': 1}
