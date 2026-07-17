from fastapi import FastAPI

app = FastAPI(
    title="StackSprint API",
    description="""
    Hello!!!
    StackSprint is a modern, multi-tenant SaaS Project Management Platform.

    It is designed to help organizations plan, manage, and track projects efficiently
    through workspaces, Kanban boards, sprint planning, analytics, AI-powered insights,
    and real-time collaboration.

    This backend is built using FastAPI and follows a scalable, production-ready architecture.
    """,
    version="1.0.0",
)


@app.get("/", tags=["Home"])
def root():
    return {
        "application": "StackSprint API",
        "version": "1.0.0",
        "status": "Running",
        "message": "Welcome to StackSprint - A Multi-Tenant SaaS Project Management Platform.",
        "documentation": "/docs",
    }