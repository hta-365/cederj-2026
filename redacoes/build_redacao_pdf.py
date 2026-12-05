import os

OUT_HTML = r"c:\Users\DP-JU\Documents\AGATA\CEDERJ-2026\redacoes\caderno_redacao_print.html"

FILLED_LINES = [
    # Introducao (01-05)
    (1,  'indent', '<span class="hl-b">No vestibular do CEDERJ</span>, a produção de um texto dissertativo-argumentativo claro', 'intro', 5,
         '<strong>1. INTRODUÇÃO</strong><br>(Linhas 01-05)<br>- Comece situando o tema<br>- Responda DIRETO à pergunta (<strong>Tese</strong>)<br>- Anuncie <strong>Motivo 1 + Motivo 2</strong>'),
    (2,  '',       'e bem estruturado é decisiva para a aprovação. <span class="hl-b">Diante disso, verifica-se que</span>', None, 0, ''),
    (3,  '',       'construir uma boa redação não depende de palavras difíceis, mas de organização', None, 0, ''),
    (4,  '',       'lógica entre 20 e 25 linhas. <span class="hl-b">Esse domínio ocorre principalmente por meio da</span>', None, 0, ''),
    (5,  '',       'divisão fixa em quatro parágrafos (Motivo 1) e do uso de conectores (Motivo 2).', None, 0, ''),

    # Desenvolvimento 1 (06-11)
    (6,  'indent', '<span class="hl-d1">Em primeiro lugar</span>, é preciso analisar a divisão em quatro parágrafos equilibrados.', 'd1', 6,
         '<strong>2. DESENVOLVIMENTO 1</strong><br>(Linhas 06-11)<br>- Abra com <em>Em primeiro lugar</em><br>- Fale <strong>só do Motivo 1</strong><br>- Explique (<em>Isso ocorre porque</em>)<br>- Dê 1 exemplo (<em>Por exemplo</em>)<br>- Feche (<em>Dessa forma</em>)'),
    (7,  '',       '<span class="hl-d1">Isso ocorre porque</span> separar o texto em introdução, dois argumentos e conclusão', None, 0, ''),
    (8,  '',       'evita misturar assuntos ou errar a contagem obrigatória. <span class="hl-d1">Por exemplo</span>, ao reservar', None, 0, ''),
    (9,  '',       'cinco linhas para abrir, seis para cada motivo e cinco para fechar, o candidato', None, 0, ''),
    (10, '',       'atinge com folga a marca ideal de 22 linhas. <span class="hl-d1">Dessa forma</span>, a estrutura pronta', None, 0, ''),
    (11, '',       'transforma a folha em branco em um roteiro seguro e fácil de preencher.', None, 0, ''),

    # Desenvolvimento 2 (12-17)
    (12, 'indent', '<span class="hl-d2">Além disso</span>, o uso correto dos conectores garante nota alta em coesão textual.', 'd2', 6,
         '<strong>3. DESENVOLVIMENTO 2</strong><br>(Linhas 12-17)<br>- Abra somando: <em>Além disso</em><br>- Fale <strong>só do Motivo 2</strong><br>- Aprofunde (<em>Sob essa ótica</em>)<br>- Prove (<em>Um reflexo claro</em>)<br>- Feche (<em>Logo</em>)'),
    (13, '',       '<span class="hl-d2">Sob essa ótica</span>, essas palavras funcionam como pontes que indicam quando uma', None, 0, ''),
    (14, '',       'ideia soma, explica, contrasta ou conclui a anterior. <span class="hl-d2">Um reflexo claro disso</span> é', None, 0, ''),
    (15, '',       'empregar termos formais em terceira pessoa, como "contudo" e "portanto", no', None, 0, ''),
    (16, '',       'lugar de marcas orais como "eu acho" ou "a gente". <span class="hl-d2">Logo</span>, com frases curtas e', None, 0, ''),
    (17, '',       'bem ligadas entre si, a argumentação ganha clareza e evita erros de vírgula.', None, 0, ''),

    # Conclusao (18-22)
    (18, 'indent', '<span class="hl-c">Portanto, confirma-se que</span> fazer uma ótima redação no CEDERJ é uma técnica', 'conc', 5,
         '<strong>4. CONCLUSÃO</strong><br>(Linhas 18-22)<br>- Abra: <em>Portanto, confirma-se</em><br>- Repita a Tese (outras palavras)<br>- Solução: <strong>Quem + O quê + Como</strong><br>- Sem ideia nova!'),
    (19, '',       'prática baseada em planejamento e conectores. <span class="hl-c">Para mudar o medo da prova</span>,', None, 0, ''),
    (20, '',       '<span class="hl-c">cabe</span> ao candidato montar um esqueleto rápido de dois motivos e revisar a conta', None, 0, ''),
    (21, '',       'de linhas, <span class="hl-c">por meio de</span> frases curtas no rascunho. <span class="hl-c">Assim</span>, será possível garantir', None, 0, ''),
    (22, '',       'uma nota excelente com tranquilidade e dentro das regras do edital.', None, 0, ''),

    # Margem segura (23-25)
    (23, '',       '<span class="margin-txt">&lt;-- Passou da linha 20 (NAO ZERA!) e ainda sobram 3 linhas de seguranca!</span>', 'safe', 3,
         '<strong>MARGEM SEGURA</strong><br>(Linhas 23-25)<br>Alvo ideal: 22-23 linhas!'),
    (24, '',       '', None, 0, ''),
    (25, '',       '', None, 0, ''),
]

def build_filled_table():
    rows = []
    for num, cls, txt, side_cls, rowspan, side_html in FILLED_LINES:
        tr_cls = ''
        extra_mark = ''
        if num == 20:
            tr_cls = ' class="row-min"'
            extra_mark = '<span class="badge-min">MIN. 20</span>'
        elif num == 25:
            tr_cls = ' class="row-max"'
            extra_mark = '<span class="badge-max">MAX. 25</span>'
        indent_html = '<span class="para-indent"></span>' if cls == 'indent' else ''
        side_td = f'<td class="side-cell side-{side_cls}" rowspan="{rowspan}">{side_html}</td>' if side_cls else ''
        rows.append(
            f'<tr{tr_cls}>'
            f'<td class="num-cell">{num:02d}</td>'
            f'<td class="txt-cell">{indent_html}{txt}{extra_mark}</td>'
            f'{side_td}'
            f'</tr>'
        )
    return '\n'.join(rows)

def build_blank_sheet(sheet_num, subtitle):
    rows = []
    for i in range(1, 26):
        tr_cls = ''
        marker = '&nbsp;'
        if i == 20:
            tr_cls = ' class="row-min"'
            marker = '<span class="line-marker-min">MINIMO OBRIGATORIO: 20 LINHAS PREENCHIDAS</span>'
        elif i == 25:
            tr_cls = ' class="row-max"'
            marker = '<span class="line-marker-max">LIMITE MAXIMO: 25 LINHAS</span>'
        rows.append(f'<tr{tr_cls}><td class="num-cell">{i:02d}</td><td class="blank-cell">{marker}</td></tr>')
    rows_html = '\n'.join(rows)
    return f"""
<div class="page">
  <div class="sheet-header">
    <div class="sheet-title">VESTIBULAR CEDERJ 2027.1 - FOLHA DE REDAÇÃO {sheet_num} ({subtitle})</div>
    <div class="sheet-sub">Caneta esferográfica transparente (azul ou preta) | Mínimo 20 linhas preenchidas | Máximo 25 linhas | Sem título</div>
    <table class="meta-tbl">
      <tr>
        <td style="width:54%;"><strong>Tema escolhido:</strong> ____________________________________</td>
        <td style="width:28%;"><strong>Tempo:</strong> ___:___ às ___:___</td>
        <td style="width:18%;"><strong>Linhas:</strong> ___ / 25</td>
      </tr>
    </table>
  </div>
  <div class="sheet-hint">Meta de linhas: Introdução (01-05) | D1 (06-11) | D2 (12-17) | Conclusão (18-22) -&gt; Alvo seguro: 22-23 linhas</div>
  <table class="lines-table">
    {rows_html}
  </table>
  <table class="footer-tbl">
    <tr>
      <td>[ ] 20 a 25 linhas</td>
      <td>[ ] Respondi à pergunta</td>
      <td>[ ] 3a pessoa (sem "eu acho")</td>
      <td>[ ] Conectivos D1/D2/Concl.</td>
      <td>[ ] Frases curtas e legíveis</td>
    </tr>
  </table>
</div>
"""

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Caderno de Redação CEDERJ 2027.1 - Pronto para Imprimir</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 11mm 13mm 11mm 13mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: Arial, Helvetica, sans-serif;
    color: #1a202c;
    margin: 0;
    padding: 0;
    font-size: 9.4pt;
    line-height: 1.4;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .page {{
    page-break-after: always;
    break-after: page;
  }}
  .page:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}

  .header-bar {{
    width: 100%;
    border: 2px solid #1e3a5f;
    background: #f0f4f8;
    margin-bottom: 9px;
    border-collapse: collapse;
  }}
  .header-bar td {{ padding: 7px 11px; vertical-align: middle; }}
  .header-bar h1 {{ margin: 0; font-size: 12.6pt; color: #1e3a5f; }}
  .header-bar .sub {{ font-size: 8.3pt; color: #334e68; margin-top: 2px; }}
  .badge-peso {{
    background: #1e3a5f;
    color: #fff;
    font-weight: 700;
    padding: 5px 9px;
    font-size: 8.6pt;
    text-align: center;
    white-space: nowrap;
  }}

  h2 {{
    font-size: 10.4pt;
    color: #1e3a5f;
    border-bottom: 2px solid #cbd5e1;
    padding-bottom: 3px;
    margin: 9px 0 6px 0;
    text-transform: uppercase;
  }}

  .alert-box {{
    background: #fff5f5;
    border: 1px solid #fecaca;
    border-left: 4px solid #c53030;
    padding: 6px 10px;
    font-size: 8.7pt;
    margin-bottom: 8px;
  }}

  table.two-col {{ width: 100%; border-collapse: separate; border-spacing: 8px 0; margin: 0 -8px; }}
  table.two-col td {{ width: 50%; vertical-align: top; }}

  .lego-box {{
    border: 1.4px solid #94a3b8;
    padding: 7px 9px;
    margin-bottom: 7px;
    background: #fff;
  }}
  .lego-title {{ font-weight: 700; color: #1e3a5f; font-size: 9.2pt; margin-bottom: 3px; }}
  .lego-lines {{
    float: right;
    background: #e2e8f0;
    color: #1e3a5f;
    padding: 1px 6px;
    font-size: 7.8pt;
  }}
  .lego-box ul {{ margin: 3px 0 0 15px; padding: 0; font-size: 8.5pt; }}
  .lego-box li {{ margin-bottom: 2px; }}

  .word-card {{
    border: 1px solid #cbd5e1;
    padding: 7px 9px;
    background: #f8fafc;
    margin-bottom: 7px;
    font-size: 8.4pt;
  }}
  .wc-head {{ font-weight: 700; color: #1e3a5f; margin-bottom: 3px; font-size: 9pt; }}

  table.clean {{ width: 100%; border-collapse: collapse; font-size: 8.4pt; margin-top: 4px; }}
  table.clean th, table.clean td {{ border: 1px solid #cbd5e1; padding: 4px 6px; text-align: left; }}
  table.clean th {{ background: #e2e8f0; color: #1e3a5f; }}

  /* PAGINA 2: FOLHA-AULA PREENCHIDA 01-25 */
  table.filled-sheet {{
    width: 100%;
    border-collapse: collapse;
    border: 2px solid #0f172a;
    table-layout: fixed;
  }}
  table.filled-sheet tr {{ height: 7.4mm; }}
  table.filled-sheet td {{ border-bottom: 1px solid #64748b; vertical-align: middle; }}
  table.filled-sheet tr:last-child td {{ border-bottom: none; }}
  .num-cell {{
    width: 26px;
    text-align: center;
    font-size: 8pt;
    font-weight: 700;
    color: #334155;
    background: #f8fafc;
    border-right: 1.5px solid #334155;
  }}
  .txt-cell {{
    width: 68%;
    padding: 0 5px;
    font-family: Arial, Helvetica, sans-serif;
    font-size: 7.85pt;
    color: #0f172a;
    white-space: nowrap;
  }}
  .para-indent {{ display: inline-block; width: 18px; border-bottom: 1px dotted #94a3b8; margin-right: 3px; }}
  .hl-b  {{ background: #e0f2fe; color: #075985; font-weight: 700; padding: 0 2px; }}
  .hl-d1 {{ background: #fef3c7; color: #92400e; font-weight: 700; padding: 0 2px; }}
  .hl-d2 {{ background: #ede9fe; color: #5b21b6; font-weight: 700; padding: 0 2px; }}
  .hl-c  {{ background: #dcfce7; color: #166534; font-weight: 700; padding: 0 2px; }}
  .margin-txt {{ font-size: 7.6pt; color: #15803d; font-weight: 700; font-style: italic; }}

  .side-cell {{
    width: 28%;
    border-left: 2px solid #0f172a;
    padding: 4px 6px;
    font-size: 7.5pt;
    line-height: 1.3;
    vertical-align: middle !important;
  }}
  .side-intro {{ background: #f0f9ff; color: #0c4a6e; border-bottom: 1.5px solid #0284c7 !important; }}
  .side-d1    {{ background: #fffbeb; color: #78350f; border-bottom: 1.5px solid #d97706 !important; }}
  .side-d2    {{ background: #f5f3ff; color: #4c1d95; border-bottom: 1.5px solid #7c3aed !important; }}
  .side-conc  {{ background: #f0fdf4; color: #14532d; border-bottom: 1.5px solid #16a34a !important; }}
  .side-safe  {{ background: #f8fafc; color: #15803d; }}

  .badge-min {{
    float: right; font-size: 6.8pt; font-weight: 700; color: #b45309; background: #fef3c7; padding: 0 4px;
  }}
  .badge-max {{
    float: right; font-size: 6.8pt; font-weight: 700; color: #991b1b; background: #fee2e2; padding: 0 4px;
  }}

  .ritual-mini {{
    margin-top: 7px;
    border: 1.5px dashed #1e3a5f;
    background: #f0f9ff;
    padding: 6px 9px;
    font-size: 8.2pt;
  }}

  /* PROPOSTAS */
  .proposta-card {{
    border: 1.8px solid #1e3a5f;
    padding: 9px 11px;
    margin-bottom: 11px;
    background: #fff;
  }}
  .proposta-tag {{
    display: inline-block; background: #1e3a5f; color: #fff;
    font-weight: 700; font-size: 8.3pt; padding: 2px 8px; margin-bottom: 4px;
  }}
  .proposta-pergunta {{
    background: #f1f5f9; border: 1.5px solid #1e3a5f;
    padding: 6px 10px; text-align: center; font-size: 10.6pt; font-weight: 700; color: #0f172a; margin: 6px 0;
  }}
  .proposta-textos {{ font-size: 8.5pt; color: #334155; margin: 4px 0 7px 0; }}
  .proposta-textos ul {{ margin: 3px 0 0 16px; padding: 0; }}
  .proposta-textos li {{ margin-bottom: 2px; }}
  .esqueleto-box {{
    border: 1px dashed #64748b; padding: 5px 8px; background: #fafafa; font-size: 8.3pt;
  }}
  .esqueleto-line {{ border-bottom: 1px solid #94a3b8; height: 17px; margin-top: 2px; color: #475569; font-weight: 700; }}

  /* FOLHAS EM BRANCO */
  .sheet-header {{
    border: 2px solid #0f172a;
    padding: 6px 9px;
    margin-bottom: 5px;
    background: #f8fafc;
  }}
  .sheet-title {{ font-size: 10.4pt; font-weight: 700; text-align: center; color: #0f172a; }}
  .sheet-sub {{ font-size: 7.8pt; text-align: center; color: #334155; margin-top: 2px; }}
  table.meta-tbl {{ width: 100%; border-collapse: collapse; margin-top: 5px; border-top: 1px solid #cbd5e1; }}
  table.meta-tbl td {{ padding-top: 4px; font-size: 8.2pt; color: #0f172a; }}
  .sheet-hint {{
    font-size: 7.8pt; text-align: center; background: #eef2f6;
    border: 1px solid #cbd5e1; padding: 3px 6px; margin-bottom: 5px; color: #1e3a5f; font-weight: 700;
  }}

  table.lines-table {{
    width: 100%;
    border-collapse: collapse;
    border: 2px solid #0f172a;
    table-layout: fixed;
  }}
  table.lines-table tr {{ height: 8.05mm; }}
  table.lines-table td {{
    border-bottom: 1px solid #475569;
    vertical-align: bottom;
  }}
  table.lines-table tr:last-child td {{ border-bottom: none; }}
  table.lines-table td.num-cell {{
    width: 28px;
    vertical-align: middle;
    text-align: center;
    font-size: 8.2pt;
    font-weight: 700;
    color: #334155;
    background: #f8fafc;
    border-right: 1.5px solid #0f172a;
  }}
  table.lines-table td.blank-cell {{
    padding: 0 8px 2px 8px;
    text-align: right;
  }}

  tr.row-min td {{ background: #fffbeb !important; border-bottom: 2px solid #b45309 !important; }}
  tr.row-min td.num-cell {{ background: #fef3c7 !important; color: #92400e !important; }}
  tr.row-max td.num-cell {{ background: #fee2e2 !important; color: #991b1b !important; }}
  .line-marker-min {{ font-size: 7.3pt; font-weight: 700; color: #b45309; }}
  .line-marker-max {{ font-size: 7.3pt; font-weight: 700; color: #991b1b; }}

  table.footer-tbl {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 5px;
    border: 1px solid #94a3b8;
    background: #f8fafc;
  }}
  table.footer-tbl td {{
    padding: 4px 5px;
    font-size: 7.7pt;
    text-align: center;
    font-weight: 700;
    color: #1e293b;
  }}
</style>
</head>
<body>

<!-- PAGINA 1 -->
<div class="page">
  <table class="header-bar">
    <tr>
      <td>
        <h1>CADERNO DE REDAÇÃO - VESTIBULAR CEDERJ 2027.1</h1>
        <div class="sub">Esquema Mestre Visual + Folha-Aula Preenchida (01-25) + 4 Propostas Reais + 4 Folhas Oficiais (25 Linhas)</div>
      </td>
      <td style="width:120px;text-align:right;">
        <div class="badge-peso">37 PONTOS<br><span style="font-weight:400;font-size:7.3pt;">(20 a 25 linhas)</span></div>
      </td>
    </tr>
  </table>

  <div class="alert-box">
    <strong>ALERTA - REGRAS QUE ZERAM NA HORA (Edital 2027.1):</strong> Menos de <strong>20 linhas preenchidas</strong> | Mais de <strong>25 linhas</strong> | Fugir da pergunta do tema | Copiar frases dos textos motivadores (linhas copiadas são descontadas!) | Escrever nome/assinatura ou letra ilegível. <strong>Critérios (100 pts):</strong> Discursivos 40 | Textuais 30 | Formais 30.
  </div>

  <h2>1. Mapa LEGO da Redação (Alvo Seguro: 22 a 23 Linhas)</h2>
  <table class="two-col">
    <tr>
      <td>
        <div class="lego-box">
          <div class="lego-title">1. INÍCIO - Introdução <span class="lego-lines">Linhas 01-05</span></div>
          <ul>
            <li><strong>Frase 1 [Contextualização]:</strong> coloca o tema no Brasil atual.</li>
            <li><strong>Frase 2 [Tese]:</strong> responde <strong>DIRETO</strong> à pergunta da banca!</li>
            <li><strong>Frase 3 [Projeto de Texto]:</strong> anuncia Motivo 1 + Motivo 2.</li>
          </ul>
        </div>
        <div class="lego-box">
          <div class="lego-title">2. MEIO A - Desenvolvimento 1 <span class="lego-lines">Linhas 06-11</span></div>
          <ul>
            <li><strong>Frase 1 [Tópico Frasal]:</strong> conector + apresenta só o <strong>Motivo 1</strong>.</li>
            <li><strong>Frase 2 [Explicação]:</strong> explica POR QUE isso acontece.</li>
            <li><strong>Frase 3 [Prova/Exemplo]:</strong> 1 exemplo do cotidiano ou fato real.</li>
            <li><strong>Frase 4 [Fechamento]:</strong> consequência ligada à pergunta!</li>
          </ul>
        </div>
      </td>
      <td>
        <div class="lego-box">
          <div class="lego-title">3. MEIO B - Desenvolvimento 2 <span class="lego-lines">Linhas 12-17</span></div>
          <ul>
            <li><strong>Frase 1 [Tópico Frasal]:</strong> conector + apresenta só o <strong>Motivo 2</strong>.</li>
            <li><strong>Frase 2 [Explicação]:</strong> aprofunda a 2a causa ou outro lado.</li>
            <li><strong>Frase 3 [Prova/Exemplo]:</strong> 1 exemplo concreto ou dado conhecido.</li>
            <li><strong>Frase 4 [Fechamento]:</strong> reforça o impacto na sociedade.</li>
          </ul>
        </div>
        <div class="lego-box">
          <div class="lego-title">4. FIM - Conclusão <span class="lego-lines">Linhas 18-22</span></div>
          <ul>
            <li><strong>Frase 1 [Retomada]:</strong> conector final + repete a Tese (outras palavras).</li>
            <li><strong>Frase 2 [Solução]:</strong> <strong>QUEM</strong> faz + <strong>O QUÊ</strong> faz + <strong>COMO</strong> faz.</li>
            <li><strong>Frase 3 [Fechamento]:</strong> frase curta de resultado. (Zero ideia nova!)</li>
          </ul>
        </div>
      </td>
    </tr>
  </table>

  <h2>2. Caixa de Palavras Exatas (Início, Meio e Fim)</h2>
  <table class="two-col">
    <tr>
      <td>
        <div class="word-card">
          <div class="wc-head">INÍCIO (Introdução)</div>
          - <strong>Abrir:</strong> <em>"Na sociedade brasileira atual, [TEMA] tornou-se um debate urgente."</em><br>
          - <strong>Responder (Tese):</strong> <em>"Diante disso, verifica-se que [SUA RESPOSTA DIRETA]."</em><br>
          - <strong>Anunciar 2 motivos:</strong> <em>"Esse cenário ocorre principalmente por causa de [M1] e de [M2]."</em>
        </div>
        <div class="word-card">
          <div class="wc-head">FIM (Conclusão)</div>
          - <strong>Abrir:</strong> <em>"Portanto, confirma-se que [TESE REAFIRMADA]."</em> / <em>"Diante do exposto,..."</em><br>
          - <strong>Solução:</strong> <em>"Para mudar esse cenário, cabe [ao Estado / às escolas / à sociedade] promover [AÇÃO], por meio de [COMO]."</em><br>
          - <strong>Fechar:</strong> <em>"Assim, será possível construir uma sociedade mais justa e equilibrada."</em>
        </div>
      </td>
      <td>
        <div class="word-card">
          <div class="wc-head">MEIO (Desenvolvimento 1 e 2)</div>
          - <strong>Abrir D1:</strong> <em>"Em primeiro lugar, é preciso analisar..."</em> / <em>"Primeiramente,..."</em><br>
          - <strong>Abrir D2 (somar):</strong> <em>"Além disso,..."</em> / <em>"Ademais,..."</em> / <em>"Outro fator relevante é..."</em><br>
          - <strong>Abrir D2 (opor):</strong> <em>"Por outro lado,..."</em> / <em>"No entanto,..."</em> / <em>"Contudo,..."</em><br>
          - <strong>Explicar:</strong> <em>"Isso ocorre porque..."</em> / <em>"Sob essa ótica,..."</em> / <em>"Ou seja,..."</em><br>
          - <strong>Exemplificar:</strong> <em>"Por exemplo,..."</em> / <em>"Um reflexo claro disso..."</em><br>
          - <strong>Fechar parágrafo:</strong> <em>"Dessa forma,..."</em> / <em>"Logo,..."</em> / <em>"Assim,..."</em>
        </div>
      </td>
    </tr>
  </table>

  <h2>3. Troca Rápida: Palavras Proibidas x Norma Culta Nota 100</h2>
  <table class="clean">
    <thead>
      <tr>
        <th>EVITE (tira ponto formal!)</th>
        <th>TROQUE POR (3a pessoa formal)</th>
        <th>EVITE</th>
        <th>TROQUE POR</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><em>Eu acho / Na minha opinião</em></td>
        <td><strong>Verifica-se que / É evidente que</strong></td>
        <td><em>Coisa / Negócio / Tipo assim</em></td>
        <td><strong>Fator / Problema / Aspecto</strong></td>
      </tr>
      <tr>
        <td><em>A gente vê / Nós temos que</em></td>
        <td><strong>Observa-se / É necessário que</strong></td>
        <td><em>Hoje em dia / Todo mundo sabe</em></td>
        <td><strong>Atualmente / É amplamente reconhecido</strong></td>
      </tr>
      <tr>
        <td><em>Por causa que / Daí / Aí</em></td>
        <td><strong>Porque / Dessa forma / Logo</strong></td>
        <td><em>Onde</em> (sem ser lugar físico!)</td>
        <td><strong>Em que / No qual / Na qual</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<!-- PAGINA 2 -->
<div class="page">
  <table class="header-bar">
    <tr>
      <td>
        <h1>AULA EM FORMATO DE FOLHA DE REDAÇÃO (01 A 25 LINHAS)</h1>
        <div class="sub">Veja <strong>na própria folha da prova</strong> onde entra o recuo, cada conector colorido e o tamanho real de cada parágrafo!</div>
      </td>
      <td style="width:120px;text-align:right;">
        <div class="badge-peso">FOLHA-AULA<br><span style="font-weight:400;font-size:7.3pt;">22 LINHAS REAIS</span></div>
      </td>
    </tr>
  </table>

  <div class="sheet-hint">Tema demonstrativo: "COMO CONSTRUIR UMA BOA REDAÇÃO NO VESTIBULAR CEDERJ?" | Note o recuo (2 cm) no início das linhas 01, 06, 12 e 18!</div>

  <table class="filled-sheet">
    {build_filled_table()}
  </table>

  <div class="ritual-mini">
    <strong>RITUAL DE 5 MINUTOS ANTES DE ESCREVER:</strong>
    <strong>1)</strong> Circule a <strong>PERGUNTA</strong> da banca -&gt;
    <strong>2)</strong> Escreva sua <strong>TESE</strong> em 1 linha -&gt;
    <strong>3)</strong> Liste só <strong>2 MOTIVOS + 1 exemplo</strong> de cada -&gt;
    <strong>4)</strong> Anote a <strong>SOLUÇÃO</strong> (Quem + O quê + Como) -&gt;
    <strong>5)</strong> Escreva com <strong>frases curtas</strong> (ponto final a cada 2 linhas!) mirando <strong>22-23 linhas</strong>!
  </div>
</div>

<!-- PAGINA 3 -->
<div class="page">
  <table class="header-bar">
    <tr>
      <td>
        <h1>PROPOSTAS OFICIAIS DE REDAÇÃO CEDERJ (2026.2 e 2026.1)</h1>
        <div class="sub">Leia os textos motivadores (SEM copiar frases!), monte seu esqueleto de 5 minutos e escreva nas folhas pautadas a seguir.</div>
      </td>
      <td style="width:105px;text-align:right;">
        <div class="badge-peso">PROPOSTAS<br><span style="font-weight:400;font-size:7.3pt;">1 e 2</span></div>
      </td>
    </tr>
  </table>

  <div class="proposta-card">
    <span class="proposta-tag">PROPOSTA 1 - VESTIBULAR CEDERJ 2026.2</span>
    <p style="margin:4px 0;font-size:8.7pt;">
      Tiroteios, balas perdidas, ataques homofóbicos, assassinatos e prisões injustas de negros, feminicídios sem fim, guerras, genocídios: a humanidade vive imersa em violência. Apesar disso - ou por causa disso - pensadores e ativistas defendem uma cidadania que busca seus direitos sem o uso da violência. Com base em seus conhecimentos e nos textos motivadores abaixo, elabore um texto de opinião em norma culta (20 a 25 linhas), respondendo à seguinte pergunta:
    </p>
    <div class="proposta-pergunta">A ÉTICA DA NÃO VIOLÊNCIA É POSSÍVEL?</div>
    <div class="proposta-textos">
      <strong>Textos motivadores (resumo oficial):</strong>
      <ul>
        <li><strong>Texto 1:</strong> Não violência significa rejeitar injustiças sem recorrer à força física - com exemplos históricos de Mahatma Gandhi (desobediência civil na Índia) e Martin Luther King (luta pelos direitos civis nos EUA).</li>
        <li><strong>Texto 2 (Judith Butler):</strong> Defende a não violência como compromisso ativo com a igualdade radical contra o racismo e as lógicas de guerra.</li>
        <li><strong>Texto 3:</strong> Fotografia de protesto pacífico indígena na entrada da COP30 em Belém, avaliado pela ONU Clima como manifestação legítima e sem perigo.</li>
      </ul>
    </div>
    <div class="esqueleto-box">
      <strong>Esqueleto Rápido (5 min antes de escrever na folha pautada):</strong>
      <div class="esqueleto-line">Tese (resposta direta): </div>
      <div class="esqueleto-line">Motivo 1 + Exemplo: </div>
      <div class="esqueleto-line">Motivo 2 + Exemplo: </div>
      <div class="esqueleto-line">Solução (Quem + O quê + Como): </div>
    </div>
  </div>

  <div class="proposta-card">
    <span class="proposta-tag">PROPOSTA 2 - VESTIBULAR CEDERJ 2026.1</span>
    <p style="margin:4px 0;font-size:8.7pt;">
      O IBGE passou a adotar oficialmente o termo "favela" para cerca de 5 milhões de domicílios brasileiros. Apesar do preconceito geográfico e da ausência histórica de serviços públicos, moradores constroem redes de trabalho, afeto e cultura. Com base em seus conhecimentos e nos textos motivadores abaixo, elabore um texto de opinião em norma culta (20 a 25 linhas), respondendo à seguinte pergunta:
    </p>
    <div class="proposta-pergunta">A FAVELA É LUGAR DE QUÊ?</div>
    <div class="proposta-textos">
      <strong>Textos motivadores (resumo oficial):</strong>
      <ul>
        <li><strong>Texto 1 (WikiFavelas):</strong> Define "preconceito geográfico" como discriminação e estereótipos ligados ao local de moradia (na escola, no emprego e nas instituições).</li>
        <li><strong>Texto 2 (Otávio Júnior - <em>Da minha janela</em>):</strong> Apresenta um olhar afetivo e poético sobre o cotidiano e os aprendizados dentro da favela.</li>
        <li><strong>Texto 3 (Celso Athayde):</strong> Contrasta o estigma e a falta de assistência estatal com a honestidade, o empreendedorismo local, o afeto e o alcance global de coletivos como a CUFA.</li>
      </ul>
    </div>
    <div class="esqueleto-box">
      <strong>Esqueleto Rápido (5 min antes de escrever na folha pautada):</strong>
      <div class="esqueleto-line">Tese (resposta direta): </div>
      <div class="esqueleto-line">Motivo 1 + Exemplo: </div>
      <div class="esqueleto-line">Motivo 2 + Exemplo: </div>
      <div class="esqueleto-line">Solução (Quem + O quê + Como): </div>
    </div>
  </div>
</div>

<!-- PAGINA 4 -->
<div class="page">
  <table class="header-bar">
    <tr>
      <td>
        <h1>PROPOSTAS OFICIAIS DE REDAÇÃO CEDERJ (2025.2 e 2025.1)</h1>
        <div class="sub">Mais 2 propostas oficiais recentes - escolha pelo menos 1 hoje para treinar cronometrado (35 min) nas folhas a seguir!</div>
      </td>
      <td style="width:105px;text-align:right;">
        <div class="badge-peso">PROPOSTAS<br><span style="font-weight:400;font-size:7.3pt;">3 e 4</span></div>
      </td>
    </tr>
  </table>

  <div class="proposta-card">
    <span class="proposta-tag">PROPOSTA 3 - VESTIBULAR CEDERJ 2025.2</span>
    <p style="margin:4px 0;font-size:8.7pt;">
      Embora todos reconheçam que a Educação é essencial para a sociedade, registra-se a procura cada vez menor por cursos de licenciatura, a ponto de se temer a falta de professores no futuro. No Brasil, constata-se a desvalorização do magistério no salário e nas condições das escolas. Com base em seus conhecimentos e nos textos motivadores abaixo, elabore um texto de opinião em norma culta (20 a 25 linhas), respondendo à seguinte pergunta:
    </p>
    <div class="proposta-pergunta">SER PROFESSOR NO BRASIL: PARA QUÊ?</div>
    <div class="proposta-textos">
      <strong>Textos motivadores (resumo oficial):</strong>
      <ul>
        <li><strong>Texto 1 (Revista Educação / Unesco):</strong> Prevê déficit global de 44 milhões de professores até 2030; segundo o diretor do Pisa (Andreas Schleicher), o status/prestígio social pesa tanto quanto o salário (caso da Finlândia).</li>
        <li><strong>Texto 2 (Tirinha Alexandre Beck):</strong> Destaca que a docência é a base de todas as profissões e mede o valor que uma nação dá ao próprio futuro.</li>
        <li><strong>Texto 3:</strong> Define ser professor no Brasil como um "ato de resistência" capaz de transformar o país por meio da educação de qualidade.</li>
      </ul>
    </div>
    <div class="esqueleto-box">
      <strong>Esqueleto Rápido (5 min antes de escrever na folha pautada):</strong>
      <div class="esqueleto-line">Tese (resposta direta): </div>
      <div class="esqueleto-line">Motivo 1 + Exemplo: </div>
      <div class="esqueleto-line">Motivo 2 + Exemplo: </div>
      <div class="esqueleto-line">Solução (Quem + O quê + Como): </div>
    </div>
  </div>

  <div class="proposta-card">
    <span class="proposta-tag">PROPOSTA 4 - VESTIBULAR CEDERJ 2025.1</span>
    <p style="margin:4px 0;font-size:8.7pt;">
      Redes sociais, indústria estética e cobranças cotidianas impõem historicamente um padrão único de aparência às mulheres. Com base em seus conhecimentos e nos textos motivadores abaixo, elabore um texto de opinião em norma culta (20 a 25 linhas), respondendo à seguinte pergunta:
    </p>
    <div class="proposta-pergunta">A MULHER DEVE SEGUIR PADRÃO DE BELEZA? POR QUÊ?</div>
    <div class="proposta-textos">
      <strong>Textos motivadores (resumo oficial):</strong>
      <ul>
        <li><strong>Texto 1 (Meme):</strong> Ironiza a pressão estética internalizada ("quero o fim da ditadura da beleza, mas só depois de passar batom").</li>
        <li><strong>Texto 2 (Entrevista Mariana Xavier):</strong> Relata os danos da "ditadura da magreza", uso de remédios e transtornos de imagem quando se usa "magra" como sinônimo automático de elogio.</li>
        <li><strong>Texto 3 (bell hooks - <em>Comunhão</em>):</strong> Afirma que o julgamento brutal sobre o corpo feminino frequentemente começa dentro da própria família, antes mesmo da mídia.</li>
      </ul>
    </div>
    <div class="esqueleto-box">
      <strong>Esqueleto Rápido (5 min antes de escrever na folha pautada):</strong>
      <div class="esqueleto-line">Tese (resposta direta): </div>
      <div class="esqueleto-line">Motivo 1 + Exemplo: </div>
      <div class="esqueleto-line">Motivo 2 + Exemplo: </div>
      <div class="esqueleto-line">Solução (Quem + O quê + Como): </div>
    </div>
  </div>
</div>

<!-- PAGINAS 5 A 8: 4 FOLHAS OFICIAIS PAUTADAS -->
{build_blank_sheet(1, "TREINO 2026.2 / LIVRE")}
{build_blank_sheet(2, "TREINO 2026.1 / LIVRE")}
{build_blank_sheet(3, "TREINO 2025.2 / LIVRE")}
{build_blank_sheet(4, "TREINO 2025.1 / LIVRE")}

</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)
print("HTML puro Arial sem emojis gerado:", OUT_HTML, len(html), "bytes")
