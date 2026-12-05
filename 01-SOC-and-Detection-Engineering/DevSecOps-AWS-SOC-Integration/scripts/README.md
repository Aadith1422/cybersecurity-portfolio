# Automation script inventory

The original report pp. 47–48 lists the following authored automation. Full files were not supplied; these are responsibilities, not newly generated source code. [Original application repository](https://github.com/Aadith1422/DevSecOps-Flask-App).

| Script | Responsibility |
|---|---|
| terraform_security_gate.py | Required Checkov coverage |
| terraform_plan_gate.py | Plan and drift validation |
| dast_security_gate.py | DAST severity gate |
| rollback_security_gate.py | Rollback requirements |
| docker_log_policy.py | Bounded Docker logging |
| jenkins_security_event.py | Structured security telemetry |
| verify_selected_image.sh | Image identity |
| verify_deployment_approval.sh | Approval/context integrity |
| pre_deployment_backup.sh | State and SQLite backup |
| pre_apply_verification.sh | Final security revalidation |
| verify_deployed_runtime.sh | Runtime configuration |
| terraform_provider_manifest.sh | Provider integrity evidence |
| run-zap-staging.sh | ZAP scan and cleanup |
| docker_events.py | Docker event collector |
| flask_events.py | Flask event collector |
| update-trusted-ip.sh | Trusted ingress update |
| wazuh-alert-retention | Dated alert archive retention |
