Self-Healing Infrastructure Project Report
August 24, 2025
Abstract
Introducing a self-healing infrastructure using Docker containers, this project automates
the detection and recovery of service failures, focusing on an NGINX web server. Leveraging Prometheus for monitoring, Blackbox Exporter for external probing, Alertmanager
for alert management, and a Webhook-Runner with Ansible for automation, the system ensures high availability. The setup detects NGINX downtime, triggers alerts, and
executes recovery actions, providing a robust solution for fault tolerance in dynamic
environments.
Introduction
In modern IT infrastructures, ensuring service availability is critical. Downtime can
lead to significant losses, making self-healing systems essential. This project builds a
self-healing infrastructure using open-source tools to monitor an NGINX server, detect
failures, and automatically recover it. The solution integrates real-time monitoring with
automated recovery, suitable for small-scale deployments or as a proof-of-concept for
larger systems.
Tools Used
• Docker: Containerization platform to run services like NGINX, Prometheus, and
Alertmanager.
• Prometheus: Time-series database for monitoring and alerting, collecting metrics
from Blackbox Exporter.
• Blackbox Exporter: Probes external endpoints (e.g., NGINX) to check availability and performance.
• Alertmanager: Manages alerts from Prometheus, routing them to a webhook
receiver.
• NGINX: Web server acting as the monitored service.
• Webhook-Runner: Custom Python Flask app to receive alerts and trigger Ansible playbooks.
1
Self-Healing Infrastructure Report August 24, 2025
• Ansible: Automation tool to execute NGINX restart commands.
• Docker Compose: Orchestrates multi-container Docker applications.
Steps Involved in Building the Project
1. Setup Environment: Installed Docker and Docker Compose on a Linux VM.
2. Configure Docker Compose: Defined services (NGINX, Prometheus, Alertmanager, Blackbox, Webhook-Runner) in docker-compose.yml, mapping ports and volumes.
3. Configure Monitoring: Set up Prometheus with scrape configs for Blackbox and
Node Exporter, and defined alert rules (e.g., NginxDown) in alertrules.yml.Enable Probing :
Conf iguredBlackboxExportertoprobeNGINXviahttp2xxmodule, ensuringprobesuccessmetrics4. Set Up Alerting: Configured Alertmanager with a webhook receiver to route alerts to
Webhook-Runner.
5. Implement Automation: Developed a webhook.py script to restart NGINX and an
Ansible playbook as an alternative.
6. Test Failure and Recovery: Stopped NGINX, verified alert firing in Alertmanager,
and confirmed auto-restart via webhook logs.
7. Validate: Checked probesuccess = 1andresolvedalertspost − recovery.
Conclusion
This project successfully implemented a self-healing infrastructure, demonstrating automated failure detection and recovery for an NGINX server. The integration of Prometheus,
Blackbox Exporter, Alertmanager, and Webhook-Runner with Ansible provides a scalable
model for ensuring service uptime. Future enhancements could include multi-server monitoring, advanced alerting (e.g., email notifications), and load balancing. The solution is
now ready for deployment, with logs and screenshots as proof of functionality.
2