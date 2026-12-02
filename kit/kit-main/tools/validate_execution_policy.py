#!/usr/bin/env python3
"""Validate a Kit execution policy using only the Python standard library."""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path

ALLOWED_STOPS = {
    "wall_time_exceeded", "tool_call_limit_reached", "token_budget_exceeded",
    "cost_budget_exceeded", "retry_limit_reached", "validation_failed",
    "permission_denied", "output_limit_reached", "manual_cancel",
}
INTEGER_LIMITS = {
    "max_wall_seconds": 1, "max_tool_calls": 0, "max_tokens": 0,
    "max_retries": 0, "max_subagents": 0, "max_parallel_tasks": 1,
    "max_input_bytes": 1, "max_output_bytes": 1,
}
REQUIRED_OBSERVABILITY = {
    "record_run_id": True, "record_status": True, "record_reason_code": True,
    "record_duration_ms": True, "record_cost_as_estimated_when_unconfirmed": True,
    "store_private_chain_of_thought": False, "store_raw_sensitive_payloads": False,
}


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("policy_version") != "1": errors.append("policy_version deve ser '1'")
    if not isinstance(data.get("profile"), str) or not data["profile"].strip(): errors.append("profile obrigatório")
    limits = data.get("limits")
    if not isinstance(limits, dict):
        errors.append("limits deve ser objeto")
        limits = {}
    for name, minimum in INTEGER_LIMITS.items():
        value = limits.get(name)
        if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
            errors.append(f"limits.{name} deve ser inteiro >= {minimum}")
    unknown_limits = set(limits) - (set(INTEGER_LIMITS) | {"max_cost_usd"})
    if unknown_limits:
        errors.append(f"limites desconhecidos: {', '.join(sorted(unknown_limits))}")
    cost = limits.get("max_cost_usd")
    if cost is not None and (isinstance(cost, bool) or not isinstance(cost, (int, float)) or not math.isfinite(cost) or cost < 0):
        errors.append("limits.max_cost_usd deve ser número finito >= 0")
    stops = data.get("stop_conditions")
    if (not isinstance(stops, list) or not stops
            or any(not isinstance(x, str) for x in stops)
            or len(stops) != len(set(stops))
            or any(x not in ALLOWED_STOPS for x in stops)):
        errors.append("stop_conditions deve conter condições válidas, únicas e não vazias")
    obs = data.get("observability")
    if not isinstance(obs, dict) or any(obs.get(k) is not v for k, v in REQUIRED_OBSERVABILITY.items()):
        errors.append("observability não atende ao contrato de privacidade e trilha mínima")
    unknown = set(data) - {"policy_version", "profile", "limits", "stop_conditions", "observability"}
    if unknown: errors.append(f"campos desconhecidos: {', '.join(sorted(unknown))}")
    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv or sys.argv[1:]
    if len(args) != 1:
        print("uso: python tools/validate_execution_policy.py <policy.json>", file=sys.stderr)
        return 2
    path = Path(args[0])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: não foi possível ler JSON: {exc}", file=sys.stderr)
        return 1
    errors = validate(data) if isinstance(data, dict) else ["raiz deve ser objeto"]
    if errors:
        for error in errors: print(f"FAIL: {error}")
        return 1
    print(f"PASS: {path} atende à política de execução v1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
