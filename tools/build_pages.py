"""Gera as subpáginas estáticas (SEO/AEO) a partir do conteúdo definido aqui.
uso (na raiz do repo): python3 tools/build_pages.py
Escreve <slug>/index.html, sitemap.xml e llms.txt. Fatos: só dna-oferta.md + fontes citadas na própria página.
"""
import json, os, html

BASE = 'https://franquia-belem.netlify.app'
HOJE = '2026-12-10'
SITE = 'Repasse de Loja — Franquia Cacau Show em Belém/PA'
OG = BASE + '/images/og-card.jpg'

# ---------- blocos reutilizáveis ----------
def faq(items):
    return ''.join('<details><summary>%s</summary><div class="a">%s</div></details>' % (q, a) for q, a in items)

def plain(s):
    import re
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()

STEPS = '''<ol class="steps">
<li><div><strong>Cadastro e triagem</strong>Você preenche o formulário do site. O retorno vem em até 2 dias úteis.</div></li>
<li><div><strong>Conversa e confidencialidade</strong>Conversa direta com o franqueado atual e assinatura do termo de confidencialidade.</div></li>
<li><div><strong>Acesso ao DRE completo</strong>DRE dos últimos 12 meses e endereço exato, só para quem passou pela triagem e assinou o termo.</div></li>
<li><div><strong>Aprovação da franqueadora</strong>A transferência depende da aprovação do comprador pela Cacau Show.</div></li>
<li><div><strong>Transferência</strong>Com a loja funcionando. O franqueado atual fica disponível para orientar nas primeiras semanas.</div></li>
</ol>'''

SAZ = ('<p>A Páscoa concentra cerca de um terço do faturamento do ano em um único mês. '
       'Cerca de dois terços vêm dos outros onze meses, puxados por datas de presente: Dia das Mães, Dia dos Namorados e Natal. '
       'Quem assume precisa estar pronto para um ano de duas velocidades.</p>')

AVISO = ('<p>Faturamento é receita bruta dos últimos 12 meses, não é lucro e não é promessa de resultado. '
         'A transferência depende da aprovação da franqueadora. Endereço exato e DRE completo só depois da triagem e do termo de confidencialidade.</p>')

# ---------- páginas ----------
PAGES = {}

PAGES['franquia-cacau-show-belem'] = dict(
    nav='Belém',
    title='Franquia Cacau Show em Belém/PA: repasse de lojas em operação',
    desc='Duas lojas Cacau Show de rua em Belém/PA em repasse direto: Marambaia (R$ 200 mil) e Icoaraci (R$ 158 mil). Números, processo e dúvidas.',
    h1='Franquia Cacau Show em Belém: duas lojas em operação para assumir',
    lead='Sou o franqueado atual e estou repassando duas lojas de rua, sem corretor e sem intermediário. As duas seguem abertas e vendendo durante todo o processo.',
    ficha=[('Lojas', 'Marambaia e Icoaraci'), ('Marambaia', 'R$ 200.000', 1), ('Icoaraci', 'R$ 158.000', 1),
           ('Faturamento 12 meses', 'R$ 1,23 mi · R$ 756 mil'), ('Formato', 'Individual ou conjunto')],
    toc=[('lojas', 'As duas lojas'), ('repasse', 'O que é repasse'), ('sazonalidade', 'Sazonalidade'), ('processo', 'Como funciona'), ('perfil', 'Para quem faz sentido'), ('faq', 'Perguntas')],
    body='''
<section id="lojas"><h2>As duas lojas lado a lado</h2>
<p>As duas são lojas de rua da Cacau Show em Belém. Podem ser assumidas individualmente ou em conjunto.</p>
<div class="tbl"><table><caption>Números públicos de cada loja. Receita bruta, sem lucro.</caption>
<thead><tr><th></th><th>Marambaia</th><th>Icoaraci</th></tr></thead><tbody>
<tr><th>Valor do repasse</th><td class="num">R$ 200.000</td><td class="num">R$ 158.000</td></tr>
<tr><th>Faturamento, 12 meses</th><td class="num">R$ 1,23 milhão</td><td class="num">R$ 756 mil</td></tr>
<tr><th>Pico mensal (Páscoa 2026)</th><td class="num">R$ 400.897,14</td><td class="num">R$ 269.705,89</td></tr>
<tr><th>Loja nova, custo estimado</th><td class="num">cerca de R$ 350 mil</td><td class="num">cerca de R$ 250 mil</td></tr>
<tr><th>Perfil do ponto</th><td>Bairro residencial denso, classe B e C</td><td>Principal avenida comercial do bairro</td></tr>
<tr><th>Aluguel</th><td>Contrato transferível</td><td class="num">R$ 3.000 por mês</td></tr>
</tbody></table></div>
<p>Detalhes de cada operação: <a href="/franquia-cacau-show-marambaia/">loja da Marambaia</a> e <a href="/franquia-cacau-show-icoaraci/">loja de Icoaraci</a>.</p>
</section>
<section id="repasse"><h2>O que é repasse de franquia</h2>
<p>Repasse é a transferência de uma unidade que já funciona de um franqueado para outro. Você não abre do zero: assume ponto, mobília, equipamentos e a clientela do bairro, depois que a franqueadora aprova o seu perfil.</p>
<p>O estoque do dia da transferência é vendido à parte, a preço de custo. Os funcionários atuais estão na loja, mas manter ou não a equipe é decisão de quem assume. Para o passo a passo completo, leia <a href="/repasse-de-franquia-cacau-show/">como funciona o repasse de franquia Cacau Show</a>.</p>
</section>
<section id="sazonalidade"><h2>A Páscoa decide o ano</h2>''' + SAZ + '''</section>
<section id="processo"><h2>Como funciona o repasse</h2>''' + STEPS + '''</section>
<section id="perfil"><h2>Para quem faz sentido</h2>
<ul><li>Quem quer assumir uma operação com histórico de vendas, em vez de montar uma loja nova.</li>
<li>Quem tem capital para o repasse, para o estoque do dia da transferência e para o giro inicial.</li>
<li>Quem aceita o ritmo sazonal e o processo formal de aprovação pela franqueadora.</li></ul>
<p>Não faz sentido para quem busca retorno garantido. Esta página não promete lucro: o DRE completo é mostrado a quem passa na triagem.</p>
<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Quanto custa uma loja Cacau Show em Belém em repasse?', 'A loja da Marambaia custa R$ 200 mil e a de Icoaraci, R$ 158 mil. Montar uma loja nova custaria cerca de R$ 350 mil e R$ 250 mil, respectivamente, segundo estimativa do franqueado atual. O estoque do dia da transferência é vendido à parte, a preço de custo.'),
        ('As lojas continuam abertas durante o repasse?', 'Sim. As duas seguem abertas e vendendo até a transferência. Por isso o endereço exato só é informado após a triagem e o termo de confidencialidade.'),
        ('Posso comprar só uma das lojas?', 'Sim. As duas estão disponíveis para transferência individual ou conjunta.'),
        ('Preciso da aprovação da Cacau Show?', 'Sim. A transferência só acontece se a franqueadora aprovar o comprador. O processo é formal, não uma venda informal.'),
    ],
    crumbs=[('Início', '/'), ('Franquia Cacau Show em Belém', None)],
    schema='webpage',
)

PAGES['franquia-cacau-show-marambaia'] = dict(
    nav='Marambaia',
    title='Loja Cacau Show na Marambaia, Belém: repasse por R$ 200 mil',
    desc='Loja Cacau Show de rua na Marambaia, Belém/PA, em operação: R$ 1,23 mi em 12 meses e pico de R$ 400 mil na Páscoa. Repasse direto, R$ 200 mil.',
    h1='Loja Cacau Show na Marambaia, Belém: repasse por R$ 200 mil',
    lead='Loja de rua em bairro residencial denso, aberta e vendendo. Você assume o ponto, a estrutura e a clientela do bairro, com aprovação da franqueadora.',
    ficha=[('Valor do repasse', 'R$ 200.000', 1), ('Faturamento, 12 meses', 'R$ 1,23 milhão'), ('Pico (Páscoa 2026)', 'R$ 400.897,14'),
           ('Loja nova, estimativa', 'cerca de R$ 350 mil'), ('Perfil do bairro', 'Classe B e C')],
    toc=[('numeros', 'Números'), ('inclui', 'O que está incluso'), ('ponto', 'O ponto'), ('sazonalidade', 'Sazonalidade'), ('processo', 'Como funciona'), ('faq', 'Perguntas')],
    body='''
<section id="numeros"><h2>Números da loja da Marambaia</h2>
<div class="tbl"><table><caption>Dados da operação. Receita bruta dos últimos 12 meses, não lucro.</caption><tbody>
<tr><th>Valor do repasse</th><td class="num">R$ 200.000</td></tr>
<tr><th>Faturamento nos últimos 12 meses</th><td class="num">R$ 1,23 milhão</td></tr>
<tr><th>Pico mensal, Páscoa de 2026</th><td class="num">R$ 400.897,14</td></tr>
<tr><th>Custo estimado de uma loja nova</th><td class="num">cerca de R$ 350 mil</td></tr>
</tbody></table></div>
<p>Comparando: assumir a loja custa cerca de 57% da estimativa de montar uma nova. A conta não é só preço. Uma loja nova leva meses para ter histórico; esta já tem.</p>
</section>
<section id="inclui"><h2>O que o repasse inclui</h2>
<ul><li>Ponto comercial de rua, com contrato de aluguel transferível.</li>
<li>Mobília, equipamentos, climatização, cafeteria e padrão visual da rede. Sem obra e sem montagem.</li>
<li>Transferência formal do contrato de franquia para o comprador aprovado pela franqueadora.</li>
<li>Histórico de vendas da loja e a clientela do bairro.</li></ul>
<p><strong>À parte:</strong> o estoque do dia da transferência, vendido a preço de custo.</p>
<p><strong>Sem garantia:</strong> a equipe. Os funcionários atuais estão na loja; manter ou não é decisão de quem assume.</p>
</section>
<section id="ponto"><h2>O ponto</h2>
<p>A Marambaia é um bairro residencial denso, de classe B e C, com fluxo diário constante do próprio bairro. A loja não depende de shopping nem de turismo. O endereço exato é informado só após a triagem e o termo de confidencialidade.</p>
</section>
<section id="sazonalidade"><h2>Sazonalidade</h2>''' + SAZ + '''</section>
<section id="processo"><h2>Como funciona</h2>''' + STEPS + '''<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Quanto custa a loja Cacau Show da Marambaia?', 'O repasse é de R$ 200 mil. O estoque do dia da transferência é vendido à parte, a preço de custo.'),
        ('Quanto a loja da Marambaia fatura?', 'R$ 1,23 milhão nos últimos 12 meses, com pico de R$ 400.897,14 na Páscoa de 2026. É receita bruta, não lucro. O DRE completo é mostrado após a triagem.'),
        ('Onde fica a loja?', 'Na Marambaia, em Belém/PA. O endereço exato só é informado após a triagem e o termo de confidencialidade, porque a loja continua aberta.'),
        ('O que está incluso nos R$ 200 mil?', 'Ponto de rua com contrato de aluguel transferível, mobília, equipamentos, climatização, cafeteria e padrão visual da rede, mais a transferência do contrato de franquia.'),
        ('A equipe vem junto?', 'Não há garantia. Os funcionários atuais estão na loja e manter ou não é decisão de quem assume.'),
    ],
    crumbs=[('Início', '/'), ('Franquia Cacau Show em Belém', '/franquia-cacau-show-belem/'), ('Marambaia', None)],
    schema='offer', price='200000', local='Marambaia, Belém, PA',
)

PAGES['franquia-cacau-show-icoaraci'] = dict(
    nav='Icoaraci',
    title='Loja Cacau Show em Icoaraci, Belém: repasse por R$ 158 mil',
    desc='Loja Cacau Show de rua em Icoaraci, Belém/PA, na principal avenida comercial: R$ 756 mil em 12 meses, aluguel de R$ 3 mil. Repasse de R$ 158 mil.',
    h1='Loja Cacau Show em Icoaraci, Belém: repasse por R$ 158 mil',
    lead='Loja de rua na principal avenida comercial de Icoaraci, aberta e vendendo, com aluguel de R$ 3 mil por mês e vendas 20% maiores que no ano anterior.',
    ficha=[('Valor do repasse', 'R$ 158.000', 1), ('Faturamento, 12 meses', 'R$ 756 mil'), ('Pico (Páscoa)', 'R$ 269.705,89'),
           ('Aluguel', 'R$ 3.000 por mês'), ('Loja nova, estimativa', 'cerca de R$ 250 mil')],
    toc=[('numeros', 'Números'), ('inclui', 'O que está incluso'), ('ponto', 'O ponto'), ('sazonalidade', 'Sazonalidade'), ('processo', 'Como funciona'), ('faq', 'Perguntas')],
    body='''
<section id="numeros"><h2>Números da loja de Icoaraci</h2>
<div class="tbl"><table><caption>Dados da operação. Receita bruta dos últimos 12 meses, não lucro.</caption><tbody>
<tr><th>Valor do repasse</th><td class="num">R$ 158.000</td></tr>
<tr><th>Faturamento nos últimos 12 meses</th><td class="num">R$ 756.341,47</td></tr>
<tr><th>Pico mensal, Páscoa</th><td class="num">R$ 269.705,89</td></tr>
<tr><th>Vendas, 2026 contra 2025</th><td class="num">+20,0%</td></tr>
<tr><th>Aluguel comercial</th><td class="num">R$ 3.000 por mês (cerca de 4,7% da receita)</td></tr>
<tr><th>Custo estimado de uma loja nova</th><td class="num">cerca de R$ 250 mil</td></tr>
</tbody></table></div>
<p>Assumir a loja custa cerca de 63% da estimativa de montar uma nova, e a operação já tem histórico de vendas em crescimento.</p>
</section>
<section id="inclui"><h2>O que o repasse inclui</h2>
<ul><li>Ponto comercial de rua, com contrato de aluguel transferível.</li>
<li>Mobília, equipamentos, climatização, cafeteria e padrão visual da rede. Sem obra e sem montagem.</li>
<li>Transferência formal do contrato de franquia para o comprador aprovado pela franqueadora.</li>
<li>Histórico de vendas da loja e a clientela do bairro.</li></ul>
<p><strong>À parte:</strong> o estoque do dia da transferência, vendido a preço de custo.</p>
<p><strong>Sem garantia:</strong> a equipe. Os funcionários atuais estão na loja; manter ou não é decisão de quem assume.</p>
</section>
<section id="ponto"><h2>O ponto</h2>
<p>Icoaraci tem na avenida principal o corredor de bancos e varejo do bairro. O fluxo vem do próprio bairro, ao longo do dia. O endereço exato é informado só após a triagem e o termo de confidencialidade.</p>
</section>
<section id="sazonalidade"><h2>Sazonalidade</h2>''' + SAZ + '''</section>
<section id="processo"><h2>Como funciona</h2>''' + STEPS + '''<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Quanto custa a loja Cacau Show de Icoaraci?', 'O repasse é de R$ 158 mil. O estoque do dia da transferência é vendido à parte, a preço de custo.'),
        ('Quanto a loja de Icoaraci fatura?', 'R$ 756 mil nos últimos 12 meses, com pico de R$ 269.705,89 na Páscoa. É receita bruta, não lucro. O DRE completo é mostrado após a triagem.'),
        ('Qual o valor do aluguel?', 'R$ 3.000 por mês, cerca de 4,7% da receita. Quem assume recebe o contrato de aluguel transferível.'),
        ('Onde fica a loja?', 'Na principal avenida comercial de Icoaraci, em Belém/PA. O endereço exato só é informado após a triagem e o termo de confidencialidade.'),
        ('Posso levar Icoaraci junto com a Marambaia?', 'Sim. As duas lojas estão disponíveis para transferência individual ou conjunta.'),
    ],
    crumbs=[('Início', '/'), ('Franquia Cacau Show em Belém', '/franquia-cacau-show-belem/'), ('Icoaraci', None)],
    schema='offer', price='158000', local='Icoaraci, Belém, PA',
)

PAGES['repasse-de-franquia-cacau-show'] = dict(
    nav='Como funciona',
    title='Repasse de franquia Cacau Show: como funciona, passo a passo',
    desc='Como comprar uma loja Cacau Show em repasse: aprovação da franqueadora, COF, DRE, estoque, aluguel e o que conferir antes de assinar.',
    h1='Repasse de franquia Cacau Show: como funciona, passo a passo',
    lead='Repasse é assumir uma loja que já opera, com a franqueadora aprovando você. Este guia mostra as etapas e o que conferir antes de assinar.',
    ficha=[('Quem aprova', 'A franqueadora'), ('Documento-chave', 'COF'), ('Retorno da triagem', 'Até 2 dias úteis'), ('Estoque', 'À parte, a preço de custo')],
    toc=[('definicao', 'O que é'), ('etapas', 'Etapas'), ('conferir', 'O que conferir'), ('cof', 'COF e a lei'), ('vale', 'Quando vale a pena'), ('faq', 'Perguntas')],
    body='''
<section id="definicao"><h2>O que é repasse de franquia</h2>
<p>Repasse é a transferência de uma unidade em operação de um franqueado para outro. Quem compra recebe o ponto, a estrutura e o histórico de vendas, e assina com a franqueadora como novo franqueado. Diferente de comprar um imóvel ou uma loja independente, a rede precisa aprovar o comprador e as regras de transferência vêm do contrato de franquia.</p>
<p>Foi o que fiz com as lojas da Marambaia e de Icoaraci: o franqueado atual conduz a conversa direto, e a Cacau Show aprova a transferência. As duas lojas estão em <a href="/franquia-cacau-show-belem/">repasse em Belém</a>.</p>
</section>
<section id="etapas"><h2>As etapas, na ordem</h2>''' + STEPS + '''</section>
<section id="conferir"><h2>O que conferir antes de assinar</h2>
<p>Vale para qualquer repasse, com qualquer vendedor. Faça estas perguntas e peça as respostas por escrito.</p>
<ul>
<li><strong>DRE de 12 meses</strong> e extratos que o confirmem. Faturamento sem DRE não diz quanto sobra.</li>
<li><strong>Prazo restante do aluguel</strong> e se o contrato é transferível ao novo franqueado.</li>
<li><strong>Taxa de transferência</strong> cobrada pela franqueadora e quem a paga.</li>
<li><strong>Estoque:</strong> se está incluso, quanto vale e como será pago.</li>
<li><strong>Equipe:</strong> quem fica e quais passivos trabalhistas existem.</li>
<li><strong>Aprovação da franqueadora</strong> como condição do negócio, antes de qualquer pagamento grande.</li>
<li><strong>Pendências</strong> do vendedor com a rede, com fornecedores e com o proprietário do ponto.</li></ul>
</section>
<section id="cof"><h2>COF e a lei de franquia</h2>
<p>A Circular de Oferta de Franquia (COF) reúne as informações da rede e as condições do contrato. A Lei 13.966/2019, que regula a franquia empresarial no Brasil, prevê a entrega da COF ao interessado com antecedência mínima de 10 dias antes da assinatura do contrato. Leia o texto da lei no <a href="https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13966.htm" rel="noopener">site do Planalto</a>. Para dúvidas jurídicas do seu caso, consulte um advogado de franquias.</p>
</section>
<section id="vale"><h2>Quando o repasse vale a pena</h2>
<p>Vale mais quando a loja tem números comprováveis, o ponto é sólido e a franqueadora aprova o seu perfil. Vale menos quando o vendedor não mostra o DRE, não deixa claro o que está incluso ou empurra pressa. Comparar com o custo de abrir uma loja nova ajuda: veja <a href="/quanto-custa-franquia-cacau-show/">quanto custa uma franquia Cacau Show</a>.</p>
<div class="callout"><p>Nenhuma etapa aqui garante lucro. O resultado depende da loja, do ponto, da sazonalidade e da gestão de quem assume.</p></div>
</section>''',
    faqs=[
        ('O que é repasse de franquia?', 'É a transferência de uma unidade que já opera de um franqueado para outro, com aprovação prévia da franqueadora.'),
        ('A Cacau Show precisa aprovar o comprador?', 'Sim. Sem aprovação da franqueadora a transferência não acontece. Por isso ela é condição do negócio.'),
        ('Quanto tempo leva um repasse?', 'Depende da triagem, da análise do DRE e do prazo de aprovação da franqueadora. Neste repasse, o retorno do cadastro vem em até 2 dias úteis; o prazo da aprovação é definido pela franqueadora.'),
        ('O estoque está incluso?', 'Neste repasse, não. O estoque do dia da transferência é vendido à parte, a preço de custo.'),
        ('Quando recebo o endereço e o DRE?', 'Depois da triagem e da assinatura do termo de confidencialidade, porque as lojas continuam abertas durante o processo.'),
    ],
    crumbs=[('Início', '/'), ('Como funciona o repasse', None)],
    schema='article',
)

PAGES['quanto-custa-franquia-cacau-show'] = dict(
    nav='Quanto custa',
    title='Quanto custa uma franquia Cacau Show? Loja nova x repasse',
    desc='Investimento inicial dos modelos Cacau Show (de R$ 64,9 mil a R$ 310 mil) comparado a lojas em repasse em Belém: R$ 158 mil e R$ 200 mil.',
    h1='Quanto custa uma franquia Cacau Show? Loja nova ou repasse',
    lead='A Cacau Show publica investimento a partir de R$ 64,9 mil, conforme o modelo. Uma loja de rua já em operação segue outra conta. Aqui estão os dois lados.',
    ficha=[('Container, a partir de', 'R$ 64,9 mil'), ('Intensidade, a partir de', 'R$ 310 mil'), ('Repasse Icoaraci', 'R$ 158.000', 1), ('Repasse Marambaia', 'R$ 200.000', 1)],
    toc=[('oficial', 'Modelos da franqueadora'), ('repasse', 'Lojas em repasse'), ('comparar', 'Como comparar'), ('faq', 'Perguntas')],
    body='''
<section id="oficial"><h2>O que a franqueadora publica</h2>
<p>Valores de investimento inicial divulgados pela Cacau Show na página de franquia, consultada em 10/12/2026. Incluem taxa de franquia, instalações e estoque inicial.</p>
<div class="tbl"><table><caption>Fonte: <a href="https://www.cacaushow.com.br/franquia.html" rel="noopener">cacaushow.com.br/franquia</a>. Valores &quot;a partir de&quot;, sujeitos a mudança.</caption>
<thead><tr><th>Modelo</th><th>Investimento inicial</th><th>Para quem</th></tr></thead><tbody>
<tr><th>Loja Container</th><td class="num">a partir de R$ 64,9 mil</td><td>Módulo de 6 m²</td></tr>
<tr><th>Quiosque</th><td class="num">a partir de R$ 114 mil</td><td>Shoppings, universidades, rodoviárias</td></tr>
<tr><th>Loja Smart Intensidade</th><td class="num">a partir de R$ 240 mil</td><td>Cidades e bairros com potencial de até R$ 1,4 mi por ano</td></tr>
<tr><th>Loja Intensidade</th><td class="num">a partir de R$ 310 mil</td><td>Pontos com área mínima de 40 m²</td></tr>
</tbody></table></div>
<p class="src">A franqueadora trabalha com faturamento estimado e prazos de retorno próprios para cada modelo. Confirme tudo com ela antes de decidir.</p>
</section>
<section id="repasse"><h2>O que custa assumir uma loja em operação</h2>
<p>No repasse você paga o valor combinado com o franqueado atual e, à parte, o estoque do dia da transferência, a preço de custo.</p>
<div class="tbl"><table><caption>Lojas de rua em Belém/PA. Faturamento é receita bruta dos últimos 12 meses.</caption>
<thead><tr><th>Loja</th><th>Repasse</th><th>Loja nova, estimativa</th><th>Faturamento, 12 meses</th></tr></thead><tbody>
<tr><th><a href="/franquia-cacau-show-marambaia/">Marambaia</a></th><td class="num">R$ 200.000</td><td class="num">cerca de R$ 350 mil</td><td class="num">R$ 1,23 milhão</td></tr>
<tr><th><a href="/franquia-cacau-show-icoaraci/">Icoaraci</a></th><td class="num">R$ 158.000</td><td class="num">cerca de R$ 250 mil</td><td class="num">R$ 756 mil</td></tr>
</tbody></table></div>
</section>
<section id="comparar"><h2>Como comparar sem se enganar</h2>
<ul><li>O investimento da franqueadora inclui o estoque inicial. No repasse, o estoque é à parte.</li>
<li>A estimativa de loja nova (R$ 350 mil e R$ 250 mil) é minha, do franqueado atual, para lojas de rua nesses bairros. Não é valor da franqueadora.</li>
<li>Loja nova leva tempo para formar clientela e histórico. Loja em operação já tem os dois, e também as despesas que vêm com eles.</li>
<li>Transferência exige aprovação da franqueadora. Pode haver taxa de transferência; pergunte a ela.</li>
<li>Nenhum dos números acima é promessa de lucro.</li></ul>
<p>Entenda o processo em <a href="/repasse-de-franquia-cacau-show/">como funciona o repasse</a>.</p>
</section>''',
    faqs=[
        ('Quanto custa abrir uma franquia Cacau Show?', 'Segundo a página de franquia da Cacau Show, consultada em 10/12/2026, o investimento inicial parte de R$ 64,9 mil (Loja Container), R$ 114 mil (Quiosque), R$ 240 mil (Smart Intensidade) e R$ 310 mil (Intensidade), incluindo taxa de franquia, instalações e estoque inicial.'),
        ('Comprar uma loja em repasse é mais barato?', 'Depende da loja. Em Belém, a Marambaia custa R$ 200 mil e Icoaraci, R$ 158 mil, contra estimativas de cerca de R$ 350 mil e R$ 250 mil para montar lojas de rua novas. O estoque do dia da transferência é à parte.'),
        ('Há taxa de transferência?', 'Quem define é a franqueadora. Pergunte a ela o valor e quem paga antes de fechar negócio.'),
        ('Quanto tempo leva para recuperar o investimento?', 'Não é possível afirmar. Este site não promete retorno. A franqueadora publica previsões por modelo, e o DRE da loja mostra o que ela realmente fez nos últimos 12 meses.'),
    ],
    crumbs=[('Início', '/'), ('Quanto custa uma franquia Cacau Show', None)],
    schema='article',
)

FAQ_GERAL = [
    ('O que está sendo repassado?', 'Duas lojas de rua da franquia Cacau Show em Belém/PA, em operação: Marambaia (R$ 200 mil) e Icoaraci (R$ 158 mil). Podem ser assumidas individualmente ou em conjunto.'),
    ('Por que o endereço exato não aparece?', 'As lojas continuam abertas e vendendo. Endereço e DRE completo são compartilhados só com quem assina o termo de confidencialidade, para proteger funcionários e clientes de verem uma placa de venda na porta.'),
    ('Quem conduz o repasse?', 'O próprio franqueado atual, que opera as lojas há 4 anos, sem corretor e sem intermediário.'),
    ('Por que está repassando?', 'Estou encerrando meu ciclo como franqueado para me dedicar a um novo projeto em outro setor, e repasso as operações de forma organizada.'),
    ('Qual o valor e como é o pagamento?', 'Marambaia, R$ 200 mil. Icoaraci, R$ 158 mil. A forma de pagamento é tratada diretamente na conversa de triagem. O estoque do dia da transferência é vendido à parte, a preço de custo.'),
    ('O que está incluso?', 'Ponto de rua com contrato de aluguel transferível, mobília, equipamentos, climatização, cafeteria e padrão visual da rede, histórico de vendas e clientela do bairro. Sem obra e sem montagem.'),
    ('A equipe está inclusa?', 'Não há garantia. Os funcionários atuais estão nas lojas e manter ou não é decisão de quem assume.'),
    ('Quanto as lojas faturam?', 'Marambaia: R$ 1,23 milhão nos últimos 12 meses. Icoaraci: R$ 756 mil. É receita bruta, não lucro. O DRE de 12 meses é mostrado após a triagem.'),
    ('Vocês prometem lucro?', 'Não. Não prometo lucro em página pública. Mostro o DRE completo a quem passa na triagem.'),
    ('A Cacau Show precisa aprovar a transferência?', 'Sim. A transferência depende de aprovação da franqueadora e acontece com a loja funcionando.'),
    ('Como me cadastro?', 'Pelo formulário de triagem do site. O retorno vem em até 2 dias úteis.'),
    ('Como é a sazonalidade?', 'A Páscoa concentra cerca de um terço do faturamento do ano em um mês. Cerca de dois terços vêm dos outros 11 meses, com datas como Dia das Mães, Dia dos Namorados e Natal.'),
]

PAGES['perguntas-frequentes'] = dict(
    nav='Perguntas',
    title='Perguntas frequentes: repasse das lojas Cacau Show em Belém',
    desc='Respostas diretas sobre o repasse das lojas Cacau Show de Marambaia e Icoaraci, em Belém/PA: valores, o que está incluso, processo, equipe e aprovação.',
    h1='Perguntas frequentes sobre o repasse das lojas Cacau Show em Belém',
    lead='As dúvidas mais comuns de quem avalia assumir uma das duas lojas, com respostas diretas.',
    ficha=[('Marambaia', 'R$ 200.000', 1), ('Icoaraci', 'R$ 158.000', 1), ('Retorno da triagem', 'Até 2 dias úteis')],
    toc=[('faq', 'Todas as perguntas')],
    body='<section id="faq"><h2>Perguntas e respostas</h2>' + faq(FAQ_GERAL) + '</section><div class="callout">' + AVISO + '</div>',
    faqs=None, faq_in_body=True,
    crumbs=[('Início', '/'), ('Perguntas frequentes', None)],
    schema='faqpage', allfaq=FAQ_GERAL,
)

NAV = [('franquia-cacau-show-belem', 'Belém'), ('franquia-cacau-show-marambaia', 'Marambaia'), ('franquia-cacau-show-icoaraci', 'Icoaraci'),
       ('repasse-de-franquia-cacau-show', 'Como funciona'), ('quanto-custa-franquia-cacau-show', 'Quanto custa'), ('perguntas-frequentes', 'Perguntas')]
RELATED = {
    'franquia-cacau-show-belem': ['franquia-cacau-show-marambaia', 'franquia-cacau-show-icoaraci', 'repasse-de-franquia-cacau-show', 'quanto-custa-franquia-cacau-show'],
    'franquia-cacau-show-marambaia': ['franquia-cacau-show-icoaraci', 'quanto-custa-franquia-cacau-show', 'repasse-de-franquia-cacau-show', 'perguntas-frequentes'],
    'franquia-cacau-show-icoaraci': ['franquia-cacau-show-marambaia', 'quanto-custa-franquia-cacau-show', 'repasse-de-franquia-cacau-show', 'perguntas-frequentes'],
    'repasse-de-franquia-cacau-show': ['quanto-custa-franquia-cacau-show', 'franquia-cacau-show-belem', 'perguntas-frequentes', 'franquia-cacau-show-marambaia'],
    'quanto-custa-franquia-cacau-show': ['repasse-de-franquia-cacau-show', 'franquia-cacau-show-marambaia', 'franquia-cacau-show-icoaraci', 'perguntas-frequentes'],
    'perguntas-frequentes': ['franquia-cacau-show-belem', 'repasse-de-franquia-cacau-show', 'quanto-custa-franquia-cacau-show', 'franquia-cacau-show-marambaia'],
}
TITLES = {s: p['h1'] for s, p in PAGES.items()}
TITLES['franquia-cacau-show-belem'] = 'Franquia Cacau Show em Belém'
TITLES['franquia-cacau-show-marambaia'] = 'Loja Cacau Show na Marambaia'
TITLES['franquia-cacau-show-icoaraci'] = 'Loja Cacau Show em Icoaraci'
TITLES['repasse-de-franquia-cacau-show'] = 'Como funciona o repasse de franquia'
TITLES['quanto-custa-franquia-cacau-show'] = 'Quanto custa uma franquia Cacau Show'
TITLES['perguntas-frequentes'] = 'Perguntas frequentes sobre o repasse'

PIXEL = """<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','1125639163296575');fbq('track','PageView');
</script>"""

CHOC = dict(
    nav=NAV[:5], related=RELATED, titles=TITLES, brand='Repasse de Loja', brand_small='Cacau Show · Belém/PA', home='/',
    cta_href='/?utm_source=site&utm_medium=subpagina&utm_content=%s#lead-form-container', theme_css='', theme_color='#1c120d',
    pixel=PIXEL, og=OG, site=SITE, ga_page=None, og_alt='Repasse de loja Cacau Show em operação em Belém/PA', eyebrow='Repasse direto do franqueado', hero_note='Receita bruta, não é lucro. Transferência sujeita à aprovação da franqueadora.',
    cta_btn='Cadastrar meu interesse', cta_head='Quer ver o DRE completo?',
    cta_text='Cadastre seu interesse. Respondo pessoalmente em até 2 dias úteis e envio o termo de confidencialidade.',
    footer="""<p>Repasse direto do franqueado: lojas Cacau Show em operação na Marambaia e em Icoaraci, Belém/PA. Este é um site independente de repasse; não é um canal oficial da Cacau Show. A marca pertence aos seus titulares.</p>
<p>Faturamento citado é receita bruta dos últimos 12 meses, sem promessa de lucro ou retorno. A transferência depende da aprovação da franqueadora.</p>
<p><a href="/">Página inicial</a> · <a href="/perguntas-frequentes/">Perguntas frequentes</a> · © 2026</p>""",
)

def esc(s): return html.escape(s, quote=True)

def schema_json(slug, p, cfg=None):
    cfg = cfg or CHOC
    OGX, SITEX = cfg['og'], cfg['site']
    url = '%s/%s/' % (BASE, slug)
    qa = p.get('allfaq') or p.get('faqs') or []
    graph = [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['desc'], 'inLanguage': 'pt-BR',
         'isPartOf': {'@id': BASE + '/#website'}, 'primaryImageOfPage': OGX, 'dateModified': HOJE},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': (BASE + h if h else url)} for i, (n, h) in enumerate(p['crumbs'])]},
    ]
    if p['schema'] == 'article':
        graph.append({'@type': 'Article', '@id': url + '#article', 'headline': p['h1'], 'description': p['desc'], 'inLanguage': 'pt-BR',
                      'mainEntityOfPage': {'@id': url + '#webpage'}, 'datePublished': HOJE, 'dateModified': HOJE, 'image': OGX,
                      'author': {'@type': 'Organization', 'name': SITEX, 'url': BASE + '/'},
                      'publisher': {'@type': 'Organization', 'name': SITEX, 'url': BASE + '/'}})
    if p['schema'] == 'offer':
        graph.append({'@type': 'Offer', '@id': url + '#oferta', 'name': p['h1'], 'description': p['desc'], 'price': p['price'], 'priceCurrency': 'BRL',
                      'availability': 'https://schema.org/InStock', 'areaServed': {'@type': 'Place', 'name': p['local']}, 'url': url})
    if qa:
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'isPartOf': {'@id': url + '#webpage'}, 'inLanguage': 'pt-BR',
                      'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in qa]})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)

def render(slug, p, cfg=None):
    cfg = cfg or CHOC
    url = '%s/%s/' % (BASE, slug)
    cta = cfg['cta_href'] % slug
    ficha = ''.join('<div><dt>%s</dt><dd%s>%s</dd></div>' % (esc(t[0]), ' class="big"' if len(t) > 2 else '', esc(t[1])) for t in p['ficha'])
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (a, esc(t)) for a, t in p['toc'])
    crumbs = '<span aria-hidden="true">/</span>'.join(('<a href="%s">%s</a>' % (h, esc(n)) if h else '<span aria-current="page">%s</span>' % esc(n)) for n, h in p['crumbs'])
    nav = ''.join('<a href="/%s/"%s>%s</a>' % (s, ' aria-current="page"' if s == slug else '', esc(n)) for s, n in cfg['nav'])
    rel = ''.join('<li><a href="/%s/">%s</a></li>' % (s, esc(cfg['titles'][s])) for s in cfg['related'][slug])
    body = p['body']
    if p.get('faqs'):
        body += '<section id="faq"><h2>Perguntas frequentes</h2>' + faq(p['faqs']) + '</section>'
        p['toc']  # (toc já inclui faq)
    return '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{site}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="{theme_color}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
{theme_css}
<script type="application/ld+json">
{schema}
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-F6TLK2YJGE"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','G-F6TLK2YJGE');
</script>
{pixel}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{home}">{brand}<small>{brand_small}</small></a>
<nav aria-label="Principal">{nav}</nav>
<a class="btn sm" href="{cta}" data-cta="header">Quero saber mais</a>
</div></header>
<main>
<div class="hero"><div class="wrap">
<nav class="crumbs" aria-label="Você está em">{crumbs}</nav>
<div class="hero-grid">
<div><p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="cta-row"><a class="btn" href="{cta}" data-cta="hero">{cta_btn}</a><a class="btn line" href="#faq">Ver perguntas</a></div></div>
<div><dl class="fiche">{ficha}</dl><p class="fiche-note">{hero_note}</p></div>
</div></div></div>
<div class="wrap body">
<aside class="toc" aria-label="Neste guia"><p>Neste guia</p><ol>{toc}</ol></aside>
<article>{body}</article>
</div>
<section class="cta"><div class="wrap">
<div><h2>{cta_head}</h2><p>{cta_text}</p></div>
<div><a class="btn" href="{cta}" data-cta="final">{cta_btn}</a></div>
</div></section>
<div class="wrap more"><h2>Continue lendo</h2><ul>{rel}</ul></div>
</main>
<footer><div class="wrap">
{footer}
</div></footer>
<script>
document.addEventListener('click',function(e){{var a=e.target.closest('[data-cta]');if(a&&window.gtag){{gtag('event','cta_click',{{page:'{slug}',position:a.getAttribute('data-cta')}});}}}});
</script>
</body>
</html>
'''.format(title=esc(p['title']), desc=esc(p['desc']), url=url, site=esc(cfg['site']), og=cfg['og'], og_alt=esc(cfg.get('og_alt','')), schema=schema_json(slug, p, cfg), nav=nav, cta=cta, theme_color=cfg['theme_color'], theme_css=cfg['theme_css'], pixel=cfg['pixel'], home=cfg['home'], brand=cfg['brand'], brand_small=cfg['brand_small'], eyebrow=cfg['eyebrow'], cta_btn=cfg['cta_btn'], hero_note=cfg['hero_note'], cta_head=cfg['cta_head'], cta_text=cfg['cta_text'], footer=cfg['footer'],
           crumbs=crumbs, h1=esc(p['h1']), lead=esc(p['lead']), ficha=ficha, toc=toc, body=body, rel=rel, slug=slug)

def main():
    for slug, p in PAGES.items():
        assert len(p['title']) <= 65, (slug, len(p['title']))
        assert len(p['desc']) <= 160, (slug, len(p['desc']))
        os.makedirs(slug, exist_ok=True)
        open(os.path.join(slug, 'index.html'), 'w', encoding='utf-8').write(render(slug, p))
        print('ok', slug, len(p['title']), len(p['desc']))
    urls = [('/', '1.0'), ('/franquia-cacau-show-belem/', '0.9'), ('/franquia-cacau-show-marambaia/', '0.9'), ('/franquia-cacau-show-icoaraci/', '0.9'),
            ('/repasse-de-franquia-cacau-show/', '0.8'), ('/quanto-custa-franquia-cacau-show/', '0.8'), ('/perguntas-frequentes/', '0.7'), ('/circuito/', '0.7'), ('/circuito/aluguel-de-carrinhos-eletricos-infantis/', '0.6'), ('/circuito/comprar-circuito-infantil-em-operacao/', '0.6'), ('/circuito/circuito-infantil-a-venda-belem/', '0.7'), ('/circuito/perguntas-frequentes/', '0.5')]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        '  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>%s</priority>\n  </url>\n' % (BASE, u, HOJE, pr) for u, pr in urls) + '</urlset>\n'
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)

if __name__ == '__main__':
    main()
