"""
Configuration module for the Duty Roster System.

This module contains system-wide settings and sensitive credentials.
"""

# Admin password used for initial authentication to load backup data.
# TODO: Consider moving this to environment variables for better security in production.
ADMIN_PASSWD = 'admin'