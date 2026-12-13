# Skill: OmniCovert-Forensics

Esta skill integra conceitos de **Perícia Digital, Esteganografia e Análise Criptográfica** ao GuardAI, inspirada no projeto *Técnicas Forenses Criptográficas*.

## Objetivo
Permitir que o agente atue na detecção de canais encobertos (covert channels), caracteres Unicode invisíveis, homóglifos e metadados ocultos em documentos e códigos-fonte, sempre coletando o contexto do perito/usuário antes de emitir laudos padronizados.

## Estrutura
- `SKILL.md`: Roteiro de triagem pericial e emissão de laudos (Técnico, Jurídico ou Acadêmico).
- `scripts/verificador_oculto.py`: Utilitário em Python para varredura local de caracteres de largura zero (`U+200B`, `U+FEFF`, etc.).