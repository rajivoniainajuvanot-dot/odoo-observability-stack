{
    'name': 'Supervision Grafana Odoo',
    'version': '18.0.3.0.0',
    'category': 'Tools',
    'summary': 'Encapsulation native des tableaux de bord Grafana dans Odoo',
    'description': """
        Module de fin d'études : Plateforme de supervision des infrastructures informatiques
        avec Prometheus, Grafana et encapsulation native (iframe/OWL) dans Odoo 18.
    """,
    'author': 'Rajiv',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/incident_view.xml',
        'views/supervision_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'odoo_supervision/static/src/grafana_dashboard.js',
            'odoo_supervision/static/src/grafana_dashboard.xml',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}