"""Subpáginas do circuito infantil (/circuito/...). Reusa o gerador de tools/build_pages.py.
uso (na raiz do repo): python3 tools/build_circuito.py
Fatos: só circuito/dna-oferta-circuito.md e o que já está em circuito/index.html. Sem nome do shopping, aluguel ou lucro.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import BASE, HOJE, esc, faq, render

OGC = BASE + '/circuito/images/og-circuito.jpg'
S_OFERTA = 'circuito/circuito-infantil-a-venda-belem'
S_NEGOCIO = 'circuito/aluguel-de-carrinhos-eletricos-infantis'
S_COMPRAR = 'circuito/comprar-circuito-infantil-em-operacao'
S_FAQ = 'circuito/perguntas-frequentes'
T = {S_OFERTA: 'Circuito infantil à venda em Belém', S_NEGOCIO: 'Como funciona o aluguel de carrinhos elétricos',
     S_COMPRAR: 'O que conferir ao comprar um circuito', S_FAQ: 'Perguntas frequentes sobre o circuito'}
REL = {S_OFERTA: [S_NEGOCIO, S_COMPRAR, S_FAQ], S_NEGOCIO: [S_OFERTA, S_COMPRAR, S_FAQ],
       S_COMPRAR: [S_OFERTA, S_NEGOCIO, S_FAQ], S_FAQ: [S_OFERTA, S_NEGOCIO, S_COMPRAR]}

CIRC = dict(
    nav=[(S_OFERTA, 'À venda'), (S_NEGOCIO, 'Como funciona'), (S_COMPRAR, 'O que conferir'), (S_FAQ, 'Perguntas')],
    related=REL, titles=T, brand='FaçaAmigos', brand_small='Repasse do circuito · Belém/PA', home='/circuito/',
    cta_href='/circuito/?utm_source=site&utm_medium=subpagina&utm_content=%s#interesse', theme_css='<link rel="stylesheet" href="/assets/circuito.css">',
    theme_color='#0a2a31', pixel='', og=OGC, site='Repasse do circuito infantil — FaçaAmigos',
    og_alt='Caminhão de bombeiros elétrico infantil vermelho e moto, do circuito de carrinhos elétricos', ga_page='circuito',
    eyebrow='Repasse direto, sem intermediários',
    hero_note='Faturamento é receita bruta e média histórica de PDV, não é lucro nem garantia de resultado. Cessão sujeita à aprovação do shopping.',
    cta_btn='Quero ver os números', cta_head='Pronto para ver os números?',
    cta_text='Preencha o formulário na página do circuito. Respondo pessoalmente e envio o termo de sigilo antes dos documentos.',
    footer="""<p><b>FaçaAmigos</b> | Repasse do circuito de veículos elétricos infantis, Belém (PA). Contato: <a href="mailto:institutofacaamigos@gmail.com">institutofacaamigos@gmail.com</a>.</p>
<p>Os números são médias históricas de PDV e não constituem garantia de resultado futuro. A cessão do contrato depende da aprovação do shopping.</p>
<p><a href="/circuito/">Página do circuito</a> · <a href="/circuito/perguntas-frequentes/">Perguntas frequentes</a> · © 2026</p>""",
)

AVISO = ('<p>Faturamento é receita bruta e média histórica de PDV, não é lucro nem garantia de resultado futuro. '
         'A cessão do contrato depende da aprovação do shopping. Extratos, custos e contrato só depois do termo de sigilo.</p>')

STEPS = '''<ol class="steps">
<li><div><strong>Interesse e termo de sigilo</strong>Você preenche o formulário na página do circuito e assinamos o termo de sigilo.</div></li>
<li><div><strong>Documentos</strong>Pasta com extratos do PDV, lista de ativos com fotos e contrato.</div></li>
<li><div><strong>Visita</strong>Visita ao local fora do horário de pico.</div></li>
<li><div><strong>Proposta e shopping</strong>Proposta e aprovação da cessão pelo shopping. Aprovada, você assume.</div></li>
</ol>'''

PAGES = {}

PAGES[S_OFERTA] = dict(
    title='Circuito infantil à venda em Belém/PA: operação por R$ 75 mil',
    desc='Circuito de 9 carrinhos elétricos infantis em shopping na Av. Augusto Montenegro, Belém: média de R$ 14,7 mil por mês (PDV). Venda por R$ 75 mil.',
    h1='Circuito infantil à venda em Belém: 9 veículos elétricos por R$ 75 mil',
    lead='Operação em shopping na Av. Augusto Montenegro, com cerca de 3 meses de histórico de PDV. Fechada a cessão pelo shopping, você assume no dia seguinte, sob a sua marca.',
    ficha=[('Valor de venda', 'R$ 75.000', 1), ('Faturamento médio', 'R$ 14,7 mil por mês'), ('Veículos', '9'), ('Por veículo', 'cerca de R$ 1,6 mil por mês'), ('Histórico', 'cerca de 3 meses')],
    toc=[('numeros', 'Números'), ('frota', 'A frota'), ('inclui', 'O que está incluso'), ('vender', 'Por que estou vendendo'), ('crescer', 'Onde crescer'), ('processo', 'Processo'), ('faq', 'Perguntas')],
    body='''
<section id="numeros"><h2>Os números públicos</h2>
<div class="tbl"><table><caption>Média de setembro a novembro de 2026, medida pelo PDV. Receita bruta, não é lucro.</caption><tbody>
<tr><th>Valor de venda</th><td class="num">R$ 75.000</td></tr>
<tr><th>Faturamento médio por mês</th><td class="num">R$ 14,7 mil</td></tr>
<tr><th>Faturamento por veículo, por mês</th><td class="num">cerca de R$ 1,6 mil</td></tr>
<tr><th>Veículos</th><td class="num">9</td></tr>
<tr><th>Modelo de venda</th><td>Passeio avulso de 20 e 30 minutos, sem planos nem mensalidades</td></tr>
</tbody></table></div>
<p>O histórico é curto e eu digo isso de frente: são cerca de 3 meses de dados reais de PDV, que você confere nos extratos depois do termo de sigilo. Lucro e prazo de retorno não são publicados em página aberta.</p>
</section>
<section id="frota"><h2>A frota</h2>
<p>Nove veículos em uso diário: 4 pelúcias elétricas, moto, jipe, carro de bombeiros, SUV branco e esportivo amarelo. A lista completa de ativos, com foto de cada veículo, vem na pasta de documentos depois do termo de sigilo.</p>
<div class="shots">
<figure><img src="/circuito/images/circuito-caminhao-bombeiros.jpg" width="1400" height="1050" loading="lazy" alt="Caminhão de bombeiros elétrico infantil vermelho ao lado de uma moto, sobre o piso de madeira da pista"><figcaption>Foto real da operação. A marca no quiosque é da FaçaAmigos e não faz parte da venda.</figcaption></figure>
</div></section>
<section id="inclui"><h2>O que você assume e o que fica de fora</h2>
<p><strong>Incluído:</strong></p>
<ul><li>9 veículos elétricos e acessórios.</li>
<li>Estrutura da pista e equipamentos de apoio.</li>
<li>Cessão do contrato de locação com o shopping, sujeita à aprovação dele.</li>
<li>Procedimentos operacionais documentados.</li>
<li>Equipe atual: 2 funcionárias treinadas, em escala 12x36, com a transferência incluída.</li></ul>
<p><strong>Não incluído:</strong> marca e personagens da FaçaAmigos. Você opera sob marca própria. Você compra uma operação, não uma franquia nem uma licença de marca.</p>
</section>
<section id="vender"><h2>Por que estou vendendo com 3 meses de operação</h2>
<p>Montei este circuito em 2026 e hoje concentro capital e equipe nos Playgrounds, na Clínica e no Instituto. O circuito funciona e fatura, mas precisa de um operador dedicado para crescer, e esse não é mais o meu foco.</p>
</section>
<section id="crescer"><h2>Onde está o crescimento</h2>
<p>Nos fins de semana a ocupação é boa. Nos dias úteis a frota fica parada parte do tempo, e é aí que um operador dedicado ganha mais: parcerias com escolas, ações para horários de baixa, pacotes e comunicação própria. Não projeto número de crescimento, porque o histórico é curto. O equipamento é praticamente novo, sem reposição imediata.</p>
<p>Para entender o negócio por dentro, leia <a href="/circuito/aluguel-de-carrinhos-eletricos-infantis/">como funciona o aluguel de carrinhos elétricos infantis</a>.</p>
</section>
<section id="processo"><h2>Quatro etapas</h2>''' + STEPS + '''<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Quanto custa o circuito infantil à venda em Belém?', 'O valor de venda é R$ 75.000. É o valor agregado da operação: veículos, acessórios, estrutura da pista, equipamentos de apoio e cessão do contrato com o shopping, que depende da aprovação dele.'),
        ('Quanto o circuito fatura por mês?', 'Em média R$ 14,7 mil por mês, de setembro a novembro de 2026, medido pelo PDV. É receita bruta, não lucro, e o histórico é de cerca de 3 meses.'),
        ('O shopping pode recusar a cessão?', 'Pode. A cessão depende da aprovação do shopping, por isso é a última etapa antes de você assumir. Acompanho a conversa com o shopping junto com você.'),
        ('A equipe está inclusa?', 'Sim. São 2 funcionárias treinadas, em escala 12x36, com a transferência incluída.'),
        ('Posso usar a marca da FaçaAmigos?', 'Não. Marca e personagens não estão incluídos. Você opera sob marca própria.'),
    ],
    crumbs=[('Circuito', '/circuito/'), ('Circuito infantil à venda em Belém', None)], schema='offer', price='75000', local='Av. Augusto Montenegro, Belém, PA',
)

PAGES[S_NEGOCIO] = dict(
    title='Aluguel de carrinhos elétricos infantis: como funciona o negócio',
    desc='Como funciona o aluguel de carrinhos elétricos infantis em shopping: de onde vem a receita, quais custos pesar e onde estão os riscos.',
    h1='Aluguel de carrinhos elétricos infantis em shopping: como funciona o negócio',
    lead='Um circuito vende passeios curtos em veículos elétricos para crianças. A conta parece simples, mas depende do ponto, da frota e dos dias de semana. Este guia mostra o que pesar.',
    ficha=[('Modelo', 'Passeio avulso por tempo'), ('Duração no circuito à venda', '20 e 30 minutos'), ('Exemplo real, por veículo', 'cerca de R$ 1,6 mil por mês'), ('Exemplo real, circuito', 'R$ 14,7 mil por mês')],
    toc=[('modelo', 'O modelo'), ('receita', 'De onde vem a receita'), ('custos', 'Custos a levantar'), ('ritmo', 'Fim de semana x dias úteis'), ('riscos', 'Riscos'), ('exemplo', 'Um exemplo real'), ('faq', 'Perguntas')],
    body='''
<section id="modelo"><h2>O modelo</h2>
<p>O circuito é uma pista em shopping com veículos elétricos infantis: pelúcias, motos, jipes, carros. A criança paga por um passeio de poucos minutos, e o negócio vende esse tempo. Não é mensalidade nem plano: é venda avulsa, passeio a passeio.</p>
</section>
<section id="receita"><h2>De onde vem a receita</h2>
<p>A receita do mês é a soma dos passeios vendidos. Ela depende de três coisas: quantos veículos a pista tem, quantas horas por dia funciona e quanto da frota está ocupada em cada horário.</p>
<p>Por isso o faturamento por veículo é um número melhor para comparar operações do que o faturamento total: ele mostra quanto cada ativo rende.</p>
</section>
<section id="custos"><h2>Custos a levantar antes de decidir</h2>
<p>O faturamento não é o que sobra. Antes de comprar ou montar, levante:</p>
<ul><li>Custo do ponto no shopping (aluguel, condomínio, taxas) e reajustes previstos em contrato.</li>
<li>Equipe e escala necessárias para cobrir o horário de funcionamento.</li>
<li>Manutenção e reposição de baterias e veículos.</li>
<li>Energia, limpeza, seguros e meios de pagamento.</li>
<li>Comunicação e ações para atrair público em horários de baixa.</li></ul>
<p>Não existe um custo médio confiável para publicar aqui. Peça sempre os números reais da operação que está avaliando.</p>
</section>
<section id="ritmo"><h2>Fim de semana x dias úteis</h2>
<p>Em shopping, o fim de semana costuma encher e os dias úteis sobram. É assim na operação que tenho: ocupação boa nos fins de semana e frota parada parte do tempo nos dias úteis. Quem opera de perto pode trabalhar essa lacuna com parcerias com escolas, ações para horários de baixa, pacotes e comunicação própria.</p>
</section>
<section id="riscos"><h2>Riscos que você precisa pesar</h2>
<ul><li><strong>Contrato com o shopping.</strong> O ponto é concedido pelo shopping, e a cessão a um novo operador depende da aprovação dele.</li>
<li><strong>Desgaste da frota.</strong> Veículos e baterias têm vida útil. Pergunte o tempo de uso de cada ativo.</li>
<li><strong>Histórico curto.</strong> Poucos meses de dados não mostram um ano inteiro, com suas datas fortes e fracas.</li>
<li><strong>Dependência de presença.</strong> Quem vai gerir o dia a dia define boa parte do resultado.</li></ul>
</section>
<section id="exemplo"><h2>Um exemplo real</h2>
<p>O circuito que estou vendendo tem 9 veículos e faturou, em média, R$ 14,7 mil por mês entre setembro e novembro de 2026, medido pelo PDV: cerca de R$ 1,6 mil por veículo por mês. Vende passeios avulsos de 20 e 30 minutos. É receita bruta, não lucro, com cerca de 3 meses de histórico.</p>
<p>Veja a <a href="/circuito/circuito-infantil-a-venda-belem/">operação à venda</a> e o que <a href="/circuito/comprar-circuito-infantil-em-operacao/">conferir antes de comprar</a>.</p>
<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Como funciona o aluguel de carrinhos elétricos infantis em shopping?', 'A criança faz um passeio curto, de alguns minutos, em um veículo elétrico dentro de uma pista. O circuito vende esse tempo por passeio, sem plano nem mensalidade.'),
        ('Preciso ter experiência para operar um circuito?', 'Não é pré-requisito. Operações bem montadas têm procedimentos documentados. Quem aproveita melhor o potencial é quem vai estar presente na gestão.'),
        ('Um circuito de carrinhos elétricos dá lucro?', 'Não é possível afirmar. Faturamento não é lucro: custos de ponto, equipe e manutenção mudam o resultado. Nenhuma página aberta deve prometer retorno; peça os extratos e faça a conta com os seus custos.'),
        ('Quais são os principais riscos?', 'Dependência do contrato com o shopping, desgaste da frota, histórico curto de dados e necessidade de gestão presente.'),
    ],
    crumbs=[('Circuito', '/circuito/'), ('Como funciona o aluguel de carrinhos elétricos', None)], schema='article',
)

PAGES[S_COMPRAR] = dict(
    title='Comprar um circuito infantil em operação: o que conferir',
    desc='Checklist para comprar um circuito de carrinhos elétricos infantis já em operação: extratos do PDV, contrato com o shopping, frota, equipe e marca.',
    h1='Comprar um circuito infantil em operação: o que conferir antes de assinar',
    lead='Comprar uma operação em andamento evita montar do zero, mas só vale com os documentos certos. Esta é a lista de verificação, com qualquer vendedor.',
    ficha=[('Primeiro documento', 'Extratos do PDV'), ('Segundo', 'Contrato com o shopping'), ('Terceiro', 'Lista de ativos com fotos'), ('Quem decide a cessão', 'O shopping')],
    toc=[('lista', 'A lista'), ('alertas', 'Sinais de alerta'), ('aqui', 'O que entrego'), ('processo', 'Processo'), ('faq', 'Perguntas')],
    body='''
<section id="lista"><h2>O que conferir, item a item</h2>
<ol class="steps">
<li><div><strong>Extratos do PDV, mês a mês</strong>Peça os extratos, não um resumo. Separe fins de semana de dias úteis para ver onde está a ocupação.</div></li>
<li><div><strong>Contrato com o shopping</strong>Prazo, reajuste, regras de cessão e quem aprova. Sem aprovação do shopping, o negócio não se completa.</div></li>
<li><div><strong>Frota e ativos</strong>Lista com foto de cada veículo, tempo de uso, estado das baterias e o que precisa ser reposto em breve.</div></li>
<li><div><strong>Custos da operação</strong>Ponto, equipe, manutenção, energia, seguros. Faturamento não é o que sobra.</div></li>
<li><div><strong>Equipe</strong>Quem fica, em qual escala e sob quais condições. Confirme por escrito o que vai incluído.</div></li>
<li><div><strong>Marca e personagens</strong>Descubra o que é do vendedor e sai da operação. Você precisará de identidade própria.</div></li>
<li><div><strong>Concorrência do vendedor</strong>Pergunte se ele mantém operação parecida perto e se aceita cláusula de não concorrência.</div></li>
<li><div><strong>Visita</strong>Vá fora do horário de pico para ver a pista, a frota e a rotina sem encenação.</div></li>
</ol>
</section>
<section id="alertas"><h2>Sinais de alerta</h2>
<ul><li>O vendedor não mostra extratos ou só mostra um resumo.</li>
<li>Histórico curto vendido como se fosse média de longo prazo.</li>
<li>Promessa de lucro ou de retorno em prazo certo.</li>
<li>Pressa para fechar antes da visita ou da conversa com o shopping.</li>
<li>Equipe ou marca &quot;incluídas&quot; sem nada por escrito.</li></ul>
</section>
<section id="aqui"><h2>O que entrego nesta operação</h2>
<p>Depois do termo de sigilo envio extratos do PDV, custos e resultado da operação, o contrato com o shopping e a lista de ativos com fotos. O histórico é de cerca de 3 meses, e eu digo isso desde a primeira conversa. Mantenho um Playground no mesmo shopping e aceito cláusula de não concorrência, a combinar com você. Veja a <a href="/circuito/circuito-infantil-a-venda-belem/">operação à venda</a>.</p>
</section>
<section id="processo"><h2>Processo</h2>''' + STEPS + '''<div class="callout">''' + AVISO + '''</div></section>''',
    faqs=[
        ('Quais documentos pedir ao comprar um circuito infantil?', 'Extratos do PDV mês a mês, contrato com o shopping, lista de ativos com fotos, custos da operação e o que a equipe tem de vínculo.'),
        ('O shopping precisa aprovar a compra?', 'Sim, a cessão do contrato de locação depende da aprovação do shopping. Por isso ela é a última etapa antes de você assumir.'),
        ('Três meses de histórico bastam?', 'Mostram o ritmo atual, mas não um ano inteiro com datas fortes e fracas. Por isso não projeto crescimento, e você deve fazer a sua conta com os extratos.'),
        ('Posso usar a marca do vendedor?', 'Neste caso, não. Marca e personagens da FaçaAmigos não estão incluídos; você opera sob marca própria.'),
    ],
    crumbs=[('Circuito', '/circuito/'), ('O que conferir ao comprar', None)], schema='article',
)

FAQ_GERAL = [
    ('O que está à venda?', 'Um circuito de veículos elétricos infantis em shopping na Av. Augusto Montenegro, em Belém/PA, em operação, com 9 veículos, equipamentos, procedimentos documentados e cessão do contrato com o shopping.'),
    ('Quanto custa?', 'R$ 75.000. É o valor agregado da operação: veículos, acessórios, estrutura da pista, equipamentos de apoio e cessão do contrato, que depende da aprovação do shopping.'),
    ('Quanto fatura por mês?', 'Em média R$ 14,7 mil por mês, de setembro a novembro de 2026 (PDV), cerca de R$ 1,6 mil por veículo. É receita bruta e histórico de cerca de 3 meses.'),
    ('Qual é o lucro mensal?', 'Não publico lucro em página aberta. Custos e resultado vêm com os documentos, depois do termo de sigilo.'),
    ('Por que vender uma operação com 3 meses?', 'Concentro capital e equipe nos Playgrounds, na Clínica e no Instituto. O circuito funciona, mas precisa de um operador dedicado para crescer, e esse não é mais o meu foco.'),
    ('O shopping pode recusar a cessão?', 'Pode. A cessão depende da aprovação do shopping, por isso é a última etapa antes de você assumir. Acompanho a conversa com o shopping junto com você.'),
    ('Preciso ter experiência com circuito infantil?', 'Não é pré-requisito. A operação tem procedimentos documentados. Quem aproveita melhor o potencial é quem vai estar presente na gestão.'),
    ('A equipe está inclusa?', 'Sim. São 2 funcionárias treinadas, em escala 12x36, com a transferência incluída.'),
    ('Posso usar a marca e os personagens da FaçaAmigos?', 'Não. Marca e personagens não estão incluídos. Você opera sob marca própria.'),
    ('A FaçaAmigos tem um Playground no mesmo shopping. Isso concorre com o circuito?', 'Mantenho um Playground no mesmo shopping. São produtos diferentes: o Playground é um espaço de brincar, e o circuito é passeio em veículos elétricos. Aceito cláusula de não concorrência, a combinar com você.'),
    ('Como é o processo?', 'Quatro etapas: interesse e termo de sigilo, documentos, visita e proposta com aprovação da cessão pelo shopping.'),
]

PAGES[S_FAQ] = dict(
    title='Perguntas frequentes: circuito infantil à venda em Belém',
    desc='Respostas diretas sobre o circuito de carrinhos elétricos infantis à venda em Belém/PA: valor, faturamento, equipe, marca, shopping e processo.',
    h1='Perguntas frequentes sobre o circuito infantil à venda em Belém',
    lead='As dúvidas mais comuns de quem avalia assumir o circuito, com respostas diretas.',
    ficha=[('Valor de venda', 'R$ 75.000', 1), ('Faturamento médio', 'R$ 14,7 mil por mês'), ('Veículos', '9')],
    toc=[('faq', 'Todas as perguntas')],
    body='<section id="faq"><h2>Perguntas e respostas</h2>' + faq(FAQ_GERAL) + '</section><div class="callout">' + AVISO + '</div>',
    faqs=None, crumbs=[('Circuito', '/circuito/'), ('Perguntas frequentes', None)], schema='faqpage', allfaq=FAQ_GERAL,
)

def main():
    for slug, p in PAGES.items():
        assert len(p['title']) <= 65, (slug, len(p['title']))
        assert len(p['desc']) <= 160, (slug, len(p['desc']))
        os.makedirs(slug, exist_ok=True)
        open(os.path.join(slug, 'index.html'), 'w', encoding='utf-8').write(render(slug, p, CIRC))
        print('ok', slug, len(p['title']), len(p['desc']))

if __name__ == '__main__':
    main()
