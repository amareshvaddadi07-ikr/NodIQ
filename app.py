"""Main Streamlit entry point for NODIQ.

Loads validated configuration, initializes SQLite, applies the design system,
renders the shared Midnight Navy sidebar, and routes to modular pages.
"""

from __future__ import annotations

import streamlit as st

from components.sidebar import render_sidebar
from components.styles import inject_styles
from components.ui_elements import render_config_warning
from config.settings import get_settings
from core.ai_service import get_ai_status
from database.db import init_db
from modules.ai_assistant import render_ai_assistant
from modules.context_graph import render_context_graph
from modules.dashboard import render_dashboard
from modules.knowledge_hub import render_knowledge_hub
from modules.smart_planner import render_smart_planner


def main() -> None:
    """Configure and render the NODIQ Streamlit application."""
    settings = get_settings()

    st.set_page_config(
        page_title=f"{settings.app_name} — Connect the dots",
        page_icon="◈",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    inject_styles()

    db_ready = False
    db_error: str | None = None
    try:
        init_db(settings.database_path)
        db_ready = True
    except Exception as exc:
        db_error = str(exc)

    ai_status = get_ai_status(settings)

    selected_page = render_sidebar(
        project_root=settings.project_root,
        tagline=settings.tagline,
        db_ready=db_ready,
        ai_status=ai_status,
    )

    if db_error:
        st.error(f"Database initialization failed: {db_error}")
        return

    if not ai_status.configured:
        render_config_warning(ai_status.message)

    if selected_page == "Dashboard":
        render_dashboard(settings, ai_status)
    elif selected_page == "Knowledge Hub":
        render_knowledge_hub(settings)
    elif selected_page == "AI Assistant":
        render_ai_assistant(settings, ai_status)
    elif selected_page == "Context Graph":
        render_context_graph(settings)
    elif selected_page == "Smart Planner":
        render_smart_planner(settings)


if __name__ == "__main__":
    main()
