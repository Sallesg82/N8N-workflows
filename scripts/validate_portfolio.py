#!/usr/bin/env python3
"""Valida JSONs do portfólio e referências entre nós dos workflows n8n."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
checked = 0

def validate_workflow(path, data):
    if not isinstance(data, dict) or "nodes" not in data or "connections" not in data:
        return
    nodes, connections = data.get("nodes"), data.get("connections")
    if not isinstance(nodes, list):
        errors.append(f"{path}: 'nodes' deve ser uma lista")
        return
    if not isinstance(connections, dict):
        errors.append(f"{path}: 'connections' deve ser um objeto")
        return
    names = []
    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"{path}: nodes[{i}] não é objeto")
            continue
        for field in ("name", "type", "position", "parameters"):
            if field not in node:
                errors.append(f"{path}: nodes[{i}] sem campo '{field}'")
        if isinstance(node.get("name"), str):
            names.append(node["name"])
    if len(names) != len(set(names)):
        errors.append(f"{path}: nomes de nós duplicados")
    known = set(names)
    for source, outputs in connections.items():
        if source not in known:
            errors.append(f"{path}: nó de origem inexistente '{source}'")
        if not isinstance(outputs, dict):
            errors.append(f"{path}: conexões de '{source}' inválidas")
            continue
        for output_type, groups in outputs.items():
            if not isinstance(groups, list):
                errors.append(f"{path}: saída '{output_type}' inválida")
                continue
            for group in groups:
                if group is None:
                    continue
                if not isinstance(group, list):
                    errors.append(f"{path}: grupo de conexões inválido em '{source}'")
                    continue
                for edge in group:
                    if not isinstance(edge, dict) or edge.get("node") not in known:
                        target = edge.get("node") if isinstance(edge, dict) else "<aresta inválida>"
                        errors.append(f"{path}: destino de conexão inexistente '{target}'")

for folder in ("projects", "templates"):
    base = ROOT / folder
    if base.exists():
        for path in sorted(base.rglob("*.json")):
            checked += 1
            try:
                validate_workflow(path.relative_to(ROOT), json.loads(path.read_text(encoding="utf-8")))
            except Exception as exc:
                errors.append(f"{path.relative_to(ROOT)}: JSON inválido: {exc}")

if errors:
    print("FALHA — problemas encontrados:")
    for error in errors:
        print(" -", error)
    sys.exit(1)
print(f"OK — {checked} arquivos JSON válidos; estrutura e referências de workflows verificadas.")
