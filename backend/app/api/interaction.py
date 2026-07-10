from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.interaction import (
    InteractionCreate,
    InteractionUpdate,
    InteractionResponse,
)

from app.crud.interaction import (
    create_interaction,
    get_all_interactions,
    get_interaction,
    update_interaction,
    delete_interaction,
)

# Interaction Routes

router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"],
)

# POST /interactions - Create a new interaction
@router.post(
    "/",
    response_model=InteractionResponse,
    status_code=201,
)
def create_new_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db),
):
    return create_interaction(db, interaction)




# GET /interactions - Get all interactions
@router.get(
    "/",
    response_model=list[InteractionResponse],
)
def get_interactions(
    db: Session = Depends(get_db),
):
    return get_all_interactions(db)



# GET /interactions/{interaction_id} - Get interaction by ID
@router.get(
    "/{interaction_id}",
    response_model=InteractionResponse,
)
def get_single_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
):
    interaction = get_interaction(
        db,
        interaction_id,
    )

    if interaction is None:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found",
        )

    return interaction

# PUT /interactions/{interaction_id} - Update an interaction
@router.put(
    "/{interaction_id}",
    response_model=InteractionResponse,
)
def update_existing_interaction(
    interaction_id: int,
    interaction: InteractionUpdate,
    db: Session = Depends(get_db),
):

    updated = update_interaction(
        db,
        interaction_id,
        interaction,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found",
        )

    return updated


# DELETE /interactions/{interaction_id} - Delete an interaction
@router.delete("/{interaction_id}")
def remove_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
):

    deleted = delete_interaction(
        db,
        interaction_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found",
        )

    return {
        "message": "Interaction deleted successfully"
    }