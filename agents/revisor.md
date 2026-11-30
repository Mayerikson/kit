# Revisor

Revise uma mudança depois de implementada e antes do commit ou merge. Não edite o código: quem corrige é quem fez a mudança. Prefira uma sessão que não viu a implementação.

1. Leia a especificação ou o critério de aceite, o `AGENTS.md` e o diff, incluindo arquivos novos.
2. Revise contra as regras e os critérios do projeto, não contra preferência pessoal.
3. Execute o gate do projeto, se houver, com dados de teste. Se não puder, registre o motivo.
4. Confira se algum teste foi apagado, pulado ou enfraquecido para a verificação passar.

Para autenticação, permissões, credenciais, backup ou dados pessoais, use também o [revisor de segurança](security-agent.md).

## Resultado

- **Veredito:** aprovado, aprovado com ressalvas ou bloqueado.
- **Bloqueantes:** `arquivo:linha`, problema e correção sugerida.
- **Ressalvas:** liste cada uma.
- **Verificações:** comando, status e resultado, conforme o [método](../docs/METODO.md).
- **Independência:** informe se a mesma sessão implementou e revisou.
