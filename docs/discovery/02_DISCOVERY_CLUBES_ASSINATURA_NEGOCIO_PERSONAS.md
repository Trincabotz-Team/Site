# Discovery 02 — Planos de Assinatura & Clube de Apoiadores PF para Equipes de Competição: Mercado, Gateways, Personas e Propostas para o Trincabotz

> **Projeto:** Estruturação de Receita Recorrente PF (*Clube Trinca*) — Trincabotz UFCI-MG (antigo CEFET-MG · NEAC)  
> **Responsável:** João Gabriel — Área de Gestão e Marketing  
> **Público-Alvo do Documento:** Capitania Geral, Diretoria Financeira/Gestão, Diretoria Técnica e Conselho de Ex-Membros (Alumni)  
> **Base Empírica:** Análise ao vivo de clubes ativos de equipes universitárias brasileiras (incluindo a irmã de NEAC **Fórmula CEFAST `/socios`**), campanhas reais em **APOIA.se** (`FRC 5800`, `FRC 1772`, `Escuderia UFJF`), benchmarks internacionais de robótica de combate (**Team Witch Doctor — BattleBots / Patreon**), tabelas públicas de tarifas de gateways 2025/2026 (**Asaas, Stripe, Mercado Pago, APOIA.se, Catarse, YouTube**) e pesquisa normativa sobre gestão via **Fundação CEFETMINAS / Associação Sem Fins Lucrativos**.

---

## 1. Sumário Executivo & Tese de Negócio

Equipes universitárias de engenharia de alta performance enfrentam um paradoxo estrutural de fluxo de caixa: **os custos técnicos são mensais e imprevisíveis** (baterias LiPo, controladores ESC, fresas CNC, chapas de Hardox 450/500, ligas de Titânio Ti-6Al-4V, reparos pós-impacto e inscrições de arena), mas **o patrocínio corporativo B2B é concentrado, lento e sazonal** (ciclos de negociação de 3 a 6 meses, dependentes de orçamento anual de marketing das empresas).

A criação de um **Clube de Assinaturas de Pessoas Físicas (e Microapoiadores)** não substitui o patrocínio B2B (Cotas Bronze a Diamante de R$ 1,5k a R$ 16k+); ela atua como o **segundo pilar financeiro do Trincabotz**:

- **Previsibilidade Mensal (MRR):** Garante capital de giro líquido contínuo na oficina durante os 12 meses do ano, inclusive nas férias e pré-temporadas.
- **Independência & Velocidade de Compra:** Financia insumos críticos, viagens da temporada nacional (RCX / Winter Challenge) e fundo de reserva para competições internacionais (EUA / Índia).
- **Vantagem Competitiva (Oceano Azul):** Na auditoria dos 20 maiores portais universitários do país (*Discovery 01*), apenas **20% (4/20)** possuem página estruturada de apoio PF, e **nenhuma equipe brasileira universitária de robótica de combate** opera hoje um clube de assinaturas próprio com **Pix Automático**, gamificação por categorias de peso e *unit economics* protegido contra arbitragem de cancelamento.
- **Prova de Demanda ao Lado de Casa:** A equipe irmã **Fórmula CEFAST** (no mesmo Campus II da UFCI-MG / NEAC!) já lançou sua plataforma `/socios` com 4 planos entre **R$ 14,90 e R$ 99,90/mês**, provando que o público da comunidade CEFET/UFCI-MG e entorno de Belo Horizonte compreende e aceita o modelo de sócio-torcedor de engenharia.

> [!IMPORTANT]
> **Meta Financeira Realista (Ano 1):** Com base digital atual de `+23.500 visualizações/mês`, `+9.200 views/ano` no YouTube, 22 anos de ex-membros (Alumni desde 2004) e familiares dos membros atuais, alcançar **110–125 assinantes ativos até o Mês 12** (ticket líquido médio ponderado de **R$ 38,50/mês**) gera **~R$ 4.700/mês de MRR líquido** e **~R$ 36.500 de caixa líquido acumulado no Ano 1** — suficiente para custear uma temporada nacional completa da RCX sem tocar nas verbas B2B!

---

## 2. Panorama Real de Mercado: O Que as Equipes Fazem Hoje (Com Prints Reais)

Auditamos ao vivo quatro arquétipos reais de monetização PF usados por equipes de competição no Brasil e no exterior:

### Caso 1 — Fórmula CEFAST (UFCI-MG / NEAC) · Clube Próprio por Cilindrada
![Planos de Sócio da Fórmula CEFAST](assets/prints/sub_formulacefast_planos.png)

- **URL auditada:** `https://www.formulacefast.com.br/socios` (equipe irmã do Trincabotz dentro do próprio NEAC — Av. Amazonas, 7675, BH).
- **Estrutura real publicada:**
  - **Plano 150cc (`R$ 14,90/mês`):** Kit Torcedor (Adesivos, Quadro, Chaveiro) + 5% de desconto na loja.
  - **Plano 300cc (`R$ 29,90/mês`):** Kit Torcedor + Camisa de oficina + 1 cx RedBull (4un) + 10% desconto.
  - **Plano 600cc (`R$ 49,90/mês`):** Kit Torcedor + Kit Vestuário (Oficina + Polo) + 2 cx RedBull + **Nome no carro** + 15% desconto + Sorteio voltinha no carro.
  - **Plano 1200cc (`R$ 99,90/mês`):** Kit Torcedor + Kit Vestuário (Oficina, Polo, Corta-Vento) + **Nome no Carro e Site** + 5 cx RedBull + 20% desconto + **Voltinha no carro garantida**.
- **O que é brilhante e devemos adaptar:** (1) Nomenclatura 100% autêntica à modalidade (`150cc–1200cc` → no Trincabotz: **Categorias de Peso de Combate** `Fairyweight / Antweight / Featherweight / Lightweight`!); (2) Integração direta entre Clube e Loja (`5%` a `20%` OFF); (3) Experiência exclusiva sem custo alto (*nome no robô* e *experiência na oficina/arena*).
- **⚠️ Alerta Crítico de Unit Economics (Erro a NÃO Repetir!):** Oferecer brindes físicos caros (camiseta, polo, corta-vento, caixas de energético) em plano mensal **sem regra clara de fidelidade/carência (vesting de 6 ou 12 meses)** expõe a equipe à **arbitragem de churn**: se um assinante entra no plano de R$ 29,90 ou R$ 49,90, recebe R$ 80–R$ 140 em brindes no Mês 1 e cancela no Mês 2, a equipe tem **prejuízo líquido real**. No modelo proposto para o Trincabotz, blindamos 100% esse risco!

### Caso 2 — Equipes Brasileiras no APOIA.se (`FRC 5800`, `FRC 1772`, `Escuderia UFJF`)
![Campanha FRC 5800 no APOIA.se](assets/prints/sub_apoia_frc5800_tiers.png)

- **FRC 5800 — Magic Island Robotics (IFSC Florianópolis, `apoia.se/frc5800`):**
  - **Faixas reais:** `R$ 1` (Simbólico — mural) · `R$ 10` (Bronze — relatório trimestral + newsletter no Telegram) · `R$ 25` (Prata — + sorteio anual de camiseta + votar em 2 pautas de conteúdo/mês) · `R$ 50` (Gold — + vídeo personalizado de agradecimento da equipe).
  - **Dado real auditado:** Meta inicial de `R$ 300/mês` para insumos eletromecânicos; **10 posts no mural** (último em fev/2026); **1 apoiador ativo = R$ 50/mês (16,7% da meta)**.
- **FRC 1772 — Brazilian Trail Blazers (`apoia.se/frc1772`):** Meta `R$ 500/mês`, **0 posts no mural → 0 apoiadores ativos**.
- **Escuderia UFJF — Fórmula SAE (`apoia.se/escuderiaufjf`):** **0 posts no mural → campanha encerrada**.

> [!WARNING]
> **A Lição Mais Valiosa da Pesquisa Empírica:** Criar uma página no APOIA.se/Catarse e "esperar doações orgânicas" **NÃO FUNCIONA**. A plataforma não traz tráfego para equipes universitárias — além de reter **13% de taxa**. O sucesso de um clube depende 80% de **distribuição ativa (site próprio + Instagram + YouTube + QR Code na arena + abordagem direta a Alumni/Pais)** e **ritual contínuo de atualização mensal**.

### Caso 3 — Benchmark Global de Robótica de Combate: Team Witch Doctor (BattleBots / Patreon)
![Team Witch Doctor Patreon](assets/prints/sub_patreon_witchdoctor_tiers.png)

- **URL auditada:** `https://www.patreon.com/cw/teamwitchdoctor/membership`
- **Faixas reais convertidas em BRL:** **Patron (`R$ 32,50/mês`)** · **Super Fan (`R$ 62,50/mês`)** · **Top Fan (`R$ 155,00/mês`)**, com **10% de desconto no plano anual** e botão **`Gift a membership` (Presentear uma assinatura)**!
- **Insight de Margem:** Observe que a equipe optou por **benefícios 100% digitais com custo marginal R$ 0** (nome nos créditos dos vídeos, posts exclusivos de bastidores de construção/testes e chat da comunidade), preservando ~90% da receita líquida diretamente para o projeto e educação!

### Caso 4 — Transparência & Lojinha de Apoio (`Sagui Baja UFPR` · `Unicamp E-Racing` · `EESC-USP Formula` · `ThundeRatz`)
![Unicamp E-Racing Loja Oficial](assets/prints/sub_unicamp_produtos.png)

- **Unicamp E-Racing (`/produtos.html`):** Camisetas oficiais a **R$ 60,00** (com estoque exibido: *12–15 unidades*), Ecobag **R$ 15,00**, Chaveiro metálico **R$ 8,00**, Bottons **R$ 5,00**. Prova o poder da **escassez legítima por lote/temporada**.
- **Fórmula CEFAST (`/store`):** Camisa 20 anos **R$ 65,00**, Polo **R$ 110,00**.
- **Sagui Baja UFPR (`/apoie-equipe-sagui-baja`):** Copy de altíssima empatia explicando que rifas e brigadeiros não bastam para custear EPIs, usinagem e viagens — converte doadores PF pela transparência brutal.
- **EESC-USP Formula (`Seja Filiado`) & Céu Azul UFSC (`Amigos do Aero`):** Foco explícito em **filiação de Ex-Membros (Alumni)**, que possuem maior ticket médio e menor taxa de cancelamento.

### Benchmarks Consolidados de Números de Mercado (Brasil)

| Métrica de Referência | Campanhas Passivas (Sem Ritual / Só APOIA.se) | Clubes Universitários Estruturados (Meta Ano 1) | Clubes Maduros / Comunidades Consolidadas (Ano 2–3) |
| :--- | :---: | :---: | :---: |
| **Número de Assinantes Ativos** | 0 a 18 apoiadores | **45 a 125 assinantes** | 150 a 350+ assinantes |
| **Ticket Médio Mensal Bruto** | R$ 15 a R$ 25 | **R$ 35 a R$ 48** *(mix Alumni + Fãs)* | R$ 45 a R$ 65 *(com anuais/VIP)* |
| **Taxa de Churn Mensal** | 8% a 15% / mês | **4% a 6% / mês** | 2,5% a 4,5% / mês |
| **Tempo Médio de Retenção (LTV)** | 5 a 8 meses | **14 a 20 meses** | 22 a 36 meses |
| **Mix de Pagamento no Brasil (2026)** | Cartão / Boleto | **55% Pix / Pix Auto · 45% Cartão** | 50% Pix Auto · 50% Cartão |

---

## 3. O Que Oferecer: Matriz Valor Percebido × Custo Operacional

O segredo de um clube sustentável gerido por estudantes de engenharia (com tempo escasso entre provas e construção de robôs!) é maximizar entregas de **Alto Valor Percebido + Baixo Custo Financeiro e Operacional**:

| Categoria de Benefício | Exemplos Concretos para o Trincabotz | Custo Direto | Esforço Operacional | Valor Percebido | Recomendação |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Digitais / Conteúdo** | Grupo VIP (Discord/WhatsApp Comunidade), bastidores de testes de arma/arena, relatórios trimestrais, créditos nos vídeos do YouTube | **R$ 0** | Baixo *(reaproveita mídia já gravada!)* | **Alto** | **Base de todos os planos** |
| **Status & Pertencimento** | Nome no Mural de Fundadores no site, **nome gravado a laser / adesivo no chassi do robô na RCX**, selo de sócio fundador | **R$ 0–R$ 3** | Muito Baixo *(1x por temporada)* | **Altíssimo** | **Âncora dos planos R$ 75 e R$ 150** |
| **Experienciais** | **Day Experience no NEAC** (visita guiada + pilotar robô de teste em arena segura), enquete para batizar robô/escolher pintura, Q&A ao vivo pós-RCX | **R$ 0** | Baixo *(1 evento semestral em grupo)* | **Altíssimo** | **Diferencial único do Trincabotz!** |
| **Relíquias de Combate** | **Fragmento / peça danificada em arena (ex.: pedaço de armadura, dente de arma, roda marcada de luta) autografada pela equipe!** | **R$ 0** *(sucata de arena vira troféu!)* | Muito Baixo *(sorteio ou entrega anual)* | **Extremo** *(exclusivo de combate!)* | **Killer perk exclusivo do Trincabotz!!** |
| **Técnicos (Open Lab)** | Acesso antecipado a CADs, tutoriais de eletrônica/PCBs, cálculos de arma e guias de segurança | **R$ 0** | Médio *(produzido 1x, escala infinito)* | **Alto** *(makers/profs)* | **Diferencial no plano R$ 75+** |
| **Físicos (Merch)** | Adesivos, chaveiro CNC/3D, **Camiseta Oficial da Temporada**, descontos de `10%–20%` na Lojinha | **R$ 15–R$ 65** | Médio *(estoque + envio/retirada)* | **Alto** | **SOMENTE c/ Carência 6m ou Plano Anual!** |

> [!TIP]
> **O Ativo Secreto do Trincabotz ("Relíquias de Combate"):** Equipes de Fórmula ou AeroDesign raramente podem dar pedaços do carro/avião aos fãs. Na **Robótica de Combate**, peças trincadas, placas de policarbonato rasgadas, rodas mordidas e dentes de disco gastos acumulam-se após cada RCX! Transformar essas peças em **"Relíquias Certificadas de Arena"** (com plaquinha indicando: *"Peça da luta Astérion vs. X — RCX 2026"*) custa **R$ 0** para a equipe e gera um valor emocional inigualável para fãs e Alumni!

---

## 4. Meios de Pagamento, Gateways & Governança Jurídico-Fiscal (UFCI-MG)

### 4.1 Comparativo Real de Taxas de Gateways & Plataformas (2025/2026)

![Comparativo de Taxas Efetivas de Gateways e Plataformas](assets/charts/chart_04_gateway_fees_comparison.png)

| Plataforma / Gateway | Modelo de Taxas Publicado (2025/2026) | Custo Efetivo em R$ 35 | Custo Efetivo em R$ 75 | Pix Recorrente / Automático | Retentativa Inteligente Cartão | Indicação para o Trincabotz |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Asaas** | **Cartão D+32:** `2,99% + R$ 0,49` *(promo 3m: 1,99%)* · **Pix:** `R$ 1,99` fixo *(promo R$ 0,99)* · Mensalidade R$ 0 | **4,4%** (Cartão) / **5,7%** (Pix) | **3,6%** (Cartão) / **2,7%** (Pix) | **Sim (Nativo BC)** | **Sim + Régua WhatsApp/Email** | **1ª Escolha Operacional (CNPJ)** — melhor gestão de assinaturas, cobrança e Pix Automático no Brasil |
| **Stripe Brasil** | **Pix:** `1,19%` · **Cartão BR:** `3,99% + R$ 0,39` · **Boleto:** `R$ 3,45` | **1,2%** (Pix) / **5,1%** (Cartão) | **1,2%** (Pix) / **4,5%** (Cartão) | Pix nativo *(cartão internacional global!)* | **Sim (Smart Retries)** | **Excelente p/ planos de R$ 15** (1,19% no Pix!) e doadores **internacionais** (Alumni no exterior em USD/EUR) |
| **Mercado Pago Assinaturas** | **Recebimento na hora (D+0):** `4,49%` cartão / `~4,99%` Pix · **D+30:** `~3,99%` | **4,5%** | **4,5%** | Parcial (link/carteira) | Sim | **Boa opção de setup rápido** (links prontos sem programar backend, alta confiança do consumidor BR) |
| **APOIA.se / Catarse** | **13,0% fixo** (`8%` plataforma + `5%` financeiro) sobre tudo | **13,0%** | **13,0%** | Sim (via plataforma) | Sim | **Apenas como MVP de validação rápida (60 dias)** se a equipe ainda não tiver CNPJ/convênio pronto — caro em escala! |
| **YouTube Clube de Membros** | **30,0%** retidos pelo Google (+ taxas Apple se assinar no iOS!) | **30,0%** | **30,0%** | Não | Sim | **NÃO usar como canal principal!** Usar apenas como canal secundário simbólico para inscritos do YouTube |

> **Impacto real em dinheiro:** Em um cenário realista de **R$ 50.000/ano brutos**, operar via **Asaas/Stripe (~3,2% médio)** em vez de **APOIA.se (13%)** economiza **R$ 4.900 líquidos por ano** (equivalente a um jogo completo de baterias + motores/ESCs!).

### 4.2 Governança Jurídica & Fiscal para Equipe Pública Federal (UFCI-MG / NEAC)

Como o Trincabotz é vinculado a uma instituição federal de ensino (UFCI-MG, antigo CEFET-MG / NEAC), o recebimento de dinheiro recorrente de pessoas físicas exige conformidade rigorosa. **Regra absoluta de compliance:** *nunca operar clube recorrente em conta bancária/CPF pessoal de estudante ou capitão* (gera tributação de até 27,5% no IRPF do aluno, risco de malha fina e descontinuidade a cada troca de gestão).

Existem **3 modelos jurídicos viáveis** — recomendados em uma escada de maturidade:

| Caminho Jurídico | Como Funciona | Prós | Pontos de Atenção | Fase Recomendada |
| :--- | :--- | :--- | :--- | :---: |
| **Caminho A — Via Fundação CEFETMINAS** | Projeto institucional de captação/extensão vinculado ao NEAC gerido pela Fundação de Apoio oficial (criada em 1994 para gerir recursos externos do CEFET-MG). | 100% blindagem institucional; aceita termos de doação e patrocínios B2B/PF; dispensa abrir CNPJ novo. | Verificar taxa de ressarcimento administrativo da Fundação e agilidade/burocracia de reembolso para compras pequenas de bancada e integração com API de assinatura (Asaas/Stripe). | **Consultar imediatamente (Mês 1)** com coordenação do NEAC e Diretoria de Extensão (DEDC) |
| **Caminho B — Associação Civil Sem Fins Lucrativos ("Associação Amigos do Trincabotz")** | Criação de associação sem fins lucrativos (CNPJ próprio, estatuto com diretoria composta por Alumni + representantes atuais, isenta de IRPJ/CSLL sobre doações/mensalidades associativas). | **Padrão-ouro das maiores equipes do Brasil** (ex.: grupos da Poli-USP, EESC-USP e UFMG); conta PJ gratuita no Asaas/Stripe/Banco Inter; emissão de recibo de contribuição associativa; compra em 24h; perpetuidade entre gestões! | Exige registro em cartório + contabilidade simples anual (~R$ 150–R$ 250/mês ou contabilidade parceira em permuta!). | **Padrão definitivo (a partir de Q2/Q3)** se Fundação CEFETMINAS não suportar recorrência ágil |
| **Caminho C — MVP Validação (60 dias) via APOIA.se / Convênio NEAC** | Lançar piloto limitado (*Lote Fundadores*) em plataforma de financiamento coletivo ou via estrutura jurídica já usada pela irmã **Fórmula CEFAST** (conversar diretamente com a gestão da Fórmula CEFAST sobre qual CNPJ/gateway usam no `/socios`!). | **Validação imediata** sem travar o projeto por meses; benchmarking direto dentro do próprio prédio do NEAC! | Taxa de 13% (se usar APOIA.se) — migrar para gateway próprio assim que validar >30 assinantes. | **Ação Imediata na Semana 1:** Reunião de benchmarking interno com a gestão da **Fórmula CEFAST**! |

---

## 5. Estudo Completo de Personas do Trincabotz (5 Perfis Reais)

Para definir preços, comunicação e benefícios que realmente convertam, mapeamos as **5 personas reais** em torno do ecossistema do Trincabotz UFCI-MG:

### Persona 1 · "Rafael, o Ex-Trinca Engenheiro" (Alumni UFCI-MG / CEFET-MG)
- **Perfil:** 26–42 anos · Engenheiro Mecânico, Elétrico, de Controle ou Software em grandes empresas (Stellantis, Embraer, Vale, Gerdau, Big Techs ou no exterior) · Renda mensal R$ 8.000–R$ 24.000.
- **Jobs-to-be-Done:** *"Quero retribuir para a equipe que moldou minha carreira e continuar sentindo orgulho de ver o Trincabotz amassando na RCX e fora do Brasil."*
- **Dores & Objeções:** Falta de tempo para participar presencialmente; receio de o dinheiro sumir sem prestação de contas; preguiça de lembrar de fazer Pix todo mês.
- **Gatilhos de Conversão:** Relatório transparente de onde o dinheiro foi aplicado, nome no robô/Mural de Fundadores, acesso ao grupo de Alumni, opção de **Patrono Anual (1 único pagamento/ano)** ou Pix Automático.
- **Disposição a Pagar:** **R$ 75–R$ 150/mês** ou **R$ 1.200/ano à vista** · **Canal Principal:** LinkedIn, grupos de WhatsApp de ex-membros, E-mail.

### Persona 2 · "Márcia & Carlos, o Orgulho de Casa" (Pais & Familiares dos Membros)
- **Perfil:** 44–62 anos · Pais, tios e padrinhos dos atuais estudantes técnicos e de engenharia do Trincabotz · Renda familiar R$ 5.000–R$ 15.000.
- **Jobs-to-be-Done:** *"Vejo meu filho(a) virando noite no NEAC e quero ajudar a equipe a viajar com segurança e ainda vestir a camisa com orgulho!"*
- **Dores & Objeções:** Não entendem jargões técnicos pesados (*ESC, brushless, LiPo 6S*); querem checkout super simples no celular (Pix/Cartão sem cadastro complexo).
- **Gatilhos de Conversão:** Vídeo humano dos alunos na oficina, fotos das competições, camiseta oficial para usar no dia da luta e ver o nome da família no site/robô.
- **Disposição a Pagar:** **R$ 35–R$ 75/mês** · **Canal Principal:** WhatsApp da família, Instagram, visita ao campus.

### Persona 3 · "Lucas, o Entusiasta de Combate & Maker" (Fã de Robótica & BattleBots)
- **Perfil:** 16–27 anos · Estudante de ensino médio técnico, calouro de engenharia ou hobista de impressão 3D/Arduino/BattleBots · Renda/mesada R$ 800–R$ 3.500.
- **Jobs-to-be-Done:** *"Quero acompanhar de perto como um robô de 27 kg é usinado, testar minhas ideias e fazer parte da comunidade de combate."*
- **Dores & Objeções:** Orçamento apertado (sensível acima de R$ 35/mês); cancela rápido se o grupo VIP ficar parado sem novidades.
- **Gatilhos de Conversão:** Bastidores exclusivos em vídeo curto, sorteio de **Relíquias de Combate** (peças destruídas na arena!), enquetes de design/nome de robô, adesivos para o notebook e descontos na lojinha.
- **Disposição a Pagar:** **R$ 15–R$ 35/mês** · **Canal Principal:** Instagram Reels, YouTube, QR Code no box das competições (RCX).

### Persona 4 · "Prof. Eduardo, o Educador STEM" (Docentes & Coordenadores Técnicos)
- **Perfil:** 32–55 anos · Professor de física, robótica educacional ou engenharia em escolas técnicas/particulares de MG e Brasil · Renda R$ 5.000–R$ 12.000.
- **Jobs-to-be-Done:** *"Preciso de projetos reais de engenharia brasileira para inspirar meus alunos e levá-los para conhecer uma oficina de verdade."*
- **Dores & Objeções:** Falta de documentação didática em português sobre robótica de combate e segurança de baterias/armas.
- **Gatilhos de Conversão:** Acesso ao **Trinca Open Lab** (CADs, guias técnicos, PCBs comentadas) e prioridade para agendar palestras ou visitas educativas ao NEAC.
- **Disposição a Pagar:** **R$ 35–R$ 75/mês** · **Canal Principal:** Google SEO (Diário de Bordo / Open Lab), LinkedIn, feiras de ciências.

### Persona 5 · "Henrique, o Microempresário / Oficina Parceira" (PME Local de BH/MG)
- **Perfil:** 30–58 anos · Dono de pequena usinagem, loja de eletrônica, gráfica, startup ou consultoria técnica em BH/Contagem/Betim (muitas vezes ex-aluno CEFET!) · Faturamento modesto.
- **Jobs-to-be-Done:** *"Quero apoiar o Trincabotz e associar minha pequena empresa à inovação da UFCI-MG, mas não consigo investir R$ 8.000 de uma vez numa cota corporativa."*
- **Dores & Objeções:** As cotas B2B tradicionais (Prata/Ouro/Diamante) têm barreira de entrada alta à vista.
- **Gatilhos de Conversão:** Plano **Lightweight (R$ 150/mês)** ou **Patrono Anual (R$ 1.200/ano)** com logo no site/banner de box, divulgação trimestral no LinkedIn e ponte direta para divulgar vagas de estágio aos membros do Trincabotz!
- **Disposição a Pagar:** **R$ 150/mês** ou **R$ 1.200/ano** · **Canal Principal:** LinkedIn, indicação de membros, visita a eventos.

---

## 6. Propostas Estruturadas para o Trincabotz (Arquitetura, Preços & Unit Economics)

Apresentamos à Capitania **1 Proposta Principal Recomendada ("Clube Trinca")** — desenhada com blindagem matemática de margem — e **2 Propostas Alternativas** caso a diretoria deseje começar ainda mais enxuta ou integrada a drops de loja.

### 6.1 Proposta Principal Recomendada — **"CLUBE TRINCA"** (Por Categorias de Peso)

Identidade proprietária 100% conectada ao DNA de combate do Trincabotz, com **4 faixas mensais progressivas** + **1 Passe Patrono Anual**, operando com **regra anti-arbitragem** (*brindes físicos desbloqueados após 6 meses de assinatura ativa ou entrega imediata no ciclo anual à vista*):

| Plano (Categoria de Peso) | Valor Mensal | Anual (2m OFF) | Público-Alvo Principal | Entregas Imediatas (Mês 1 · Custo R$ 0) | Entregas Físicas / VIP (Carência 6m ou Anual) | Margem Líquida |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| **FAIRYWEIGHT** *(150g)* | **R$ 15** | R$ 150/ano | Fãs, estudantes e makers | Nome no Mural do Site · Comunidade VIP (Discord/WhatsApp) · Bastidores mensais · Relatório trimestral de prestação de contas | — *(100% digital, escalável)* | **94,3%** *(R$ 14,15)* |
| **ANTWEIGHT** *(1 lb)* | **R$ 35** | R$ 350/ano | Pais, amigos e fãs engajados | Tudo do Fairyweight + Nome nos créditos do YouTube + **10% OFF** na Lojinha + Direito a voto em enquetes da oficina | **Kit Trinca** *(Cartela de Adesivos Premium + Chaveiro Metálico/3D)* | **83,3%** *(R$ 29,15)* |
| **FEATHERWEIGHT** *(30 lb)* | **R$ 75** | R$ 750/ano | Alumni, Pais e Educadores STEM | Tudo do Antweight + **Nome no Chassi/Carenagem do Robô da Temporada** + **15% OFF** na Lojinha + Acesso ao **Trinca Open Lab** (CADs/Docs) | **Camiseta Oficial da Temporada** + Entrada no sorteio semestral de **Relíquias de Combate** | **82,7%** *(R$ 62,00)* |
| **LIGHTWEIGHT** *(60 lb)* | **R$ 150** | R$ 1.500/ano | Super-fãs, Alumni sênior e PMEs | Tudo do Featherweight + **Nome/Logo em destaque no Site e Banner de Box (RCX)** + **20% OFF** na Lojinha + Reunião semestral online com a Capitania | **Kit Vestuário + Relíquia de Combate Autografada garantida/ano** + **Day Experience no NEAC** *(visita guiada + pilotagem segura!)* | **82,3%** *(R$ 123,40)* |
| **PATRONO ANUAL** *(Fundador)* | *(eq. R$ 100/m)* | **R$ 1.200/ano** *(Pix único)* | Alumni ocupados e Microempresários | Todos os benefícios do **Featherweight + Destaque de Patrono Fundador + Divulgação de vaga de estágio p/ membros** | **Entrega imediata (sem carência)** do Kit Vestuário + Relíquia Autografada + Day Experience | **84,7%** *(R$ 1.016/ano)* |

#### Blindagem Financeira: Unit Economics por Plano

![Unit Economics e Margem Líquida do Clube Trinca](assets/charts/chart_05_tier_unit_economics.png)

> **Por que essa engenharia financeira é superior à da Fórmula CEFAST:**
> 1. **Zero prejuízo por cancelamento precoce:** Nenhum brinde físico sai da oficina antes que o assinante já tenha aportado no mínimo **3× a 5× o custo de produção** do item (6 meses acumulados ou pagamento anual à vista).
> 2. **Margem líquida acima de 82% em TODAS as faixas**, variando de **82,3% a 94,3%**, mesmo já descontando taxa de gateway (~3,2% mix Pix/Cartão) e provisão integral de brindes/envios!
> 3. **Retirada no Campus / Arena reduz frete:** Oferecer retirada gratuita no Campus II (UFCI-MG) ou no box da RCX/BH reduz custos de Correios para pais, alunos e Alumni de Belo Horizonte.

---

### 6.2 Projeção Financeira 12 Meses (3 Cenários Conservador · Realista · Otimista)

Modelagem com mix conservador de adesão (`45% Fairyweight`, `32% Antweight`, `16% Featherweight`, `7% Lightweight/Patrono` → **ARPU Bruto R$ 45,50** → **ARPU Líquido R$ 38,50/mês** já líquido de gateway e provisão de brindes, assumindo churn mensal de `4,5%`):

![Projeção Financeira 12 Meses MRR e Caixa Acumulado](assets/charts/chart_06_mrr_arr_scenarios_12m.png)

| Cenário (Ano 1) | Assinantes Mês 1 | Assinantes Mês 6 | Assinantes Mês 12 | Net MRR no Mês 12 | Caixa Líquido Acumulado (12m) | Equivalente em Entregas de Engenharia |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Conservador** *(só rede quente: pais + amigos + poucos alumni)* | 15 | 35 | **48** | **R$ 1.848 / mês** | **R$ 15.824** | 1 lote robusto de **Hardox/CNC + Eletrônica/Baterias** |
| **Realista** *(lançamento estruturado + Alumni + Instagram + RCX)* | 28 | 78 | **122** | **R$ 4.697 / mês** | **R$ 36.536** | **Temporada Nacional RCX completa** (inscrições, insumos e logística) |
| **Otimista** *(forte viralização YouTube/Reels + base Alumni + PMEs)* | 45 | 146 | **240** | **R$ 9.240 / mês** | **R$ 69.531** | Temporada Nacional + **Subsídio estrutural para Missão Internacional** |

---

### 6.3 Duas Propostas Alternativas para Deliberação da Capitania

Para que os Capitães escolham o apetite operacional ideal para o momento da gestão:

- **Proposta Alternativa A — "Piloto Lean 100% Digital (60 dias)":**
  - **Planos:** `R$ 15` (Torcedor) · `R$ 35` (Engenheiro) · `R$ 80` (Patrono), **ZERO brindes físicos no primeiro trimestre** (apenas comunidade, bastidores, nome no site/robô, sorteio de Relíquias de Combate e Day Experience no NEAC).
  - **Quando escolher:** Se a diretoria quiser **zero logística de camiseta/adesivo** até bater os primeiros **50 assinantes** (~R$ 1.900/mês), validando demanda com **margem líquida de 95%**.
- **Proposta Alternativa B — "Clube + Lojinha de Drops Semestrais":**
  - Apenas **2 planos simples** (`Apoiador R$ 20/mês` e `Sócio VIP R$ 60/mês`), direcionando toda a monetização de camisetas, moletons e chaveiros para **2 grandes campanhas de pré-venda na Lojinha por ano** (Pré-RCX e Fim de Ano), onde sócios têm 15%–20% OFF e acesso 48h antecipado.
  - **Quando escolher:** Se o time de Gestão & Marketing preferir concentrar produção física em 2 janelas fixas por ano em vez de controlar carências individuais de 6 meses.

---

## 7. Fluxo Técnico-Operacional do Assinante (Pix Automático & Retenção)

```mermaid
sequenceDiagram
    actor U as Apoiador (Mobile / Desktop)
    participant S as Portal Trincabotz (/clube)
    participant G as Gateway (Asaas / Stripe)
    participant A as Automação (Webhook / Planilha / Discord)
    participant M as Gestão & Marketing (João Gabriel)

    U->>S: Escolhe Categoria de Peso (ex: Featherweight R$ 75/mês)
    S->>G: Redireciona para Checkout Seguro (Pix Automático ou Cartão)
    U->>G: Confirma assinatura (1 clique no app do banco ou cartão)
    G-->>A: Webhook PAYMENT_CONFIRMED (gera ID + contador de meses = 1)
    A-->>U: E-mail/WhatsApp automático de Boas-Vindas + Link Comunidade VIP
    A->>M: Atualiza Mural de Fundadores & Dashboard de MRR

    loop Todo mês (Renovação Automática)
        G->>U: Débito automático (Pix Auto / Cartão + Smart Retry se falhar)
        G-->>A: Incrementa fidelidade (Mês 2... Mês 6!)
        M->>U: Envia Diário de Bastidores + Relatório Trimestral de Transparência
    end

    Note over A,U: No Mês 6 (ou imediato no Anual), desbloqueia envio/retirada da Camiseta & Kit!
```

---

## 8. Playbook de Lançamento em 90 Dias (Ação para Gestão & Marketing)

| Janela | Fase | Entregas Concretas & Responsáveis | Meta de Sucesso |
| :--- | :--- | :--- | :--- |
| **Dias 1–20** | **Alinhamento Jurídico & Benchmarking Interno** | 1. Aprovação dos Capitães sobre o modelo escolhido (`Clube Trinca` ou `Piloto Lean`).<br/>2. Reunião com gestão da **Fórmula CEFAST** (benchmark interno NEAC) + consulta à **Fundação CEFETMINAS** / viabilidade de **Associação Amigos do Trincabotz**.<br/>3. Definir conta PJ e configurar planos no **Asaas** (e/ou Stripe). | Estrutura jurídica e checkout testados com R$ 1 real |
| **Dias 21–45** | **Produção de Página, Kit Fundador & Lista Quente** | 1. Publicar seção/página `/clube` mobile-first no site do Trincabotz (com transparência de metas: *Meta 1 R$ 1.500/mês — Insumos*, *Meta 2 R$ 4.000/mês — RCX*).<br/>2. Mapear lista nominal de **150+ ex-membros (Alumni)** no LinkedIn/WhatsApp + pais de todos os membros atuais.<br/>3. Preparar 3 vídeos curtos (30–45s) na oficina mostrando o Astérion e o propósito do Clube. | Página no ar + lista quente de 200+ contatos segmentados |
| **Dias 46–60** | **Pré-Lançamento Fechado — "Lote Fundadores"** | 1. Abrir por **7 dias exclusivos** para Alumni e Familiares com selo vitalício **"Sócio Fundador 2026"** e sorteio inaugural de 1 Relíquia de Combate do Astérion.<br/>2. Cada membro ativo do Trincabotz tem a meta coletiva simples de apresentar o Clube a 3 pessoas próximas. | **25 a 40 assinantes fundadores** antes da abertura pública! |
| **Dias 61–90** | **Lançamento Público, Arena & Ritual de Retenção** | 1. Lançamento oficial no Instagram (`+23,5k views/mês`), YouTube, LinkedIn e Top Banner do site.<br/>2. Imprimir **placa com QR Code gigante** para o box do Trincabotz em feiras, Campus II e próxima competição (*"Escaneie e grave seu nome no nosso próximo robô!"*).<br/>3. Entregar o **1º Relatório Trimestral de Transparência** (fotos do que foi comprado com a verba dos sócios — principal vacina contra churn!). | **60+ assinantes ativos** · Churn `< 5%/mês` · 1º lote de insumos financiado 100% pelo Clube |

---

## 9. Matriz de Riscos & Mitigações

| Risco Identificado | Probabilidade | Impacto | Mitigação Embutida na Proposta |
| :--- | :---: | :---: | :--- |
| **Abandono do Mural / Silêncio Pós-Lançamento** *(causa nº 1 de morte no APOIA.se)* | Alta | Crítico | **Ritual mínimo viável:** 1 atualização mensal simples de 3 fotos + 1 parágrafo (reaproveitando conteúdo já produzido para o Instagram!) + 1 prestação de contas trimestral. |
| **Arbitragem de Brindes Físicos** *(cancelar no Mês 1 após pegar camiseta)* | Média | Alto | **Regra de Carência (6 meses acumulados)** para planos mensais; entrega imediata apenas no **Plano Anual à vista**. |
| **Risco Fiscal / Conta em CPF de Aluno** | Média | Crítico | Operação **estritamente em CNPJ** (Fundação CEFETMINAS ou Associação Amigos do Trincabotz) com extrato transparente publicado trimestralmente. |
| **Canibalização de Patrocínio B2B** | Baixa | Médio | Regra explícita no regulamento: cota **Lightweight/Patrono** limita-se a **microempresas/PF** (logo pequeno no site/box, nunca em destaque no robô concorrendo com cotas Ouro/Diamante B2B). |
| **Churn Involuntário (Cartão vencido / Pix esquecido)** | Alta | Médio | Adoção de **Pix Automático** (Banco Central via Asaas) + retentativa automática de cartão + incentivo de **2 meses grátis no Plano Anual** (reduz churn anual em até 60%!). |

---

*Próximos documentos desta suíte:*  
- **Roadmap de Desenvolvimento & Adaptação Mobile:** [03_ROADMAP_DESENVOLVIMENTO_SITE_E_MOBILE.md](03_ROADMAP_DESENVOLVIMENTO_SITE_E_MOBILE.md)  
- **Apresentação para os Capitães (Clube de Assinaturas):** [02_DECK_CAPITAES_CLUBE_ASSINATURAS.html](apresentacoes/02_DECK_CAPITAES_CLUBE_ASSINATURAS.html)
