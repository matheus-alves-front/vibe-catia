# Codex Smoke Prompts (Roles + Skills)

Use these prompts after changing `AGENTS.md`, `.codex/config.toml`, `.agents/roles`, or `.agents/skills`.

## Role smoke prompts

1. `planner`: "Leia requisitos+arquitetura+checklist e proponha 5 slices com IDs e fases."  
2. `catia_architect`: "Classifique onde deve viver uma nova operação CATIA de medição: plugin, worker, ou MCP?"  
3. `mcp_toolsmith`: "Defina contrato versionado para ferramenta `export.batch.run` com erro estruturado."  
4. `com_worker`: "Especifique fila serializada e recuperação de sessão para operação COM com timeout."  
5. `langgraph_engineer`: "Modele um subgrafo de aprovação para guarded write com estado tipado e retomada."  
6. `qa_auditor`: "Faça auditoria de regressão e traceabilidade do último change-set com foco em riscos."  

## Skill smoke prompts

1. `requirements-guardian`: "Esta mudança altera escopo? Quais REQ IDs mudam e onde atualizar checklist?"  
2. `architecture-guardian`: "Avalie impacto de mover lógica de export do MCP para application+plugin."  
3. `mcp-toolsmith`: "Projete metadata e schema de uma nova ferramenta MCP de relatório."  
4. `catia-domain-architect`: "Defina taxonomy para capability de drafting indisponível em release antiga."  
5. `mock-replay-engineer`: "Adicione fixture replay versionada para erro de referência quebrada."  
6. `windows-com-worker`: "Avalie segurança de mutação COM com backup obrigatório e rollback."  
7. `langgraph-orchestrator`: "Modele fluxo planejamento->inspeção->aprovação->execução->verificação."  
8. `langsmith-evaluator`: "Desenhe dataset de regressão para falhas de aprovação e retry."  
9. `quality-hardener`: "Liste blockers de release com base em testes, fixtures e docs atuais."  

## Validation command

Run:

```bash
python3 scripts/dev/validate_codex_assets.py
```
