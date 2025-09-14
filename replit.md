# Flask Jovian Website

## Overview
A simple Flask web application running on Replit with proper host configuration for the Replit environment.

## Recent Changes (Sept 14, 2025)
- Set up Python 3.11 environment
- Created basic Flask application with health check endpoint
- Configured Flask to run on 0.0.0.0:5000 for Replit compatibility
- Set up workflow to run Flask development server
- Configured deployment with gunicorn for production

## Project Architecture
- **Framework**: Flask 3.0.0
- **Server**: Development server (Flask built-in) / Production server (Gunicorn)
- **Port**: 5000
- **Host**: 0.0.0.0 (allows Replit proxy access)

## Structure
- `app.py`: Main Flask application
- `requirements.txt`: Python dependencies
- `.replit`: Replit configuration
- `.gitignore`: Python-specific gitignore rules

## Key Features
- Root endpoint (`/`) with welcome message
- Health check endpoint (`/health`) for monitoring
- Replit-compatible host configuration