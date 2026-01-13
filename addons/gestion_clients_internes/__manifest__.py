{
    'name': 'Gestion des Clients Internes',
    'version': '1.0',
    'summary': 'Enregistrement et suivi des clients internes',
    'description': """
Module de gestion des clients internes.
Permet l’enregistrement des clients internes,
leur service d’appartenance et le responsable.
""",
    'category': 'Administration',
    'author': 'HIMAFI Salma',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/client_interne_views.xml',
    ],
    'installable': True,
    'application': True,
}
