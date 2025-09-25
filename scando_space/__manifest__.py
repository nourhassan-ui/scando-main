{
    'name': 'Scando Space',
    'version': '1.0',
    'summary': 'A high-level portfolio or container for managing a group of related "Plans".',
    'description': """
Scando Space
============
A high-level portfolio or container for managing a group of related "Plans".
    """,
    'author': 'Scando Integrated Solutions',
    'website': 'https://www.scando.solutions',
    'category': 'Services/Project',
    'depends': ['base', 'mail', 'project'],
    'data': [
        'security/ir.model.access.csv',
        'views/space_space_views.xml',
        'views/space_type_views.xml',
        'views/space_member_role_views.xml',
        'views/space_plan_views.xml',
        'views/space_plan_type_views.xml',
        'views/space_member_views.xml',
        'views/space_stakeholder_views.xml',
        'views/project_project_views.xml',
        'data/space_member_role_data_clean.xml',
    ],
    'installable': True,
    'application': True,
}
