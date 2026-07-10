from datetime import datetime, date
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.schemas.interaction import InteractionCreate
from app.crud.interaction import create_interaction
from app.crud.interaction import get_latest_interaction_by_hcp

from langchain_core.messages import HumanMessage

from app.ai.prompts import SUMMARY_PROMPT
from app.services.groq_service import llm

from app.crud.interaction import (
    get_latest_interaction_by_hcp,
    update_ai_summary,
)

def log_interaction_tool(db, extracted_data):

    try:

        interaction = create_interaction(
            db=db,
            interaction=InteractionCreate(**extracted_data)
        )

        # Generate Summary
        summary_result = summarize_interaction_tool(
            db=db,
            extracted_data=
            {
                "hcp_name": interaction.hcp_name
            }
        )

        # Generate Recommendation
        recommendation_result = recommend_next_action_tool(
            db=db,
            extracted_data={
                "hcp_name": interaction.hcp_name
            }
        )

        return {
            "status": "success",
            "message": "Interaction logged successfully.",

            "interaction_id": interaction.id,

            "summary": summary_result.get("summary", ""),

            "recommendation": recommendation_result.get(
                "recommendation",
                ""
            ),

            "data": {
                "id": interaction.id,
                "hcp_name": interaction.hcp_name
            }
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }
    

# Placeholder for future implementation of edit_interaction_tool

from app.crud.interaction import (
    get_latest_interaction_by_hcp,
    update_interaction,
)

from app.schemas.interaction import InteractionUpdate


def edit_interaction_tool(
    db: Session,
    extracted_data: dict,
) -> dict:
    """
    Update the latest interaction for an HCP.
    New information is appended instead of replacing existing data.
    """

    try:

        hcp_name = extracted_data.get("hcp_name")

        if not hcp_name:
            return {
                "status": "error",
                "message": "HCP name is required."
            }

        interaction = get_latest_interaction_by_hcp(
            db,
            hcp_name,
        )

        if not interaction:
            return {
                "status": "error",
                "message": f"No interaction found for {hcp_name}."
            }

        # ---------- Products ----------
        existing_products = []

        if interaction.products:
            existing_products = [
                p.strip()
                for p in interaction.products.split(",")
                if p.strip()
            ]

        for product in extracted_data.get("products", []):

            if product not in existing_products:
                existing_products.append(product)

        # ---------- Materials ----------
        existing_materials = []

        if interaction.materials:
            existing_materials = [
                m.strip()
                for m in interaction.materials.split(",")
                if m.strip()
            ]

        for material in extracted_data.get("materials", []):

            if material not in existing_materials:
                existing_materials.append(material)

        # ---------- Attendees ----------
        existing_attendees = []

        if interaction.attendees:
            existing_attendees = [
                a.strip()
                for a in interaction.attendees.split(",")
                if a.strip()
            ]

        for attendee in extracted_data.get("attendees", []):

            if attendee not in existing_attendees:
                existing_attendees.append(attendee)

        # ---------- Notes ----------
        notes = interaction.notes or ""

        new_notes = extracted_data.get("notes", "")

        if new_notes:

            notes = notes + "\n" + new_notes

        # ---------- Topics ----------
        topics = interaction.topics

        if extracted_data.get("topics"):

            if extracted_data["topics"] not in topics:

                topics = topics + ", " + extracted_data["topics"]

        update = InteractionUpdate(

            attendees=existing_attendees,
            products=existing_products,
            materials=existing_materials,
            notes=notes,
            topics=topics,

            follow_up_date=(
                extracted_data.get("follow_up_date")
                or interaction.follow_up_date
            )
        )

        updated = update_interaction(
            db,
            interaction.id,
            update,
        )

        return {

            "status": "success",
            "interaction_id": updated.id,
            "message": "Interaction updated successfully.",
            "data": {
                "id": updated.id,
                "hcp_name": updated.hcp_name,
            }

        }

    except Exception as e:

        db.rollback()

        return {

            "status": "error",

            "message": str(e),

        }


# Search interaction tool to retrieve the latest interaction for a given HCP

def search_interaction_tool(
    db: Session,
    extracted_data: dict,
):
    """
    Search the latest interaction for an HCP.
    """

    try:

        hcp_name = extracted_data.get("hcp_name")

        if not hcp_name:

            return {
                "status": "error",
                "message": "HCP name is required."
            }

        interaction = get_latest_interaction_by_hcp(
            db,
            hcp_name,
        )

        if not interaction:

            return {
                "status": "error",
                "message": f"No interaction found for {hcp_name}."
            }

        return {

            "status": "success",
            "message": "Interaction found.",
            "interaction": {
                "id": interaction.id,
                "hcp_name": interaction.hcp_name,
                "interaction_type": interaction.interaction_type,
                "interaction_date": (
                    str(interaction.interaction_date)
                    if interaction.interaction_date
                    else None
                ),

                "interaction_time": (
                    str(interaction.interaction_time)
                    if interaction.interaction_time
                    else None
                ),

                "attendees": interaction.attendees,

                "topics": interaction.topics,

                "products": interaction.products,

                "materials": interaction.materials,

                "notes": interaction.notes,

                "follow_up_date": (
                    str(interaction.follow_up_date)
                    if interaction.follow_up_date
                    else None
                ),

                "ai_summary": interaction.ai_summary,

                "created_at": str(interaction.created_at),

            }

        }

    except Exception as e:

        return {

            "status": "error",

            "message": str(e),

        }
    

# summarize interaction tool to generate an AI summary for the latest interaction

def summarize_interaction_tool(
    db: Session,
    extracted_data: dict,
):
    """
    Generate an AI summary for the latest interaction.
    """

    try:

        hcp_name = extracted_data.get("hcp_name")

        if not hcp_name:

            return {
                "status": "error",
                "message": "HCP name is required."
            }

        interaction = get_latest_interaction_by_hcp(
            db,
            hcp_name,
        )

        if not interaction:

            return {
                "status": "error",
                "message": f"No interaction found for {hcp_name}."
            }

        interaction_text = f"""
HCP Name: {interaction.hcp_name}

Interaction Type: {interaction.interaction_type}

Date: {interaction.interaction_date}

Time: {interaction.interaction_time}

Topics: {interaction.topics}

Products: {interaction.products}

Materials: {interaction.materials}

Notes: {interaction.notes}

Follow Up: {interaction.follow_up_date}
"""

        prompt = SUMMARY_PROMPT.format(
            interaction=interaction_text
        )

        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )

        summary = response.content.strip()

        update_ai_summary(
            db,
            interaction.id,
            summary,
        )

        return {

            "status": "success",

            "message": "Summary generated successfully.",

            "interaction_id": interaction.id,

            "summary": summary

        }

    except Exception as e:

        return {

            "status": "error",

            "message": str(e),

        }
    

from app.ai.prompts import NEXT_ACTION_PROMPT

from langchain_core.messages import HumanMessage

from app.services.groq_service import llm
from app.crud.interaction import get_latest_interaction_by_hcp


def recommend_next_action_tool(
    db,
    extracted_data: dict,
):
    """
    Generate AI-powered next action recommendations.
    """

    try:

        hcp_name = extracted_data.get("hcp_name")

        if not hcp_name:
            return {
                "status": "error",
                "message": "HCP name is required."
            }

        interaction = get_latest_interaction_by_hcp(
            db,
            hcp_name,
        )

        if not interaction:
            return {
                "status": "error",
                "message": f"No interaction found for {hcp_name}."
            }

        interaction_text = f"""
HCP Name: {interaction.hcp_name}

Interaction Type: {interaction.interaction_type}

Interaction Date: {interaction.interaction_date}

Topics: {interaction.topics}

Products: {interaction.products}

Materials: {interaction.materials}

Notes: {interaction.notes}

Follow Up Date: {interaction.follow_up_date}
"""

        prompt = NEXT_ACTION_PROMPT.format(
            interaction=interaction_text
        )

        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )

        recommendation = response.content.strip()

        return {
            "status": "success",
            "message": "Recommendation generated successfully.",
            "interaction_id": interaction.id,
            "recommendation": recommendation,
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
        }