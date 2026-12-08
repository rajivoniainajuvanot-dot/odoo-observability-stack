import json
from odoo import http
from odoo.http import request, Response


class SupervisionMetricsController(http.Controller):

    @http.route('/supervision/metrics', type='http', auth='public', methods=['GET'], csrf=False)
    def prometheus_metrics(self, **kwargs):
        env = request.env(su=True)
        active_users = env['res.users'].search_count([('active', '=', True), ('share', '=', False)])
        active_crons = env['ir.cron'].search_count([('active', '=', True)])
        installed_modules = env['ir.module.module'].search_count([('state', '=', 'installed')])
        open_incidents = env['supervision.incident'].search_count([('state', '!=', 'resolved')])
        critical_incidents = env['supervision.incident'].search_count([
            ('state', '!=', 'resolved'),
            ('severity', '=', 'critical'),
        ])

        lines = [
            '# HELP odoo_active_internal_users Nombre d utilisateurs internes actifs dans Odoo',
            '# TYPE odoo_active_internal_users gauge',
            f'odoo_active_internal_users {active_users}',
            '# HELP odoo_active_crons Nombre de taches planifiees actives',
            '# TYPE odoo_active_crons gauge',
            f'odoo_active_crons {active_crons}',
            '# HELP odoo_installed_modules Nombre de modules Odoo installes',
            '# TYPE odoo_installed_modules gauge',
            f'odoo_installed_modules {installed_modules}',
            '# HELP odoo_supervision_open_incidents Nombre d incidents de supervision non resolus',
            '# TYPE odoo_supervision_open_incidents gauge',
            f'odoo_supervision_open_incidents {open_incidents}',
            '# HELP odoo_supervision_critical_incidents Nombre d incidents critiques ouverts',
            '# TYPE odoo_supervision_critical_incidents gauge',
            f'odoo_supervision_critical_incidents {critical_incidents}',
        ]
        return Response('\n'.join(lines) + '\n', content_type='text/plain; version=0.0.4; charset=utf-8')

    @http.route('/supervision/webhook/alert', type='http', auth='public', methods=['POST'], csrf=False)
    def grafana_webhook(self, **kwargs):
        try:
            raw_data = request.httprequest.data.decode('utf-8') or '{}'
            payload = json.loads(raw_data)
        except Exception:
            payload = {'raw': str(request.httprequest.data)}

        env = request.env(su=True)
        alerts = payload.get('alerts', [])
        created_ids = []

        if alerts:
            for alert in alerts:
                if alert.get('status') == 'resolved':
                    continue
                labels = alert.get('labels', {})
                annotations = alert.get('annotations', {})
                title = labels.get('alertname', 'Alerte Grafana')
                sev = labels.get('severity', 'warning')
                if sev not in ('info', 'warning', 'critical'):
                    sev = 'warning'
                desc = annotations.get('summary') or annotations.get('description') or json.dumps(alert, indent=2)
                inc = env['supervision.incident'].create({
                    'name': title,
                    'source': 'loki' if 'loki' in str(labels).lower() else 'prometheus',
                    'severity': sev,
                    'description': desc,
                })
                created_ids.append(inc.id)
        else:
            inc = env['supervision.incident'].create({
                'name': payload.get('title', 'Alerte externe reçue'),
                'source': 'prometheus',
                'severity': 'warning',
                'description': json.dumps(payload, indent=2),
            })
            created_ids.append(inc.id)

        return Response(
            json.dumps({'status': 'ok', 'created_incidents': created_ids}),
            content_type='application/json',
            status=200,
        )
