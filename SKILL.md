---
name: antigravity-token-saver
description: >-
  Reduz o consumo de tokens e créditos no Antigravity aplicando execução em
  prompt único, roteamento de modelos e esforço, preservação de contexto e
  proibição de servidores contínuos. Use quando o usuário pedir economia de
  tokens, otimização de sessão ou ativar boas práticas de baixo custo no Antigravity.
---

# Antigravity Token Saver

Regras operacionais para reduzir o gasto de tokens na sessão mantendo a qualidade funcional da entrega.

## Matriz de Decisão Rápida

| Tipo de Tarefa | Modelo | Esforço | `/swarm` |
| :--- | :--- | :--- | :--- |
| Visual, texto, cor, botão, formulário, ordenação simples | `Hydrogen` | `medium` | Não |
| Nova tela/resumo com dados já carregados | `Hydrogen` ou `Neon` | `medium` | Não |
| Lógica complexa ou arquitetura crítica | `Neon` ou `Carbon` | `medium` (`high` só se excepcional) | Não |
| Demanda grande ou crítica em produção (ex.: pagamentos, segurança) | `Neon` ou `Carbon` | `medium` ou `high` | Sim |

## Regras Obrigatórias

1. **Prompt Único e Definição de Pronto**
   - Consolide tarefa, critérios de aceite e Definição de Pronto em um único prompt completo.
   - Evite prompts encadeados ou mensagens na fila (geram reprocessamento e mais que dobram o custo).
   - Execute diretamente sem perguntas prévias desnecessárias.
   - Ao final de alterações de código, rode apenas o build de verificação e garanta que nenhum servidor fique ligado.

2. **Proibição de Subir Servidores**
   - NUNCA execute comandos de inicialização contínua (ex.: `npm run dev`).
   - Informe o comando ao usuário para que ele inicie manualmente no terminal e abra no navegador.

3. **Esforço e Roteamento de Modelos**
   - Use `medium` como esforço padrão diário; reserve `high` apenas para problemas excepcionais.
   - Use `Hydrogen` para tarefas simples/moderadas; reserve `Neon` ou `Carbon` para lógica complexa.

4. **Preservação de Contexto e `BTW`**
   - Permaneça na mesma conversa; evite `clear` ou novas abas por funcionalidade (reiniciar força a releitura do projeto).
   - Use `BTW` para dúvidas sobre o projeto, aproveitando a memória da conversa sem custo adicional de tokens.

5. **Uso Restrito do `/swarm`**
   - Bloqueie `/swarm` em tarefas pequenas, medianas ou puramente visuais.
   - Recomende `/swarm` apenas para demandas grandes ou críticas em produção (pagamentos, alta criticidade de segurança).

6. **Reaproveitamento de Esqueleto Base**
   - Ao iniciar projetos do zero, parta de uma estrutura base (esqueleto) já salva para evitar variação de gasto na criação inicial.

## Fazer vs. Evitar

- **Ajuste visual ou ordenação simples**
  - **Evitar:** Manter `Neon` em `high`, abrir nova aba, pedir um campo por vez e rodar `npm run dev`.
  - **Fazer:** Manter a conversa atual, usar `Hydrogen` em `medium`, enviar um único prompt com todos os critérios, rodar apenas o build de verificação e informar `npm run dev` para o usuário executar.
- **Nova página de resumo com dados já carregados**
  - **Evitar:** Disparar `/swarm` com múltiplos agentes para montar uma tela simples.
  - **Fazer:** Usar `Neon` ou `Hydrogen` em `medium` na mesma conversa, sem `/swarm`, em execução única.
