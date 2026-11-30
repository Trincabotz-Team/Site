export interface Robot {
  id: string;
  name: string;
  category: string;
  weight?: string;
  weapon?: string;
  topSpeed?: string;
  armor?: string;
  chassis?: string;
  power?: string;
  status: "Ativo" | "Campeão" | "Em Desenvolvimento" | "Legado de Combate";
  victories?: string;
  description: string;
  image?: string;
  blueprintFeatures?: string[];
}

export interface AutonomousProject {
  id: string;
  name: string;
  category: string;
  type: string;
  status: string;
  description: string;
  specs: {
    mcu: string;
    sensors: string;
    odometry: string;
    speed?: string;
    features: string[];
  };
  image: string;
}

export interface ActionEvent {
  id: string;
  title: string;
  date: string;
  category: "Oficinas Escolares" | "Competições" | "Workshops" | "Engenharia";
  readTime: string;
  summary: string;
  content: string;
  impactMetrics: { label: string; value: string }[];
  image: string;
}

export const TEAM_DATA = {
  name: "Trincabotz CEFET-MG",
  shortName: "Trincabotz",
  institution: "Centro Federal de Educação Tecnológica de Minas Gerais (CEFET-MG)",
  slogan: "Beware of the dog!",
  foundationYear: 2004,
  location: "Avenida Amazonas, 7675 - Campus II, Nova Gameleira, Belo Horizonte - MG",
  contact: {
    email: "equipe@trincabotz.com.br",
    phone: "(31) 98973-1976",
  },
  leadership: {
    captain: "Rian Victor",
    role: "Capitão Geral da Equipe",
    course: "Engenharia Elétrica - CEFET-MG",
    memberSince: "2024",
    bio: "À frente da gestão técnica e de operações do Trincabotz, coordenando a integração entre os núcleos de Mecânica, Eletrônica e Gestão para os campeonatos nacionais e mundiais.",
  },
  metrics: [
    { label: "História e Tradição", value: "Desde 2004" },
    { label: "Ranking Nacional", value: "5ª Maior do Brasil" },
    { label: "Palmarés Oficial", value: "+100 Troféus" },
    { label: "Impacto Comunitário", value: "Dezenas de Ações" },
  ],
  socials: {
    instagram: "https://www.instagram.com/trincabotz/",
    youtube: "https://www.youtube.com/user/trincabotz",
    facebook: "https://www.facebook.com/trincabotzcefetmg/?locale=pt_BR",
    processoSeletivo: "https://ps.trincabotz.com.br/",
  },
};

export const COMBAT_ROBOTS: Robot[] = [
  {
    id: "asterion",
    name: "Astérion",
    category: "Lightweight",
    weight: "27,2 kg (60 lb)",
    weapon: "Disco Vertical (Vertical Spinner)",
    status: "Campeão",
    victories: "35V–22D · 25 KOs (71%) · 7 pódios (3O, 1P, 3B) · #2 RoboCore",
    description: "Robô de combate invertível de duas rodas com disco vertical na categoria Lightweight (27,2 kg / 60 lb), em atividade desde 2016. Competiu na RoboGames 2017 e 2018 (EUA) e ocupa o #2 lugar no ranking geral Lightweight da RoboCore e #2 no Elo Tapout.",
    image: "/assets/robos/asterion.jpg",
  },
  {
    id: "caragor",
    name: "Cáragor",
    category: "Lightweight",
    weight: "27,2 kg (60 lb)",
    weapon: "Eggbeater (Tambor Vertical)",
    status: "Campeão",
    victories: "18V–13D · 13 KOs (72%) · 3 pódios (1O, 2B) · #3 RoboCore",
    description: "Robô invertível de tambor eggbeater da categoria Lightweight (27,2 kg / 60 lb), em atividade desde 2018. Conquistou 3º lugar (Bronze) na RoboGames 2018 (EUA), 3º lugar na RCX CPBR16 (2024) e 1º lugar (Ouro) na RCX CPBR17 (2025), ocupando o #3 lugar no ranking Lightweight.",
    image: "/assets/robos/caragor.jpg",
  },
  {
    id: "f18",
    name: "F-18",
    category: "Featherweight",
    weight: "13,6 kg (30 lb)",
    status: "Ativo",
    victories: "17V–14D · 10 KOs (59%) · 3 pódios (1P, 2B) · #6 RoboCore",
    description: "Robô da categoria Featherweight (13,6 kg / 30 lb) em atividade desde 2019, com 31 lutas oficiais registradas, 3 pódios em 7 eventos e #6 posição no ranking Featherweight da RoboCore.",
    image: "/assets/robos/f18.png",
  },
  {
    id: "orthus",
    name: "Orthus",
    category: "Hobbyweight",
    weight: "5,44 kg (12 lb)",
    weapon: "Vertical Spinner",
    status: "Ativo",
    victories: "25V–16D · 19 KOs (76%) · 3 pódios (1P, 2B) · #11 RoboCore",
    description: "Vertical spinner da categoria Hobbyweight (5,44 kg / 12 lb) em atividade desde 2016. Soma 41 lutas oficiais, 19 nocautes (76% KO/TKO) e 3 pódios em 8 eventos oficiais.",
    image: "/assets/robos/orthus.jpg",
  },
  {
    id: "drumsday",
    name: "DrumsDay",
    category: "Beetleweight",
    weight: "1,36 kg (3 lb)",
    status: "Ativo",
    victories: "4V–9D · 5 eventos oficiais · #284 RoboCore",
    description: "Combatente da categoria Beetleweight (1,36 kg / 3 lb) em atividade desde 2019, com 13 lutas oficiais e 5 participações no circuito RoboCore.",
    image: "/assets/robos/drumsday.jpg",
  },
  {
    id: "cronos",
    name: "Cronos",
    category: "Middleweight",
    weight: "54,4 kg (120 lb)",
    status: "Legado de Combate",
    victories: "Middleweight comemorativo dos 15 anos do Trincabotz (2019)",
    description: "Robô da categoria Middleweight (54,4 kg / 120 lb) desenvolvido em comemoração aos 15 anos do Trincabotz, registrado oficialmente na RoboCore e no Tapout.",
    image: "/assets/robos/cronos.jpg",
  },
];

export const CELERITAS_PROJECT: AutonomousProject = {
  id: "celeritas",
  name: "Celeritas",
  category: "Seguidor de Linha Pro",
  type: "Robótica Autônoma & Controle Avançado",
  status: "Ativo · 6º lugar RCX 2026 Mauá (21,238 s)",
  image: "/assets/robos/celeritas.jpg",
  description:
    "A Celeritas é um robô autônomo da categoria seguidor de linha, desenvolvido como um salto tecnológico para o Trincabotz. Incorpora novos sensores, arquitetura de controle avançado e a futura integração de um sistema de sucção.\n\nO sistema conta com 15 sensores de reflectância frontais para leitura em tempo real da pista, complementados por sensores laterais esquerdo e direito para detecção de marcações de curva, início e fim.\n\nPara localização precisa, utiliza encoders magnéticos MA702 no eixo dos motores combinados com a IMU LSM6DSRX, gerando cálculo contínuo de posição, velocidade e orientação por odometria e fusão sensorial.\n\nO cérebro do robô é o microcontrolador STM32G473VET6 (ARM Cortex-M4 a 170 MHz), estruturado em dois modos: Mapeamento (gravando a geometria do traçado na memória Flash interna) e Corrida (calculando as velocidades por seção para percorrer a pista sem leitura direta da linha), além de comunicação via módulo Bluetooth por UART.",
  specs: {
    mcu: "STM32G473VET6 (ARM Cortex-M4, 170 MHz)",
    sensors: "15 sensores frontais de reflectância + sensores laterais esquerdo e direito",
    odometry: "IMU LSM6DSRX + Encoders Magnéticos MA702 acoplados aos motores",
    features: [
      "Modo Mapeamento com gravação dos pontos de trajetória na memória Flash interna",
      "Modo Corrida com cálculo de velocidades por seção sem leitura direta da linha",
      "Fusão sensorial de IMU (LSM6DSRX) e odometria (MA702)",
      "Comunicação e coleta de dados via módulo Bluetooth integrado por UART",
      "Arquitetura preparada para futura integração de sistema de sucção",
    ],
  },
};

export const ACTIONS_AND_EVENTS: ActionEvent[] = [
  {
    id: "oficinas-escolas-bh",
    title: "Oficinas de Robótica na Escola Madre Gertrudes",
    date: "2024",
    category: "Oficinas Escolares",
    readTime: "4 min de leitura",
    summary: "Membros do Trincabotz levaram kits didáticos, circuitos e noções práticas de robótica e eletrônica para estudantes da rede pública.",
    content: `Acreditamos que a engenharia de alto nível só tem sentido quando compartilhada. Como projeto de extensão vinculado ao CEFET-MG, a equipe Trincabotz realiza periodicamente oficinas práticas de introdução à robótica para estudantes de escolas estaduais e municipais de Belo Horizonte e região metropolitana.

Durante as oficinas realizadas na Escola Madre Gertrudes, os alunos montaram circuitos práticos, aprenderam sobre sensores e entenderam como a física, a matemática e o raciocínio computacional ganham vida nas máquinas de competição.`,
    impactMetrics: [
      { label: "Estudantes Atendidos", value: "+350" },
      { label: "Kits Didáticos Montados", value: "40" },
      { label: "Escolas Visitadas", value: "8" },
    ],
    image: "/assets/acoes/oficina_madre_gertrudes.jpg",
  },
  {
    id: "semana-ct-cefetmg",
    title: "Oficinas Práticas e Demonstrações do Trincabotz",
    date: "2024 / 2025",
    category: "Workshops",
    readTime: "3 min de leitura",
    summary: "Demonstrações ao vivo de robôs de combate, sumôs autônomos e o projeto Celeritas para centenas de estudantes e jovens entusiastas.",
    content: `Durante as ações e mostras de tecnologia do CEFET-MG, o Trincabotz abre as portas do seu laboratório. Os estudantes têm a oportunidade de ver de perto a engenharia por trás dos robôs de combate e a precisão dos projetos autônomos.

Além das demonstrações, são ministradas palestras sobre modelagem mecânica, segurança em baterias LiPo e programação de microcontroladores.`,
    impactMetrics: [
      { label: "Visitantes Atendidos", value: "+2.000" },
      { label: "Horas de Oficinas", value: "32h" },
      { label: "Kits de Montagem", value: "50+" },
    ],
    image: "/assets/acoes/oficina_madre_gertrudes_2.jpg",
  },
  {
    id: "expedicao-rcx",
    title: "Expedição Trincabotz: Desafio nas Arenas da RCX",
    date: "RCX 2025 / 2026",
    category: "Competições",
    readTime: "5 min de leitura",
    summary: "Batalhas eletrizantes nas arenas da RoboCore Experience: Asterion, Cáragor, F-18 e Orthus em combates de alta energia cinética.",
    content: `A RoboCore Experience (RCX) representa o teste supremo da engenharia sob estresse extremo. Em poucos minutos de batalha, meses de projeto são colocados à prova contra impactos brutais.

Nossa equipe técnica demonstrou resiliência incomparável nos boxes da RCX: reparos de chassi em tempo recorde, ajustes finos de eletrônica e mais uma campanha memorável que mantém o Trincabotz entre as maiores potências da robótica brasileira.`,
    impactMetrics: [
      { label: "Robôs em Arena", value: "8" },
      { label: "Batalhas Travadas", value: "26" },
      { label: "Pódios e Troféus", value: "Top 5 Geral" },
    ],
    image: "/assets/competicoes/rcx_arena_1.jpg",
  },
];

export const PARTNERSHIP_TIERS = [
  {
    tier: "Apoio",
    value: "Até R$ 1.500,00 ou Permuta",
    title: "Cota Apoio & Permuta Técnica",
    description: "Ideal para fornecedores de ferramentas, componentes, insumos, serviços de corte e materiais essenciais para a equipe.",
    benefits: [
      "Certificado anual de reconhecimento de parceria",
      "Logomarca da empresa no site oficial do Trincabotz",
      "Divulgação nas redes sociais da utilização do produto/serviço",
      "Distribuição de brindes e materiais promocionais para a equipe",
    ],
  },
  {
    tier: "Bronze",
    value: "R$ 1.500 a R$ 4.000 / ano",
    title: "Cota Bronze",
    description: "Exposição da marca em eventos regionais e estaduais, vídeos de bastidores e nas redes da equipe.",
    benefits: [
      "Todos os benefícios da Cota Apoio",
      "Exposição da logomarca em banners oficiais em eventos e feiras",
      "Logomarca nos vídeos do canal do YouTube (+9.200 views/ano)",
      "Página descritiva da empresa parceira no site oficial",
    ],
  },
  {
    tier: "Prata",
    value: "R$ 4.000 a R$ 8.000 / ano",
    title: "Cota Prata",
    description: "Presença estampada na camisa oficial da equipe e divulgação estratégica em campeonatos de grande visibilidade.",
    benefits: [
      "Todos os benefícios da Cota Bronze",
      "Aplicação da logomarca na camisa oficial anual da equipe",
      "Banner institucional compartilhado em feiras e arenas nacionais",
      "Relatórios anuais de impacto e utilização do recurso/material",
    ],
  },
  {
    tier: "Ouro",
    value: "R$ 8.000 a R$ 16.000 / ano",
    title: "Cota Ouro",
    description: "Logomarca gravada diretamente nas armaduras dos robôs de combate e autônomos nas maiores arenas da América Latina.",
    benefits: [
      "Todos os benefícios da Cota Prata",
      "Logomarca adesivada diretamente nos robôs em arena (ex: Astérion, Cáragor, F-18)",
      "Posicionamento estratégico de destaque nas camisas oficiais",
      "Possibilidade de visitas técnicas e participação em eventos internos da empresa",
    ],
  },
  {
    tier: "Diamante",
    value: "A partir de R$ 16.000 / ano",
    title: "Cota Diamante (Master)",
    description: "Parceria estratégica máxima com naming rights de projetos, recrutamento exclusivo e presença internacional.",
    benefits: [
      "Todos os benefícios da Cota Ouro",
      "Banner e ativação exclusiva em torneios nacionais (RCX, Iron Cup) e mundiais",
      "Naming rights de projetos selecionados da equipe",
      "Acesso prioritário a talentos formados em engenharia do CEFET-MG para estágios",
    ],
  },
];
