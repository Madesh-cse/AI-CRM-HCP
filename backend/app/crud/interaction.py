from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.schemas.interaction import (
    InteractionCreate,
    InteractionUpdate,
)


# CRUD Operations for Interaction
# Create a new interaction
def create_interaction(
    db: Session,
    interaction: InteractionCreate,
):

    db_interaction = Interaction(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        interaction_date=interaction.interaction_date,
        interaction_time=interaction.interaction_time,
        attendees=", ".join(interaction.attendees),
        topics=interaction.topics,
        products=", ".join(interaction.products),
        materials=", ".join(interaction.materials),
        notes=interaction.notes,
        follow_up_date=interaction.follow_up_date,
    )
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

# Get all interactions
def get_all_interactions(db: Session):

    return db.query(Interaction).all()

# Get interaction by ID
def get_interaction(
    db: Session,
    interaction_id: int,
):

    return (
        db.query(Interaction)
        .filter(
            Interaction.id == interaction_id
        )
        .first()
    )

# Update an interaction
def update_interaction(
    db: Session,
    interaction_id: int,
    interaction: InteractionUpdate,
):

    db_interaction = get_interaction(
        db,
        interaction_id,
    )

    if not db_interaction:
        return None

    update_data = interaction.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():

        if key in ["attendees", "products", "materials"]:

            value = ", ".join(value)

        setattr(
            db_interaction,
            key,
            value,
        )

    db.commit()

    db.refresh(db_interaction)

    return db_interaction

# Delete an interaction
def delete_interaction(
    db: Session,
    interaction_id: int,
):

    interaction = get_interaction(
        db,
        interaction_id,
    )

    if not interaction:
        return False

    db.delete(interaction)

    db.commit()

    return True

from app.models.interaction import Interaction


# Get the latest interaction for a given HCP

def get_latest_interaction_by_hcp(
    db: Session,
    hcp_name: str,
):
    """
    Return the latest interaction for a given HCP.
    """

    return (
        db.query(Interaction)
        .filter(Interaction.hcp_name.ilike(hcp_name))
        .order_by(Interaction.created_at.desc())
        .first()
    )


# Update the AI-generated summary for a given interaction
def update_ai_summary(
    db: Session,
    interaction_id: int,
    summary: str,
):

    interaction = get_interaction(
        db,
        interaction_id,
    )

    if not interaction:
        return None

    interaction.ai_summary = summary

    db.commit()

    db.refresh(interaction)

    return interaction