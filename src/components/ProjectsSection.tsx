"use client";

import { useState, useEffect } from "react";
import Image from "next/image";
import {
  ChevronRight,
  ChevronLeft,
  X,
  Search,
  Trophy,
} from "lucide-react";

export interface ProjectItem {
  id: string;
  name: string;
  category: string;
  group: string;
  weight: string;
  weapon: string;
  topSpeed: string;
  armor: string;
  chassis: string;
  power: string;
  status: string;
  victories: string;
  description: string;
  image: string | null;
  gallery?: (string | null)[] | null;
  blueprintFeatures?: (string | null)[] | null;
}

const DEFAULT_PROJECT_IMAGE = "/assets/logos/favicon.png";

function getImagePath(image: string | null | undefined): string {
  const imagePath = typeof image === "string" ? image.trim() : "";
  if (!imagePath) return DEFAULT_PROJECT_IMAGE;
  return imagePath.startsWith("/") ? imagePath : `/${imagePath}`;
}

function getProjectGallery(project: ProjectItem): string[] {
  const gallery = Array.isArray(project.gallery)
    ? project.gallery.filter(
        (image): image is string => typeof image === "string" && image.trim().length > 0
      )
    : [];
  return (gallery.length > 0 ? gallery : [project.image]).map(getImagePath);
}

function normalize(str: string): string {
  return (str || "")
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .trim();
}

export default function ProjectsSection() {
  const [projects, setProjects] = useState<ProjectItem[]>([]);
  const [activeFilter, setActiveFilter] = useState<string>("all");
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [activeModalRobot, setActiveModalRobot] = useState<ProjectItem | null>(null);
  const [activeImageIndex, setActiveImageIndex] = useState<number>(0);

  useEffect(() => {
    fetch("/api/cms")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && Array.isArray(data.robots) && data.robots.length > 0) {
          setProjects(data.robots);
        }
      })
      .catch(() => {});
  }, []);

  // Keyboard navigation for search and modal
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (activeModalRobot) {
        if (e.key === "Escape") {
          setActiveModalRobot(null);
        } else if (e.key === "ArrowLeft") {
          const gallery = getProjectGallery(activeModalRobot);
          setActiveImageIndex((prev) => (prev - 1 + gallery.length) % gallery.length);
        } else if (e.key === "ArrowRight") {
          const gallery = getProjectGallery(activeModalRobot);
          setActiveImageIndex((prev) => (prev + 1) % gallery.length);
        }
      } else if (
        e.key === "/" &&
        document.activeElement?.tagName !== "INPUT" &&
        document.activeElement?.tagName !== "TEXTAREA"
      ) {
        e.preventDefault();
        const searchInput = document.getElementById("projects-search-input");
        searchInput?.focus();
        searchInput?.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [activeModalRobot]);

  const filterTabs = [
    { id: "all", label: `Todos (${projects.length || 22})` },
    { id: "combate", label: "Combate (13)" },
    { id: "autonomos", label: "Autônomos (4)" },
    { id: "sumo", label: "Sumô (3)" },
    { id: "hardware", label: "Hardware & Hockey (2)" },
  ];

  const q = normalize(searchQuery);

  const filtered = projects.filter((r) => {
    const matchesGroup = activeFilter === "all" || r.group === activeFilter;
    if (!matchesGroup) return false;
    if (!q) return true;
    const searchSpace = normalize(
      `${r.name} ${r.category} ${r.weight} ${r.weapon} ${r.armor} ${r.chassis} ${(r.blueprintFeatures || []).join(" ")} ${r.description}`
    );
    return searchSpace.includes(q);
  });

  const showFeatured =
    (activeFilter === "all" || activeFilter === "autonomos") &&
    (!q || normalize("Celeritas seguidor de linha stm32 arm").includes(q));

  const modalGallery = activeModalRobot ? getProjectGallery(activeModalRobot) : [];

  return (
    <section id="projetos" className="relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">
      <div className="max-w-7xl mx-auto">
        {/* HEADER & CONTROLS */}
        <div className="flex flex-col lg:flex-row lg:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
          <div>
            <span className="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">
              02 · PROJETOS TÉCNICOS
            </span>
            <h2 className="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
              CATÁLOGO DE ENGENHARIA
              <br />
              <span className="text-titanium-300">COMBATE, AUTÔNOMOS, RC E HARDWARE</span>
            </h2>
            <p className="text-sm text-titanium-400 font-sans mt-2 max-w-xl">
              Projetos desenvolvidos pela equipe Trincabotz, divididos por limites de peso, requisitos de impacto e algoritmos de controle.
            </p>
          </div>

          {/* SEARCH & FILTERS TOOLBAR */}
          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
            {/* SEARCH INPUT */}
            <div className="relative min-w-[240px] sm:w-72">
              <Search className="w-4 h-4 text-titanium-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" />
              <input
                id="projects-search-input"
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Buscar robô, arma, liga... (/)"
                className="w-full pl-9 pr-8 py-2 rounded-lg bg-surface border border-surface-border text-xs font-mono text-white placeholder-titanium-500 focus:border-primary transition-colors outline-none"
              />
              {searchQuery && (
                <button
                  onClick={() => setSearchQuery("")}
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 text-titanium-400 hover:text-white p-1"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* FILTER PILLS */}
            <div className="flex flex-wrap items-center gap-1.5 p-1 rounded-xl bg-surface border border-surface-border">
              {filterTabs.map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveFilter(tab.id)}
                  className={`touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider transition-all ${
                    activeFilter === tab.id
                      ? "bg-primary text-white"
                      : "text-titanium-400 hover:text-white"
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* FEATURED: CELERITAS BLUEPRINT */}
        {showFeatured && (
          <div className="mb-12 bg-surface border border-surface-border rounded-2xl p-6 sm:p-10 relative overflow-hidden">
            <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6 mb-8 pb-6 border-b border-surface-border">
              <div>
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300 text-xs font-mono uppercase mb-3">
                  <span>Projeto em Destaque</span>
                  <span>·</span>
                  <span>Algoritmos Preditivos & Downforce</span>
                </div>
                <h3 className="font-display font-black text-4xl sm:text-5xl text-white uppercase tracking-tight">
                  Celeritas
                </h3>
                <p className="text-sm font-mono text-titanium-400 mt-1">
                  Seguidor de Linha Pro · Processador STM32 ARM Cortex-M4 a 170 MHz
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-3 font-mono text-xs">
                <span className="px-3.5 py-2 rounded-lg bg-surface-raised border border-surface-border text-titanium-300">
                  Downforce Turbina 45.000 RPM
                </span>
                <span className="px-3.5 py-2 rounded-lg bg-surface-raised border border-surface-border text-titanium-300">
                  IMU 6-DOF + Encoders
                </span>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="p-6 rounded-xl bg-surface-raised border border-surface-border flex flex-col justify-between">
                <span className="text-xs font-mono uppercase text-titanium-400 block mb-2">
                  Dinâmica Veicular
                </span>
                <div className="text-3xl font-display font-bold text-white mb-2">3,8 m/s</div>
                <p className="text-xs text-titanium-400 font-sans leading-relaxed">
                  Velocidade em reta com downforce aerodinâmico ativo por ventoinha centrífuga.
                </p>
              </div>
              <div className="p-6 rounded-xl bg-surface-raised border border-surface-border flex flex-col justify-between">
                <span className="text-xs font-mono uppercase text-titanium-400 block mb-2">
                  Taxa de Amostragem
                </span>
                <div className="text-3xl font-display font-bold text-white mb-2">1.000 Hz</div>
                <p className="text-xs text-titanium-400 font-sans leading-relaxed">
                  Loop de controle PID com feedforward e mapeamento de pista em tempo real.
                </p>
              </div>
              <div className="p-6 rounded-xl bg-surface-raised border border-surface-border flex flex-col justify-between">
                <span className="text-xs font-mono uppercase text-titanium-400 block mb-2">
                  Material Estrutural
                </span>
                <div className="text-3xl font-display font-bold text-white mb-2">Fibra de Carbono</div>
                <p className="text-xs text-titanium-400 font-sans leading-relaxed">
                  Chassi ultraleve com centro de gravidade rebaixado a poucos milímetros do solo.
                </p>
              </div>
            </div>
          </div>
        )}

        {/* PROJECTS GRID */}
        {filtered.length === 0 ? (
          <div className="py-20 text-center rounded-2xl bg-surface border border-surface-border">
            <p className="text-titanium-400 font-mono text-sm">
              Nenhum projeto encontrado para os termos da busca.
            </p>
            <button
              onClick={() => {
                setSearchQuery("");
                setActiveFilter("all");
              }}
              className="mt-4 px-4 py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white hover:border-primary transition-colors"
            >
              Limpar Filtros
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filtered.map((r) => (
              <div
                key={r.id}
                onClick={() => {
                  setActiveModalRobot(r);
                  setActiveImageIndex(0);
                }}
                className="group rounded-xl bg-surface/90 border border-surface-border hover:border-primary/50 transition-all duration-300 overflow-hidden cursor-pointer flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98] relative"
              >
                <div className="relative h-52 w-full overflow-hidden bg-surface-raised">
                  <Image
                    src={getImagePath(r.image)}
                    alt={r.name}
                    fill
                    className="object-cover transition-transform duration-500 ease-out group-hover:scale-[1.025]"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-surface via-surface/20 to-transparent" />
                  <span className="absolute top-3 left-3 text-[10px] font-mono uppercase tracking-wider px-2 py-0.5 rounded bg-surface-raised/90 text-titanium-300 border border-surface-border">
                    {r.category}
                  </span>
                </div>

                <div className="p-5 flex-1 flex flex-col justify-between">
                  <div>
                    <div className="flex items-center justify-between">
                      <h3 className="font-display font-bold text-xl text-white uppercase tracking-tight group-hover:text-primary transition-colors">
                        {r.name}
                      </h3>
                      <ChevronRight className="w-4 h-4 text-titanium-500 group-hover:text-primary transition-transform group-hover:translate-x-0.5" />
                    </div>
                    <p className="text-xs text-titanium-400 font-sans mt-2 line-clamp-2 leading-relaxed">
                      {r.description}
                    </p>
                  </div>

                  <div className="mt-4 pt-3 border-t border-surface-border/60 grid grid-cols-2 gap-2 text-xs font-mono">
                    <div>
                      <span className="text-[10px] text-titanium-500 uppercase block tracking-wider">Massa</span>
                      <span className="text-titanium-200 font-medium">{r.weight}</span>
                    </div>
                    <div>
                      <span className="text-[10px] text-titanium-500 uppercase block tracking-wider">Capacidade</span>
                      <span className="text-titanium-200 font-medium">{r.topSpeed}</span>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* MODAL TEAR-DOWN WITH MULTI-IMAGE GALLERY */}
      {activeModalRobot && (
        <div
          className="fixed inset-0 z-50 flex items-end sm:items-center justify-center p-0 sm:p-4 bg-background/80 backdrop-blur-xl"
          onClick={(e) => {
            if (e.target === e.currentTarget) setActiveModalRobot(null);
          }}
        >
          <div className="relative w-full max-w-3xl rounded-t-2xl sm:rounded-2xl bg-surface border border-surface-border p-6 sm:p-8 max-h-[85vh] overflow-y-auto shadow-2xl pb-[calc(1.5rem+env(safe-area-inset-bottom))]">
            {/* MOBILE DRAG HANDLE */}
            <div className="sm:hidden w-12 h-1.5 rounded-full bg-titanium-600 mx-auto mb-4" />

            <button
              onClick={() => setActiveModalRobot(null)}
              className="touch-target absolute top-4 right-4 p-2 rounded-lg bg-surface-raised border border-surface-border text-titanium-400 hover:text-white transition-colors"
            >
              <X className="w-4 h-4" />
            </button>

            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
              <span className="inline-flex px-2.5 py-0.5 rounded bg-surface-raised text-titanium-300 border border-surface-border font-mono text-xs uppercase tracking-wider">
                {activeModalRobot.category} · {activeModalRobot.weight}
              </span>
              <span className="text-xs font-mono text-titanium-400">
                {activeModalRobot.victories}
              </span>
            </div>

            {/* MULTI-IMAGE GALLERY SHOWCASE */}
            <div className="relative h-60 sm:h-80 md:h-96 w-full rounded-xl overflow-hidden bg-surface-raised mb-3 border border-surface-border group">
              <Image
                src={modalGallery[activeImageIndex] || DEFAULT_PROJECT_IMAGE}
                alt={activeModalRobot.name}
                fill
                className="object-cover transition-opacity duration-200"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-surface/80 via-transparent to-transparent pointer-events-none" />

              {/* GALLERY COUNTER */}
              <div className="absolute top-3 right-3 px-2.5 py-1 rounded-full bg-surface/90 border border-surface-border text-[11px] font-mono text-titanium-300 backdrop-blur-md z-10 pointer-events-none">
                {activeImageIndex + 1} / {modalGallery.length}
              </div>

              {/* ARROWS */}
              {modalGallery.length > 1 && (
                <>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      setActiveImageIndex(
                        (prev) => (prev - 1 + modalGallery.length) % modalGallery.length
                      );
                    }}
                    aria-label="Foto anterior"
                    className="touch-target absolute left-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10"
                  >
                    <ChevronLeft className="w-4 h-4" />
                  </button>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      setActiveImageIndex((prev) => (prev + 1) % modalGallery.length);
                    }}
                    aria-label="Próxima foto"
                    className="touch-target absolute right-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10"
                  >
                    <ChevronRight className="w-4 h-4" />
                  </button>
                </>
              )}
            </div>

            {/* THUMBNAILS STRIP */}
            {modalGallery.length > 1 && (
              <div className="flex items-center gap-2 overflow-x-auto pb-3 mb-6 scrollbar-none">
                {modalGallery.map((img, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => setActiveImageIndex(idx)}
                    className={`modal-thumb-btn relative h-14 w-20 sm:h-16 sm:w-24 rounded-lg overflow-hidden border-2 shrink-0 transition-all cursor-pointer ${
                      idx === activeImageIndex
                        ? "border-primary ring-2 ring-primary/40 opacity-100 scale-[1.02]"
                        : "border-surface-border opacity-60 hover:opacity-100"
                    }`}
                  >
                    <Image
                      src={img}
                      alt={`Miniatura ${idx + 1}`}
                      fill
                      className="object-cover"
                    />
                  </button>
                ))}
              </div>
            )}

            <h3 className="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-2">
              {activeModalRobot.name}
            </h3>
            <p className="text-sm text-titanium-300 font-sans leading-relaxed mb-6">
              {activeModalRobot.description}
            </p>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
              <div className="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
                <span className="text-[10px] text-titanium-500 uppercase block mb-1">Arma / Princípio</span>
                <span className="text-white font-medium">{activeModalRobot.weapon}</span>
              </div>
              <div className="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
                <span className="text-[10px] text-titanium-500 uppercase block mb-1">Blindagem / Material</span>
                <span className="text-white font-medium">{activeModalRobot.armor}</span>
              </div>
              <div className="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
                <span className="text-[10px] text-titanium-500 uppercase block mb-1">Chassi / Estrutura</span>
                <span className="text-titanium-200 font-medium">{activeModalRobot.chassis}</span>
              </div>
              <div className="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
                <span className="text-[10px] text-titanium-500 uppercase block mb-1">Capacidade / Velocidade</span>
                <span className="text-white font-medium">{activeModalRobot.topSpeed}</span>
              </div>
            </div>

            <div>
              <h4 className="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-3">
                Especificações & Manufatura
              </h4>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
                {(activeModalRobot.blueprintFeatures || []).map((f, i) => (
                  <div
                    key={i}
                    className="p-2.5 rounded bg-surface-raised border border-surface-border flex items-center gap-2"
                  >
                    <span className="w-1.5 h-1.5 rounded-full bg-primary shrink-0" />
                    <span>{f}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
