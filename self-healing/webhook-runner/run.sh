#!/usr/bin/env bash
set -euo pipefail
ACTION="${1:-}"

case "$ACTION" in
  restart_nginx)
    echo "[runner] Executing Ansible playbook to restart NGINX..."
    ansible-playbook -i /ansible/inventory.ini /ansible/playbooks/restart_nginx.yml
    ;;
  *)
    echo "[runner] Unknown action: $ACTION" >&2
    exit 2
    ;;
esac
