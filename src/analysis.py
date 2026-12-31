"""Evaluates an invented lab inventory for isolation, access-control, logging, rollback and data-retention safeguards."""
from .core import boolean, choice, positive_int, require_object, rows, text, unique


def assess(data):
    require_object(data, {'max_retention_days', 'assets'}, 'inventory')
    policy = positive_int(data['max_retention_days'], 'max retention', 3650)
    seen, findings = set(), []
    for item in rows(data['assets'], 'assets'):
        require_object(item, {'id', 'owner', 'zone', 'external_route', 'admin_auth', 'logging', 'snapshot', 'retention_days'}, 'asset')
        aid = unique(item['id'], seen, 'asset ID')
        owner = text(item['owner'], 'owner')
        zone = choice(item['zone'], {'isolated-lab', 'shared-lab'}, 'zone')
        external = boolean(item['external_route'], 'outside routing')
        auth = choice(item['admin_auth'], {'mfa', 'password_only', 'shared'}, 'administrative auth')
        logging = boolean(item['logging'], 'logging')
        snapshot = boolean(item['snapshot'], 'snapshot')
        retention = positive_int(item['retention_days'], 'retention days', 3650)
        checks = [
            (zone != 'isolated-lab' or external, 'isolation_gap', 'high', 'Document and verify isolation before authorized use.'),
            (auth != 'mfa', 'admin_auth_gap', 'high', 'Use unique strong administrative authentication.'),
            (not logging, 'logging_gap', 'medium', 'Enable and validate local audit telemetry.'),
            (not snapshot, 'rollback_gap', 'medium', 'Verify a recoverable baseline before testing.'),
            (retention > policy, 'retention_gap', 'low', 'Align synthetic evidence retention with lab policy.'),
        ]
        for triggered, control, severity, remediation in checks:
            if triggered:
                findings.append({'asset': aid, 'owner': owner, 'control': control, 'severity': severity, 'remediation': remediation})
    findings.sort(key=lambda f: ({'high': 0, 'medium': 1, 'low': 2}[f['severity']], f['asset'], f['control']))
    return {'mode': 'synthetic-offline', 'assets_reviewed': len(seen), 'findings': findings,
            'high_risk_findings': sum(f['severity'] == 'high' for f in findings),
            'review_state': 'remediation_required' if findings else 'ready_for_human_review'}
