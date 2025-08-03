"""Vercel entry point for the FastAPI application."""

from main import app

# Vercel expects the app to be available as a variable
handler = app
