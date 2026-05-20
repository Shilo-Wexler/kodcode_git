"""
Constants module for the roster system.

This module defines the static configuration values used across 
the application, such as allowed working days and valid duty statuses.
"""

ALLOWED_DAYS = frozenset({
    'sunday', 'monday', 'tuesday',
    'wednesday', 'thursday'
})

VALID_STATUSES = frozenset({
    'pending', 'completed', 'missed'
})