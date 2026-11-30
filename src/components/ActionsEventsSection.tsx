"use client";

import { useState, useEffect } from "react";
import Image from "next/image";
import { ACTIONS_AND_EVENTS, ActionEvent } from "@/data/teamData";
import {
  Calendar,
  Clock,
  ArrowRight,
  X,
  BookOpen,
} from "lucide-react";

export default function ActionsEventsSection() {
  const [events, setEvents] = useState<ActionEvent[]>(ACTIONS_AND_EVENTS);
  const [selectedCategory, setSelectedCategory] = useState<string>("all");
  const [activeEventModal, setActiveEventModal] = useState<ActionEvent | null>(null);

  useEffect(() => {
    fetch("/api/cms")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && Array.isArray(data.actions) && data.actions.length > 0) {
          setEvents(data.actions);
        }
      })
      .catch(() => {});
  }, []);

  const filterOptions = [
    { id: "all", label: "Todas as Ações & Eventos" },
    { id: "Oficinas Escolares", label: "Oficinas em Escolas" },
    { id: "Workshops", label: "Workshops & Semana C&T" },
    { id: "Competições", label: "Expedições de Arena" },
    { id: "Engenharia", label: "Engenharia Aberta" },
  ];

  const filteredEvents =
    selectedCategory === "all"
      ? events
      : events.filter((e) => e.category === selectedCategory);

  return (
    <section id="acoes" className="relative py-28 px-4 sm:px-6 lg:px-8 z-10 bg-surface/30 overflow-hidden">
      {/* AUTHENTIC COMMUNITY STICKERS */}
      <div className="absolute top-10 right-8 lg:right-16 z-20 pointer-events-auto transition-transform hover:scale-110 hover:rotate-6 duration-300 hidden sm:block">
        <div className="relative w-28 h-28 sm:w-36 sm:h-36 drop-shadow-[0_15px_25px_rgba(0,0,0,0.6)] rotate-6">
          <Image
            src="/assets/adesivos/eu_amo_combate.png"
            alt="Adesivo Eu Amo Combate de Robôs"
            fill
            className="object-contain"
          />
        </div>
      </div>

      <div className="absolute bottom-8 left-6 lg:left-14 z-20 pointer-events-auto transition-transform hover:scale-110 hover:-rotate-6 duration-300 hidden sm:block">
        <div className="relative w-28 h-28 sm:w-36 sm:h-36 drop-shadow-[0_15px_25px_rgba(0,0,0,0.6)] -rotate-6">
          <Image
            src="/assets/adesivos/alto_em_trincabotz.png"
            alt="Adesivo Alto em Trincabotz"
            fill
            className="object-contain"
          />
        </div>
      </div>

      <div className="max-w-7xl mx-auto">
        {/* HEADER */}
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
          <div>
            <span className="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">
              03 // EXTENSÃO & COMUNIDADE
            </span>
            <h2 className="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
              AÇÕES & EVENTOS
              <br />
              <span className="text-titanium-300">DEMOCRATIZANDO A TECNOLOGIA</span>
            </h2>
          </div>

          <p className="max-w-md text-sm text-titanium-400 font-sans leading-relaxed">
            Como projeto de extensão universitária do CEFET-MG, levamos a paixão pela robótica para além da universidade, impactando escolas públicas e a sociedade com oficinas práticas e ciência aplicada.
          </p>
        </div>

        {/* CATEGORY FILTER PILLS */}
        <div className="flex flex-wrap items-center gap-2 mb-10">
          {filterOptions.map((opt) => (
            <button
              key={opt.id}
              onClick={() => setSelectedCategory(opt.id)}
              className={`px-4 py-2 rounded-full text-xs font-mono transition-all ${
                selectedCategory === opt.id
                  ? "bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                  : "bg-surface border border-surface-border text-titanium-400 hover:text-white"
              }`}
            >
              {opt.label}
            </button>
          ))}
        </div>

        {/* EDITORIAL FEED: ASYMMETRIC HIERARCHY (NO GENERIC 3-CARD ROW) */}
        {filteredEvents.length > 0 && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-12">
            {/* FEATURED STORY (PRIMARY FOCUS - COL SPAN 7) */}
            <article
              onClick={() => setActiveEventModal(filteredEvents[0])}
              className="lg:col-span-7 group cursor-pointer rounded-xl bg-surface border border-surface-border hover:border-titanium-400 transition-all duration-200 overflow-hidden flex flex-col justify-between hover:-translate-y-0.5"
            >
              <div>
                <div className="relative h-64 sm:h-80 w-full overflow-hidden bg-surface-raised">
                  <Image
                    src={filteredEvents[0].image}
                    alt={filteredEvents[0].title}
                    fill
                    className="object-cover transition-transform duration-500 group-hover:scale-[1.025]"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-surface via-transparent to-transparent" />
                  <div className="absolute top-4 left-4">
                    <span className="px-3 py-1 rounded bg-surface/90 border border-surface-border text-xs font-mono text-primary font-semibold">
                      {filteredEvents[0].category} · Destaque
                    </span>
                  </div>
                </div>

                <div className="p-6 sm:p-8">
                  <div className="flex items-center gap-4 text-xs font-mono text-titanium-400 mb-3">
                    <span className="flex items-center gap-1.5">
                      <Calendar className="w-3.5 h-3.5 text-primary" />
                      {filteredEvents[0].date}
                    </span>
                    <span className="flex items-center gap-1.5">
                      <Clock className="w-3.5 h-3.5" />
                      {filteredEvents[0].readTime}
                    </span>
                  </div>

                  <h3 className="font-display font-bold text-2xl text-white group-hover:text-primary transition-colors leading-snug mb-3">
                    {filteredEvents[0].title}
                  </h3>

                  <p className="text-sm text-titanium-300 font-sans leading-relaxed line-clamp-3">
                    {filteredEvents[0].summary}
                  </p>
                </div>
              </div>

              <div className="p-6 sm:p-8 pt-0 flex items-center justify-between text-xs font-mono text-primary font-bold">
                <span className="flex items-center gap-1.5">
                  <BookOpen className="w-4 h-4" />
                  Ler relato completo
                </span>
                <ArrowRight className="w-4 h-4 transition-transform group-hover:translate-x-1" />
              </div>
            </article>

            {/* SECONDARY STORIES (COL SPAN 5) */}
            <div className="lg:col-span-5 flex flex-col gap-6">
              {filteredEvents.slice(1).map((item) => (
                <article
                  key={item.id}
                  onClick={() => setActiveEventModal(item)}
                  className="group cursor-pointer rounded-xl bg-surface border border-surface-border hover:border-titanium-400 transition-all duration-200 overflow-hidden p-6 flex flex-col justify-between hover:-translate-y-0.5 flex-1"
                >
                  <div>
                    <div className="flex items-center justify-between text-xs font-mono text-titanium-400 mb-2">
                      <span className="text-primary font-semibold">{item.category}</span>
                      <span>{item.date}</span>
                    </div>

                    <h4 className="font-display font-bold text-lg text-white group-hover:text-primary transition-colors leading-snug mb-2">
                      {item.title}
                    </h4>

                    <p className="text-xs text-titanium-300 font-sans leading-relaxed line-clamp-2">
                      {item.summary}
                    </p>
                  </div>

                  <div className="pt-4 flex items-center justify-between text-xs font-mono text-primary font-medium">
                    <span>Ver detalhes</span>
                    <ArrowRight className="w-3.5 h-3.5 transition-transform group-hover:translate-x-1" />
                  </div>
                </article>
              ))}
            </div>
          </div>
        )}

        {/* FULL ARTICLE MODAL */}
        {activeEventModal && (
          <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-background/85 backdrop-blur-xl animate-in fade-in duration-200">
            <div className="relative w-full max-w-3xl rounded-2xl bg-surface border border-surface-border max-h-[90vh] overflow-y-auto shadow-2xl p-6 sm:p-10">
              <button
                onClick={() => setActiveEventModal(null)}
                className="absolute top-5 right-5 p-2 rounded-full bg-surface-raised border border-surface-border text-titanium-400 hover:text-white transition-colors"
              >
                <X className="w-5 h-5" />
              </button>

              <div className="flex items-center gap-3 text-xs font-mono text-primary mb-3">
                <span className="px-2.5 py-1 rounded bg-primary/20 border border-primary/30">
                  {activeEventModal.category}
                </span>
                <span className="text-titanium-400">{activeEventModal.date}</span>
              </div>

              <h3 className="font-display font-black text-2xl sm:text-4xl text-white uppercase tracking-tight mb-6">
                {activeEventModal.title}
              </h3>

              <div className="relative h-72 w-full rounded-xl overflow-hidden mb-8 border border-surface-border">
                <Image
                  src={activeEventModal.image}
                  alt={activeEventModal.title}
                  fill
                  className="object-cover"
                />
              </div>

              {/* IMPACT STATS BANNER */}
              {activeEventModal.impactMetrics && activeEventModal.impactMetrics.length > 0 && (
                <div className="grid grid-cols-3 gap-3 p-4 rounded-xl bg-surface-raised border border-surface-border mb-8">
                  {activeEventModal.impactMetrics.map((metric, idx) => (
                    <div key={idx} className="text-center font-mono">
                      <span className="text-xl sm:text-2xl font-black text-primary block">
                        {metric.value}
                      </span>
                      <span className="text-[10px] text-titanium-400 uppercase">
                        {metric.label}
                      </span>
                    </div>
                  ))}
                </div>
              )}

              {/* BODY TEXT */}
              <div className="text-sm text-titanium-300 font-sans leading-relaxed space-y-4 whitespace-pre-line border-t border-surface-border pt-6">
                {activeEventModal.content}
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
