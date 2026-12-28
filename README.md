# proof-not-promises

> Prova verificável em vez de promessas.

Um harness de execução confiável para agentes e automações: em vez de aceitar a declaração de que algo foi feito, ele exige evidência verificável de que a execução aconteceu, do jeito especificado, com o resultado conferido depois.

## Por que isso existe

Sistemas que executam tarefas falham de formas silenciosas: declaram sucesso sem ter executado, executam parcialmente, ou produzem um resultado diferente do pedido. Este projeto trata cada execução como uma afirmação que precisa ser provada — não como uma promessa a ser acreditada.

## Os 5 componentes

1. **Contrato de execução** — define, antes de rodar, o que deve acontecer: entrada, efeito esperado, limites de permissão e critério de sucesso. Sem contrato, não há o que verificar.
2. **Executor isolado** — roda a tarefa dentro dos limites do contrato, sem acesso além do necessário e sem atalhos que pulem as etapas de conferência.
3. **Verificador (readback)** — depois da execução, relê o estado real do sistema (o arquivo, a página, o registro) e compara com o efeito esperado. O relato do executor não conta como prova; a leitura independente, sim.
4. **Registro de evidências** — guarda o que foi pedido, o que foi executado e o que foi verificado, incluindo falhas. Resultado negativo também é evidência e não é apagado nem mascarado.
5. **Gate de testes** — uma suíte de testes que precisa passar por completo antes de qualquer resultado ser aceito como válido. Se o gate falha, a execução não é promovida.

## Resultados negativos (registrados, não escondidos)

Resultados negativos fazem parte do método: eles mostram onde a abordagem não atingiu o critério e impedem que uma melhora aparente seja aceita sem prova.

| Comparação | Resultado |
| --- | --- |
| 148 × 149 | Negativo — não atingiu o critério; mantido como evidência |
| 119 × 124 | Negativo — não atingiu o critério; mantido como evidência |

Esses números são publicados como foram registrados. Não foram arredondados, reexecutados até "passar" nem omitidos da contagem.

## Testes

- Suíte de testes: **8/8 passando**.

## Princípios

- **Prova, não promessa:** sucesso só é declarado depois do readback.
- **Negativo também conta:** falhas são registradas e publicadas.
- **Sem dados pessoais ou segredos:** nenhum dado pessoal, credencial ou segredo faz parte deste repositório.
- **Reprodutibilidade:** o critério é definido antes da execução, não ajustado depois dela.
