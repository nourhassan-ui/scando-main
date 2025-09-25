# -*- coding: utf-8 -*-
{
    'name': 'Scando Theme - Website Blocks',
    'version': '18.0.1.0.0',
    'category': 'Website/Theme',
    'summary': 'Custom website blocks and theme elements for Scando Solutions',
    'description': """
        Scando Theme Module
        ==================
        
        This module provides custom website blocks and theme elements for the Scando Solutions website.
        It includes various reusable blocks that can be used with the website builder.
        
        Features:
        - Custom website blocks
        - Responsive design elements
        - Theme customizations
        - Website builder integration
        - Optimized for Odoo.sh hosting
    """,
    'author': 'Scando Integrated Solutions',
    'website': 'https://www.scando.solutions',
    'depends': [
        'website',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/website_templates.xml',
        'views/valor_hero_section.xml',
        'views/valor_pathways_section.xml',
        'views/valor_services_section.xml',
        'views/valor_why_us_section.xml',
        'views/valor_mission_vision_section.xml',
        'views/valor_process_section.xml',
        'views/valor_clients_section.xml',
        'views/valor_footer_section.xml',
        'views/snippets.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'scando_theme/static/src/css/valor_theme.css',
            'scando_theme/static/src/js/valor_theme.js',
        ],
        'website.assets_wysiwyg': [
            'scando_theme/static/src/css/valor_theme.css',
        ],
    },
    'images': [
        'static/description/icon.png',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
