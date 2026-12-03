/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";

export class GrafanaOdooDashboard extends Component {
    setup() {
        this.grafanaUrl = "http://localhost:3000/d/ad8krns/supervision-odoo?kiosk";
        this.title = "Supervision Odoo";
    }
}
GrafanaOdooDashboard.template = "odoo_supervision.GrafanaDashboard";

export class GrafanaNodeExporterDashboard extends Component {
    setup() {
        this.grafanaUrl = "http://localhost:3000/d/rYdddlPWk/node-exporter-full?kiosk";
        this.title = "Infrastructure Serveur";
    }
}
GrafanaNodeExporterDashboard.template = "odoo_supervision.GrafanaDashboard";

registry.category("actions").add("odoo_supervision.grafana_dashboard", GrafanaOdooDashboard);
registry.category("actions").add("odoo_supervision.node_exporter_dashboard", GrafanaNodeExporterDashboard);