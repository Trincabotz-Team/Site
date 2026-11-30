"use client";

import Image from "next/image";
import { Wrench, Cpu, BarChart3, ArrowUpRight, GraduationCap, Users } from "lucide-react";
import { TEAM_DATA } from "@/data/teamData";

export default function TeamSection() {
  const departments = [
    {
      icon: Wrench,
      name: "Núcleo de Mecânica",
      tagline: "CAD, FEA, Usinagem & Resistência Balística",
      description:
        "Responsável pelo projeto estrutural 3D em SolidWorks, análise de tensões mecânicas, dimensionamento de eixos em cromo-molibdênio, caixas de redução planetárias e montagem das carcaças em Hardox 450 e Titânio Grau 5.",
      skills: ["SolidWorks CAD/CAM", "Análise FEA", "Usinagem CNC & Torno", "Corte Jato d'Água", "Soldagem TIG"],
    },
    {
      icon: Cpu,
      name: "Núcleo de Eletrônica",
      tagline: "PCBs, Microcontroladores & Eletrônica de Potência",
      description:
        "Projeta e confecciona as placas de circuito impresso (PCBs), desenvolve firmwares em C/C++ para STM32 e PIC, dimensiona pontes H para motores de centenas de ampères e integra telemetria sem fio e baterias LiPo de alta descarga.",
      skills: ["Design de PCBs (Proteus/KiCad)", "STM32 & Microcontroladores", "Pontes H MOSFET", "Odometria & IMU", "Telemetria UART/RF"],
    },
    {
      icon: BarChart3,
      name: "Núcleo de Gestão & Marketing",
      tagline: "Parcerias, Mídias de Combate & Logística",
      description:
        "Gerencia os patrocínios industriais, criação de conteúdo audiovisual das lutas, design gráfico dos uniformes comemorativos, relatórios institucionais e a complexa logística de transporte de robôs e membros para torneios nacionais.",
      skills: ["Captação de Patrocínios", "Audiovisual de Combate", "Branding & Mídias Sociais", "Logística de Campeonatos", "Planejamento Orçamentário"],
    },
  ];

  return (
    <section id="equipe" className="relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">
      {/* AUTHENTIC ENGINEERING STICKERS */}
      <div className="absolute top-10 right-8 lg:right-16 z-20 pointer-events-auto transition-transform hover:scale-110 hover:-rotate-6 duration-300 hidden sm:block">
        <div className="relative w-28 h-28 sm:w-36 sm:h-36 drop-shadow-[0_15px_25px_rgba(0,0,0,0.7)] -rotate-6">
          <Image
            src="/assets/adesivos/erro_do_solid.png"
            alt="Adesivo Erro do SolidWorks"
            fill
            className="object-contain"
          />
        </div>
      </div>

      <div className="absolute top-16 left-6 lg:left-14 z-20 pointer-events-auto transition-transform hover:scale-110 hover:rotate-6 duration-300 hidden sm:block">
        <div className="relative w-28 h-28 sm:w-36 sm:h-36 drop-shadow-[0_15px_25px_rgba(0,0,0,0.7)] rotate-6">
          <Image
            src="/assets/adesivos/bota_na_lipo.png"
            alt="Adesivo Bota na LiPo"
            fill
            className="object-contain"
          />
        </div>
      </div>

      <div className="max-w-7xl mx-auto">
        {/* HEADER */}
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-16 gap-6 border-b border-surface-border pb-8">
          <div>
            <span className="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">
              05 // EQUIPE & PROCESSOS
            </span>
            <h2 className="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
              A FORÇA COLETIVA
              <br />
              <span className="text-titanium-300">DOS NÚCLEOS TÉCNICOS</span>
            </h2>
          </div>

          <p className="max-w-md text-sm text-titanium-400 font-sans leading-relaxed">
            Nossa estrutura é dividida em três pilares de alta exigência técnica que operam de forma integrada para viabilizar projetos de excelência no CEFET-MG.
          </p>
        </div>

        {/* 3 DEPARTMENTS */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16">
          {departments.map((dept, idx) => {
            const Icon = dept.icon;
            return (
              <div
                key={idx}
                className="p-8 rounded-xl bg-surface border border-surface-border hover:border-primary/50 transition-all duration-300 flex flex-col justify-between group hover:-translate-y-1"
              >
                <div>
                  <div className="w-12 h-12 rounded-lg bg-surface-raised border border-surface-border flex items-center justify-center text-primary group-hover:bg-primary group-hover:text-white transition-all mb-6">
                    <Icon className="w-6 h-6" />
                  </div>

                  <h3 className="font-display font-bold text-2xl text-white uppercase tracking-tight mb-1">
                    {dept.name}
                  </h3>
                  <p className="text-xs font-mono text-primary font-semibold uppercase mb-4">
                    {dept.tagline}
                  </p>

                  <p className="text-xs text-titanium-400 font-sans leading-relaxed mb-6">
                    {dept.description}
                  </p>
                </div>

                <div className="pt-6 border-t border-surface-border/60">
                  <span className="text-[10px] font-mono uppercase tracking-widest text-titanium-500 block mb-2.5">
                    Habilidades Desenvolvidas
                  </span>
                  <div className="flex flex-wrap gap-1.5">
                    {dept.skills.map((skill, sIdx) => (
                      <span
                        key={sIdx}
                        className="px-2 py-0.5 rounded bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300"
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {/* RECRUITMENT / PROCESSO SELETIVO BANNER */}
        <div className="rounded-2xl bg-gradient-to-r from-surface via-surface-raised to-surface border border-primary/40 p-8 sm:p-12 relative overflow-hidden shadow-[0_0_40px_rgba(236,49,54,0.12)]">
          <div className="absolute -right-12 -bottom-12 w-64 h-64 bg-primary/20 rounded-full blur-3xl pointer-events-none" />
          
          <div className="max-w-2xl">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded bg-primary/20 text-primary border border-primary/40 font-mono text-xs font-bold uppercase mb-4">
              <GraduationCap className="w-4 h-4" />
              <span>Processo Seletivo • Vagas Abertas</span>
            </div>

            <h3 className="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-4">
              Quer fazer parte da equipe de combate?
            </h3>

            <p className="text-sm text-titanium-300 font-sans leading-relaxed mb-8">
              O Processo Seletivo do Trincabotz é aberto anualmente para estudantes de cursos técnicos e graduação do CEFET-MG. Oferecemos um programa completo de capacitação trainee nas áreas de Mecânica, Eletrônica e Gestão.
            </p>

            <div className="flex flex-wrap items-center gap-4">
              <a
                href={TEAM_DATA.socials.processoSeletivo}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 px-8 py-3.5 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all shadow-[0_0_25px_rgba(236,49,54,0.4)]"
              >
                <span>Acessar Portal do Trainee</span>
                <ArrowUpRight className="w-4 h-4" />
              </a>

              <a
                href={TEAM_DATA.socials.instagram}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 px-6 py-3.5 rounded bg-surface border border-surface-border hover:text-white font-mono text-xs text-titanium-300 transition-colors"
              >
                <Users className="w-4 h-4 text-primary" />
                <span>Acompanhar Editais no Instagram</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
