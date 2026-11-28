# Projeto-SIGAE
SIGAE WEB: projeto acadêmico para simular o gerenciamento de atendimentos em uma UPA, organizando pacientes, classificação de risco e distribuição médica. Com interface simples e intuitiva, permite cadastros, controle da fila de espera, gestão dos atendimentos e consulta ao histórico de consultas de forma ágil e organizada na web em saúde pública.

Interface web acadêmica para gerenciamento de atendimentos de emergência. O projeto utiliza HTML, CSS e JavaScript puro, sem frameworks.

## Como executar

1. Extraia os arquivos para uma pasta.
2. Abra `index.html` em um navegador atualizado.
3. Cadastre primeiro os médicos e, em seguida, os pacientes para testar a chamada automática.

Os registros ficam salvos no `localStorage` do navegador utilizado. Para iniciar uma demonstração limpa, limpe os dados do site no navegador.

## Regras implementadas na interface

- A fila prioriza o menor número de classificação de risco; em caso de empate, considera a chegada mais antiga e, depois, o menor ID.
- A chamada seleciona um médico disponível com menor quantidade de consultas concluídas; em caso de empate, considera a atribuição mais antiga e, depois, o menor ID.
- Um médico em atendimento não pode receber outra consulta.
- A conclusão libera o médico e incrementa o total de consultas concluídas.
- Cancelamentos não incrementam o contador de consultas concluídas.
- A reclassificação atualiza a posição na fila sem criar outro cadastro.
- O tempo de espera é calculado a partir do horário de chegada e atualizado automaticamente a cada 30 segundos.
- Pacientes aguardando há 30 minutos ou mais recebem um alerta visual no painel e na fila; o alerta não altera a classificação de risco nem a prioridade de atendimento.
- O limite inicial de alerta é de 30 minutos e pode ser ajustado pela constante `limiteEspera` no arquivo `script.js`.
