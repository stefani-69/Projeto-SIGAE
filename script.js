const chaveDados = 'sigae_dados_v1';
let dados = carregarDados();
let pacienteSelecionado = null;
let acaoPendente = null;

const nomesRisco = {1:'Emergência',2:'Muito urgente',3:'Urgente',4:'Pouco urgente',5:'Não urgente'};
const titulosTelas = {inicio:'Visão geral',pacientes:'Pacientes',atendimentos:'Atendimentos',medicos:'Médicos',historico:'Histórico'};
const limiteEspera = 30 * 60 * 1000;

function carregarDados(){
  try{return JSON.parse(localStorage.getItem(chaveDados)) || {pacientes:[],medicos:[],atendimentos:[],proximoPaciente:1,proximoMedico:1,proximoAtendimento:1};}
  catch{return {pacientes:[],medicos:[],atendimentos:[],proximoPaciente:1,proximoMedico:1,proximoAtendimento:1};}
}

function salvarDados(){localStorage.setItem(chaveDados,JSON.stringify(dados));}
function dataHora(valor=new Date()){return new Intl.DateTimeFormat('pt-BR',{dateStyle:'short',timeStyle:'short'}).format(new Date(valor));}
function tempoEspera(chegada){const minutos=Math.max(0,Math.floor((Date.now()-new Date(chegada).getTime())/60000));const horas=Math.floor(minutos/60);const restantes=minutos%60;return horas?`${horas}h ${restantes}min`:`${minutos} min`;}
function esperaProlongada(paciente){return paciente.situacao==='Aguardando'&&Date.now()-new Date(paciente.chegada).getTime()>=limiteEspera;}
function etiquetaTempoEspera(paciente){return `<span class="tempo-espera ${esperaProlongada(paciente)?'tempo-prolongado':''}" data-chegada="${paciente.chegada}">${tempoEspera(paciente.chegada)}${esperaProlongada(paciente)?' · Atenção':''}</span>`;}
function escapar(valor){return String(valor).replace(/[&<>"']/g,caractere=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[caractere]));}
function mostrarMensagem(texto,erro=false){
  const mensagens=document.getElementById('mensagens');
  const mensagem=document.createElement('div');
  mensagem.className=`mensagem ${erro?'erro':''}`;
  mensagem.textContent=texto;
  mensagens.appendChild(mensagem);
  setTimeout(()=>mensagem.remove(),3500);
}
function situacaoClasse(situacao){return situacao.toLowerCase().replaceAll(' ','-').replace('í','i');}
function etiquetaSituacao(situacao){return `<span class="etiqueta situacao-${situacaoClasse(situacao)}">${escapar(situacao)}</span>`;}
function etiquetaRisco(risco){return `<span class="etiqueta risco-${risco}">${risco} — ${nomesRisco[risco]}</span>`;}
function pacientePorId(id){return dados.pacientes.find(paciente=>paciente.id===id);}
function medicoPorId(id){return dados.medicos.find(medico=>medico.id===id);}
function ordenarFila(){return dados.pacientes.filter(paciente=>paciente.situacao==='Aguardando').sort((a,b)=>a.risco-b.risco||new Date(a.chegada)-new Date(b.chegada)||a.id-b.id);}
function abrirTela(tela){
  document.querySelectorAll('.tela').forEach(secao=>secao.classList.toggle('ativa',secao.id===`tela-${tela}`));
  document.querySelectorAll('.item-menu').forEach(botao=>botao.classList.toggle('ativo',botao.dataset.tela===tela));
  document.getElementById('titulo-pagina').textContent=titulosTelas[tela];
  window.scrollTo({top:0,behavior:'smooth'});
}
function atualizarTudo(){salvarDados();atualizarInicio();atualizarPacientes();atualizarFila();atualizarMedicos();atualizarHistorico();atualizarAlertasEspera();}
function atualizarTemposEspera(){document.querySelectorAll('[data-chegada]').forEach(elemento=>{const chegada=elemento.dataset.chegada;const paciente=dados.pacientes.find(item=>item.chegada===chegada&&item.situacao==='Aguardando');if(paciente)elemento.outerHTML=etiquetaTempoEspera(paciente);});atualizarAlertasEspera();}
function atualizarAlertasEspera(){const pacientes=dados.pacientes.filter(esperaProlongada).sort((a,b)=>new Date(a.chegada)-new Date(b.chegada));const contador=document.getElementById('contador-espera-prolongada');const lista=document.getElementById('lista-espera-prolongada');if(!contador||!lista)return;contador.textContent=`${pacientes.length} alerta${pacientes.length===1?'':'s'}`;lista.innerHTML=pacientes.length?pacientes.map(paciente=>`<div class="item-alerta-espera"><div><strong>${escapar(paciente.nome)}</strong><small>Paciente #${paciente.id} · Aguardando há ${tempoEspera(paciente.chegada)}</small></div><div class="alerta-detalhes">${etiquetaRisco(paciente.risco)}<span class="selo-alerta">Espera prolongada</span></div></div>`).join(''):'<div class="estado-vazio pequeno">Nenhum paciente com espera prolongada.</div>';}

function atualizarInicio(){
  const fila=ordenarFila();
  const emAtendimento=dados.pacientes.filter(paciente=>paciente.situacao==='Em atendimento').length;
  const disponiveis=dados.medicos.filter(medico=>medico.situacao==='Disponível').length;
  const ocupados=dados.medicos.filter(medico=>medico.situacao==='Em atendimento').length;
  document.getElementById('total-espera').textContent=fila.length;
  document.getElementById('total-atendimento').textContent=emAtendimento;
  document.getElementById('total-disponiveis').textContent=disponiveis;
  document.getElementById('total-ocupados').textContent=ocupados;
  const proximoPaciente=fila[0];
  const medicoDisponivel=dados.medicos.some(medico=>medico.situacao==='Disponível');
  const resumoProximo=document.getElementById('resumo-proximo');
  const botaoChamarInicio=document.getElementById('botao-chamar-inicio');
  const statusProximaChamada=document.getElementById('status-proxima-chamada');
  botaoChamarInicio.disabled=!proximoPaciente||!medicoDisponivel;
  if(!proximoPaciente){
    resumoProximo.innerHTML='<div class="estado-vazio pequeno">Nenhum paciente aguardando na fila.</div>';
    statusProximaChamada.textContent='Fila vazia';
  }else{
    resumoProximo.innerHTML=`<div class="proximo-paciente-dados"><div><span class="texto-secundario">Paciente #${proximoPaciente.id}</span><strong>${escapar(proximoPaciente.nome)}</strong><small>Chegada: ${dataHora(proximoPaciente.chegada)} · Espera: <span data-chegada="${proximoPaciente.chegada}">${tempoEspera(proximoPaciente.chegada)}</span></small></div>${etiquetaRisco(proximoPaciente.risco)}</div><p class="aviso-chamada">${medicoDisponivel?'Há médico disponível para realizar a chamada.':'Nenhum médico disponível no momento. O paciente permanece na fila.'}</p>`;
    statusProximaChamada.textContent=medicoDisponivel?'Pronto para chamar':'Sem médico disponível';
  }
  const resumoFila=document.getElementById('resumo-fila');
  resumoFila.innerHTML=fila.length?fila.slice(0,5).map((paciente,index)=>`<div class="medico-resumo"><div><strong>${index+1}. ${escapar(paciente.nome)}</strong><small>ID ${paciente.id} · Chegada ${dataHora(paciente.chegada)} · Espera <span data-chegada="${paciente.chegada}">${tempoEspera(paciente.chegada)}</span></small></div><div class="resumo-fila-etiquetas">${etiquetaRisco(paciente.risco)}${esperaProlongada(paciente)?'<span class="selo-alerta">Espera prolongada</span>':''}</div></div>`).join(''):'<div class="estado-vazio pequeno">Nenhum paciente aguardando.</div>';
  const resumoMedicos=document.getElementById('resumo-medicos');
  resumoMedicos.innerHTML=dados.medicos.length?dados.medicos.slice(0,5).map(medico=>`<div class="medico-resumo"><div><strong>${escapar(medico.nome)}</strong><small>${escapar(medico.registro)} · ${medico.consultasConcluidas} concluídas</small></div>${etiquetaSituacao(medico.situacao)}</div>`).join(''):'<div class="estado-vazio pequeno">Nenhum médico cadastrado.</div>';
}

function atualizarPacientes(){
  const termo=document.getElementById('busca-paciente').value.toLocaleLowerCase('pt-BR');
  const pacientes=[...dados.pacientes].sort((a,b)=>b.id-a.id).filter(paciente=>`${paciente.nome} ${paciente.id}`.toLocaleLowerCase('pt-BR').includes(termo));
  const corpo=document.getElementById('tabela-pacientes');
  corpo.innerHTML=pacientes.length?pacientes.map(paciente=>`<tr><td class="id-texto">#${paciente.id}</td><td><strong>${escapar(paciente.nome)}</strong></td><td>${dataHora(paciente.chegada)}</td><td>${etiquetaRisco(paciente.risco)}</td><td>${etiquetaSituacao(paciente.situacao)}</td><td>${paciente.situacao==='Aguardando'?`<button class="acao-link" data-acao="risco" data-id="${paciente.id}">Alterar urgência</button><button class="acao-link perigo-link" data-acao="cancelar" data-id="${paciente.id}">Cancelar</button>`:'—'}</td></tr>`).join(''):'<tr><td colspan="6" class="sem-registros">Nenhum paciente encontrado.</td></tr>';
}

function atualizarFila(){
  const fila=ordenarFila();
  document.getElementById('contador-fila').textContent=`${fila.length} paciente${fila.length===1?'':'s'}`;
  document.getElementById('tabela-fila').innerHTML=fila.length?fila.map((paciente,index)=>`<tr><td><strong>${index+1}º</strong></td><td class="id-texto">#${paciente.id}</td><td><strong>${escapar(paciente.nome)}</strong></td><td>${dataHora(paciente.chegada)}</td><td>${etiquetaTempoEspera(paciente)}</td><td>${etiquetaRisco(paciente.risco)}</td><td><button class="acao-link" data-acao="risco" data-id="${paciente.id}">Alterar urgência</button><button class="acao-link perigo-link" data-acao="cancelar" data-id="${paciente.id}">Cancelar</button></td></tr>`).join(''):'<tr><td colspan="7" class="sem-registros">Não há pacientes na fila de espera.</td></tr>';
  const atendimentos=dados.pacientes.filter(paciente=>paciente.situacao==='Em atendimento');
  document.getElementById('contador-consultas').textContent=`${atendimentos.length} consulta${atendimentos.length===1?'':'s'}`;
  document.getElementById('tabela-atendimentos').innerHTML=atendimentos.length?atendimentos.map(paciente=>{const atendimento=dados.atendimentos.find(item=>item.pacienteId===paciente.id&&item.situacao==='Em atendimento');const medico=medicoPorId(atendimento?.medicoId);return `<tr><td><strong>${escapar(paciente.nome)}</strong><small class="texto-secundario">ID #${paciente.id}</small></td><td>${medico?escapar(medico.nome):'—'}</td><td>${atendimento?dataHora(atendimento.inicio):'—'}</td><td>${etiquetaRisco(paciente.risco)}</td><td><button class="acao-link" data-acao="concluir" data-id="${paciente.id}">Concluir</button><button class="acao-link perigo-link" data-acao="cancelar" data-id="${paciente.id}">Cancelar</button></td></tr>`;}).join(''):'<tr><td colspan="5" class="sem-registros">Nenhum atendimento em andamento.</td></tr>';
}

function atualizarMedicos(){
  const termo=document.getElementById('busca-medico').value.toLocaleLowerCase('pt-BR');
  const medicos=dados.medicos.filter(medico=>`${medico.nome} ${medico.registro} ${medico.id}`.toLocaleLowerCase('pt-BR').includes(termo));
  document.getElementById('tabela-medicos').innerHTML=medicos.length?medicos.map(medico=>`<tr><td class="id-texto">#${medico.id}</td><td><strong>${escapar(medico.nome)}</strong></td><td>${escapar(medico.registro)}</td><td>${medico.consultasConcluidas}</td><td>${etiquetaSituacao(medico.situacao)}</td><td>${medico.situacao==='Em atendimento'?'Consulta em andamento':`<button class="acao-link" data-acao="disponibilidade" data-id="${medico.id}">${medico.situacao==='Disponível'?'Tornar indisponível':'Tornar disponível'}</button>`}</td></tr>`).join(''):'<tr><td colspan="6" class="sem-registros">Nenhum médico encontrado.</td></tr>';
}

function atualizarHistorico(){
  const termo=document.getElementById('busca-historico').value.toLocaleLowerCase('pt-BR');
  const registros=dados.atendimentos.filter(atendimento=>atendimento.situacao!=='Em atendimento').sort((a,b)=>new Date(b.fim||b.inicio)-new Date(a.fim||a.inicio)).filter(atendimento=>{const paciente=pacientePorId(atendimento.pacienteId);const medico=medicoPorId(atendimento.medicoId);return `${atendimento.id} ${paciente?.id||''} ${paciente?.nome||''} ${medico?.nome||''}`.toLocaleLowerCase('pt-BR').includes(termo);});
  document.getElementById('tabela-historico').innerHTML=registros.length?registros.map(atendimento=>{const paciente=pacientePorId(atendimento.pacienteId);const medico=medicoPorId(atendimento.medicoId);return `<tr><td class="id-texto">#${atendimento.id}</td><td>${paciente?escapar(paciente.nome):'—'} <small class="texto-secundario">Paciente #${atendimento.pacienteId}</small></td><td>${medico?escapar(medico.nome):'Não atribuído'}</td><td>${paciente?dataHora(paciente.chegada):'—'}</td><td>${atendimento.inicio?dataHora(atendimento.inicio):'—'}</td><td>${atendimento.fim?dataHora(atendimento.fim):'—'}</td><td>${etiquetaSituacao(atendimento.situacao)}</td></tr>`;}).join(''):'<tr><td colspan="7" class="sem-registros">Nenhum registro no histórico.</td></tr>';
}

function cadastrarPaciente(evento){
  evento.preventDefault();
  const nome=document.getElementById('nome-paciente').value.trim();
  const risco=Number(document.getElementById('risco-paciente').value);
  if(nome.length<3){mostrarMensagem('Informe o nome completo do paciente.',true);return;}
  if(!nomesRisco[risco]){mostrarMensagem('Selecione uma classificação de risco válida.',true);return;}
  dados.pacientes.push({id:dados.proximoPaciente++,nome,risco,chegada:new Date().toISOString(),situacao:'Aguardando'});
  atualizarTudo();
  evento.target.reset();
  mostrarMensagem('Paciente cadastrado e incluído na fila.');
}

function cadastrarMedico(evento){
  evento.preventDefault();
  const nome=document.getElementById('nome-medico').value.trim();
  const registro=document.getElementById('registro-medico').value.trim();
  const situacao=document.getElementById('status-medico').value;
  if(nome.length<3||registro.length<3){mostrarMensagem('Preencha o nome e o registro profissional corretamente.',true);return;}
  if(dados.medicos.some(medico=>medico.registro.toLocaleLowerCase('pt-BR')===registro.toLocaleLowerCase('pt-BR'))){mostrarMensagem('Já existe um médico cadastrado com esse registro.',true);return;}
  dados.medicos.push({id:dados.proximoMedico++,nome,registro,situacao,consultasConcluidas:0,ultimaAtribuicao:null});
  atualizarTudo();evento.target.reset();mostrarMensagem('Médico cadastrado com sucesso.');
}

function chamarProximo(){
  const fila=ordenarFila();
  const medicos=dados.medicos.filter(medico=>medico.situacao==='Disponível').sort((a,b)=>a.consultasConcluidas-b.consultasConcluidas||new Date(a.ultimaAtribuicao||0)-new Date(b.ultimaAtribuicao||0)||a.id-b.id);
  if(!fila.length){mostrarMensagem('Não há pacientes aguardando na fila.',true);return;}
  if(!medicos.length){mostrarMensagem('Não há médicos disponíveis. O paciente continua na fila.',true);return;}
  const paciente=fila[0];const medico=medicos[0];const agora=new Date().toISOString();
  paciente.situacao='Em atendimento';
  medico.situacao='Em atendimento';medico.ultimaAtribuicao=agora;
  dados.atendimentos.push({id:dados.proximoAtendimento++,pacienteId:paciente.id,medicoId:medico.id,inicio:agora,fim:null,situacao:'Em atendimento'});
  atualizarTudo();mostrarMensagem(`${paciente.nome} chamado(a) para atendimento com ${medico.nome}.`);
}

function concluirAtendimento(id){
  const paciente=pacientePorId(id);const atendimento=dados.atendimentos.find(item=>item.pacienteId===id&&item.situacao==='Em atendimento');
  if(!paciente||!atendimento){mostrarMensagem('Não foi possível localizar o atendimento.',true);return;}
  const medico=medicoPorId(atendimento.medicoId);
  paciente.situacao='Concluído';atendimento.situacao='Concluído';atendimento.fim=new Date().toISOString();
  if(medico){medico.situacao='Disponível';medico.consultasConcluidas++;}
  atualizarTudo();mostrarMensagem('Atendimento concluído. Médico disponível para nova chamada.');
}

function abrirConfirmacao(titulo,texto,acao){
  acaoPendente=acao;document.getElementById('titulo-confirmacao').textContent=titulo;document.getElementById('texto-confirmacao').textContent=texto;document.getElementById('modal-confirmacao').showModal();
}
function cancelarPaciente(id){
  const paciente=pacientePorId(id);if(!paciente)return;
  const agora=new Date().toISOString();
  if(paciente.situacao==='Em atendimento'){
    const atendimento=dados.atendimentos.find(item=>item.pacienteId===id&&item.situacao==='Em atendimento');
    if(atendimento){atendimento.situacao='Cancelado';atendimento.fim=agora;const medico=medicoPorId(atendimento.medicoId);if(medico)medico.situacao='Disponível';}
  }else if(paciente.situacao==='Aguardando'){
    dados.atendimentos.push({id:dados.proximoAtendimento++,pacienteId:paciente.id,medicoId:null,inicio:null,fim:agora,situacao:'Cancelado'});
  }
  paciente.situacao='Cancelado';atualizarTudo();mostrarMensagem('Registro cancelado.');
}
function abrirAlteracaoRisco(id){
  const paciente=pacientePorId(id);if(!paciente||paciente.situacao!=='Aguardando')return;
  pacienteSelecionado=id;document.getElementById('texto-modal-risco').textContent=`Deseja alterar a classificação de risco de ${paciente.nome}? A posição na fila será atualizada automaticamente.`;document.getElementById('novo-risco').value=paciente.risco;document.getElementById('modal-risco').showModal();
}
function alterarDisponibilidade(id){
  const medico=medicoPorId(id);if(!medico||medico.situacao==='Em atendimento')return;
  medico.situacao=medico.situacao==='Disponível'?'Indisponível':'Disponível';atualizarTudo();mostrarMensagem('Disponibilidade do médico atualizada.');
}

function executarAcao(botao){
  const id=Number(botao.dataset.id);const acao=botao.dataset.acao;
  if(acao==='risco')abrirAlteracaoRisco(id);
  if(acao==='cancelar')abrirConfirmacao('Cancelar registro?','Tem certeza de que deseja cancelar este paciente ou atendimento? Essa ação será registrada no histórico.',()=>cancelarPaciente(id));
  if(acao==='concluir')abrirConfirmacao('Concluir atendimento?','Confirma a conclusão desta consulta? O médico ficará disponível para uma nova chamada.',()=>concluirAtendimento(id));
  if(acao==='disponibilidade')alterarDisponibilidade(id);
}

document.querySelectorAll('.item-menu').forEach(botao=>botao.addEventListener('click',()=>abrirTela(botao.dataset.tela)));
document.querySelectorAll('[data-ir]').forEach(botao=>botao.addEventListener('click',()=>abrirTela(botao.dataset.ir)));
document.getElementById('form-paciente').addEventListener('submit',cadastrarPaciente);
document.getElementById('form-medico').addEventListener('submit',cadastrarMedico);
document.getElementById('botao-chamar').addEventListener('click',chamarProximo);
document.getElementById('botao-chamar-inicio').addEventListener('click',chamarProximo);
document.getElementById('busca-paciente').addEventListener('input',atualizarPacientes);
document.getElementById('busca-medico').addEventListener('input',atualizarMedicos);
document.getElementById('busca-historico').addEventListener('input',atualizarHistorico);
document.addEventListener('click',evento=>{const botao=evento.target.closest('[data-acao]');if(botao)executarAcao(botao);});
document.getElementById('confirmar-acao').addEventListener('click',evento=>{evento.preventDefault();document.getElementById('modal-confirmacao').close();if(acaoPendente)acaoPendente();acaoPendente=null;});
document.getElementById('confirmar-risco').addEventListener('click',evento=>{evento.preventDefault();const paciente=pacientePorId(pacienteSelecionado);const risco=Number(document.getElementById('novo-risco').value);if(paciente&&nomesRisco[risco]){paciente.risco=risco;atualizarTudo();mostrarMensagem('Classificação de risco atualizada.');}document.getElementById('modal-risco').close();});
document.getElementById('data-atual').textContent=new Intl.DateTimeFormat('pt-BR',{dateStyle:'full'}).format(new Date());
atualizarTudo();
setInterval(atualizarTemposEspera,30000);
