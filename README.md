# Odoo Observability Stack (`odoo_supervision`)

Stack complète d'observabilité, de supervision et d'alerting pour **Odoo 18.0** déployée via Docker Compose, réalisée dans le cadre d'un projet stage.

Ce dépôt inclut le module personnalisé `odoo_supervision` permettant d'intégrer directement les tableaux de bord **Grafana** dans Odoo, d'exposer des métriques applicatives à **Prometheus** et de centraliser les incidents via un webhook dédié (`supervision.incident`).

---

## Architecture & Composants

| Service | Rôle | Port / Endpoint principal |
| :--- | :--- | :--- |
| **Odoo 18.0** | Application métier et module `odoo_supervision` | `http://localhost:8069` |
| **PostgreSQL 15** | Base de données Odoo (`supervision-Odoo`) | Interne (`5432`) |
| **Prometheus** | Collecte et stockage des métriques (`UP`/`DOWN`) | `http://localhost:9090` |
| **Grafana** | Visualisation, alertes SMTP et exploration Loki | `http://localhost:3000` |
| **Loki** | Centralisation des journaux Docker Compose | Interne |
| **Node Exporter** | Métriques système (CPU, RAM, réseau, swap) | Interne (`9100`) |
| **Postgres Exporter** | Métriques de la base PostgreSQL | Interne (`9187`) |
| **Blackbox Exporter** | Sondes de disponibilité HTTP (`odoo-http`) | Interne (`9115`) |

---

## Installation

### Prérequis
- **Docker** et **Docker Compose** installés sur le poste hôte.
- Un compte **SMTP** (ex. Gmail avec mot de passe d'application) si vous souhaitez activer les notifications par e-mail depuis Grafana.

### Déploiement de la stack
1. Cloner le dépôt et se placer dans le répertoire du projet :
   ```bash
   git clone [https://github.com/rajivoniainajuvanot-dot/odoo-observability-stack.git](https://github.com/rajivoniainajuvanot-dot/odoo-observability-stack.git)
   cd odoo-observability-stack