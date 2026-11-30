"use client";

import Image from "next/image";
import { ArrowUp, Instagram, Youtube, Facebook, Mail, Phone, MapPin, Lock } from "lucide-react";
import Link from "next/link";
import { TEAM_DATA } from "@/data/teamData";

export default function Footer() {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <footer className="relative bg-surface border-t border-surface-border text-titanium-400 z-10 pt-16 pb-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-10 pb-12 border-b border-surface-border">
          {/* BRAND COL */}
          <div className="lg:col-span-5 space-y-4">
            <div className="flex items-center gap-3">
              <div className="relative h-12 w-32 sm:w-40">
                <Image
                  src="/assets/logos/logo_inline.png"
                  alt="Trincabotz CEFET-MG"
                  fill
                  className="object-contain"
                />
              </div>
            </div>

            <p className="text-xs text-titanium-300 font-sans leading-relaxed max-w-sm">
              Equipe de robótica aplicada à competição do Centro Federal de Educação Tecnológica de Minas Gerais. Desde 2004 transformando paixão por combate e autonomia em engenharia de classe mundial.
            </p>

            <p className="text-xs font-mono font-bold text-white tracking-widest uppercase">
              BEWARE OF THE DOG!
            </p>
          </div>

          {/* NAVIGATION LINKS */}
          <div className="lg:col-span-3 space-y-3">
            <h4 className="text-xs font-mono font-bold uppercase text-white tracking-widest">
              Navegação Tática
            </h4>
            <ul className="space-y-2 text-xs font-mono">
              <li>
                <a href="#hero" className="hover:text-primary transition-colors">Início</a>
              </li>
              <li>
                <a href="#sobre" className="hover:text-primary transition-colors">Sobre o Legado</a>
              </li>
              <li>
                <a href="#projetos" className="hover:text-primary transition-colors">Projetos & Celeritas</a>
              </li>
              <li>
                <a href="#acoes" className="hover:text-primary transition-colors">Ações & Eventos</a>
              </li>
              <li>
                <a href="#parcerias" className="hover:text-primary transition-colors">Parcerias Industriais</a>
              </li>
              <li>
                <a href="#equipe" className="hover:text-primary transition-colors">Equipe & Processo Seletivo</a>
              </li>
            </ul>
          </div>

          {/* CONTACT INFO */}
          <div className="lg:col-span-4 space-y-3">
            <h4 className="text-xs font-mono font-bold uppercase text-white tracking-widest">
              Equipe & Contato
            </h4>

            <div className="space-y-2.5 text-xs font-mono text-titanium-300">
              <div className="flex items-start gap-2.5">
                <MapPin className="w-4 h-4 text-primary shrink-0 mt-0.5" />
                <span className="leading-tight">{TEAM_DATA.location}</span>
              </div>

              <div className="flex items-center gap-2.5">
                <Mail className="w-4 h-4 text-primary shrink-0" />
                <a href={`mailto:${TEAM_DATA.contact.email}`} className="hover:text-white transition-colors">
                  {TEAM_DATA.contact.email}
                </a>
              </div>

              <div className="flex items-center gap-2.5">
                <Phone className="w-4 h-4 text-primary shrink-0" />
                <span>{TEAM_DATA.contact.phone}</span>
              </div>
            </div>

            {/* SOCIAL ICONS */}
            <div className="pt-3 flex items-center gap-3">
              <a
                href={TEAM_DATA.socials.instagram}
                target="_blank"
                rel="noopener noreferrer"
                title="Instagram @trincabotz"
                className="w-8 h-8 rounded bg-surface-raised border border-surface-border flex items-center justify-center text-titanium-300 hover:text-primary hover:border-primary transition-colors"
              >
                <Instagram className="w-4 h-4" />
              </a>

              <a
                href={TEAM_DATA.socials.youtube}
                target="_blank"
                rel="noopener noreferrer"
                title="Canal no YouTube"
                className="w-8 h-8 rounded bg-surface-raised border border-surface-border flex items-center justify-center text-titanium-300 hover:text-primary hover:border-primary transition-colors"
              >
                <Youtube className="w-4 h-4" />
              </a>

              <a
                href={TEAM_DATA.socials.facebook}
                target="_blank"
                rel="noopener noreferrer"
                title="Página no Facebook"
                className="w-8 h-8 rounded bg-surface-raised border border-surface-border flex items-center justify-center text-titanium-300 hover:text-primary hover:border-primary transition-colors"
              >
                <Facebook className="w-4 h-4" />
              </a>
            </div>
          </div>
        </div>

        {/* BOTTOM COPYRIGHT & ADMIN LINK */}
        <div className="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs font-mono text-titanium-500">
          <div className="flex items-center gap-4">
            <p>
              © {new Date().getFullYear()} Equipe Trincabotz CEFET-MG. Todos os direitos reservados.
            </p>
            <Link
              href="/admin"
              className="flex items-center gap-1 text-[11px] text-titanium-600 hover:text-primary transition-colors"
              title="Área Administrativa da Equipe"
            >
              <Lock className="w-3 h-3" />
              <span>Painel ADM</span>
            </Link>
          </div>

          <button
            onClick={scrollToTop}
            className="flex items-center gap-2 px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-titanium-300 hover:text-white hover:border-primary transition-colors"
          >
            <span>Voltar ao Topo</span>
            <ArrowUp className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>
    </footer>
  );
}
