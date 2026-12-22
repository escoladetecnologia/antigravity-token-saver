# Antigravity Token Saver

Skill enxuta para o Google Antigravity focada em reduzir até 70% do consumo de tokens na sessão (superando a economia base observada de ~56% ao combinar todas as regras com reaproveitamento de esqueleto inicial), mantendo a qualidade funcional das entregas.

## O que esta skill aplica

1. **Execução em Prompt Único e Definição de Pronto**: consolida tarefa, critérios de aceite e verificação em um único prompt, sem perguntas prévias desnecessárias e sem prompts encadeados/na fila.
2. **Proibição de Subir Servidores via IA**: impede o agente de rodar servidores contínuos (como `npm run dev`), apenas informando o comando para execução manual pelo usuário.
3. **Gestão de Esforço e Roteamento de Modelos**: padroniza esforço `medium` no dia a dia (`high` apenas em exceções) e direciona tarefas simples/visuais para `Hydrogen`, reservando `Neon` ou `Carbon` para lógica complexa.
4. **Preservação de Contexto e `BTW`**: mantém o trabalho na mesma conversa (evitando `clear` ou novas abas) e usa `BTW` para dúvidas sem custo adicional de tokens.
5. **Uso Restrito do `/swarm`**: bloqueia `/swarm` para tarefas pequenas, medianas ou visuais, restringindo-o a demandas grandes ou críticas em produção.
6. **Reaproveitamento de Esqueleto Base**: recomenda partir de estruturas base já salvas ao iniciar projetos do zero.

## Instalação

Copie a pasta `antigravity-token-saver` para o diretório de skills do seu projeto (`.agents/skills/` ou `.agent/skills/`) ou para a pasta global `~/.gemini/config/skills/`:

```text
.agents/skills/antigravity-token-saver/
├── SKILL.md
└── README.md
```

O Antigravity descobre a skill automaticamente a partir do `SKILL.md`.
