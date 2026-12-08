from odoo import models, fields, api


class SupervisionIncident(models.Model):
    _name = 'supervision.incident'
    _description = 'Incident de Supervision IT'
    _order = 'create_date desc'

    name = fields.Char(string='Titre de l\'incident', required=True)
    source = fields.Selection([
        ('prometheus', 'Métrique Prometheus'),
        ('loki', 'Log Loki'),
        ('odoo', 'Interne Odoo'),
        ('manual', 'Manuel'),
    ], string='Source', default='prometheus', required=True)
    severity = fields.Selection([
        ('info', 'Information'),
        ('warning', 'Avertissement'),
        ('critical', 'Critique'),
    ], string='Sévérité', default='warning', required=True)
    state = fields.Selection([
        ('open', 'Ouvert'),
        ('in_progress', 'En cours'),
        ('resolved', 'Résolu'),
    ], string='État', default='open', required=True)
    description = fields.Text(string='Détails / Payload')
    resolved_date = fields.Datetime(string='Résolu le', readonly=True)

    def action_set_in_progress(self):
        self.write({'state': 'in_progress'})

    def action_resolve(self):
        self.write({
            'state': 'resolved',
            'resolved_date': fields.Datetime.now(),
        })
