"use client";

import Image from "next/image";
import { Award, Compass, Cpu, Wrench, ShieldCheck, UserCheck, MapPin, Shield } from "lucide-react";
import { TEAM_DATA } from "@/data/teamData";

export default function AboutSection() {
  const pillars = [
    {
      icon: Wrench,
      title: "Mecânica Pesada",
      desc: "Usinagem CNC, corte por jato de água, conformação de aços balísticos Hardox 450/500 e ligas aeroespaciais de Titânio e Alumínio 7075-T6.",
    },
    {
      icon: Cpu,
      title: "Eletrônica & Firmware",
      desc: "Desenvolvimento de PCBs dedicadas, dimensionamento de pontes H de alta corrente, microcontroladores STM32 de 170MHz e telemetria sem fio.",
    },
    {
      icon: Compass,
      title: "Autonomia & Algoritmos",
      desc: "Fusão sensorial (IMU de 6 graus de liberdade + encoders magnéticos) e algoritmos preditivos para navegação de alta velocidade.",
    },
    {
      icon: ShieldCheck,
      title: "Extensão & Formação",
      desc: "Formação intensa de engenheiros e cientistas no CEFET-MG, com oficinas sociais que democratizam a robótica em escolas públicas.",
    },
  ];

  return (
    <section id="sobre" className="relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">
      {/* FLOATING AUTHENTIC STICKER (DECALS) */}
      <div className="absolute top-12 right-6 lg:right-16 z-20 pointer-events-auto transition-transform hover:scale-110 hover:rotate-3 duration-300">
        <div className="relative w-28 h-28 sm:w-36 sm:h-36 drop-shadow-[0_15px_25px_rgba(0,0,0,0.6)] rotate-6">
          <Image
            src="/assets/adesivos/cuidado_cao_bravo.png"
            alt="Adesivo Cuidado Cão Bravo"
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
              01 // LEGADO & IDENTIDADE
            </span>
            <h2 className="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
              DUAS DÉCADAS DE
              <br />
              <span className="text-titanium-300">AÇO, FOGO E ENGENHARIA</span>
            </h2>
          </div>
          <p className="max-w-md text-sm text-titanium-400 font-sans leading-relaxed">
            Fundado em 2004 no CEFET-MG, o Trincabotz consolidou-se como uma das maiores forças da robótica de competição da América Latina, acumulando mais de cem troféus e forjando líderes industriais.
          </p>
        </div>

        {/* GRID: STORY & CAPTAIN SPOTLIGHT */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-16">
          {/* LEFT: MANIFESTO */}
          <div className="lg:col-span-7 bg-surface/80 border border-surface-border rounded-xl p-8 sm:p-10 backdrop-blur-md relative overflow-hidden group">
            <div className="absolute top-0 right-0 w-64 h-64 bg-primary/10 rounded-full blur-3xl pointer-events-none" />
            
            <div className="flex items-center gap-2 text-xs font-mono text-electric mb-6">
              <Award className="w-4 h-4" />
              <span>TRINCABOTZ CEFET-MG • CAMPUS II</span>
            </div>

            <h3 className="font-display font-bold text-2xl text-white uppercase mb-4">
              A vitória nasce na equipe, muito antes da arena
            </h3>

            <div className="space-y-4 text-titanium-300 text-sm leading-relaxed font-sans">
              <p>
                No combate de robôs, forças de múltiplos quilogramas em rotação a mais de 8.000 RPM colidem em frações de segundo. Não há espaço para improviso. Cada engrenagem, cada linha de código C/C++ e cada cordão de solda são calculados para suportar impactos brutais.
              </p>
              <p>
                Vinculada ao Departamento de Engenharia de Materiais (DEMAT) e aos cursos de Engenharia Mecânica, Elétrica e Técnico do CEFET-MG, nossa equipe reúne futuros engenheiros que dedicam centenas de horas no laboratório para manter o nome de Minas Gerais no topo dos rankings nacionais e internacionais da RoboCore.
              </p>
            </div>

            <div className="mt-8 pt-6 border-t border-surface-border/60 flex flex-wrap gap-4 text-xs font-mono text-titanium-400">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded bg-surface-raised border border-surface-border">
                <MapPin className="w-3.5 h-3.5 text-primary" />
                <span>Campus II · Nova Gameleira, BH</span>
              </span>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded bg-surface-raised border border-surface-border">
                <Shield className="w-3.5 h-3.5 text-titanium-300" />
                <span>Mascote: Bulldog (&quot;Beware of the dog&quot;)</span>
              </span>
            </div>
          </div>

          {/* RIGHT: CAPTAIN SPOTLIGHT + RETRO STICKER */}
          <div className="lg:col-span-5 bg-gradient-to-br from-surface to-surface-raised border border-surface-border rounded-xl p-8 backdrop-blur-md flex flex-col justify-between relative overflow-hidden">
            <div className="absolute top-0 left-0 w-1 h-full bg-primary" />
            
            {/* PIXEL BULLDOG STICKER */}
            <div className="absolute bottom-4 right-4 z-10 opacity-70 hover:opacity-100 transition-opacity">
              <div className="relative w-20 h-20 -rotate-12 drop-shadow-lg">
                <Image
                  src="/assets/adesivos/cerbero_pixel.png"
                  alt="Adesivo Cérbero Pixel"
                  fill
                  className="object-contain"
                />
              </div>
            </div>

            <div>
              <div className="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-primary/15 border border-primary/30 text-primary text-[11px] font-mono font-bold uppercase mb-4">
                <UserCheck className="w-3.5 h-3.5" />
                <span>Liderança Geral</span>
              </div>

              <h4 className="font-display font-bold text-2xl text-white tracking-tight mb-1">
                {TEAM_DATA.leadership.captain}
              </h4>
              <p className="text-xs font-mono text-primary font-semibold uppercase mb-4">
                {TEAM_DATA.leadership.role} • {TEAM_DATA.leadership.course}
              </p>

              <blockquote className="text-sm text-titanium-300 italic border-l-2 border-titanium-600 pl-4 py-1 mb-6">
                "{TEAM_DATA.leadership.bio}"
              </blockquote>
            </div>

            <div className="pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
              <span>Membro desde {TEAM_DATA.leadership.memberSince}</span>
              <span className="text-emerald-400 flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                Gestão 2024-2026
              </span>
            </div>
          </div>
        </div>

        {/* 4 PILLARS OF ENGINEERING */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {pillars.map((pillar, idx) => {
            const Icon = pillar.icon;
            return (
              <div
                key={idx}
                className="p-6 rounded-lg bg-surface/60 border border-surface-border hover:border-primary/50 transition-all duration-300 group hover:-translate-y-1"
              >
                <div className="w-10 h-10 rounded bg-surface-raised border border-surface-border flex items-center justify-center text-primary group-hover:bg-primary group-hover:text-white transition-all duration-200 mb-4">
                  <Icon className="w-5 h-5" />
                </div>
                <h4 className="font-display font-bold text-lg text-white mb-2 uppercase tracking-wide">
                  {pillar.title}
                </h4>
                <p className="text-xs text-titanium-400 leading-relaxed font-sans">
                  {pillar.desc}
                </p>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
