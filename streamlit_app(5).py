"""Painel financeiro para Streamlit.

Arquivo único: o painel inteiro (HTML, CSS e JavaScript) está embutido abaixo.
Não precisa de nenhum outro arquivo na pasta do app.
"""

import streamlit as st

st.set_page_config(page_title="Painel financeiro", layout="wide")

PAINEL_HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Painel financeiro 2027</title>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Rajdhani:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  color-scheme:light;
  --bg:radial-gradient(1000px 560px at 0% -10%,rgba(0,170,255,.16),transparent 60%),radial-gradient(900px 520px at 100% 0%,rgba(150,90,255,.14),transparent 58%),linear-gradient(180deg,#f2f7ff 0%,#e8f0fb 100%);
  --card:#ffffff;--texto:#0b1a33;--suave:#4a6282;--borda:#c6d9f0;--grade:#e1ebf8;
  --marca:#0a6fb0;--sobre-marca:#ffffff;--foco:#0096c7;--azul-in:#0047ab;--verde:#00805a;--vermelho:#c81d4b;
  --cab:#e9f3ff;--total:#f1f7ff;--aviso-bg:#fff6d6;--aviso-borda:#e0a800;
  --brilho:rgba(0,150,199,.22);--sombra:0 10px 26px rgba(16,64,120,.10);
  --texto-fundo:#0b1a33;--titulo-fundo:#0a5d8f;--suave-fundo:#3d5a80;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    color-scheme:dark;
    --bg:radial-gradient(1100px 620px at 8% -8%,rgba(0,229,255,.16),transparent 60%),radial-gradient(900px 560px at 100% 4%,rgba(155,93,229,.20),transparent 58%),linear-gradient(180deg,#040814 0%,#070d1d 60%,#050a16 100%);
    --card:#0b1528;--texto:#e6f6ff;--suave:#8fb0cf;--borda:#1c3557;--grade:#16294a;
    --marca:#00e5ff;--sobre-marca:#03111f;--foco:#00e5ff;--azul-in:#7cc7ff;--verde:#3dffb5;--vermelho:#ff5c7a;
    --cab:#10233f;--total:#0d1c35;--aviso-bg:#2b2110;--aviso-borda:#ffb703;
    --brilho:rgba(0,229,255,.35);--sombra:0 10px 30px rgba(0,0,0,.35),0 0 0 1px rgba(0,229,255,.05);
    --texto-fundo:#e6f6ff;--titulo-fundo:#7ff3ff;--suave-fundo:#a9c6e2;
  }
}
:root[data-theme="dark"]{
  color-scheme:dark;
  --bg:radial-gradient(1100px 620px at 8% -8%,rgba(0,229,255,.16),transparent 60%),radial-gradient(900px 560px at 100% 4%,rgba(155,93,229,.20),transparent 58%),linear-gradient(180deg,#040814 0%,#070d1d 60%,#050a16 100%);
  --card:#0b1528;--texto:#e6f6ff;--suave:#8fb0cf;--borda:#1c3557;--grade:#16294a;
  --marca:#00e5ff;--sobre-marca:#03111f;--foco:#00e5ff;--azul-in:#7cc7ff;--verde:#3dffb5;--vermelho:#ff5c7a;
  --cab:#10233f;--total:#0d1c35;--aviso-bg:#2b2110;--aviso-borda:#ffb703;
  --brilho:rgba(0,229,255,.35);--sombra:0 10px 30px rgba(0,0,0,.35),0 0 0 1px rgba(0,229,255,.05);
  --texto-fundo:#e6f6ff;--titulo-fundo:#7ff3ff;--suave-fundo:#a9c6e2;
}
:root{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*,*::before,*::after{box-sizing:inherit}
body{margin:0;min-height:100vh;background:var(--bg);background-attachment:fixed;color:var(--texto-fundo);font-family:'Rajdhani','Segoe UI',Arial,Helvetica,sans-serif;font-size:16px;line-height:1.45;letter-spacing:.2px}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:20;background:var(--card)}
.topo{position:sticky;top:env(safe-area-inset-top,0px);z-index:10;background:var(--card);color:var(--texto);border-bottom:1px solid var(--borda);box-shadow:0 1px 0 var(--marca),var(--sombra)}
.topo-linha{max-width:1280px;margin:0 auto;padding:12px 16px 0;display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 16px}
h1{font-family:'Orbitron','Rajdhani',Arial,sans-serif;font-size:19px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;margin:0;color:var(--marca);text-shadow:0 0 16px var(--brilho)}
h2{font-family:'Orbitron','Rajdhani',Arial,sans-serif;font-size:14px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;margin:22px 0 10px;color:var(--titulo-fundo);display:flex;align-items:center;gap:10px}
h2::before{content:"";flex:0 0 auto;width:9px;height:9px;border-radius:2px;background:var(--marca);box-shadow:0 0 10px var(--brilho)}
h3{font-size:15px;font-weight:700;margin:0 0 8px;color:var(--texto)}
.status{font-size:13px;color:var(--suave)}
.menu{max-width:1280px;margin:0 auto;padding:10px 16px 12px;display:flex;gap:8px;overflow-x:auto}
.menu a{flex:0 0 auto;color:var(--texto);text-decoration:none;border:1px solid var(--borda);border-radius:999px;padding:7px 14px;font-size:14px;font-weight:600;letter-spacing:.3px;white-space:nowrap;background:var(--card);transition:border-color .2s,box-shadow .2s}
.menu a:hover{border-color:var(--marca);box-shadow:0 0 12px var(--brilho)}
.menu a[aria-current="page"]{background:var(--marca);border-color:var(--marca);color:var(--sobre-marca);box-shadow:0 0 16px var(--brilho)}
main{max-width:1280px;margin:0 auto;padding:16px}
.view{display:none}
.view.ativa{display:block;animation:entrar .35s ease both}
@keyframes entrar{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.aviso{background:var(--aviso-bg);color:var(--texto);border:1px solid var(--aviso-borda);border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:14px}
.aviso[hidden]{display:none}
.barra{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.btn{font:inherit;font-size:14px;font-weight:600;color:var(--marca);background:transparent;border:1px solid var(--marca);border-radius:10px;padding:7px 12px;cursor:pointer;transition:box-shadow .2s,background .2s}
.btn:hover{background:var(--brilho);box-shadow:0 0 14px var(--brilho)}
.btn:disabled{opacity:.45;cursor:default;box-shadow:none}
[hidden]{display:none!important}
.btn[hidden]{display:none}
.sel-grupo label.chk{flex-direction:row;align-items:center;gap:8px}
button:focus-visible,input:focus-visible,select:focus-visible,.menu a:focus-visible{outline:2px solid var(--foco);outline-offset:2px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:8px}
.card,.dest,.graf{background:var(--card);color:var(--texto);border:1px solid var(--borda);border-radius:16px;padding:14px;min-width:0;box-shadow:var(--sombra)}
.card{position:relative;overflow:hidden}
.card::after{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:linear-gradient(90deg,transparent,var(--marca),transparent)}
.card .rot,.dest .rot{font-size:12px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;color:var(--suave)}
.card .val{font-family:'Orbitron','Rajdhani',Arial,sans-serif;font-size:20px;font-weight:700;margin-top:6px;word-break:break-word;color:var(--texto)}
.kpi-sub{font-size:12px;color:var(--suave);margin-top:6px;line-height:1.3}
.val.pos{color:var(--verde)}
.val.neg{color:var(--vermelho)}
.destaques{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.dest .val{font-weight:700;margin-top:6px;word-break:break-word;color:var(--texto)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.graf h3{display:flex;align-items:center;gap:8px}
.graf h3::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--marca);box-shadow:0 0 8px var(--brilho);flex:0 0 auto}
.graf svg{width:100%;height:auto;display:block}
.graf > div[id]{overflow-x:auto}
.graf > div[id] > svg{min-width:500px}
#g-rosca > svg{min-width:0}
.grade{stroke:var(--grade);stroke-width:1}
.zero{stroke:var(--suave);stroke-width:1.2}
.eixo{fill:var(--suave);font-size:11px;font-family:'Rajdhani',Arial,Helvetica,sans-serif}
.rotulo{fill:var(--texto);font-size:12px;font-family:'Rajdhani',Arial,Helvetica,sans-serif}
.trilho-svg{fill:var(--grade)}
.miolo{fill:var(--card)}
.rosca-rot{fill:var(--suave);font-size:11px;font-family:'Rajdhani',Arial,Helvetica,sans-serif}
.rosca-val{fill:var(--texto);font-size:13px;font-weight:700;font-family:'Rajdhani',Arial,Helvetica,sans-serif}
.legenda{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:var(--suave);margin-top:10px}
.legenda span{display:inline-flex;align-items:center;gap:6px}
.wrap-tab{overflow-x:auto;background:var(--card);color:var(--texto);border:1px solid var(--borda);border-radius:16px;margin-bottom:12px;box-shadow:var(--sombra)}
table.tab{border-collapse:separate;border-spacing:0;width:100%;min-width:1000px;font-size:14px;font-variant-numeric:tabular-nums}
#t-rec,#t-des,#t-inv{min-width:0}
.tab th,.tab td{padding:7px 9px;border-bottom:1px solid var(--grade);text-align:right;white-space:nowrap;font-weight:normal}
.tab thead th{background:var(--marca);color:var(--sobre-marca);font-weight:700;letter-spacing:.4px}
.tab th:first-child,.tab td:first-child{position:sticky;left:0;z-index:1;background:var(--card);text-align:left;min-width:230px}
.tab thead th:first-child{z-index:3;background:var(--marca)}
.tab .esq{text-align:left}
.tab tr.grupo th,.tab tr.grupo td{background:var(--cab);font-weight:700}
.tab tr.total th,.tab tr.total td{background:var(--total);font-weight:700}
.tab tr.destaque th,.tab tr.destaque td{background:rgba(255,92,122,.12)}
.tab .vinc{color:var(--verde)}
.tab .pos{color:var(--verde)}
.tab .neg{color:var(--vermelho)}
.tab input{font:inherit;color:var(--azul-in);background:transparent;border:1px solid transparent;border-radius:8px;padding:4px 6px;width:86px;text-align:right}
.tab input:hover{border-color:var(--borda)}
.tab input:focus{border-color:var(--foco);background:var(--card);outline:none;box-shadow:0 0 0 3px var(--brilho)}
.tab input.nome{width:100%;min-width:200px;text-align:left;color:var(--texto);font-weight:inherit}
.tab tr.grupo input.nome{font-weight:700}
.tab input:disabled{color:var(--suave)}
.tab .add{font:inherit;font-size:13px;background:none;border:1px dashed var(--marca);color:var(--marca);border-radius:8px;padding:4px 12px;cursor:pointer}
.tab .add:hover{background:var(--brilho)}
.fora{display:none}
.ind{width:100%;border-collapse:collapse;font-size:14px}
.ind td{padding:9px 6px;border-bottom:1px solid var(--grade)}
.ind td:last-child{text-align:right;font-weight:700;color:var(--texto)}
.sel-grupo{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin-bottom:10px}
.sel-grupo label{display:flex;flex-direction:column;gap:4px;font-size:13px;color:var(--suave-fundo)}
input[type="number"],select{font:inherit;font-size:14px;color:var(--azul-in);background:var(--card);border:1px solid var(--borda);border-radius:10px;padding:7px 10px;width:170px}
input[type="number"]:focus,select:focus{border-color:var(--foco);outline:none;box-shadow:0 0 0 3px var(--brilho)}
select{width:auto}
.nota{font-size:13px;color:var(--suave-fundo);margin:6px 0 10px}
.topo-acoes{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px}
.campo-periodo{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:13px;color:var(--suave)}
.campo-periodo label,.faixa-bar label{display:flex;align-items:center;gap:6px}
.campo-periodo select,.faixa-bar select{width:auto}
.campo-periodo input{width:92px}
.campo-periodo .btn{padding:6px 10px}
.faixa-bar{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:13px;color:var(--suave)}
.faixa-rot{font-weight:700;color:var(--texto)}
.periodo-txt{font-size:13px;font-weight:600;color:var(--suave)}
.nav-ano:disabled{opacity:.5;cursor:default}
.seletor-fundo{position:relative}
.paleta{position:absolute;right:0;top:calc(100% + 8px);z-index:30;width:min(92vw,380px);background:var(--card);color:var(--texto);border:1px solid var(--borda);border-radius:16px;padding:14px;box-shadow:0 14px 36px rgba(0,0,0,.35)}
.paleta[hidden]{display:none}
.paleta .dica{margin:0 0 10px;font-size:13px;color:var(--suave)}
.paleta-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.paleta-grupo{grid-column:1/-1;margin:6px 0 0;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--suave)}
.amostra.larga{grid-column:1/-1;flex-direction:row;justify-content:center;gap:10px}
.amostra.larga i{width:72px;height:26px;flex:0 0 auto}
.amostra span{overflow-wrap:anywhere;text-align:center}
.amostra{font:inherit;font-size:12px;color:var(--texto);background:none;border:2px solid transparent;border-radius:12px;padding:6px;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:6px}
.amostra:hover{border-color:var(--borda)}
.amostra[aria-pressed=true]{border-color:var(--foco);box-shadow:0 0 12px var(--brilho)}
.amostra i{display:block;width:100%;height:38px;border-radius:8px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.15)}
.aula{display:flex;gap:12px;align-items:flex-start;background:linear-gradient(90deg,rgba(0,229,255,.10),rgba(155,93,229,.06) 60%,transparent),var(--card);color:var(--texto);border:1px solid var(--borda);border-left:4px solid var(--marca);border-radius:14px;padding:12px 14px;margin:0 0 14px;box-shadow:var(--sombra)}
.aula-ico{font-size:20px;line-height:1.1;flex:0 0 auto}
.aula b{display:block;font-family:'Orbitron','Rajdhani',Arial,sans-serif;font-size:12px;letter-spacing:1px;text-transform:uppercase;color:var(--marca);margin-bottom:2px}
.aula p{margin:0;font-size:15px;color:var(--texto)}
.aula-passos{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:0 0 16px}
.passo{background:var(--card);color:var(--texto);border:1px solid var(--borda);border-radius:14px;padding:12px;box-shadow:var(--sombra)}
.passo b{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:var(--marca);color:var(--sobre-marca);font-family:'Orbitron','Rajdhani',Arial,sans-serif;font-size:13px;margin-bottom:6px;box-shadow:0 0 12px var(--brilho)}
.passo span{display:block;font-weight:700;font-size:16px}
.passo p{margin:4px 0 0;font-size:14px;color:var(--suave)}
@media (max-width:820px){.grid2{grid-template-columns:1fr}}
@media (max-width:520px){.seletor-fundo{position:static}.paleta{left:12px;right:12px;width:auto}}
@media (prefers-reduced-motion:reduce){.view.ativa{animation:none}}
</style>
</head>
<body>
<header class="topo">
  <div class="topo-linha">
    <h1>Painel financeiro</h1>
    <span class='periodo-txt' id='periodo-txt'></span>
    <div class='topo-acoes'>
      <div class='seletor-fundo'>
        <button class='btn' type='button' id='btn-fundo' aria-expanded='false' aria-controls='paleta-fundo' data-acao='abrir-fundo'>Cor de fundo: Padrão do sistema</button>
        <div class='paleta' id='paleta-fundo' hidden>
          <p class='dica'>Escolha um acabamento metálico para o fundo do painel.</p>
          <div class='paleta-grid' id='paleta-grid'></div>
        </div>
      </div>
      <div class='campo-periodo'>
        <button class='btn nav-ano' type='button' id='btn-ano-ant' data-acao='ano-ant' title='Ano anterior'>◀</button>
        <label>Mês <select id='sel-mes'>
          <option value='1'>Janeiro</option><option value='2'>Fevereiro</option><option value='3'>Março</option><option value='4'>Abril</option><option value='5'>Maio</option><option value='6'>Junho</option><option value='7'>Julho</option><option value='8'>Agosto</option><option value='9'>Setembro</option><option value='10'>Outubro</option><option value='11'>Novembro</option><option value='12'>Dezembro</option>
        </select></label>
        <label>Ano <input type='number' id='ano-inicial' min='2000' max='2100' step='1' inputmode='numeric'></label>
        <button class='btn nav-ano' type='button' id='btn-ano-prox' data-acao='ano-prox'>Virar para o próximo ano ▶</button>
        <button class='btn nav-ano' type='button' id='btn-voltar' data-acao='voltar-ano' hidden>Voltar ao ano atual</button>
        <button class='btn nav-ano' type='button' id='btn-reabrir' data-acao='reabrir-ano' hidden>Reabrir para editar</button>
      </div>
      <div class='faixa-bar' title='Escolha quais meses aparecem nas abas Receitas, Despesas e Investimentos. Os totais continuam sendo do ano inteiro.'><span class='faixa-rot'>Abas de entrada: exibir de</span><label><select id='sel-faixa-ini' aria-label='Primeiro mês exibido'></select></label><span>até</span><label><select id='sel-faixa-fim' aria-label='Último mês exibido'></select></label></div>
      <span class='status' id='status' role='status' aria-live='polite'>Carregando…</span>
    </div>
  </div>
  <nav class="menu" aria-label="Seções do painel">
    <a href="#dashboard" data-v="dashboard">Dashboard</a>
    <a href="#receitas" data-v="receitas">Receitas</a>
    <a href="#despesas" data-v="despesas">Despesas</a>
    <a href="#investimentos" data-v="investimentos">Investimentos</a>
    <a href="#resultado" data-v="resultado">Resultado</a>
    <a href='#saldo-bancario' data-v='saldo-bancario'>Saldo bancário</a>
    <a href="#margem" data-v="margem">Margem</a>
    <a href="#crescimento" data-v="crescimento">Crescimento do lucro</a>
    <a href="#despesas-totais" data-v="despesas-totais">Despesas totais</a>
    <a href="#subgrupos" data-v="subgrupos">Subgrupos em alta</a>
    <a href="#historico" data-v="historico">Histórico</a>
  </nav>
</header>
<main>
  <div class='aviso' id='aviso-edicao' hidden><span id='aviso-edicao-txt'></span> <button class='btn' type='button' data-acao='concluir-edicao'>Concluir edição</button></div>
  <div class="aviso" id="aviso" hidden><strong>Dados de exemplo.</strong> Substitua os valores azuis pelos seus. Os totais, os gráficos e os indicadores se recalculam sozinhos.</div>

  <section class="view" id="v-dashboard" aria-label="Dashboard">
  <div class='aula'><span class='aula-ico' aria-hidden='true'>🧭</span><div><b>Visão do ano</b><p>Os cartões resumem o ano escolhido. Passe o mouse sobre um cartão para ver a fórmula. Os gráficos mostram como os números se movem mês a mês.</p></div></div>
  <div class='aula-passos'><div class='passo'><b>1</b><span>Escolha os meses</span><p>Mês e Ano definem o início do período. Em Abas de entrada, escolha os meses que quer preencher.</p></div><div class='passo'><b>2</b><span>Preencha os valores</span><p>Digite nas abas Receitas, Despesas e Investimentos. Os campos em azul são editáveis.</p></div><div class='passo'><b>3</b><span>Acompanhe o resultado</span><p>Receita menos despesa dá o lucro. Lucro positivo aumenta o saldo bancário.</p></div><div class='passo'><b>4</b><span>Vire o ano</span><p>Ao fechar o ano, saldo e patrimônio são levados adiante e os valores zeram para o próximo.</p></div></div>
    <div class="barra">
      <button class="btn" type="button" data-acao="exportar">Exportar backup</button>
      <button class="btn" type="button" data-acao="importar-abrir">Importar backup</button>
      <button class="btn" type="button" data-acao="reset">Restaurar exemplo</button>
    </div>
    <div class="cards" id="cards"></div>
    <h2>Destaques</h2>
    <div class="destaques" id="destaques"></div>
    <h2>Evolução mensal</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Compare a receita e a despesa de cada mês. Onde a receita fica acima da despesa, o mês fecha com lucro.</p></div></div>
    <div class="grid2">
      <div class="graf"><h3>Receitas x despesas (R$)</h3><div id="g-rd"></div><div class="legenda" id="l-rd"></div></div>
      <div class="graf"><h3>Lucro líquido mensal (R$)</h3><div id="g-lucro"></div></div>
      <div class="graf"><h3>Composição das despesas no ano</h3><div id="g-rosca"></div><div class="legenda" id="l-rosca"></div></div>
      <div class="graf"><h3>Patrimônio investido (R$)</h3><div id="g-pat"></div></div>
    </div>
    <h2>Resumo mensal</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Resumo de cada mês em uma tabela: receita, despesa, lucro e margem. Em telas pequenas, deslize a tabela para o lado.</p></div></div>
    <div class="wrap-tab"><table class="tab" id="t-resumo"></table></div>
  </section>

  <section class="view" id="v-receitas" aria-label="Receitas">
    <h2>Receitas por grupo (R$)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Entradas de dinheiro por fonte. Use Abas de entrada no topo para mostrar só os meses que quer preencher. Campos em azul são editáveis; o rendimento dos investimentos é calculado sozinho. Totais e médias sempre consideram o ano inteiro.</p></div></div>
    <p class="nota">Edite os valores azuis. O rendimento de investimentos é calculado sozinho a partir da aba Investimentos. Para incluir uma fonte, use “+ adicionar subgrupo”. Para não usar um item, deixe os valores em zero.</p>
    <div class="wrap-tab"><table class="tab" id="t-rec"></table></div>
  </section>

  <section class="view" id="v-despesas" aria-label="Despesas">
    <h2>Despesas por grupo e subgrupo (R$)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Saídas de dinheiro por grupo e subgrupo. Zere o que não se aplica e use o botão + para criar subgrupos. O total de cada grupo aparece na linha destacada.</p></div></div>
    <p class="nota">Edite os valores azuis. Quem não tem filhos ou financiamento pode zerar esses itens. Lance a fatura do cartão por categoria, sem repetir compras.</p>
    <div class="wrap-tab"><table class="tab" id="t-des"></table></div>
  </section>

  <section class="view" id="v-investimentos" aria-label="Investimentos">
    <h2>Premissas</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Premissas são os números base do ano: saldo e patrimônio iniciais, rentabilidade mensal e meta de margem. Mudanças aqui afetam todos os cálculos.</p></div></div>
  
    <div class="sel-grupo" data-so-completo>
      <label>Patrimônio investido no início do ano (R$)<input type="number" step="any" inputmode="decimal" id="p-pat" data-acao="premissa" data-campo="patrimonioInicial"></label>
      <label>Rentabilidade média mensal (%)<input type="number" step="0.01" inputmode="decimal" id="p-rent" data-acao="premissa" data-campo="rentabilidade"></label>
    </div>
    <p class="nota" data-so-completo>Rendimento do mês = saldo inicial do mês × rentabilidade. Esse valor entra automaticamente em Receitas.</p>
    <h2>Aportes e evolução do patrimônio (R$)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Aportes são os valores enviados aos investimentos em cada mês. O rendimento de um mês é o patrimônio do início do mês multiplicado pela rentabilidade.</p></div></div>
    <div class="wrap-tab"><table class="tab" id="t-inv"></table></div>
    <div class="grid2">
      <div class="graf"><h3>Aportes mensais por classe (R$)</h3><div id="g-aportes"></div><div class="legenda" id="l-aportes"></div></div>
      <div class="graf"><h3>Evolução do patrimônio investido (R$)</h3><div id="g-pat2"></div></div>
    </div>
  </section>

  <section class="view" id="v-resultado" aria-label="Resultado">
    <h2>Apuração do resultado líquido: Receita − Despesas = Lucro (R$)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Receita menos despesa dá o lucro. Um mês com lucro positivo entra no saldo bancário; um mês com prejuízo não mexe no saldo.</p></div></div>
    <div class="wrap-tab"><table class="tab" id="t-res"></table></div>
    <div class="grid2">
      <div class="graf"><h3>Lucro líquido mensal (R$)</h3><div id="g-res-barra"></div></div>
      <div class="graf"><h3>Lucro líquido acumulado no ano (R$)</h3><div id="g-res-linha"></div></div>
    </div>
  </section>

  <section class='view' id='v-saldo-bancario' aria-label='Saldo bancário'>
    <h2>Saldo bancário</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>O saldo começa no valor informado no início do ano e recebe o lucro dos meses positivos. Meses com prejuízo não alteram o saldo.</p></div></div>
    <div class='sel-grupo'>
      <label>Saldo bancário no início do ano (R$)<input type='number' step='any' inputmode='decimal' id='p-saldo' data-acao='premissa' data-campo='saldoInicial'></label>
      <button class='btn' type='button' id='btn-herdar-saldo' data-acao='herdar-saldo' hidden>Usar o fechamento do ano anterior</button>
    </div>
    <div class='sel-grupo'><label class='chk'><input type='checkbox' id='chk-simples' data-acao='simples'> Informar só o saldo bancário neste ano (oculta patrimônio, rentabilidade e meta)</label></div>
    <p class='nota' id='nota-premissas'></p>
    <p class='nota'>O saldo é atualizado com o lucro líquido dos meses que fecharam no positivo. Meses com prejuízo não alteram o saldo. Os aportes em investimentos não são descontados aqui.</p>
    <div class='wrap-tab'><table class='tab' id='t-saldo'></table></div>
    <div class='grid2'>
      <div class='graf'><h3>Saldo bancário no fim de cada mês (R$)</h3><div id='g-saldo-linha'></div></div>
      <div class='graf'><h3>Valor que entrou no saldo por mês (R$)</h3><div id='g-saldo-barra'></div></div>
    </div>
    <h2>Indicadores do saldo</h2>
    <div class='graf'><table class='ind' id='ind-saldo'></table></div>
  </section>

  <section class="view" id="v-margem" aria-label="Margem">
    <h2>Margem de lucro mensal (lucro ÷ receita)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Margem é o lucro dividido pela receita. Mostra quanto do que entra sobra no mês. A meta de margem é definida na aba Investimentos, em Premissas.</p></div></div>
    <div class="sel-grupo" data-so-completo>
      <label>Meta de margem de lucro (%)<input type="number" step="0.5" inputmode="decimal" id="p-meta" data-acao="premissa" data-campo="metaMargem"></label>
    </div>
    <div class="wrap-tab"><table class="tab" id="t-marg"></table></div>
    <div class="grid2">
      <div class="graf"><h3>Margem mensal x meta</h3><div id="g-marg"></div><div class="legenda" id="l-marg"></div></div>
      <div class="graf"><h3>Indicadores do ano</h3><table class="ind" id="ind-marg"></table></div>
    </div>
  </section>

  <section class="view" id="v-crescimento" aria-label="Crescimento do lucro">
    <h2>Crescimento do lucro líquido (%)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Variação do lucro em relação ao mês anterior, em porcentagem. Verde indica alta do lucro; vermelho, queda.</p></div></div>
    <div class="wrap-tab"><table class="tab" id="t-cres"></table></div>
    <div class="grid2">
      <div class="graf"><h3>Variação % mensal do lucro</h3><div id="g-cres-barra"></div></div>
      <div class="graf"><h3>Variação % acumulada desde janeiro</h3><div id="g-cres-linha"></div></div>
    </div>
    <h2>Indicadores</h2>
    <div class="graf"><table class="ind" id="ind-cres"></table></div>
  </section>

  <section class="view" id="v-despesas-totais" aria-label="Despesas totais">
    <h2>Despesas totais por grupo (R$)</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Quanto cada grupo representa do total gasto no ano e como as despesas se distribuem pelos meses.</p></div></div>
    <div class="wrap-tab"><table class="tab" id="t-dtot"></table></div>
    <div class="grid2">
      <div class="graf"><h3>Despesas mensais por grupo (R$)</h3><div id="g-dtot-barra"></div><div class="legenda" id="l-dtot"></div></div>
      <div class="graf"><h3>Indicadores de despesas</h3><table class="ind" id="ind-dtot"></table></div>
    </div>
  </section>

  <section class="view" id="v-subgrupos" aria-label="Subgrupos em alta">
    <h2>Subgrupos de despesa em alta</h2>
  <div class='aula'><span class='aula-ico' aria-hidden='true'>💡</span><div><b>Como ler</b><p>Compara a média mensal de dois períodos. Valor positivo indica aumento de gasto. O maior aumento aparece em destaque no topo.</p></div></div>
    <div class="sel-grupo">
      <label>Base: início<select id="s-b0" data-acao="cmp" data-cmp="0"></select></label>
      <label>Base: fim<select id="s-b1" data-acao="cmp" data-cmp="1"></select></label>
      <label>Comparação: início<select id="s-c0" data-acao="cmp" data-cmp="2"></select></label>
      <label>Comparação: fim<select id="s-c1" data-acao="cmp" data-cmp="3"></select></label>
    </div>
    <p class="nota" id="nota-sub"></p>
    <div id="res-sub"></div>
    <h2>Detalhamento por subgrupo</h2>
    <div class="wrap-tab"><table class="tab" id="t-sub"></table></div>
  </section>

  <section class='view' id='v-historico' aria-label='Histórico'>
    <h2>Histórico de anos</h2>
    <p class='nota'>Os anos fechados ficam guardados. Em Consultar, você vê os valores e gráficos daquele ano, em somente leitura. Em Editar, o ano volta a ser editável e as mudanças recalculam os anos seguintes.</p>
    <div class='wrap-tab'><table class='tab' id='t-hist'></table></div>
    <div class='grid2'>
      <div class='graf'><h3>Receita x despesa por ano (R$)</h3><div id='g-hist-rd'></div><div class='legenda' id='l-hist-rd'></div></div>
      <div class='graf'><h3>Saldo bancário e patrimônio no fim de cada ano (R$)</h3><div id='g-hist-saldo'></div><div class='legenda' id='l-hist-saldo'></div></div>
    </div>
  </section>
  <p class="nota" id="nota-dados"></p>
</main>
<input type="file" id="arquivo" accept=".json,application/json" hidden>
<script>
(function(){
"use strict";

/* ===== Constantes ===== */
const N = 12;
const MESES = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"];
const MESES_LONGOS = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"];
const CHAVE_LOCAL = "painel-financeiro-2026-zerado";
const DOC_ID = "painel-financeiro-2026";
const VISOES = ["dashboard","receitas","despesas","investimentos","resultado","saldo-bancario","margem","crescimento","despesas-totais","subgrupos","historico"];
const CORES = ["#0ea5e9","#6366f1","#7dd3fc","#f43f5e","#fb7185","#10b981","#6ee7b7","#f59e0b","#64748b","#f97316","#8b5cf6","#06b6d4"];
const EXEMPLO = {"versao":1,"exemplo":true,"premissas":{"patrimonioInicial":25000.0,"rentabilidade":0.008,"metaMargem":0.25,"saldoInicial":10000},"receitas":[{"nome":"Trabalho (sal\u00e1rios e extras)","itens":[{"nome":"Sal\u00e1rio l\u00edquido \u2014 pessoa 1","valores":[7800.0,7800.0,8100.0,8100.0,8100.0,8100.0,8100.0,8100.0,8100.0,8100.0,8100.0,8100.0]},{"nome":"Sal\u00e1rio l\u00edquido \u2014 pessoa 2","valores":[5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0,5200.0]},{"nome":"13\u00ba sal\u00e1rio (l\u00edquido)","valores":[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,6500.0,6500.0]},{"nome":"Adicional de f\u00e9rias (1/3)","valores":[0.0,0.0,0.0,0.0,0.0,0.0,3000.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"PLR e b\u00f4nus","valores":[0.0,0.0,4000.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]}]},{"nome":"Renda extra","itens":[{"nome":"Freelances e servi\u00e7os","valores":[700.0,900.0,1200.0,300.0,1500.0,800.0,600.0,1100.0,1300.0,900.0,1400.0,1000.0]},{"nome":"Vendas (usados e marketplace)","valores":[200.0,0.0,350.0,150.0,0.0,400.0,500.0,0.0,250.0,600.0,300.0,0.0]}]},{"nome":"Rendimentos e outras","itens":[{"nome":"Rendimentos de investimentos (v\u00ednculo)","calc":"rendimentos","valores":[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"Reembolsos e cashback","valores":[80.0,120.0,60.0,90.0,70.0,110.0,85.0,95.0,100.0,130.0,75.0,150.0]},{"nome":"Restitui\u00e7\u00e3o de IR e outras","valores":[0.0,0.0,0.0,0.0,0.0,1800.0,0.0,0.0,0.0,0.0,0.0,0.0]}]}],"despesas":[{"nome":"Moradia","itens":[{"nome":"Aluguel ou financiamento imobili\u00e1rio","valores":[2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0,2000.0]},{"nome":"Condom\u00ednio","valores":[650.0,650.0,650.0,650.0,650.0,650.0,680.0,680.0,680.0,680.0,680.0,680.0]},{"nome":"IPTU (parcelado)","valores":[150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0]},{"nome":"Energia el\u00e9trica","valores":[230.0,220.0,215.0,210.0,240.0,280.0,310.0,320.0,290.0,260.0,240.0,260.0]},{"nome":"\u00c1gua e esgoto","valores":[120.0,120.0,120.0,120.0,120.0,120.0,120.0,120.0,120.0,120.0,120.0,120.0]},{"nome":"G\u00e1s","valores":[90.0,90.0,90.0,90.0,90.0,90.0,90.0,90.0,90.0,90.0,90.0,90.0]},{"nome":"Internet e telefone","valores":[150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0,150.0]},{"nome":"Manuten\u00e7\u00e3o e reparos da casa","valores":[0.0,120.0,0.0,0.0,250.0,0.0,0.0,90.0,0.0,0.0,0.0,180.0]},{"nome":"Diarista e servi\u00e7os dom\u00e9sticos","valores":[240.0,240.0,240.0,240.0,240.0,240.0,240.0,240.0,240.0,240.0,240.0,240.0]}]},{"nome":"Alimenta\u00e7\u00e3o","itens":[{"nome":"Supermercado","valores":[1300.0,1280.0,1320.0,1350.0,1340.0,1380.0,1400.0,1360.0,1390.0,1420.0,1450.0,1650.0]},{"nome":"Padaria e caf\u00e9s","valores":[120.0,115.0,125.0,118.0,122.0,120.0,128.0,124.0,119.0,121.0,126.0,130.0]},{"nome":"Restaurantes e delivery","valores":[250.0,270.0,290.0,300.0,340.0,380.0,450.0,520.0,600.0,660.0,700.0,780.0]}]},{"nome":"Transporte","itens":[{"nome":"Combust\u00edvel","valores":[500.0,480.0,520.0,510.0,495.0,530.0,540.0,505.0,500.0,515.0,490.0,520.0]},{"nome":"Aplicativos e transporte p\u00fablico","valores":[120.0,130.0,110.0,140.0,125.0,115.0,150.0,160.0,120.0,135.0,145.0,170.0]},{"nome":"Manuten\u00e7\u00e3o do ve\u00edculo","valores":[0.0,0.0,420.0,0.0,0.0,0.0,0.0,280.0,0.0,0.0,150.0,0.0]},{"nome":"IPVA e seguro do ve\u00edculo","valores":[250.0,250.0,250.0,250.0,250.0,250.0,250.0,250.0,250.0,250.0,250.0,250.0]}]},{"nome":"Sa\u00fade","itens":[{"nome":"Plano de sa\u00fade","valores":[980.0,980.0,980.0,980.0,980.0,1100.0,1100.0,1100.0,1100.0,1100.0,1100.0,1100.0]},{"nome":"Farm\u00e1cia e medicamentos","valores":[150.0,180.0,140.0,160.0,120.0,170.0,190.0,150.0,130.0,160.0,180.0,230.0]},{"nome":"Consultas e exames","valores":[100.0,250.0,80.0,100.0,300.0,100.0,100.0,160.0,100.0,100.0,90.0,220.0]},{"nome":"Academia e atividade f\u00edsica","valores":[130.0,130.0,130.0,130.0,130.0,130.0,130.0,130.0,130.0,130.0,130.0,130.0]}]},{"nome":"Educa\u00e7\u00e3o","itens":[{"nome":"Faculdade ou p\u00f3s-gradua\u00e7\u00e3o","valores":[650.0,650.0,650.0,650.0,650.0,650.0,650.0,650.0,650.0,650.0,650.0,650.0]},{"nome":"Cursos e idiomas","valores":[180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0]},{"nome":"Livros e material","valores":[40.0,80.0,0.0,60.0,45.0,0.0,90.0,30.0,0.0,50.0,70.0,120.0]}]},{"nome":"Fam\u00edlia e dependentes","itens":[{"nome":"Filhos: atividades e material escolar","valores":[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"Pets (ra\u00e7\u00e3o e veterin\u00e1rio)","valores":[300.0,300.0,300.0,300.0,300.0,480.0,300.0,300.0,300.0,300.0,300.0,300.0]},{"nome":"Ajuda a familiares","valores":[200.0,200.0,200.0,200.0,200.0,200.0,200.0,200.0,200.0,200.0,200.0,200.0]}]},{"nome":"Lazer e assinaturas","itens":[{"nome":"Streaming e assinaturas","valores":[160.0,160.0,160.0,160.0,160.0,160.0,160.0,160.0,160.0,160.0,160.0,160.0]},{"nome":"Sa\u00eddas e entretenimento","valores":[300.0,280.0,320.0,330.0,350.0,380.0,420.0,400.0,450.0,500.0,600.0,650.0]},{"nome":"Viagens e passeios","valores":[0.0,0.0,0.0,0.0,0.0,0.0,1800.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"Presentes e datas especiais","valores":[0.0,0.0,0.0,0.0,180.0,200.0,0.0,0.0,0.0,0.0,0.0,400.0]}]},{"nome":"Vestu\u00e1rio e cuidados pessoais","itens":[{"nome":"Roupas e cal\u00e7ados","valores":[150.0,120.0,200.0,130.0,140.0,250.0,160.0,150.0,220.0,170.0,350.0,600.0]},{"nome":"Sal\u00e3o e barbearia","valores":[180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0,180.0]}]},{"nome":"D\u00edvidas e financiamentos","itens":[{"nome":"Financiamento do ve\u00edculo","valores":[700.0,700.0,700.0,700.0,700.0,700.0,700.0,700.0,700.0,700.0,700.0,700.0]},{"nome":"Empr\u00e9stimo pessoal","valores":[300.0,300.0,300.0,300.0,300.0,300.0,0.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"Juros, multas e encargos","valores":[0.0,90.0,0.0,60.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]},{"nome":"Tarifas banc\u00e1rias","valores":[25.0,25.0,25.0,25.0,25.0,25.0,25.0,25.0,25.0,25.0,25.0,25.0]}]},{"nome":"Impostos, seguros e outros","itens":[{"nome":"Impostos e taxas (documentos, licen\u00e7as)","valores":[0.0,0.0,0.0,180.0,0.0,0.0,0.0,0.0,150.0,0.0,0.0,0.0]},{"nome":"Seguros (vida e residencial)","valores":[95.0,95.0,95.0,95.0,95.0,95.0,95.0,95.0,95.0,95.0,95.0,95.0]},{"nome":"Imprevistos e emerg\u00eancias","valores":[200.0,0.0,0.0,450.0,0.0,0.0,0.0,300.0,0.0,0.0,0.0,0.0]},{"nome":"Doa\u00e7\u00f5es e contribui\u00e7\u00f5es","valores":[60.0,60.0,60.0,60.0,60.0,60.0,60.0,60.0,60.0,60.0,60.0,60.0]}]}],"investimentos":[{"nome":"Reserva de emerg\u00eancia (Selic / CDB liquidez)","valores":[500.0,500.0,500.0,500.0,500.0,500.0,500.0,500.0,500.0,500.0,500.0,500.0]},{"nome":"Renda fixa (CDB, LCI/LCA, IPCA+)","valores":[1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0,1000.0]},{"nome":"Fundos imobili\u00e1rios (FIIs)","valores":[400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0]},{"nome":"A\u00e7\u00f5es e ETFs","valores":[400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0,400.0]},{"nome":"Previd\u00eancia (PGBL/VGBL)","valores":[300.0,300.0,300.0,300.0,300.0,300.0,300.0,300.0,300.0,300.0,300.0,300.0]},{"nome":"Outros (multimercado, cripto)","valores":[0.0,0.0,0.0,0.0,0.0,300.0,0.0,0.0,0.0,0.0,0.0,800.0]}],"comparacao":{"base":[0,2],"comp":[9,11]}};

/* ===== Cor de fundo metálica (botão no topo) ===== */
const FUNDOS = {
  padrao: {nome: 'Padrão do sistema'},
  azulMetalico: {nome: 'Azul metálico', claro: false, vivo: true, faixas: ['#1b44a6', '#2a5cbb', '#1b44a6', '#143374', '#2656b4', '#3366c8', '#1b44a6'], cartao: '#0f1d3a', marca: '#9cc3ff', fundoTexto: '#ffffff', fundoTitulo: '#ffffff', fundoSuave: '#eaf1ff'},
  turquesa: {nome: 'Turquesa', claro: true, vivo: true, faixas: ['#19b5b0', '#7ef0e4', '#0f9590', '#16bdb6', '#11a39e', '#a4fbf2', '#19b5b0'], cartao: '#f0fffd', marca: '#0a6e6a', fundoTexto: '#021a1c', fundoTitulo: '#021a1c', fundoSuave: '#021a1c'},
  esmeralda: {nome: 'Verde esmeralda', claro: true, vivo: true, faixas: ['#12a150', '#5ff0a2', '#14aa58', '#0f9a4c', '#17b25c', '#a6f7c6', '#12a150'], cartao: '#f3fff7', marca: '#0b6b35', fundoTexto: '#04200f', fundoTitulo: '#04200f', fundoSuave: '#04200f'},
  ametista: {nome: 'Roxo ametista', claro: false, vivo: true, faixas: ['#5b2a9a', '#7a3fc0', '#4a2184', '#6a35ad', '#3f1b75', '#8450d0', '#5b2a9a'], cartao: '#1a0f2e', marca: '#d7b9ff', fundoTexto: '#ffffff', fundoTitulo: '#ffffff', fundoSuave: '#ffffff'},
  rubi: {nome: 'Vermelho rubi', claro: false, vivo: true, faixas: ['#9e1b32', '#c23a58', '#7d1428', '#b02a44', '#6a0f22', '#c23a58', '#9e1b32'], cartao: '#1f0b10', marca: '#ffb3c0', fundoTexto: '#fff5f7', fundoTitulo: '#ffffff', fundoSuave: '#fff5f7'},
  laranja: {nome: 'Laranja vivo', claro: true, vivo: true, faixas: ['#ef7d1a', '#ffb062', '#e06a14', '#f38a2c', '#e8731c', '#ffc98a', '#ef7d1a'], cartao: '#fff8f2', marca: '#a84a06', fundoTexto: '#2a1200', fundoTitulo: '#2a1200', fundoSuave: '#2a1200'},
  magenta: {nome: 'Magenta', claro: false, vivo: true, faixas: ['#a4136b', '#c42d86', '#7e0c52', '#b11e74', '#680a44', '#c42d86', '#a4136b'], cartao: '#23081a', marca: '#ffa9d6', fundoTexto: '#ffffff', fundoTitulo: '#ffffff', fundoSuave: '#ffffff'},
  ouro: {nome: 'Ouro', claro: true, faixas: ['#b8923a', '#d9b25a', '#f0d78a', '#c49a40', '#b38a34', '#e3c06a', '#b8923a'], cartao: '#fffcf2', marca: '#7a5510', fundoTexto: '#2a1d03', fundoTitulo: '#2a1d03', fundoSuave: '#2e2305'},
  ouroRose: {nome: 'Ouro rosé', claro: true, faixas: ['#c99a8c', '#e6b9aa', '#f6d9cc', '#d2a090', '#c28e80', '#eab8a8', '#c99a8c'], cartao: '#fffaf7', marca: '#8c4a3a', fundoTexto: '#3a1a12', fundoTitulo: '#3a1a12', fundoSuave: '#3a1a12'},
  prata: {nome: 'Prata', claro: true, faixas: ['#a9b2bc', '#cfd6dd', '#eef1f4', '#b3bcc6', '#9ea8b3', '#d6dce3', '#a9b2bc'], cartao: '#fbfcfd', marca: '#44556a', fundoTexto: '#1a2330', fundoTitulo: '#1a2330', fundoSuave: '#1f2a38'},
  champanhe: {nome: 'Champanhe', claro: true, faixas: ['#d2bc8c', '#ead9b0', '#f8efd9', '#c9b182', '#bfa473', '#e4d2a6', '#d2bc8c'], cartao: '#fffbf2', marca: '#7a6130', fundoTexto: '#3a2e16', fundoTitulo: '#2e2410', fundoSuave: '#3a2e16'},
  bronze: {nome: 'Bronze', claro: false, faixas: ['#6b4424', '#84552e', '#7a4d29', '#5e3b1f', '#4a2d17', '#7d4f2b', '#6b4424'], cartao: '#1e1812', marca: '#f0c9a2', fundoTexto: '#fff4e6', fundoTitulo: '#fff4e6', fundoSuave: '#f6e3cf'},
  cobre: {nome: 'Cobre', claro: false, faixas: ['#7a3e22', '#964c2c', '#84422a', '#5f2f18', '#4f2513', '#8a4628', '#7a3e22'], cartao: '#1e1410', marca: '#f2b696', fundoTexto: '#fff3ec', fundoTitulo: '#fff3ec', fundoSuave: '#f7dccd'},
  grafite: {nome: 'Grafite', claro: false, faixas: ['#2b333c', '#3d4753', '#4f5b67', '#272f38', '#1e252d', '#46515c', '#2b333c'], cartao: '#171d24', marca: '#cfd8e3', fundoTexto: '#eef2f6', fundoTitulo: '#f4f7fa', fundoSuave: '#e1e7ee'},
  aco: {nome: 'Aço', claro: false, faixas: ['#33414f', '#4b5d70', '#2a3643', '#3d4c5c', '#222c36', '#58697c', '#33414f'], cartao: '#161e27', marca: '#c5d6ea', fundoTexto: '#eef4fa', fundoTitulo: '#f4f8fc', fundoSuave: '#dfe9f4'}
};
const TOKENS_CLARO = {'--texto': '#1d1a12', '--suave': '#5a5242', '--borda': '#e3ddcd', '--grade': '#eee8d9', '--sobre-marca': '#ffffff', '--azul-in': '#0b43c4', '--verde': '#1e7b3a', '--vermelho': '#b42318', '--cab': '#f6efd9', '--total': '#f9f5e8', '--foco': '#8a6512', '--aviso-bg': '#fbf1cf', '--aviso-borda': '#e3c567'};
const TOKENS_ESCUROS = {'--texto': '#e8edf2', '--suave': '#aab4c0', '--borda': '#2c3541', '--grade': '#252d37', '--sobre-marca': '#11161c', '--azul-in': '#8fb3ff', '--verde': '#6fd08c', '--vermelho': '#ff8a80', '--cab': '#222a34', '--total': '#1c232c', '--foco': '#7fb2e6', '--aviso-bg': '#3a3117', '--aviso-borda': '#6b5a22'};
const TOKENS_DO_FUNDO = ['--brilho', '--sombra', '--bg', '--card', '--marca', '--texto', '--suave', '--borda', '--grade', '--sobre-marca', '--azul-in', '--verde', '--vermelho', '--cab', '--total', '--foco', '--aviso-bg', '--aviso-borda', '--texto-fundo', '--titulo-fundo', '--suave-fundo', 'color-scheme'];
const POSICOES_FAIXA = [0, 18, 32, 48, 62, 80, 100];
const fundoValido = k => typeof k === 'string' && Object.prototype.hasOwnProperty.call(FUNDOS, k);
const gradienteMetal = faixas => 'linear-gradient(120deg, ' + faixas.map((c, i) => c + ' ' + POSICOES_FAIXA[i] + '%').join(', ') + ')';
function hexParaRgba(hex, a){
  const h = String(hex).replace('#', '');
  if (!/^[0-9a-f]{6}$/i.test(h)) return 'rgba(0,229,255,' + a + ')';
  const n = parseInt(h, 16);
  return 'rgba(' + ((n >> 16) & 255) + ',' + ((n >> 8) & 255) + ',' + (n & 255) + ',' + a + ')';
}
function aplicarFundo(chave){
  const st = document.documentElement.style;
  TOKENS_DO_FUNDO.forEach(t => st.removeProperty(t));
  if (!fundoValido(chave) || !FUNDOS[chave].faixas) return;
  const p = FUNDOS[chave];
  const tokens = Object.assign({}, p.claro ? TOKENS_CLARO : TOKENS_ESCUROS, {
    '--bg': gradienteMetal(p.faixas),
    '--card': p.cartao,
    '--marca': p.marca,
    '--texto-fundo': p.fundoTexto,
    '--titulo-fundo': p.fundoTitulo,
    '--suave-fundo': p.fundoSuave,
    'color-scheme': p.claro ? 'light' : 'dark',
    '--brilho': hexParaRgba(p.marca, p.claro ? 0.22 : 0.35),
    '--sombra': p.claro ? '0 10px 26px rgba(40,30,0,.12)' : '0 10px 30px rgba(0,0,0,.35)'
  });
  Object.keys(tokens).forEach(t => st.setProperty(t, tokens[t]));
}
function atualizarBotaoFundo(){
  const p = fundoValido(estado.fundo) ? FUNDOS[estado.fundo] : FUNDOS.padrao;
  $('btn-fundo').textContent = 'Cor de fundo: ' + p.nome;
  document.querySelectorAll('#paleta-grid .amostra').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.fundo === estado.fundo)));
}
function mudarFundo(chave){
  if (!ATIVO) return;
  ATIVO.fundo = fundoValido(chave) ? chave : 'padrao';
  if (estado) estado.fundo = ATIVO.fundo;
  aplicarFundo(ATIVO.fundo);
  atualizarBotaoFundo();
  agendarSalvar();
}
function abrirPaleta(abrir){
  $('paleta-fundo').hidden = !abrir;
  $('btn-fundo').setAttribute('aria-expanded', String(abrir));
}
function montarPaleta(){
  const grade = $('paleta-grid');
  grade.innerHTML = '';
  let grupoAtual = null;
  Object.keys(FUNDOS).forEach(chave => {
    const p = FUNDOS[chave];
    const grupo = !p.faixas ? 'padrao' : (p.vivo ? 'vivo' : 'classico');
    if (grupo !== grupoAtual && grupo !== 'padrao'){
      const titulo = document.createElement('p');
      titulo.className = 'paleta-grupo';
      titulo.textContent = grupo === 'vivo' ? 'Cores vivas' : 'Cores clássicas';
      grade.appendChild(titulo);
      grupoAtual = grupo;
    }
    const b = document.createElement('button');
    b.type = 'button';
    b.className = grupo === 'padrao' ? 'amostra larga' : 'amostra';
    b.dataset.acao = 'fundo';
    b.dataset.fundo = chave;
    b.setAttribute('aria-pressed', 'false');
    const amostra = document.createElement('i');
    amostra.style.background = p.faixas ? gradienteMetal(p.faixas) : 'linear-gradient(90deg, #f3f5f9 50%, #171d24 50%)';
    const rotulo = document.createElement('span');
    rotulo.textContent = p.nome;
    b.appendChild(amostra);
    b.appendChild(rotulo);
    grade.appendChild(b);
  });
}
/* ===== Mês/Ano inicial do painel (rótulos das 12 colunas) ===== */
const NOMES_MES = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'];
const ABREV_MES = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'];
function lerPeriodo(p){
  const x = (p && typeof p === 'object') ? p : {};
  const ano = Math.round(numOr(x.ano, 2026)), mes = Math.round(numOr(x.mes, 1));
  return {ano: Math.min(2100, Math.max(2000, ano)), mes: Math.min(12, Math.max(1, mes))};
}
function aplicarPeriodo(){
  const p = estado.periodo;
  for (let i = 0; i < N; i++){
    const k = p.mes - 1 + i, mi = k % 12, ano = p.ano + Math.floor(k / 12);
    MESES[i] = ABREV_MES[mi] + '/' + String(ano).slice(-2);
    MESES_LONGOS[i] = NOMES_MES[mi] + '/' + ano;
  }
  $('sel-mes').value = String(p.mes);
  $('ano-inicial').value = String(p.ano);
  preencherFaixa();
}
function mudarPeriodo(){
  if (!ATIVO || consultando !== null) return;
  const mes = Math.min(12, Math.max(1, Math.round(+$('sel-mes').value) || 1));
  ATIVO.periodo = {ano: ATIVO.periodo.ano, mes: mes};
  estado = ATIVO;
  atualizarAnoDaTela();
  agendarSalvar();
}
/* Dados iniciais embutidos (usado só na exportação para o Streamlit; null na página publicada) */
const DADOS_INICIAIS = {"comparacao":{"base":[0,2],"comp":[9,11]},"despesas":[{"itens":[{"nome":"Aluguel ou financiamento imobili\u00e1rio","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Condom\u00ednio","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"IPTU (parcelado)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Energia el\u00e9trica","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"\u00c1gua e esgoto","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"G\u00e1s","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Internet e telefone","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Manuten\u00e7\u00e3o e reparos da casa","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Diarista e servi\u00e7os dom\u00e9sticos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Moradia"},{"itens":[{"nome":"Supermercado","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Padaria e caf\u00e9s","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Restaurantes e delivery","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Alimenta\u00e7\u00e3o"},{"itens":[{"nome":"Combust\u00edvel","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Aplicativos e transporte p\u00fablico","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Manuten\u00e7\u00e3o do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"IPVA e seguro do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Transporte"},{"itens":[{"nome":"Plano de sa\u00fade","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Farm\u00e1cia e medicamentos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Consultas e exames","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Academia e atividade f\u00edsica","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Sa\u00fade"},{"itens":[{"nome":"Faculdade ou p\u00f3s-gradua\u00e7\u00e3o","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Cursos e idiomas","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Livros e material","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Educa\u00e7\u00e3o"},{"itens":[{"nome":"Filhos: atividades e material escolar","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Pets (ra\u00e7\u00e3o e veterin\u00e1rio)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Ajuda a familiares","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Fam\u00edlia e dependentes"},{"itens":[{"nome":"Streaming e assinaturas","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Sa\u00eddas e entretenimento","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Viagens e passeios","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Presentes e datas especiais","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Lazer e assinaturas"},{"itens":[{"nome":"Roupas e cal\u00e7ados","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Sal\u00e3o e barbearia","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Vestu\u00e1rio e cuidados pessoais"},{"itens":[{"nome":"Financiamento do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Empr\u00e9stimo pessoal","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Juros, multas e encargos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Tarifas banc\u00e1rias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"D\u00edvidas e financiamentos"},{"itens":[{"nome":"Impostos e taxas (documentos, licen\u00e7as)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Seguros (vida e residencial)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Imprevistos e emerg\u00eancias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Doa\u00e7\u00f5es e contribui\u00e7\u00f5es","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Impostos, seguros e outros"}],"exemplo":false,"faixa":{"fim":12,"ini":1},"fundo":"turquesa","historico":{"2026":{"comparacao":{"base":[0,2],"comp":[9,11]},"despesas":[{"itens":[{"nome":"Aluguel ou financiamento imobili\u00e1rio","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Condom\u00ednio","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"IPTU (parcelado)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Energia el\u00e9trica","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"\u00c1gua e esgoto","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"G\u00e1s","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Internet e telefone","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Manuten\u00e7\u00e3o e reparos da casa","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Diarista e servi\u00e7os dom\u00e9sticos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Moradia"},{"itens":[{"nome":"Supermercado","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Padaria e caf\u00e9s","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Restaurantes e delivery","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Alimenta\u00e7\u00e3o"},{"itens":[{"nome":"Combust\u00edvel","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Aplicativos e transporte p\u00fablico","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Manuten\u00e7\u00e3o do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"IPVA e seguro do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Transporte"},{"itens":[{"nome":"Plano de sa\u00fade","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Farm\u00e1cia e medicamentos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Consultas e exames","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Academia e atividade f\u00edsica","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Sa\u00fade"},{"itens":[{"nome":"Faculdade ou p\u00f3s-gradua\u00e7\u00e3o","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Cursos e idiomas","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Livros e material","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Educa\u00e7\u00e3o"},{"itens":[{"nome":"Filhos: atividades e material escolar","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Pets (ra\u00e7\u00e3o e veterin\u00e1rio)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Ajuda a familiares","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Fam\u00edlia e dependentes"},{"itens":[{"nome":"Streaming e assinaturas","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Sa\u00eddas e entretenimento","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Viagens e passeios","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Presentes e datas especiais","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Lazer e assinaturas"},{"itens":[{"nome":"Roupas e cal\u00e7ados","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Sal\u00e3o e barbearia","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Vestu\u00e1rio e cuidados pessoais"},{"itens":[{"nome":"Financiamento do ve\u00edculo","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Empr\u00e9stimo pessoal","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Juros, multas e encargos","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Tarifas banc\u00e1rias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"D\u00edvidas e financiamentos"},{"itens":[{"nome":"Impostos e taxas (documentos, licen\u00e7as)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Seguros (vida e residencial)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Imprevistos e emerg\u00eancias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Doa\u00e7\u00f5es e contribui\u00e7\u00f5es","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Impostos, seguros e outros"}],"exemplo":false,"faixa":{"fim":12,"ini":1},"fundo":"turquesa","investimentos":[{"nome":"Reserva de emerg\u00eancia (Selic / CDB liquidez)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Renda fixa (CDB, LCI/LCA, IPCA+)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Fundos imobili\u00e1rios (FIIs)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"A\u00e7\u00f5es e ETFs","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Previd\u00eancia (PGBL/VGBL)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Outros (multimercado, cripto)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"lucroAcumulado":0,"periodo":{"ano":2026,"mes":1},"premissas":{"patrimonioInicial":0,"rentabilidade":0.008,"metaMargem":0.25,"saldoInicial":0,"saldoManual":false,"simples":true},"receitas":[{"itens":[{"nome":"Sal\u00e1rio l\u00edquido mensal","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"F\u00e9rias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"13\u00ba sal\u00e1rio (l\u00edquido)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Adicional de f\u00e9rias (1/3)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"PLR e b\u00f4nus","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Trabalho (sal\u00e1rios e extras)"},{"itens":[{"nome":"Freelances e servi\u00e7os","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Vendas (usados e marketplace)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Renda extra"},{"itens":[{"calc":"rendimentos","nome":"Rendimentos de investimentos (v\u00ednculo)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Reembolsos e cashback","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Restitui\u00e7\u00e3o de IR e outras","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Rendimentos e outras"}],"versao":1}},"investimentos":[{"nome":"Reserva de emerg\u00eancia (Selic / CDB liquidez)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Renda fixa (CDB, LCI/LCA, IPCA+)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Fundos imobili\u00e1rios (FIIs)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"A\u00e7\u00f5es e ETFs","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Previd\u00eancia (PGBL/VGBL)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Outros (multimercado, cripto)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"lucroAcumulado":0,"periodo":{"ano":2027,"mes":1},"premissas":{"patrimonioInicial":0,"rentabilidade":0.008,"metaMargem":0.25,"saldoInicial":0,"saldoManual":false,"simples":true},"receitas":[{"itens":[{"nome":"Sal\u00e1rio l\u00edquido mensal","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"F\u00e9rias","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"13\u00ba sal\u00e1rio (l\u00edquido)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Adicional de f\u00e9rias (1/3)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"PLR e b\u00f4nus","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Trabalho (sal\u00e1rios e extras)"},{"itens":[{"nome":"Freelances e servi\u00e7os","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Vendas (usados e marketplace)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Renda extra"},{"itens":[{"calc":"rendimentos","nome":"Rendimentos de investimentos (v\u00ednculo)","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Reembolsos e cashback","valores":[0,0,0,0,0,0,0,0,0,0,0,0]},{"nome":"Restitui\u00e7\u00e3o de IR e outras","valores":[0,0,0,0,0,0,0,0,0,0,0,0]}],"nome":"Rendimentos e outras"}],"versao":1};
let estado = null, ATIVO = null, consultando = null, viradaTimer = null, editando = false;
/* ===== Anos: ano atual editável, virada de ano e histórico para consulta ===== */
function clonar(x){ return JSON.parse(JSON.stringify(x)); }
function definirAtivo(novo){ ATIVO = novo; estado = novo; consultando = null; editando = false; }
function snapshotDe(s){
  return {periodo: clonar(s.periodo), fundo: s.fundo, premissas: clonar(s.premissas), comparacao: clonar(s.comparacao),
    lucroAcumulado: s.lucroAcumulado || 0, receitas: clonar(s.receitas), despesas: clonar(s.despesas), investimentos: clonar(s.investimentos)};
}
function anosGuardados(){ return Object.keys(ATIVO.historico || {}).map(Number).sort((a, b) => a - b); }
function sanitizarHistorico(h){
  const out = {};
  if (!h || typeof h !== 'object') return out;
  Object.keys(h).forEach(k => {
    const ano = Math.round(+k);
    if (!isFinite(ano) || ano < 2000 || ano > 2100 || !h[k] || typeof h[k] !== 'object') return;
    const s = sanitizar(h[k]);
    delete s.historico;
    s.exemplo = false;
    out[String(ano)] = s;
  });
  return out;
}
function zerarValores(grupos){ grupos.forEach(g => g.itens.forEach(it => { it.valores = Array(N).fill(0); })); }
function lerFaixa(f){
  const x = f && typeof f === 'object' ? f : {};
  let ini = Math.round(numOr(x.ini, 1)), fim = Math.round(numOr(x.fim, N));
  ini = Math.min(N, Math.max(1, ini)); fim = Math.min(N, Math.max(1, fim));
  if (ini > fim){ const t = ini; ini = fim; fim = t; }
  return {ini: ini, fim: fim};
}
function preencherFaixa(){
  const f = ATIVO && ATIVO.faixa ? ATIVO.faixa : {ini: 1, fim: N};
  const opcoes = MESES.map((m, i) => '<option value="' + (i + 1) + '">' + m + '</option>').join('');
  $('sel-faixa-ini').innerHTML = opcoes;
  $('sel-faixa-fim').innerHTML = opcoes;
  $('sel-faixa-ini').value = String(f.ini);
  $('sel-faixa-fim').value = String(f.fim);
}
function filtrarMeses(){
  const f = ATIVO && ATIVO.faixa ? ATIVO.faixa : {ini: 1, fim: N};
  ['t-rec', 't-des', 't-inv'].forEach(id => {
    const tabela = $(id);
    if (!tabela) return;
    [...tabela.rows].forEach(tr => {
      const cel = tr.cells;
      if (cel.length !== N + 3) return;
      for (let j = 1; j <= N; j++){
        cel[j].classList.toggle('fora', !(j >= f.ini && j <= f.fim));
      }
    });
  });
}
function mudarFaixa(){
  if (!ATIVO) return;
  let ini = Math.round(+$('sel-faixa-ini').value) || 1;
  let fim = Math.round(+$('sel-faixa-fim').value) || N;
  ini = Math.min(N, Math.max(1, ini)); fim = Math.min(N, Math.max(1, fim));
  if (ini > fim){ const t = ini; ini = fim; fim = t; }
  ATIVO.faixa = {ini: ini, fim: fim};
  atualizarAnoDaTela();
  agendarSalvar();
  setStatus('Abas de entrada: ' + MESES[ini - 1] + ' a ' + MESES[fim - 1]);
}
function premissaDerivada(){ return anosGuardados().some(a => a < estado.periodo.ano); }
function travaPremissas(){ return premissaDerivada() || bloqueado(); }
function recalcularCascata(anoEditado){
  const sequencia = anosGuardados().filter(a => a >= anoEditado).map(a => ATIVO.historico[String(a)]);
  sequencia.push(ATIVO);
  for (let k = 1; k < sequencia.length; k++){
    const anterior = sequencia[k - 1], atual = sequencia[k];
    const R = calcular(anterior);
    if (!atual.premissas.saldoManual) atual.premissas.saldoInicial = R.saldoBancoFim[N - 1];
    atual.premissas.patrimonioInicial = R.saldoFim[N - 1];
    atual.lucroAcumulado = (anterior.lucroAcumulado || 0) + R.totalLucro;
  }
}
function reabrirAno(ano){
  const s = ATIVO.historico[String(ano)];
  if (!s || ano >= ATIVO.periodo.ano || somenteLeitura()) return;
  consultando = ano;
  editando = true;
  estado = s;
  estado.fundo = ATIVO.fundo;
  atualizarAnoDaTela();
  setStatus('Ano ' + ano + ' reaberto para edição. Alterações recalculam os anos seguintes.');
}
function concluirEdicao(){
  if (consultando === null) return;
  const ano = consultando;
  consultar(ano);
  setStatus('Edição concluída. Ano ' + ano + ' em consulta.');
}
function fechamentoAnterior(ano){
  const anteriores = anosGuardados().filter(a => a < ano);
  if (!anteriores.length) return null;
  return calcular(ATIVO.historico[String(anteriores[anteriores.length - 1])]).saldoBancoFim[N - 1];
}
function herdarSaldo(){
  const v = fechamentoAnterior(estado.periodo.ano);
  if (v === null || bloqueado()) return;
  estado.premissas.saldoInicial = v;
  estado.premissas.saldoManual = false;
  preencherControles();
  atualizarNavegacao();
  alterou();
  setStatus('Saldo inicial voltou ao fechamento do ano anterior.');
}
function bloqueado(){ return somenteLeitura() || (consultando !== null && !editando); }
function atualizarAnoDaTela(){ montarTabelas(); preencherControles(); atualizarTudo(); atualizarNavegacao(); }
function consultar(ano){
  const s = ATIVO.historico[String(ano)];
  if (!s) return;
  consultando = ano;
  editando = false;
  estado = clonar(s);
  estado.exemplo = false;
  estado.fundo = ATIVO.fundo;
  atualizarAnoDaTela();
  setStatus('Consulta ao ano ' + ano + ' (somente leitura)');
}
function voltarAtivo(){
  consultando = null;
  editando = false;
  estado = ATIVO;
  atualizarAnoDaTela();
  setStatus('Ano atual');
}
function atualizarNavegacao(){
  const visto = estado.periodo.ano, emConsulta = consultando !== null, emEdicao = emConsulta && editando;
  const anteriores = anosGuardados().filter(a => a < visto);
  $('ano-inicial').value = String(visto);
  $('sel-mes').disabled = emConsulta || somenteLeitura();
  $('btn-voltar').hidden = !emConsulta;
  $('btn-ano-ant').disabled = anteriores.length === 0;
  $('btn-ano-ant').title = anteriores.length ? 'Ano anterior: ' + anteriores[anteriores.length - 1] : 'Não há anos anteriores guardados';
  $('btn-ano-prox').textContent = emConsulta ? 'Próximo ano ▶' : 'Virar para ' + (ATIVO.periodo.ano + 1) + ' ▶';
  const btnR = $('btn-reabrir');
  if (emEdicao){
    btnR.hidden = true;
  } else if (emConsulta){
    btnR.hidden = false;
    btnR.textContent = 'Reabrir para editar';
    btnR.dataset.ano = String(visto);
  } else if (anteriores.length){
    btnR.hidden = false;
    btnR.textContent = 'Editar ano anterior (' + anteriores[anteriores.length - 1] + ')';
    btnR.dataset.ano = String(anteriores[anteriores.length - 1]);
  } else {
    btnR.hidden = true;
  }
  $('periodo-txt').textContent = 'Período: ' + MESES[0] + ' a ' + MESES[N - 1] + (emEdicao ? ' · editando ano reaberto' : (emConsulta ? ' · consulta (somente leitura)' : ''));
  $('aviso-edicao').hidden = !emEdicao;
  if (emEdicao) $('aviso-edicao-txt').textContent = 'Editando ' + visto + '. Alterações neste ano recalculam o saldo, o patrimônio e o lucro acumulado dos anos seguintes.';
  const simples = !!estado.premissas.simples;
  document.querySelectorAll('[data-so-completo]').forEach(el => { el.hidden = simples; });
  $('chk-simples').checked = simples;
  const derivado = premissaDerivada(), manual = !!estado.premissas.saldoManual;
  $('nota-premissas').textContent = !derivado
    ? 'Este é o primeiro ano guardado: informe o saldo bancário inicial.'
    : (manual
      ? 'Saldo digitado por você. Para voltar ao fechamento do ano anterior, use o botão ao lado.'
      : 'Saldo herdado do fechamento do ano anterior. Digite um valor para substituí-lo.');
  $('btn-herdar-saldo').hidden = !(derivado && manual);
  $('btn-herdar-saldo').disabled = bloqueado();
  $('p-saldo').disabled = bloqueado();
  $('p-pat').disabled = travaPremissas();
}
function mudarAnoPeloCampo(){
  const alvo = Math.round(+$('ano-inicial').value);
  const ativo = ATIVO.periodo.ano, visto = estado.periodo.ano;
  if (!isFinite(alvo) || alvo < 2000 || alvo > 2100 || alvo === visto){ atualizarNavegacao(); return; }
  if (alvo === ativo){ voltarAtivo(); return; }
  if (ATIVO.historico[String(alvo)]){ consultar(alvo); return; }
  setStatus(alvo === ativo + 1 ? 'Para abrir ' + alvo + ', use o botão Virar para ' + alvo + '.' : 'Não há dados guardados para ' + alvo + '.');
  atualizarNavegacao();
}
function virarAno(){
  const A = ATIVO.periodo.ano;
  const R = calcular(ATIVO);
  ATIVO.historico = ATIVO.historico || {};
  ATIVO.historico[String(A)] = snapshotDe(ATIVO);
  ATIVO.lucroAcumulado = (ATIVO.lucroAcumulado || 0) + R.totalLucro;
  ATIVO.premissas.saldoInicial = R.saldoBancoFim[N - 1];
  ATIVO.premissas.saldoManual = false;
  ATIVO.premissas.patrimonioInicial = R.saldoFim[N - 1];
  ATIVO.periodo = {ano: A + 1, mes: ATIVO.periodo.mes};
  zerarValores(ATIVO.receitas);
  zerarValores(ATIVO.despesas);
  ATIVO.investimentos.forEach(c => { c.valores = Array(N).fill(0); });
  ATIVO.exemplo = false;
  definirAtivo(ATIVO);
  atualizarAnoDaTela();
  agendarSalvar();
  setStatus('Ano ' + A + ' guardado. ' + (A + 1) + ' aberto com saldo e patrimônio transportados.');
}
function pedirVirada(b){
  if (!b.dataset.armado){
    b.dataset.armado = '1';
    b.textContent = 'Confirmar: fechar ' + ATIVO.periodo.ano + ' e abrir ' + (ATIVO.periodo.ano + 1);
    clearTimeout(viradaTimer);
    viradaTimer = setTimeout(() => { delete b.dataset.armado; atualizarNavegacao(); }, 5000);
    return;
  }
  delete b.dataset.armado;
  clearTimeout(viradaTimer);
  virarAno();
}
function irAnoAnterior(){
  const anteriores = anosGuardados().filter(a => a < estado.periodo.ano);
  if (anteriores.length) consultar(anteriores[anteriores.length - 1]);
}
function irProximoAno(){
  const proximos = anosGuardados().filter(a => a > consultando);
  if (proximos.length) consultar(proximos[0]); else voltarAtivo();
}
function renderHistorico(){
  const linhas = anosGuardados().map(a => {
    const s = ATIVO.historico[String(a)];
    const R = calcular(s);
    return {ano: a, R: R, guardado: true, lucroAcum: (s.lucroAcumulado || 0) + R.totalLucro};
  });
  const Ra = calcular(ATIVO);
  linhas.push({ano: ATIVO.periodo.ano, R: Ra, guardado: false, lucroAcum: (ATIVO.lucroAcumulado || 0) + Ra.totalLucro});
  $('t-hist').innerHTML = cabecalho(['Ano', 'Receita', 'Despesa', 'Lucro', 'Margem', 'Saldo bancário (fim)', 'Patrimônio investido (fim)', 'Lucro acumulado (fim)', 'Ação']) +
    '<tbody>' + linhas.map(l => {
      const acao = l.guardado
        ? '<button class="add" type="button" data-acao="consultar-ano" data-ano="' + l.ano + '">Consultar</button> <button class="add" type="button" data-acao="reabrir-ano" data-ano="' + l.ano + '"' + (somenteLeitura() ? ' disabled' : '') + '>Editar</button>'
        : '<button class="add" type="button" data-acao="voltar-ano">Ano atual</button>';
      return '<tr><th>' + esc(l.ano + (l.guardado ? '' : ' (atual)')) + '</th>' +
        '<td>' + esc(fR(l.R.totalReceita)) + '</td>' +
        '<td>' + esc(fR(l.R.totalDespesa)) + '</td>' +
        '<td class="' + sinalR(l.R.totalLucro) + '">' + esc(fRS(l.R.totalLucro)) + '</td>' +
        '<td>' + esc(fP(l.R.margemAno)) + '</td>' +
        '<td>' + esc(fR(l.R.saldoBancoFim[N - 1])) + '</td>' +
        '<td>' + esc(fR(l.R.saldoFim[N - 1])) + '</td>' +
        '<td>' + esc(fR(l.lucroAcum)) + '</td>' +
        '<td>' + acao + '</td></tr>';
    }).join('') + '</tbody>';
  const anos = linhas.map(l => String(l.ano));
  $('g-hist-rd').innerHTML = svgBarras({labels: anos, series: [
    {nome: 'Receita', valores: linhas.map(l => l.R.totalReceita), cor: '#6366f1'},
    {nome: 'Despesa', valores: linhas.map(l => l.R.totalDespesa), cor: '#f43f5e'}]});
  $('l-hist-rd').innerHTML = legenda([{nome: 'Receita', cor: '#6366f1'}, {nome: 'Despesa', cor: '#f43f5e'}]);
  $('g-hist-saldo').innerHTML = svgLinhas({labels: anos, series: [
    {nome: 'Saldo bancário', valores: linhas.map(l => l.R.saldoBancoFim[N - 1]), cor: '#0ea5e9'},
    {nome: 'Patrimônio investido', valores: linhas.map(l => l.R.saldoFim[N - 1]), cor: '#10b981'}]});
  $('l-hist-saldo').innerHTML = legenda([{nome: 'Saldo bancário', cor: '#0ea5e9'}, {nome: 'Patrimônio investido', cor: '#10b981'}]);
}
let armazenamento = {tipo: "local"};
let RES = null;
let salvarTimer = null, gravando = false, pendente = false, resetTimer = null;

/* ===== Formatação ===== */
const formatar = o => new Intl.NumberFormat("pt-BR", o);
const nfInt = formatar({maximumFractionDigits: 0});
const nfIntS = formatar({maximumFractionDigits: 0, signDisplay: "exceptZero"});
const nfMoeda = formatar({style: "currency", currency: "BRL", maximumFractionDigits: 0});
const nfMoedaS = formatar({style: "currency", currency: "BRL", maximumFractionDigits: 0, signDisplay: "exceptZero"});
const nfPct = formatar({style: "percent", minimumFractionDigits: 1, maximumFractionDigits: 1});
const nfPctS = formatar({style: "percent", minimumFractionDigits: 1, maximumFractionDigits: 1, signDisplay: "exceptZero"});
const nfPctInt = formatar({style: "percent", maximumFractionDigits: 0});
const nfMil = formatar({maximumFractionDigits: 1});
const ehNum = v => typeof v === "number" && isFinite(v);
const fR = v => ehNum(v) ? nfMoeda.format(v) : "n/d";
const fRS = v => ehNum(v) ? nfMoedaS.format(v) : "n/d";
const fT = v => !ehNum(v) ? "n/d" : (Math.abs(v) < 0.5 ? "–" : nfInt.format(v));
const fTS = v => !ehNum(v) ? "n/d" : (Math.abs(v) < 0.5 ? "–" : nfIntS.format(v));
const fP = v => ehNum(v) ? nfPct.format(v) : "n/d";
const fPS = v => ehNum(v) ? nfPctS.format(v) : "n/d";
const fVarPct = (v, i) => i === 0 ? "—" : fPS(v);
const fEixo = v => Math.abs(v) >= 1000 ? nfMil.format(v / 1000) + " mil" : nfInt.format(Math.round(v));
const fEixoPct = v => nfPctInt.format(v);

/* ===== Utilitários ===== */
const soma = a => a.reduce((s, v) => s + v, 0);
const media = a => a.length ? soma(a) / a.length : 0;
const esc = t => String(t == null ? "" : t).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"}[c]));
const numOr = (v, d) => { const n = typeof v === "number" ? v : parseFloat(v); return isFinite(n) ? n : d; };
const lerNum = el => { const v = el.valueAsNumber; return isFinite(v) ? v : 0; };
const $ = id => document.getElementById(id);
const serie = a => Array.from({length: N}, (_, i) => numOr(Array.isArray(a) ? a[i] : 0, 0));
const exemploPadrao = () => { const e = JSON.parse(JSON.stringify(EXEMPLO)); if (!e.periodo) e.periodo = {ano: 2026, mes: 1}; e.historico = {}; e.lucroAcumulado = 0; e.faixa = {ini: 1, fim: 12}; return e; };
const listaSecao = sec => sec === "rec" ? estado.receitas : estado.despesas;
const ordenarPar = a => [Math.min(a[0], a[1]), Math.max(a[0], a[1])];
const medioPeriodo = (arr, a, b) => { let t = 0; for (let i = a; i <= b; i++) t += arr[i]; return t / (b - a + 1); };
function indiceExtremo(arr, tipo){
  let idx = -1, val = null;
  arr.forEach((v, i) => {
    if (!ehNum(v)) return;
    if (val === null || (tipo === "max" ? v > val : v < val)) { val = v; idx = i; }
  });
  return idx;
}

/* ===== Estado: leitura segura (aceita backups e dados salvos) ===== */
function sanitizar(o){
  const base = exemploPadrao();
  if (!o || typeof o !== "object") return base;
  const obj = v => (v && typeof v === "object" && !Array.isArray(v)) ? v : {};
  const lista = v => Array.isArray(v) ? v : [];
  const txt = (v, d) => (typeof v === "string" && v.trim()) ? v.slice(0, 80) : d;
  const itemDe = (it, comCalc) => {
    const x = obj(it);
    const item = {nome: txt(x.nome, "Subgrupo"), valores: serie(x.valores)};
    if (comCalc && x.calc === "rendimentos") item.calc = "rendimentos";
    return item;
  };
  const receitas = lista(o.receitas).map(g => {
    const x = obj(g);
    return {nome: txt(x.nome, "Grupo"), itens: lista(x.itens).map(it => itemDe(it, true))};
  });
  if (!receitas.some(g => g.itens.some(it => it.calc))){
    receitas.push({nome: "Rendimentos e outras", itens: [{nome: "Rendimentos de investimentos", calc: "rendimentos", valores: serie([])}]});
  }
  const despesas = lista(o.despesas).map(g => {
    const x = obj(g);
    return {nome: txt(x.nome, "Grupo"), itens: lista(x.itens).map(it => itemDe(it, false))};
  });
  const investimentos = lista(o.investimentos).map(c => {
    const x = obj(c);
    return {nome: txt(x.nome, "Classe"), valores: serie(x.valores)};
  });
  const p = obj(o.premissas), bp = base.premissas;
  const cmp = obj(o.comparacao), bc = base.comparacao;
  const ix = v => Math.min(N - 1, Math.max(0, Math.round(numOr(v, 0))));
  const par = (a, d) => (Array.isArray(a) && a.length >= 2) ? [ix(a[0]), ix(a[1])] : d;
  return {
    versao: 1,
    exemplo: o.exemplo === true,
    fundo: fundoValido(o.fundo) ? o.fundo : 'padrao',
    periodo: lerPeriodo(o.periodo),
    lucroAcumulado: numOr(o.lucroAcumulado, 0),
    faixa: lerFaixa(o.faixa),
    historico: sanitizarHistorico(o.historico),
    premissas: {
      simples: p.simples === true,
      saldoManual: p.saldoManual === true,
      patrimonioInicial: numOr(p.patrimonioInicial, bp.patrimonioInicial),
      rentabilidade: numOr(p.rentabilidade, bp.rentabilidade),
      metaMargem: numOr(p.metaMargem, bp.metaMargem),
      saldoInicial: numOr(p.saldoInicial, 0)
    },
    receitas, despesas, investimentos,
    comparacao: {base: par(cmp.base, bc.base), comp: par(cmp.comp, bc.comp)}
  };
}

/* ===== Cálculos: Receita − Despesas = Lucro e demais indicadores ===== */
function calcular(s){
  const P = s.premissas;
  const aportes = Array(N).fill(0);
  s.investimentos.forEach(cl => cl.valores.forEach((v, i) => { aportes[i] += v; }));
  const saldoIni = [], rendInv = [], saldoFim = [];
  let saldo = P.patrimonioInicial;
  for (let i = 0; i < N; i++){
    saldoIni[i] = saldo;
    rendInv[i] = saldo * P.rentabilidade;
    saldoFim[i] = saldo + aportes[i] + rendInv[i];
    saldo = saldoFim[i];
  }
  const montar = grupos => grupos.map(g => {
    const itens = g.itens.map(it => {
      const valores = it.calc === "rendimentos" ? rendInv.slice() : it.valores.slice();
      return {nome: it.nome, calc: !!it.calc, valores, total: soma(valores), media: media(valores)};
    });
    const valores = Array(N).fill(0);
    itens.forEach(it => it.valores.forEach((v, i) => { valores[i] += v; }));
    return {nome: g.nome, itens, valores, total: soma(valores), media: media(valores)};
  });
  const rec = montar(s.receitas), des = montar(s.despesas);
  const receita = Array(N).fill(0), despesa = Array(N).fill(0);
  rec.forEach(g => g.valores.forEach((v, i) => { receita[i] += v; }));
  des.forEach(g => g.valores.forEach((v, i) => { despesa[i] += v; }));
  const lucro = receita.map((r, i) => r - despesa[i]);
  const lucroAcum = [];
  let acc = 0;
  lucro.forEach((l, i) => { acc += l; lucroAcum[i] = acc; });
  const margem = receita.map((r, i) => r === 0 ? 0 : lucro[i] / r);
  const difMes = lucro.map((l, i) => i === 0 ? null : l - lucro[i - 1]);
  const crescMes = lucro.map((l, i) => (i === 0 || lucro[i - 1] === 0) ? null : (l - lucro[i - 1]) / Math.abs(lucro[i - 1]));
  const crescAcum = lucro.map(l => lucro[0] === 0 ? null : (l - lucro[0]) / Math.abs(lucro[0]));
  const varDesp = despesa.map((d, i) => (i === 0 || despesa[i - 1] === 0) ? null : (d - despesa[i - 1]) / Math.abs(despesa[i - 1]));
  const b = ordenarPar(s.comparacao.base), c = ordenarPar(s.comparacao.comp);
  const subs = [];
  des.forEach(g => g.itens.forEach(it => {
    const mb = medioPeriodo(it.valores, b[0], b[1]);
    const mc = medioPeriodo(it.valores, c[0], c[1]);
    const varR = mc - mb;
    subs.push({grupo: g.nome, nome: it.nome, base: mb, comp: mc, varR, varPct: mb === 0 ? null : varR / Math.abs(mb), ordem: subs.length});
  }));
  const ranking = subs.slice().sort((x, y) => (y.varR - x.varR) || (x.ordem - y.ordem));
  ranking.forEach((x, i) => { x.rank = i + 1; });
  const comPct = subs.filter(x => x.varPct !== null);
  const totalReceita = soma(receita), totalDespesa = soma(despesa), totalLucro = soma(lucro), totalAportes = soma(aportes);
  const entra = lucro.map(l => l > 0 ? l : 0);
  const saldoBancoFim = [];
  let sb = s.premissas.saldoInicial;
  entra.forEach((e, i) => { sb += e; saldoBancoFim[i] = sb; });
  const saldoBancoIni = saldoBancoFim.map((v, i) => i === 0 ? s.premissas.saldoInicial : saldoBancoFim[i - 1]);
  const totalEntra = soma(entra);
  const mesesLucro = lucro.filter(l => l > 0).length;
  const mesesPrej = lucro.filter(l => l < 0).length;
  const iMaxEntra = indiceExtremo(entra, 'max');
  return {
    rec, des, receita, despesa, lucro, lucroAcum, margem, difMes, crescMes, crescAcum, varDesp,
    aportes, saldoIni, rendInv, saldoFim, subs, ranking, b, c,
    topR: ranking[0] || null,
    topPct: comPct.length ? comPct.reduce((m, x) => x.varPct > m.varPct ? x : m) : null,
    totalReceita, totalDespesa, totalLucro, totalAportes,
    margemAno: totalReceita === 0 ? 0 : totalLucro / totalReceita,
    iMaxLucro: indiceExtremo(lucro, "max"), iMinLucro: indiceExtremo(lucro, "min"),
    iMaxMargem: indiceExtremo(margem, "max"), iMinMargem: indiceExtremo(margem, "min"),
    iMaxCresc: indiceExtremo(crescMes, "max"), iMinCresc: indiceExtremo(crescMes, "min"),
    iMaxDesp: indiceExtremo(despesa, "max"),
    entra, saldoBancoIni, saldoBancoFim, totalEntra, mesesLucro, mesesPrej, iMaxEntra,
    grupoMaior: des.length ? des.reduce((m, g) => g.total > m.total ? g : m) : {nome: "–", total: 0}
  };
}

/* ===== Chaves das células calculadas (atualizam sem recriar as tabelas de entrada) ===== */
function chaves(R){
  const K = {};
  const preencher = (sec, grupos) => grupos.forEach((g, gi) => {
    g.valores.forEach((v, m) => { K[`g|${sec}|${gi}|${m}`] = fT(v); });
    K[`g|${sec}|${gi}|T`] = fT(g.total);
    K[`g|${sec}|${gi}|M`] = fT(g.media);
    g.itens.forEach((it, ii) => {
      it.valores.forEach((v, m) => { K[`i|${sec}|${gi}|${ii}|${m}`] = fT(v); });
      K[`i|${sec}|${gi}|${ii}|T`] = fT(it.total);
      K[`i|${sec}|${gi}|${ii}|M`] = fT(it.media);
    });
  });
  preencher("rec", R.rec);
  preencher("des", R.des);
  [["rec", R.receita], ["des", R.despesa]].forEach(([sec, arr]) => {
    arr.forEach((v, m) => { K[`t|${sec}|${m}`] = fT(v); });
    K[`t|${sec}|T`] = fT(soma(arr));
    K[`t|${sec}|M`] = fT(media(arr));
  });
  estado.investimentos.forEach((cl, ci) => {
    K[`c|${ci}|T`] = fT(soma(cl.valores));
    K[`c|${ci}|M`] = fT(media(cl.valores));
  });
  [["tot|inv", R.aportes], ["apo", R.aportes], ["rend", R.rendInv]].forEach(([k, arr]) => {
    K[`${k}|T`] = fT(soma(arr));
    K[`${k}|M`] = fT(media(arr));
  });
  [["tot|inv", R.aportes], ["apo", R.aportes], ["ini", R.saldoIni], ["rend", R.rendInv], ["fim", R.saldoFim]].forEach(([k, arr]) => {
    arr.forEach((v, m) => { K[`${k}|${m}`] = fT(v); });
  });
  return K;
}

/* ===== Gráficos em SVG (sem bibliotecas externas) ===== */
function escalaEixo(vmin, vmax){
  const lo = Math.min(0, vmin), hi = Math.max(0, vmax);
  const span = (hi - lo) || 1;
  const bruto = span / 4;
  const exp = Math.pow(10, Math.floor(Math.log10(bruto)));
  const f = bruto / exp;
  const passo = (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * exp;
  let max = Math.ceil(hi / passo - 1e-9) * passo;
  const min = -Math.ceil(-lo / passo - 1e-9) * passo;
  if (max <= min) max = min + passo;
  return {min: min === 0 ? 0 : min, max: max === 0 ? passo : max, passo};
}
const svgBase = (W, H, inner) => `<svg viewBox="0 0 ${W} ${H}" role="img" focusable="false" preserveAspectRatio="xMidYMid meet">${inner}</svg>`;
const legenda = itens => itens.map(it => `<span><svg width="10" height="10" aria-hidden="true"><rect width="10" height="10" rx="2" fill="${it.cor}"/></svg>${esc(it.nome)}</span>`).join("");

function svgLinhas(o){
  const W = 640, H = o.altura || 260, pad = {l: 62, r: 12, t: 10, b: 26};
  const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b, n = o.labels.length;
  const todos = [];
  o.series.forEach(s => s.valores.forEach(v => { if (ehNum(v)) todos.push(v); }));
  const e = escalaEixo(Math.min(0, ...todos), Math.max(0, ...todos));
  const X = i => pad.l + (n > 1 ? i * iw / (n - 1) : iw / 2);
  const Y = v => pad.t + ih - (v - e.min) / (e.max - e.min) * ih;
  const fe = o.fEixo || fEixo, ft = o.fTip || fR;
  let g = "";
  const nDiv = Math.round((e.max - e.min) / e.passo);
  for (let k = 0; k <= nDiv; k++){
    const val = e.min + k * e.passo;
    g += `<line class="grade" x1="${pad.l}" x2="${W - pad.r}" y1="${Y(val).toFixed(1)}" y2="${Y(val).toFixed(1)}"/>`;
    g += `<text class="eixo" x="${pad.l - 8}" y="${(Y(val) + 4).toFixed(1)}" text-anchor="end">${esc(fe(val))}</text>`;
  }
  if (e.min < 0) g += `<line class="zero" x1="${pad.l}" x2="${W - pad.r}" y1="${Y(0).toFixed(1)}" y2="${Y(0).toFixed(1)}"/>`;
  o.labels.forEach((l, i) => { g += `<text class="eixo" x="${X(i).toFixed(1)}" y="${H - 7}" text-anchor="middle">${esc(l)}</text>`; });
  o.series.forEach(s => {
    let d = "", aberto = false;
    s.valores.forEach((v, i) => {
      if (!ehNum(v)){ aberto = false; return; }
      d += `${aberto ? "L" : "M"}${X(i).toFixed(1)} ${Y(v).toFixed(1)} `;
      aberto = true;
    });
    if (d.trim()) g += `<path d="${d.trim()}" fill="none" stroke="${s.cor}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"${s.tracejado ? ' stroke-dasharray="6 4"' : ""}/>`;
    if (s.marcadores !== false) s.valores.forEach((v, i) => {
      if (!ehNum(v)) return;
      g += `<circle cx="${X(i).toFixed(1)}" cy="${Y(v).toFixed(1)}" r="3" fill="${s.cor}"><title>${esc(s.nome + " · " + o.labels[i] + ": " + ft(v))}</title></circle>`;
    });
  });
  return svgBase(W, H, g);
}

function svgBarras(o){
  const W = 640, H = o.altura || 260, pad = {l: 62, r: 12, t: 10, b: 26};
  const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b, n = o.labels.length;
  const fe = o.fEixo || fEixo, ft = o.fTip || fR;
  const todos = [];
  if (o.empilhado){
    for (let i = 0; i < n; i++){
      let p = 0, q = 0;
      o.series.forEach(s => { const v = s.valores[i]; if (ehNum(v)){ if (v >= 0) p += v; else q += v; } });
      todos.push(p, q);
    }
  } else {
    o.series.forEach(s => s.valores.forEach(v => { if (ehNum(v)) todos.push(v); }));
  }
  const e = escalaEixo(Math.min(0, ...todos), Math.max(0, ...todos));
  const Y = v => pad.t + ih - (v - e.min) / (e.max - e.min) * ih;
  const gw = iw / n;
  const bw = o.empilhado ? gw * 0.6 : (gw * 0.8) / Math.max(1, o.series.length);
  let g = "";
  const nDiv = Math.round((e.max - e.min) / e.passo);
  for (let k = 0; k <= nDiv; k++){
    const val = e.min + k * e.passo;
    g += `<line class="grade" x1="${pad.l}" x2="${W - pad.r}" y1="${Y(val).toFixed(1)}" y2="${Y(val).toFixed(1)}"/>`;
    g += `<text class="eixo" x="${pad.l - 8}" y="${(Y(val) + 4).toFixed(1)}" text-anchor="end">${esc(fe(val))}</text>`;
  }
  g += `<line class="zero" x1="${pad.l}" x2="${W - pad.r}" y1="${Y(0).toFixed(1)}" y2="${Y(0).toFixed(1)}"/>`;
  for (let i = 0; i < n; i++){
    const x0 = pad.l + i * gw;
    if (o.empilhado){
      let basePos = 0, baseNeg = 0;
      o.series.forEach(s => {
        const v = s.valores[i];
        if (!ehNum(v) || v === 0) return;
        let a, b;
        if (v > 0){ a = basePos; b = basePos + v; basePos = b; }
        else { a = baseNeg; b = baseNeg + v; baseNeg = b; }
        const yT = Y(Math.max(a, b)), yB = Y(Math.min(a, b));
        g += `<rect x="${(x0 + (gw - bw) / 2).toFixed(1)}" y="${yT.toFixed(1)}" width="${bw.toFixed(1)}" height="${Math.max(0.5, yB - yT).toFixed(1)}" fill="${s.cor}"><title>${esc(s.nome + " · " + o.labels[i] + ": " + ft(v))}</title></rect>`;
      });
    } else {
      o.series.forEach((s, si) => {
        const v = s.valores[i];
        if (!ehNum(v)) return;
        const yT = Y(Math.max(0, v)), yB = Y(Math.min(0, v));
        const cor = o.colorir ? o.colorir(v) : s.cor;
        g += `<rect x="${(x0 + gw * 0.1 + si * bw).toFixed(1)}" y="${yT.toFixed(1)}" width="${bw.toFixed(1)}" height="${Math.max(0.5, yB - yT).toFixed(1)}" fill="${cor}"><title>${esc(s.nome + " · " + o.labels[i] + ": " + ft(v))}</title></rect>`;
      });
    }
    g += `<text class="eixo" x="${(x0 + gw / 2).toFixed(1)}" y="${H - 7}" text-anchor="middle">${esc(o.labels[i])}</text>`;
  }
  return svgBase(W, H, g);
}

function svgRosca(itens){
  const W = 240, cx = 120, cy = 120, R1 = 104, R2 = 62;
  const pos = itens.map(i => ({nome: i.nome, cor: i.cor, valor: Math.max(0, i.valor)}));
  const total = soma(pos.map(i => i.valor));
  let g = "";
  if (total <= 0){
    g += `<circle cx="${cx}" cy="${cy}" r="${R1}" class="trilho-svg"/>`;
  } else {
    let ang = -Math.PI / 2;
    const pt = (a, r) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
    pos.forEach(it => {
      const f = it.valor / total;
      if (f <= 0) return;
      if (f > 0.9999){
        g += `<circle cx="${cx}" cy="${cy}" r="${R1}" fill="${it.cor}"/>`;
        ang += 2 * Math.PI;
        return;
      }
      const a2 = ang + f * 2 * Math.PI, grande = f > 0.5 ? 1 : 0;
      const [x1, y1] = pt(ang, R1), [x2, y2] = pt(a2, R1), [x3, y3] = pt(a2, R2), [x4, y4] = pt(ang, R2);
      g += `<path d="M${x1.toFixed(2)} ${y1.toFixed(2)} A${R1} ${R1} 0 ${grande} 1 ${x2.toFixed(2)} ${y2.toFixed(2)} L${x3.toFixed(2)} ${y3.toFixed(2)} A${R2} ${R2} 0 ${grande} 0 ${x4.toFixed(2)} ${y4.toFixed(2)} Z" fill="${it.cor}"><title>${esc(it.nome + ": " + fR(it.valor) + " (" + fP(f) + ")")}</title></path>`;
      ang = a2;
    });
  }
  g += `<circle cx="${cx}" cy="${cy}" r="${R2 - 1}" class="miolo"/>`;
  g += `<text x="${cx}" y="${cy - 4}" text-anchor="middle" class="rosca-rot">Total no ano</text>`;
  g += `<text x="${cx}" y="${cy + 14}" text-anchor="middle" class="rosca-val">${esc(fR(total))}</text>`;
  return svgBase(W, W, g);
}

function svgBarrasH(itens){
  const W = 640, linha = 30, x0 = 214, larg = 300;
  const H = Math.max(1, itens.length) * linha + 10;
  const maxA = Math.max(1e-9, ...itens.map(i => Math.abs(i.valor)));
  let g = "";
  itens.forEach((it, i) => {
    const y = 6 + i * linha, w = Math.max(2, Math.abs(it.valor) / maxA * larg);
    g += `<text class="rotulo" x="0" y="${y + 18}">${esc(it.rotulo)}</text>`;
    g += `<rect class="trilho-svg" x="${x0}" y="${y + 6}" width="${larg}" height="14" rx="4"/>`;
    g += `<rect x="${x0}" y="${y + 6}" width="${w.toFixed(1)}" height="14" rx="4" fill="${it.cor}"/>`;
    g += `<text class="rotulo" x="${W}" y="${y + 18}" text-anchor="end">${esc(it.texto)}</text>`;
  });
  return svgBase(W, H, g);
}

/* ===== Tabelas de entrada (editáveis) ===== */
function montarTabelaSecao(sec){
  const grupos = listaSecao(sec);
  let corpo = "<tbody>";
  grupos.forEach((g, gi) => {
    corpo += `<tr class="grupo"><th><input type="text" class="nome" aria-label="Nome do grupo" data-acao="nome" data-sec="${sec}" data-g="${gi}" value="${esc(g.nome)}"></th>` +
      MESES.map((_, m) => `<td data-k="g|${sec}|${gi}|${m}"></td>`).join("") +
      `<td data-k="g|${sec}|${gi}|T"></td><td data-k="g|${sec}|${gi}|M"></td></tr>`;
    g.itens.forEach((it, ii) => {
      const calc = it.calc === "rendimentos";
      const celulas = calc
        ? MESES.map((_, m) => `<td class="vinc" data-k="i|${sec}|${gi}|${ii}|${m}"></td>`).join("")
        : it.valores.map((v, m) => `<td><input type="number" step="any" inputmode="decimal" aria-label="${esc(it.nome)}, ${MESES_LONGOS[m]}" data-acao="valor" data-sec="${sec}" data-g="${gi}" data-i="${ii}" data-m="${m}" value="${v}"></td>`).join("");
      corpo += `<tr><td><input type="text" class="nome" aria-label="Nome do subgrupo" data-acao="nome" data-sec="${sec}" data-g="${gi}" data-i="${ii}" value="${esc(it.nome)}"${calc ? " disabled" : ""}></td>${celulas}` +
        `<td data-k="i|${sec}|${gi}|${ii}|T"></td><td data-k="i|${sec}|${gi}|${ii}|M"></td></tr>`;
    });
    corpo += `<tr><td colspan="15"><button class="add" type="button" data-acao="add" data-sec="${sec}" data-g="${gi}">+ adicionar subgrupo</button></td></tr>`;
  });
  const rotTotal = sec === "rec" ? "Total de receitas" : "Total de despesas";
  corpo += `<tr class="total"><th>${rotTotal}</th>${MESES.map((_, m) => `<td data-k="t|${sec}|${m}"></td>`).join("")}<td data-k="t|${sec}|T"></td><td data-k="t|${sec}|M"></td></tr></tbody>`;
  return `<thead><tr><th>Grupo / subgrupo</th>${MESES.map(m => `<th>${m}</th>`).join("")}<th>Total no ano</th><th>Média mensal</th></tr></thead>` + corpo;
}

function montarTabelaInv(){
  let corpo = "<tbody>";
  estado.investimentos.forEach((cl, ci) => {
    corpo += `<tr><td><input type="text" class="nome" aria-label="Nome da classe" data-acao="nome" data-sec="inv" data-i="${ci}" value="${esc(cl.nome)}"></td>` +
      cl.valores.map((v, m) => `<td><input type="number" step="any" inputmode="decimal" aria-label="${esc(cl.nome)}, ${MESES_LONGOS[m]}" data-acao="valor" data-sec="inv" data-i="${ci}" data-m="${m}" value="${v}"></td>`).join("") +
      `<td data-k="c|${ci}|T"></td><td data-k="c|${ci}|M"></td></tr>`;
  });
  corpo += `<tr><td colspan="15"><button class="add" type="button" data-acao="add-inv">+ adicionar classe</button></td></tr>`;
  const linhaCalc = (rot, chave, classe, comTotais, celClasse) => `<tr${classe ? ` class="${classe}"` : ""}><th>${esc(rot)}</th>` +
    MESES.map((_, m) => `<td${celClasse ? ` class="${celClasse}"` : ""} data-k="${chave}|${m}"></td>`).join("") +
    (comTotais ? `<td data-k="${chave}|T"></td><td data-k="${chave}|M"></td>` : "<td></td><td></td>") + "</tr>";
  corpo += linhaCalc("Total de aportes no mês", "tot|inv", "total", true, "");
  corpo += linhaCalc("Saldo inicial do mês", "ini", "", false, "");
  corpo += linhaCalc("(+) Aportes do mês", "apo", "", true, "");
  corpo += linhaCalc("(+) Rendimentos do mês (saldo inicial × rentabilidade)", "rend", "", true, "vinc");
  corpo += linhaCalc("(=) Saldo final do mês (patrimônio)", "fim", "total", false, "");
  return `<thead><tr><th>Classe de investimento</th>${MESES.map(m => `<th>${m}</th>`).join("")}<th>Total no ano</th><th>Média mensal</th></tr></thead>` + corpo + "</tbody>";
}

function montarTabelas(){
  aplicarPeriodo();
  $('t-rec').innerHTML = montarTabelaSecao('rec');
  $('t-des').innerHTML = montarTabelaSecao('des');
  $('t-inv').innerHTML = montarTabelaInv();
  filtrarMeses();
  bloquearEdicao(bloqueado());
}

/* ===== Auxiliares de saída ===== */
const card = (rot, val, o = {}) => `<div class="card"${o.tip ? ` title="${esc(o.tip)}"` : ""}><div class="rot">${esc(rot)}</div><div class="val${o.cls ? " " + o.cls : ""}">${esc(val)}</div>${o.sub ? `<div class="kpi-sub">${esc(o.sub)}</div>` : ""}</div>`;
const dest = (rot, val) => `<div class="dest"><div class="rot">${esc(rot)}</div><div class="val">${esc(val)}</div></div>`;
const cabecalho = cols => `<thead><tr>${cols.map((c, i) => `<th${i === 0 ? ' class="esq"' : ""}>${esc(c)}</th>`).join("")}</tr></thead>`;
const sinalR = v => ehNum(v) && Math.abs(v) >= 0.5 ? (v > 0 ? "pos" : "neg") : "";
const sinalP = v => ehNum(v) && v !== 0 ? (v > 0 ? "pos" : "neg") : "";
const indTab = linhas => linhas.map(([a, b]) => `<tr><td>${esc(a)}</td><td>${esc(b)}</td></tr>`).join("");
function linhaTab(rotulo, valores, fmtF, o = {}){
  const cls = o.classe ? ` class="${o.classe}"` : "";
  const celulas = valores.map((v, i) => {
    const c = o.cor ? o.cor(v, i) : "";
    return `<td${c ? ` class="${c}"` : ""}>${esc(fmtF(v, i))}</td>`;
  }).join("");
  const ano = `<td${o.anoCls ? ` class="${o.anoCls}"` : ""}>${esc(o.ano === undefined ? "" : o.ano)}</td>`;
  return `<tr${cls}><th>${esc(rotulo)}</th>${celulas}${ano}</tr>`;
}

/* ===== Telas: Dashboard e Resultado ===== */
function renderDashboard(){
  const R = RES;
  $("cards").innerHTML = [
    card("Receita total", fR(R.totalReceita), {sub: "Soma de todas as entradas", tip: "Receita total: soma das receitas dos 12 meses"}),
    card("Despesa total", fR(R.totalDespesa), {sub: "Soma de todas as saídas", tip: "Despesa total: soma das despesas dos 12 meses"}),
    card("Lucro líquido", fR(R.totalLucro), {cls: R.totalLucro < 0 ? "neg" : "pos", sub: "Receita menos despesa", tip: "Lucro líquido = receita total menos despesa total"}),
    card("Margem do ano", fP(R.margemAno), {sub: "Lucro dividido pela receita", tip: "Margem do ano = lucro líquido dividido pela receita total"}),
    card("Aportes no ano", fR(R.totalAportes), {sub: "Enviado aos investimentos", tip: "Soma dos aportes mensais em todas as classes de investimento"}),
    card("Patrimônio no fim do ano", fR(R.saldoFim[N - 1]), {sub: "Investimentos mais rendimentos", tip: "Patrimônio investido ao final do 12º mês"}),
    card("Saldo bancário no fim do ano", fR(R.saldoBancoFim[N - 1]), {sub: "Saldo inicial mais lucros positivos", tip: "Saldo bancário ao final do 12º mês; meses com prejuízo não alteram o saldo"})
  ].join("");
  $("destaques").innerHTML = [
    dest("Mês de maior lucro", R.iMaxLucro >= 0 ? `${MESES_LONGOS[R.iMaxLucro]} (${fR(R.lucro[R.iMaxLucro])})` : "n/d"),
    dest("Mês de menor lucro", R.iMinLucro >= 0 ? `${MESES_LONGOS[R.iMinLucro]} (${fR(R.lucro[R.iMinLucro])})` : "n/d"),
    dest("Subgrupo que mais subiu (por mês)", R.topR && R.topR.varR > 0 ? `${R.topR.nome} (${fRS(R.topR.varR)})` : "Nenhuma alta neste comparativo"),
    dest("Grupo de despesa que mais pesa no ano", R.totalDespesa > 0 ? `${R.grupoMaior.nome} (${fP(R.grupoMaior.total / R.totalDespesa)} do total)` : "n/d")
  ].join("");
  $("g-rd").innerHTML = svgLinhas({labels: MESES, series: [
    {nome: "Receitas", valores: R.receita, cor: "#6366f1"},
    {nome: "Despesas", valores: R.despesa, cor: "#f43f5e"}
  ]});
  $("l-rd").innerHTML = legenda([{nome: "Receitas", cor: "#6366f1"}, {nome: "Despesas", cor: "#f43f5e"}]);
  $("g-lucro").innerHTML = svgBarras({labels: MESES, series: [{nome: "Lucro", valores: R.lucro, cor: "#10b981"}], colorir: v => v < 0 ? "#f43f5e" : "#10b981"});
  const porGrupo = R.des.map((g, i) => ({nome: g.nome, valor: g.total, cor: CORES[i % CORES.length]}));
  $("g-rosca").innerHTML = svgRosca(porGrupo);
  $("l-rosca").innerHTML = legenda(porGrupo.map(x => ({nome: `${x.nome} (${fP(R.totalDespesa > 0 ? x.valor / R.totalDespesa : 0)})`, cor: x.cor})));
  $("g-pat").innerHTML = svgLinhas({labels: MESES, series: [{nome: "Patrimônio", valores: R.saldoFim, cor: "#0ea5e9"}]});
  $("t-resumo").innerHTML = cabecalho(["Indicador", ...MESES, "Ano"]) + "<tbody>" +
    linhaTab("Receita total", R.receita, fT, {ano: fT(R.totalReceita)}) +
    linhaTab("Despesa total", R.despesa, fT, {ano: fT(R.totalDespesa)}) +
    linhaTab("Lucro líquido", R.lucro, fTS, {classe: "total", cor: sinalR, ano: fTS(R.totalLucro), anoCls: sinalR(R.totalLucro)}) +
    linhaTab("Margem de lucro", R.margem, fP, {ano: fP(R.margemAno)}) +
    linhaTab("Variação % do lucro vs. mês anterior", R.crescMes, fVarPct, {cor: sinalP}) +
    linhaTab("Aportes em investimentos", R.aportes, fT, {ano: fT(R.totalAportes)}) +
    linhaTab("Patrimônio no fim do mês", R.saldoFim, fT, {ano: fT(R.saldoFim[N - 1])}) +
    linhaTab('Saldo bancário no fim do mês', R.saldoBancoFim, fT, {ano: fT(R.saldoBancoFim[N - 1])}) +
    "</tbody>";
}

function renderResultado(){
  const R = RES;
  const sobra = R.lucro.map((l, i) => l - R.aportes[i]);
  $("t-res").innerHTML = cabecalho(["Item (R$)", ...MESES, "Ano"]) + "<tbody>" +
    linhaTab("Receita total", R.receita, fT, {ano: fT(R.totalReceita)}) +
    linhaTab("(−) Despesas totais", R.despesa, fT, {ano: fT(R.totalDespesa)}) +
    linhaTab("(=) Lucro líquido", R.lucro, fTS, {classe: "total", cor: sinalR, ano: fTS(R.totalLucro), anoCls: sinalR(R.totalLucro)}) +
    linhaTab("Lucro líquido acumulado no ano", R.lucroAcum, fTS, {cor: sinalR}) +
    linhaTab("Informativo: aportes em investimentos", R.aportes, fT, {ano: fT(R.totalAportes)}) +
    linhaTab("Informativo: sobra após aportes", sobra, fTS, {cor: sinalR, ano: fTS(soma(sobra)), anoCls: sinalR(soma(sobra))}) +
    "</tbody>";
  $("g-res-barra").innerHTML = svgBarras({labels: MESES, series: [{nome: "Lucro", valores: R.lucro, cor: "#10b981"}], colorir: v => v < 0 ? "#f43f5e" : "#10b981"});
  $("g-res-linha").innerHTML = svgLinhas({labels: MESES, series: [{nome: "Lucro acumulado", valores: R.lucroAcum, cor: "#0ea5e9"}]});
}

/* ===== Telas: Margem, Crescimento, Despesas totais, Subgrupos e Investimentos ===== */
function renderMargem(){
  const R = RES, meta = estado.premissas.metaMargem;
  const situ = R.margem.map(m => m >= meta ? "Acima da meta" : "Abaixo da meta");
  const acima = situ.filter(s => s === "Acima da meta").length;
  $("t-marg").innerHTML = cabecalho(["Indicador", ...MESES, "Ano"]) + "<tbody>" +
    linhaTab("Receita total (R$)", R.receita, fT, {ano: fT(R.totalReceita)}) +
    linhaTab("Lucro líquido (R$)", R.lucro, fTS, {cor: sinalR, ano: fTS(R.totalLucro), anoCls: sinalR(R.totalLucro)}) +
    linhaTab("Margem de lucro", R.margem, fP, {classe: "total", cor: v => v >= meta ? "pos" : "neg", ano: fP(R.margemAno), anoCls: R.margemAno >= meta ? "pos" : "neg"}) +
    linhaTab("Meta de margem", R.margem.map(() => meta), fP, {ano: fP(meta)}) +
    linhaTab("Situação no mês", situ, s => s, {ano: `${acima} de ${N} meses acima`}) +
    "</tbody>";
  const mx = R.iMaxMargem, mn = R.iMinMargem;
  $("ind-marg").innerHTML = indTab([
    ["Margem do ano (ponderada pela receita)", fP(R.margemAno)],
    ["Melhor margem do ano", mx >= 0 ? `${fP(R.margem[mx])} em ${MESES_LONGOS[mx]}` : "n/d"],
    ["Pior margem do ano", mn >= 0 ? `${fP(R.margem[mn])} em ${MESES_LONGOS[mn]}` : "n/d"],
    ["Meses acima da meta", `${acima} de ${N}`]
  ]);
  $("g-marg").innerHTML = svgLinhas({labels: MESES, fEixo: fEixoPct, fTip: fP, series: [
    {nome: "Margem", valores: R.margem, cor: "#0ea5e9"},
    {nome: "Meta", valores: R.margem.map(() => meta), cor: "#f43f5e", tracejado: true, marcadores: false}
  ]});
  $("l-marg").innerHTML = legenda([{nome: "Margem", cor: "#0ea5e9"}, {nome: "Meta", cor: "#f43f5e"}]);
}

function renderCrescimento(){
  const R = RES;
  const cres = R.crescMes.filter(ehNum);
  const mediaCres = cres.length ? soma(cres) / cres.length : null;
  const altas = cres.filter(v => v > 0).length;
  $("t-cres").innerHTML = cabecalho(["Indicador", ...MESES, "Ano"]) + "<tbody>" +
    linhaTab("Lucro líquido do mês (R$)", R.lucro, fTS, {cor: sinalR, ano: fTS(R.totalLucro), anoCls: sinalR(R.totalLucro)}) +
    linhaTab("Variação em R$ vs. mês anterior", R.difMes, (v, i) => i === 0 ? "—" : fTS(v), {cor: sinalR}) +
    linhaTab("Variação % vs. mês anterior", R.crescMes, fVarPct, {classe: "total", cor: sinalP}) +
    linhaTab("Variação % acumulada desde janeiro", R.crescAcum, fVarPct, {cor: sinalP}) +
    "</tbody>";
  $("ind-cres").innerHTML = indTab([
    ["Crescimento total no ano (dez vs. jan)", fPS(R.crescAcum[N - 1])],
    ["Média mensal da variação", mediaCres === null ? "n/d" : fPS(mediaCres)],
    ["Maior alta mensal", R.iMaxCresc >= 0 ? `${fPS(R.crescMes[R.iMaxCresc])} em ${MESES_LONGOS[R.iMaxCresc]}` : "n/d"],
    ["Menor variação mensal", R.iMinCresc >= 0 ? `${fPS(R.crescMes[R.iMinCresc])} em ${MESES_LONGOS[R.iMinCresc]}` : "n/d"],
    ["Meses com alta no lucro", `${altas} de ${cres.length}`]
  ]);
  $("g-cres-barra").innerHTML = svgBarras({labels: MESES.slice(1), fEixo: fEixoPct, fTip: fPS, colorir: v => v < 0 ? "#f43f5e" : "#10b981", series: [{nome: "Variação %", valores: R.crescMes.slice(1), cor: "#10b981"}]});
  $("g-cres-linha").innerHTML = svgLinhas({labels: MESES, fEixo: fEixoPct, fTip: fPS, series: [{nome: "Acumulado desde janeiro", valores: R.crescAcum, cor: "#1e7b3a"}]});
}

function renderDespesasTotais(){
  const R = RES;
  const linhaG = (rot, valores, extras, classe) => `<tr${classe ? ` class="${classe}"` : ""}><th>${esc(rot)}</th>${valores.map(v => `<td>${esc(fT(v))}</td>`).join("")}${extras.map(x => `<td>${esc(x)}</td>`).join("")}</tr>`;
  let corpo = R.des.map(g => linhaG(g.nome, g.valores, [fT(g.total), fP(R.totalDespesa > 0 ? g.total / R.totalDespesa : 0), fT(g.media)])).join("");
  corpo += linhaG("TOTAL DE DESPESAS", R.despesa, [fT(R.totalDespesa), fP(R.totalDespesa > 0 ? 1 : 0), fT(media(R.despesa))], "total");
  corpo += `<tr><th>Variação % vs. mês anterior</th>${R.varDesp.map((v, i) => `<td>${esc(fVarPct(v, i))}</td>`).join("")}<td></td><td></td><td></td></tr>`;
  $("t-dtot").innerHTML = cabecalho(["Grupo de despesa", ...MESES, "Total no ano", "% do total", "Média mensal"]) + "<tbody>" + corpo + "</tbody>";
  $("ind-dtot").innerHTML = indTab([
    ["Total de despesas no ano", fR(R.totalDespesa)],
    ["Mês de maior gasto", R.iMaxDesp >= 0 ? `${MESES_LONGOS[R.iMaxDesp]} (${fR(R.despesa[R.iMaxDesp])})` : "n/d"],
    ["Grupo que mais pesa no ano", R.totalDespesa > 0 ? `${R.grupoMaior.nome} (${fP(R.grupoMaior.total / R.totalDespesa)})` : "n/d"],
    ["Média mensal de despesas", fR(media(R.despesa))]
  ]);
  $("g-dtot-barra").innerHTML = svgBarras({labels: MESES, empilhado: true, series: R.des.map((g, i) => ({nome: g.nome, valores: g.valores, cor: CORES[i % CORES.length]}))});
  $("l-dtot").innerHTML = legenda(R.des.map((g, i) => ({nome: g.nome, cor: CORES[i % CORES.length]})));
}

function renderSubgrupos(){
  const R = RES;
  $("nota-sub").textContent = `Comparando a média de ${MESES_LONGOS[R.b[0]]} a ${MESES_LONGOS[R.b[1]]} com a média de ${MESES_LONGOS[R.c[0]]} a ${MESES_LONGOS[R.c[1]]}. Valor positivo = alta de despesa.`;
  if (!R.subs.length){
    $("res-sub").innerHTML = `<p class="nota">Não há subgrupos de despesa cadastrados.</p>`;
    $("t-sub").innerHTML = "";
    return;
  }
  const t = R.topR, p = R.topPct;
  $("res-sub").innerHTML = `<div class="cards">` +
    card("Subgrupo que mais subiu (R$/mês)", t && t.varR > 0 ? t.nome : "Nenhuma alta", {sub: t && t.varR > 0 ? `${t.grupo}: ${fRS(t.varR)} por mês` : "Nenhum subgrupo subiu neste comparativo"}) +
    card("Subgrupo que mais subiu (%)", p && p.varPct > 0 ? p.nome : "Nenhuma alta", {sub: p && p.varPct > 0 ? `${p.grupo}: ${fPS(p.varPct)}` : "Nenhum subgrupo subiu neste comparativo"}) +
    `</div><h2>Top 5 maiores altas (R$/mês)</h2><div class="graf">` +
    svgBarrasH(R.ranking.slice(0, 5).map(x => ({rotulo: `${x.rank}º ${x.nome}`, valor: x.varR, cor: x.varR >= 0 ? "#f43f5e" : "#10b981", texto: fRS(x.varR)}))) +
    "</div>";
  $("t-sub").innerHTML = `<thead><tr><th class="esq">Grupo</th><th class="esq">Subgrupo</th><th>Média período base (R$)</th><th>Média período de comparação (R$)</th><th>Variação (R$/mês)</th><th>Variação (%)</th><th>Ranking</th></tr></thead><tbody>` +
    R.subs.map(x => `<tr${x.rank === 1 && x.varR > 0 ? ' class="destaque"' : ""}><td class="esq">${esc(x.grupo)}</td><td class="esq">${esc(x.nome)}</td><td>${esc(fT(x.base))}</td><td>${esc(fT(x.comp))}</td><td class="${sinalR(x.varR)}">${esc(fTS(x.varR))}</td><td class="${sinalP(x.varPct)}">${esc(fPS(x.varPct))}</td><td>${x.rank}º</td></tr>`).join("") +
    "</tbody>";
}

function renderInvestimentos(){
  const R = RES;
  const classes = estado.investimentos.map((cl, i) => ({nome: cl.nome, valores: cl.valores, cor: CORES[i % CORES.length]}));
  $("g-aportes").innerHTML = svgBarras({labels: MESES, empilhado: true, series: classes});
  $("l-aportes").innerHTML = legenda(classes.map(c => ({nome: c.nome, cor: c.cor})));
  $("g-pat2").innerHTML = svgLinhas({labels: MESES, series: [{nome: "Patrimônio", valores: R.saldoFim, cor: "#0ea5e9"}]});
}

function renderSaidas(){
  renderDashboard();
  renderResultado();
  renderMargem();
  renderCrescimento();
  renderDespesasTotais();
  renderSubgrupos();
  renderInvestimentos();
  renderSaldo();
  renderHistorico();
}

function renderSaldo(){
  const R = RES;
  $('t-saldo').innerHTML = cabecalho(['Item (R$)', ...MESES, 'Ano']) + '<tbody>' +
    linhaTab('Lucro líquido do mês', R.lucro, fTS, {cor: sinalR, ano: fTS(R.totalLucro), anoCls: sinalR(R.totalLucro)}) +
    linhaTab('Mês com lucro? (entra no saldo)', R.lucro, v => v > 0 ? 'Sim' : 'Não', {ano: R.mesesLucro + ' de ' + N}) +
    linhaTab('Valor que entra no saldo', R.entra, fT, {ano: fT(R.totalEntra)}) +
    linhaTab('Saldo no início do mês', R.saldoBancoIni, fT, {ano: fT(estado.premissas.saldoInicial)}) +
    linhaTab('Saldo no fim do mês', R.saldoBancoFim, fT, {classe: 'total', ano: fT(R.saldoBancoFim[N - 1])}) +
    '</tbody>';
  const iM = R.iMaxEntra;
  $('ind-saldo').innerHTML = indTab([
    ['Saldo no início do ano', fR(estado.premissas.saldoInicial)],
    ['Lucro acumulado de anos anteriores', fR(estado.lucroAcumulado || 0)],
    ['Total que entrou no saldo no ano', fR(R.totalEntra)],
    ['Saldo no fim do ano', fR(R.saldoBancoFim[N - 1])],
    ['Meses com lucro (entraram no saldo)', R.mesesLucro + ' de ' + N],
    ['Meses com prejuízo (não entraram)', R.mesesPrej + ' de ' + N],
    ['Maior entrada no saldo', iM >= 0 && R.entra[iM] > 0 ? fR(R.entra[iM]) + ' em ' + MESES_LONGOS[iM] : 'n/d']
  ]);
  $('g-saldo-linha').innerHTML = svgLinhas({labels: MESES, series: [{nome: 'Saldo bancário', valores: R.saldoBancoFim, cor: '#0ea5e9'}]});
  $('g-saldo-barra').innerHTML = svgBarras({labels: MESES, colorir: () => '#10b981', series: [{nome: 'Entrou no saldo', valores: R.entra, cor: '#10b981'}]});
}

function atualizarTudo(){
  RES = calcular(estado);
  const K = chaves(RES);
  document.querySelectorAll("td[data-k]").forEach(td => { td.textContent = K[td.dataset.k] ?? ""; });
  $("aviso").hidden = !estado.exemplo;
  renderSaidas();
}

/* ===== Armazenamento: conta do usuário (quando disponível) ou navegador ===== */
/* ===== Armazenamento: o painel de cada pessoa fica separado, na conta dela ===== */
const MSG_LEITURA = 'Não salvo: seu acesso é só de visualização. Peça para ser colaborador do painel.';
const MSG_SEM_CONTA = 'Não salvo: entre no Claude para guardar seu painel.';
const chaveConta = uid => CHAVE_LOCAL + ':conta:' + uid;

async function abrirArmazenamento(){
  const cl = window.claude;
  if (!(cl && typeof cl.use === 'function')) return {tipo: 'local', chave: CHAVE_LOCAL};
  let db = null, uid = null;
  try {
    db = await cl.use('db');
    const user = await cl.use('user');
    uid = user ? await user.id() : null;
  } catch (err) { uid = null; }
  if (!uid) return {tipo: 'sessao'};
  if (db){
    try { return {tipo: 'db', uid: uid, chave: chaveConta(uid), ref: db.doc('data/users/' + uid + '/' + DOC_ID)}; }
    catch (err) { /* caminho recusado: usa a conta neste navegador */ }
  }
  return {tipo: 'conta', uid: uid, chave: chaveConta(uid)};
}

function somenteLeitura(){ return armazenamento.tipo === 'sessao' || armazenamento.tipo === 'leitura'; }

function bloquearEdicao(bloquear){
  document.querySelectorAll('input, select, button').forEach(el => {
    if (el.type === 'file') return;
    if (el.id === 'sel-faixa-ini' || el.id === 'sel-faixa-fim') return;
    const acao = el.dataset ? el.dataset.acao : undefined;
    if (el.classList.contains('nav-ano')){ if (somenteLeitura()) el.disabled = el.id !== 'btn-voltar'; return; }
    if (el.id === 'ano-inicial'){ el.disabled = somenteLeitura(); return; }
    if (el.id === 'sel-mes'){ el.disabled = consultando !== null || somenteLeitura(); return; }
    if (el.id === 'p-saldo'){ el.disabled = bloqueado(); return; }
    if (el.id === 'p-pat'){ el.disabled = travaPremissas(); return; }
    if (acao === 'reabrir-ano'){ el.disabled = somenteLeitura(); return; }
    if (el.tagName === 'SELECT' && acao === 'cmp') return;
    if (el.tagName === 'BUTTON' && ['add', 'add-inv', 'reset', 'importar-abrir'].indexOf(acao) < 0) return;
    if (!bloquear && acao === 'nome') return;
    el.disabled = bloquear || ((acao === 'reset' || acao === 'importar-abrir') && consultando !== null);
  });
}

function entrarSomenteLeitura(){
  armazenamento = {tipo: 'leitura', uid: armazenamento.uid, chave: armazenamento.chave};
  bloquearEdicao(true);
  $('nota-dados').textContent = textoNota();
  setStatus(MSG_LEITURA);
}

function textoNota(){
  const t = armazenamento.tipo;
  if (t === 'db') return 'Seus dados ficam guardados na sua conta e só você os vê, em qualquer dispositivo em que você entrar.';
  if (t === 'conta') return 'Seus dados ficam guardados neste navegador, separados da sua conta. O armazenamento na nuvem não está disponível agora.';
  if (t === 'leitura') return 'Seu acesso é só de visualização: o painel mostra o exemplo e não salva alterações. Peça para ser colaborador do painel.';
  if (t === 'sessao') return 'Não identificamos sua conta, então nada é salvo. Entre no Claude para guardar seu painel.';
  return 'Seus dados ficam guardados neste navegador. Use “Exportar backup” para guardar uma cópia.';
}

function lerLocal(chave){
  try {
    const t = localStorage.getItem(chave);
    return t ? JSON.parse(t) : null;
  } catch (err) { return null; }
}

async function carregarEstado(){
  if (armazenamento.tipo === 'db'){
    try {
      const snap = await armazenamento.ref.get();
      if (snap.exists){
        definirAtivo(sanitizar(snap.data()));
        return;
      }
    } catch (err) {
      armazenamento = {tipo: 'conta', uid: armazenamento.uid, chave: armazenamento.chave};
    }
  }
  const salvo = armazenamento.chave ? lerLocal(armazenamento.chave) : null;
  if (salvo){
    definirAtivo(sanitizar(salvo));
    if (armazenamento.tipo === 'db') agendarSalvar();
    return;
  }
  if (DADOS_INICIAIS){
    const inicial = sanitizar(DADOS_INICIAIS);
    inicial.exemplo = false;
    definirAtivo(inicial);
    return;
  }
  const exemplo = exemploPadrao();
  exemplo.exemplo = true;
  definirAtivo(exemplo);
}

function setStatus(t){ const el = $("status"); if (el) el.textContent = t; }

function agendarSalvar(){
  setStatus("Salvando…");
  clearTimeout(salvarTimer);
  salvarTimer = setTimeout(gravar, 600);
}

async function gravar(){
  if (gravando){ pendente = true; return; }
  gravando = true;
  const copia = JSON.parse(JSON.stringify(ATIVO));
  try {
    if (armazenamento.tipo === 'db'){
      try {
        await armazenamento.ref.set(copia);
        setStatus('Salvo na sua conta');
      } catch (err) {
        if (!(err && err.code === 'invalid_argument')) throw err;
        entrarSomenteLeitura();
      }
    } else if (armazenamento.tipo === 'conta' || armazenamento.tipo === 'local'){
      localStorage.setItem(armazenamento.chave, JSON.stringify(copia));
      setStatus(armazenamento.tipo === 'conta' ? 'Salvo neste navegador, na sua conta' : 'Salvo neste navegador');
    } else {
      setStatus(armazenamento.tipo === 'leitura' ? MSG_LEITURA : MSG_SEM_CONTA);
    }
  } catch (err) {
    setStatus(armazenamento.tipo === 'db' ? 'Não foi possível salvar na sua conta' : 'Não foi possível salvar neste navegador');
  } finally {
    gravando = false;
    if (pendente){ pendente = false; agendarSalvar(); }
  }
}

/* ===== Edição: cada alteração recalcula tudo e salva sozinha ===== */
function alterou(){
  if (consultando !== null && !editando) return;
  if (consultando !== null) recalcularCascata(consultando);
  estado.exemplo = false;
  atualizarTudo();
  agendarSalvar();
}

function aoEditar(ev){
  const el = ev.target;
  const acao = el && el.dataset ? el.dataset.acao : undefined;
  if (!acao) return;
  if (acao === "valor"){
    const m = +el.dataset.m, ii = +el.dataset.i;
    const alvo = el.dataset.sec === "inv" ? estado.investimentos[ii] : listaSecao(el.dataset.sec)[+el.dataset.g].itens[ii];
    alvo.valores[m] = lerNum(el);
  } else if (acao === "nome"){
    const v = el.value;
    if (el.dataset.sec === "inv") estado.investimentos[+el.dataset.i].nome = v;
    else if (el.dataset.i === undefined) listaSecao(el.dataset.sec)[+el.dataset.g].nome = v;
    else listaSecao(el.dataset.sec)[+el.dataset.g].itens[+el.dataset.i].nome = v;
  } else if (acao === "premissa"){
    const campo = el.dataset.campo, v = lerNum(el);
    estado.premissas[campo] = (campo === "patrimonioInicial" || campo === "saldoInicial") ? v : v / 100;
    if (campo === "saldoInicial"){ estado.premissas.saldoManual = true; atualizarNavegacao(); }
  } else if (acao === "simples"){
    estado.premissas.simples = !!el.checked;
    atualizarNavegacao();
  } else if (acao === "cmp"){
    const k = +el.dataset.cmp;
    if (k < 2) estado.comparacao.base[k] = +el.value;
    else estado.comparacao.comp[k - 2] = +el.value;
  } else {
    return;
  }
  alterou();
}

function aoClicar(ev){
  const b = ev.target && ev.target.closest ? ev.target.closest("[data-acao]") : null;
  if (!b) return;
  const acao = b.dataset.acao;
  if (acao === "add"){
    listaSecao(b.dataset.sec)[+b.dataset.g].itens.push({nome: "Novo subgrupo", valores: Array(N).fill(0)});
    montarTabelas();
    alterou();
  } else if (acao === "add-inv"){
    estado.investimentos.push({nome: "Nova classe", valores: Array(N).fill(0)});
    montarTabelas();
    alterou();
  } else if (acao === "exportar"){
    exportarBackup();
  } else if (acao === "importar-abrir"){
    $("arquivo").click();
  } else if (acao === "reset"){
    restaurarExemplo(b);
  } else if (acao === 'ano-ant'){
    irAnoAnterior();
  } else if (acao === 'ano-prox'){
    if (consultando === null) pedirVirada(b); else irProximoAno();
  } else if (acao === 'voltar-ano'){
    voltarAtivo();
  } else if (acao === 'consultar-ano'){
    consultar(+b.dataset.ano);
  } else if (acao === 'reabrir-ano'){
    reabrirAno(+b.dataset.ano);
  } else if (acao === 'concluir-edicao'){
    concluirEdicao();
  } else if (acao === 'herdar-saldo'){
    herdarSaldo();
  } else if (acao === 'abrir-fundo'){
    abrirPaleta($('paleta-fundo').hidden);
  } else if (acao === 'fundo'){
    mudarFundo(b.dataset.fundo);
    abrirPaleta(false);
    $('btn-fundo').focus();
  }
}

function restaurarExemplo(b){
  if (!b.dataset.armado){
    b.dataset.armado = '1';
    b.textContent = 'Clique de novo para confirmar';
    clearTimeout(resetTimer);
    resetTimer = setTimeout(() => { delete b.dataset.armado; b.textContent = 'Restaurar exemplo'; }, 4000);
    return;
  }
  delete b.dataset.armado;
  clearTimeout(resetTimer);
  b.textContent = 'Restaurar exemplo';
  const novo = exemploPadrao();
  novo.exemplo = true;
  novo.fundo = ATIVO.fundo;
  novo.periodo = ATIVO.periodo;
  novo.historico = ATIVO.historico || {};
  novo.lucroAcumulado = ATIVO.lucroAcumulado || 0;
  definirAtivo(novo);
  atualizarAnoDaTela();
  agendarSalvar();
}

/* ===== Backup (exportar e importar JSON) ===== */
async function exportarBackup(){
  const nome = CHAVE_LOCAL + '-backup.json';
  const texto = JSON.stringify({app: CHAVE_LOCAL, versao: 2, exportado: new Date().toISOString(), dados: ATIVO}, null, 2);
  const cl = window.claude;
  if (cl && typeof cl.use === 'function'){
    try {
      const dl = await cl.use('downloads');
      if (!dl){ setStatus('Exportação indisponível nesta visualização.'); return; }
      await dl.save({filename: nome, data: texto});
      setStatus('Backup salvo.');
    } catch (err) {
      setStatus(err && err.code === 'declined' ? 'Exportação cancelada.' : 'Não foi possível exportar.');
    }
    return;
  }
  try {
    const url = URL.createObjectURL(new Blob([texto], {type: 'application/json'}));
    const a = document.createElement('a');
    a.href = url;
    a.download = nome;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
    setStatus('Backup gerado.');
  } catch (err) {
    setStatus('Não foi possível exportar.');
  }
}

function importarArquivo(arq){
  const leitor = new FileReader();
  leitor.onload = () => {
    try {
      const obj = JSON.parse(String(leitor.result));
      const dados = obj && obj.dados && typeof obj.dados === 'object' ? obj.dados : obj;
      const fundoAtual = ATIVO.fundo, saldoAtual = ATIVO.premissas.saldoInicial, periodoAtual = ATIVO.periodo;
      const historicoAtual = ATIVO.historico, lucroAtual = ATIVO.lucroAcumulado;
      const novo = sanitizar(dados);
      novo.exemplo = false;
      if (!fundoValido(dados.fundo)) novo.fundo = fundoAtual;
      if (!(dados.premissas && typeof dados.premissas.saldoInicial === 'number')) novo.premissas.saldoInicial = saldoAtual;
      if (!(dados.periodo && typeof dados.periodo === 'object')) novo.periodo = periodoAtual;
      if (!(dados.historico && typeof dados.historico === 'object')) novo.historico = historicoAtual || {};
      if (typeof dados.lucroAcumulado !== 'number') novo.lucroAcumulado = lucroAtual || 0;
      if (!(dados.faixa && typeof dados.faixa === 'object')) novo.faixa = ATIVO.faixa;
      definirAtivo(novo);
      const anosImport = anosGuardados();
      if (anosImport.length) recalcularCascata(anosImport[0]);
      aplicarFundo(novo.fundo);
      atualizarBotaoFundo();
      atualizarAnoDaTela();
      agendarSalvar();
      setStatus('Backup importado.');
    } catch (err) {
      setStatus('Arquivo inválido. Use um backup gerado por esta página.');
    }
  };
  leitor.onerror = () => setStatus('Não foi possível ler o arquivo.');
  leitor.readAsText(arq);
}

/* ===== Controles e navegação ===== */
const definir = (id, v) => { const el = $(id); if (el) el.value = String(v); };

function preencherControles(){
  const p = estado.premissas, c = estado.comparacao;
  definir("p-saldo", p.saldoInicial);
  definir("p-pat", p.patrimonioInicial);
  definir("p-rent", +(p.rentabilidade * 100).toFixed(4));
  definir("p-meta", +(p.metaMargem * 100).toFixed(4));
  definir("s-b0", c.base[0]);
  definir("s-b1", c.base[1]);
  definir("s-c0", c.comp[0]);
  definir("s-c1", c.comp[1]);
}

function montarOpcoesMeses(){
  ["s-b0", "s-b1", "s-c0", "s-c1"].forEach(id => {
    $(id).innerHTML = MESES_LONGOS.map((m, i) => `<option value="${i}">${m}</option>`).join("");
  });
}

function mostrarVisao(alvo){
  let v = alvo || (location.hash || '').replace(/^#/, '');
  if (!VISOES.includes(v)) v = "dashboard";
  document.querySelectorAll(".view").forEach(s => s.classList.toggle("ativa", s.id === "v-" + v));
  document.querySelectorAll(".menu a").forEach(a => {
    if (a.dataset.v === v) a.setAttribute("aria-current", "page");
    else a.removeAttribute("aria-current");
  });
}

function ouvir(){
  ["input", "change"].forEach(tipo => document.addEventListener(tipo, aoEditar));
  document.addEventListener('click', aoClicar);
  document.querySelector('.menu').addEventListener('click', ev => {
    const a = ev.target && ev.target.closest ? ev.target.closest('a[data-v]') : null;
    if (!a) return;
    ev.preventDefault();
    mostrarVisao(a.dataset.v);
    window.scrollTo(0, 0);
    try { history.replaceState(null, '', '#' + a.dataset.v); } catch (err) { /* sem histórico disponível */ }
  });
  $('sel-mes').addEventListener('change', mudarPeriodo);
  $('ano-inicial').addEventListener('change', mudarAnoPeloCampo);
  $('sel-faixa-ini').addEventListener('change', mudarFaixa);
  $('sel-faixa-fim').addEventListener('change', mudarFaixa);
  window.addEventListener("hashchange", () => { mostrarVisao(); window.scrollTo(0, 0); });
  document.addEventListener('click', ev => {
    const dentro = ev.target && ev.target.closest ? ev.target.closest('.seletor-fundo') : null;
    if (!dentro && !$('paleta-fundo').hidden) abrirPaleta(false);
  });
  document.addEventListener('keydown', ev => {
    if (ev.key === 'Escape' && !$('paleta-fundo').hidden){
      abrirPaleta(false);
      $('btn-fundo').focus();
    }
  });
  $("arquivo").addEventListener("change", ev => {
    const f = ev.target.files && ev.target.files[0];
    if (f) importarArquivo(f);
    ev.target.value = "";
  });
}

async function iniciar(){
  montarOpcoesMeses();
  montarPaleta();
  armazenamento = await abrirArmazenamento();
  await carregarEstado();
  if (!fundoValido(estado.fundo)){ estado.fundo = 'padrao'; ATIVO.fundo = 'padrao'; }
  aplicarFundo(estado.fundo);
  atualizarBotaoFundo();
  montarTabelas();
  preencherControles();
  atualizarTudo();
  atualizarNavegacao();
  mostrarVisao();
  $('nota-dados').textContent = textoNota();
  bloquearEdicao(bloqueado());
  setStatus(somenteLeitura() ? 'Somente visualização' : 'Pronto');
}

ouvir();
iniciar().catch(() => setStatus("Erro ao carregar. Recarregue a página."));
})();
</script>
</body>
</html>
"""

st.iframe(PAINEL_HTML, height=1400)
