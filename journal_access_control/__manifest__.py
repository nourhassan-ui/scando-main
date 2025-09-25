# -*- coding: utf-8 -*-

{
    'name': 'Journal Access Control',
    'version': '1.0.0',
    'category': 'Accounting',
    'summary': 'Control user access to specific accounting journals',
    'description': """
Journal Access Control
======================

This module provides granular control over which accounting journals a user can access.

Key Features:
* Add many2many field to user profile for selecting allowed journals
* Control journal visibility with record rules
* Control journal entries and items access
* If no journals are selected, user has access to all journals
* If specific journals are selected, user is restricted to only those journals

    """,
    'author': 'Scando Integrated Solutions',
    'website': 'https://scandosolutions.com',
    'depends': ['base', 'account'],
    'data': [
        'security/journal_access_security.xml',
        'views/res_users_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
