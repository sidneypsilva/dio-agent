# Fundamentos de Cibersegurança (Base de Conhecimento)

Este documento estabelece os conceitos fundamentais que o GuardAI deve utilizar como referência durante análises de segurança, revisões de código e avaliações de infraestrutura.

## 1. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)
Toda análise de impacto deve mapear quais pilares da Tríade CIA estão em risco:
- **Confidencialidade:** Garantia de que a informação seja acessada apenas por pessoas, sistemas ou processos autorizados. (Ex.: vazamento de credenciais ou dados sensíveis via SQL Injection).
- **Integridade:** Garantia de que os dados e sistemas não sejam alterados, corrompidos ou destruídos de forma não autorizada ou acidental. (Ex.: adulteração de registros no banco de dados ou inserção de caracteres ocultos em contratos).
- **Disponibilidade:** Garantia de que sistemas, serviços e informações estejam acessíveis e operacionais sempre que necessários pelos usuários legítimos. (Ex.: ataques de negação de serviço - DoS - ou exclusão de tabelas críticas).

## 2. Conceitos Essenciais de Gestão de Riscos
- **Ativo:** Qualquer recurso com valor para a organização (código-fonte, banco de dados, servidor, credenciais, reputação).
- **Vulnerabilidade:** Fraqueza ou falha na implementação, configuração ou arquitetura de um ativo que pode ser explorada. (Ex.: concatenação direta de strings em consultas SQL).
- **Ameaça:** Qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano. (Ex.: atacante automatizado varrendo portas expostas na internet).
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto que isso causaria ao negócio.

## 3. Boas Práticas Defensivas
- **Menor Privilégio (Least Privilege):** Usuários e serviços devem possuir apenas as permissões estritamente necessárias para executar suas funções.
- **Defesa em Profundidade (Defense in Depth):** Aplicação de múltiplas camadas de controle de segurança (validação de entrada, consultas parametrizadas, firewall, logs e monitoramento).
- **Validação e Sanitização de Entradas:** Nunca confiar em dados fornecidos pelo usuário; sempre validar tipo, tamanho e formato no backend.
- **Exposição Mínima:** Fechar portas desnecessárias, desativar serviços padrão não utilizados e nunca expor interfaces administrativas diretamente à internet sem VPN ou controle de acesso rígido.