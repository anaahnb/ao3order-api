from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.core.security import current_user_id
from app.repositories import works as repo
from app.schemas.work import Status, WorkCreate, WorkOut, WorkUpdate
from app.utils.ao3_url import parse_ao3_url

router = APIRouter(prefix="/api/works", tags=["works"])


@router.get("", response_model=list[WorkOut])
def list_works(status: Optional[Status] = None, user_id: str = Depends(current_user_id)):
    return repo.list_works(user_id, status)


@router.post("", response_model=WorkOut, status_code=201)
def create_work(body: WorkCreate, user_id: str = Depends(current_user_id)):
    ao3_work_id, _ = parse_ao3_url(body.ao3_url)

    if repo.get_by_ao3_id(user_id, ao3_work_id):
        raise HTTPException(409, "Esta obra já está na sua biblioteca.")

    return repo.create_work(user_id, {**body.model_dump(), "ao3_work_id": ao3_work_id})


@router.get("/{work_id}", response_model=WorkOut)
def get_work(work_id: UUID, user_id: str = Depends(current_user_id)):
    work = repo.get_work(user_id, str(work_id))
    if not work:
        raise HTTPException(404, "Obra não encontrada.")
    return work


@router.patch("/{work_id}", response_model=WorkOut)
def update_work(work_id: UUID, body: WorkUpdate, user_id: str = Depends(current_user_id)):
    changes = body.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(400, "Nada para atualizar.")

    current = repo.get_work(user_id, str(work_id))
    if not current:
        raise HTTPException(404, "Obra não encontrada.")

    if changes.get("ao3_url") is not None:
        new_id, _ = parse_ao3_url(changes["ao3_url"])
        other = repo.get_by_ao3_id(user_id, new_id)
        if other and other["id"] != current["id"]:
            raise HTTPException(409, "Outra obra da sua biblioteca já usa este link.")
        changes["ao3_work_id"] = new_id

    last = changes.get("last_chapter_read", current["last_chapter_read"])
    total = changes.get("total_chapters", current["total_chapters"])
    if total is not None and last > total:
        raise HTTPException(422, "O último capítulo lido não pode ser maior que o total de capítulos.")

    return repo.update_work(user_id, str(work_id), changes)


@router.delete("/{work_id}", status_code=204)
def delete_work(work_id: UUID, user_id: str = Depends(current_user_id)):
    if not repo.delete_work(user_id, str(work_id)):
        raise HTTPException(404, "Obra não encontrada.")
