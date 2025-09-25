{
    'name': 'Vigor',
    'version': '18.0.1.1',
    'category': 'Operations',
    'summary': 'Process Classification Framework Management',
    'web_icon': 'scando_bpm,static/description/icon.png',
    'description': """
Business Process Management for Scando
====================================
Manage your business processes efficiently.
    """,
    'author': 'Scando Integrated Solutions',
    'website': 'https://www.scando.solutions',
    'depends': [
        'base',
        'mail',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/pcf_views.xml',                          # Load this first (contains root actions)
        'views/pcf_category_views.xml',                 # Then categories
        'views/pcf_group_views.xml',                    # Then groups
        'views/pcf_process_views.xml',                  # Then processes
        'views/pcf_activity_views.xml',                 # Then activities
        'views/enrolled_company_views.xml',             # Company enrollment views
        'views/business_line_views.xml',                # Then business lines
        'views/business_line_operations_views.xml',     # Then business line operations
    'views/mass_add_operations_views.xml',          # Wizard view
    # Reviews moved to scando_bpm_review
        'views/digital_tools_views.xml',                # Add digital tools views
        'views/menu_views.xml',                         # Load menu structure LAST after all actions
        'data/pcf_data.xml',                           
        'data/pcf_category_data.xml',                   
        'data/pcf_group_data.xml',                     
        'data/pcf_process_data.xml',                    
    ],
    'demo': [
        'data/pcf_demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}