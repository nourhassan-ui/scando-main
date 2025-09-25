{
    'name': 'Vigor - Reviews',
    'version': '18.0.1.0',
    'category': 'Operations',
    'summary': 'Operations Reviews for Vigor',
    'description': """
Submodule for Vigor that contains Operations Review functionality (models, views, security).
    """,
    'author': 'Scando Integrated Solutions',
    'website': 'https://www.scando.solutions',
    'depends': [
        'scando_bpm',
        'mail',
    ],
    'data': [
        'security/ir.model.access.csv',
    'views/menu_views.xml',
        'views/operations_review_views.xml',
        'views/operations_review_line_views.xml',
    'views/review_type_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
