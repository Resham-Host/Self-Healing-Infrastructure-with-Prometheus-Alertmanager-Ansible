from flask import Flask, request, jsonify
import subprocess, json, sys

app = Flask(__name__)

@app.route("/alert", methods=["POST"])
def alert():
    data = request.get_json(force=True, silent=True) or {}
    status = data.get("status")
    alerts = data.get("alerts", [])
    print("== Incoming Alertmanager webhook ==")
    print(json.dumps(data, indent=2))
    sys.stdout.flush()

    # Only act on firing alerts
    if status == "firing":
        # If any firing alert is NginxDown, kick the self-heal
        if any(a.get("labels", {}).get("alertname") == "NginxDown" for a in alerts):
            try:
                out = subprocess.run(
                    ["bash", "/app/run.sh", "restart_nginx"],
                    capture_output=True, text=True, check=False
                )
                print("Ran Ansible. rc=", out.returncode)
                print(out.stdout)
                print(out.stderr)
            except Exception as e:
                print("Error running Ansible:", e)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
