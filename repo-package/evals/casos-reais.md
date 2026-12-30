# Casos reais de falha — bateria de regressão 
Cada caso: o que aconteceu → regra que impede repetir → como verificar.
Rodar esta lista antes de declarar qualquer frente "rodando" ou entrega "pronta".

1. **Madrugada 28/12**: persistência prometida, reset sem retomada, dono detectou.
   Regra: gatilho agendado + watchdog separado. Verificar: `auditoria.py` verde.
2. **PR US$ 10 expirado (22/12)**: checklist incompleto perdeu prêmio.
   Regra: auditoria anti-perda antes do vencimento. Verificar: checklist assinado em arquivo.
3. **"70 agentes"**: definição contada como execução.
   Regra: só conta o executado com prova. Verificar: lista de saídas reais.
4. **Um revisor = "equipe julgou"**: quórum falso.
   Regra: mínimo 4 nomeados, faltou dispara complementar. Verificar: nomes + respostas.
5. **"Corrigido, agora abre"**: sem prova no aparelho dele.
   Regra: prova na superfície real do usuário. Verificar: captura/confirmação dele.
6. **Rótulo Astra sem prova**: modelo nomeado sem seletor confirmado.
   Regra: rótulo só com prova na tela. Verificar: captura do seletor/cabeçalho.
7. **Comando picado queimando limite**: referências separadas da ordem.
   Regra: um comando completo de uma só vez. Verificar: pacote único anexado.
8. **Caixinha repetida**: pedir sem conferir estado/cofre.
   Regra: conferir antes de pedir. Verificar: estado lido e citado.
9. **Prazo errado passado**: data sem conferir na fonte.
   Regra: data/regra conferidas na fonte antes do primeiro sinal. Verificar: fonte citada.
10. **Submissão inelegível barrada**: método funcionando.
    Regra: elegibilidade/Brasil/saque antes de construir. Verificar: termos lidos.
