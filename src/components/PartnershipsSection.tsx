"use client";

import { useState } from "react";
import { PARTNERSHIP_TIERS, TEAM_DATA } from "@/data/teamData";
import {
  Shield,
  CheckCircle2,
  Mail,
  Phone,
  MapPin,
  Building2,
  Download,
  FileText,
  Award,
  Sparkles,
} from "lucide-react";

export default function PartnershipsSection() {
  const [formData, setFormData] = useState({
    company: "",
    representative: "",
    email: "",
    interest: "Cota Ouro",
    message: "",
  });
  const [submitted, setSubmitted] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);

    try {
      await fetch("/api/cms/partnerships", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      });
      setSubmitted(true);
    } catch (err) {
      console.error("Error submitting partnership proposal:", err);
      setSubmitted(true);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section id="parcerias" className="relative py-28 px-4 sm:px-6 lg:px-8 z-10">
      <div className="max-w-7xl mx-auto">
        {/* HEADER */}
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
          <div>
            <span className="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">
              04 // PLANO OFICIAL DE PARCERIAS 2025
            </span>
            <h2 className="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
              ACELERE SUA MARCA
              <br />
              <span className="text-titanium-300">
                COM O TRINCABOTZ
              </span>
            </h2>
          </div>

          <p className="max-w-md text-sm text-titanium-400 font-sans leading-relaxed">
            Não atuamos com orçamentos comerciais; construímos parcerias estratégicas com empresas e indústrias que buscam inovação, visibilidade nacional nas maiores arenas da América Latina e acesso aos melhores talentos de engenharia do CEFET-MG.
          </p>
        </div>

        {/* DOWNLOAD OFFICIAL DOCUMENTS CALLOUT */}
        <div className="mb-12 p-6 rounded-2xl bg-surface-raised/80 border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <div className="w-12 h-12 rounded-xl bg-primary/20 border border-primary/30 flex items-center justify-center text-primary shrink-0">
              <FileText className="w-6 h-6" />
            </div>
            <div>
              <h4 className="font-display font-bold text-white text-base uppercase">
                Documentos Oficiais de Parceria 2025
              </h4>
              <p className="text-xs text-titanium-400 font-sans">
                Consulte nossa proposta formal com detalhamento de contrapartidas, alcance nas redes (+23.500 views) e cotas.
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <a
              href="/assets/docs/proposta_parceria_trincabotz_2025.pdf"
              download
              className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-surface border border-surface-border hover:border-primary text-xs font-mono font-bold text-white transition-all"
            >
              <Download className="w-4 h-4 text-primary" />
              <span>Proposta de Parceria (PDF)</span>
            </a>
            <a
              href="/assets/docs/midia_kit_trincabotz.pdf"
              download
              className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-surface border border-surface-border hover:border-titanium-400 text-xs font-mono font-bold text-white transition-all"
            >
              <Download className="w-4 h-4 text-titanium-300" />
              <span>Mídia Kit Oficial (PDF)</span>
            </a>
          </div>
        </div>

        {/* 5 OFFICIAL COTAS TIERS */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-6 mb-16">
          {PARTNERSHIP_TIERS.map((tier, idx) => {
            const isDiamante = tier.tier === "Diamante";
            const isOuro = tier.tier === "Ouro";

            return (
              <div
                key={idx}
                className={`p-6 rounded-xl bg-surface border transition-all duration-300 flex flex-col justify-between group hover:-translate-y-1 relative ${
                  isDiamante
                    ? "border-electric/50 shadow-[0_0_30px_rgba(0,240,255,0.15)] bg-gradient-to-b from-surface via-surface to-surface-raised"
                    : isOuro
                    ? "border-amber-500/40 shadow-[0_0_20px_rgba(245,158,11,0.1)]"
                    : "border-surface-border hover:border-primary/50"
                }`}
              >
                <div>
                  <div className="flex items-center justify-between mb-4">
                    <span
                      className={`text-[10px] font-mono font-bold uppercase px-2 py-0.5 rounded border ${
                        isDiamante
                          ? "bg-electric/20 text-electric border-electric/40"
                          : isOuro
                          ? "bg-amber-500/20 text-amber-300 border-amber-500/40"
                          : "bg-surface-raised text-titanium-300 border-surface-border"
                      }`}
                    >
                      {tier.tier}
                    </span>
                    <Shield className="w-4 h-4 text-titanium-500" />
                  </div>

                  <div className="font-display font-black text-xl text-white uppercase mb-1">
                    {tier.value}
                  </div>

                  <h3 className="font-mono font-bold text-xs text-titanium-300 uppercase mb-3">
                    {tier.title}
                  </h3>

                  <p className="text-[11px] text-titanium-400 font-sans leading-relaxed mb-4">
                    {tier.description}
                  </p>

                  <div className="space-y-2 pt-4 border-t border-surface-border/60">
                    <span className="text-[9px] font-mono uppercase tracking-widest text-titanium-500 block mb-1">
                      Contrapartidas
                    </span>
                    {tier.benefits.map((b, bIdx) => (
                      <div key={bIdx} className="flex items-start gap-2 text-[11px] text-titanium-300">
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 shrink-0 mt-0.5" />
                        <span className="font-sans leading-tight">{b}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="mt-6 pt-3">
                  <a
                    href="#contato-form"
                    onClick={() => setFormData({ ...formData, interest: `Cota ${tier.tier}` })}
                    className="block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono font-bold text-titanium-200 hover:text-white hover:border-primary transition-all"
                  >
                    Selecionar Cota
                  </a>
                </div>
              </div>
            );
          })}
        </div>

        {/* CONTACT FORM & DIRECT INFO */}
        <div id="contato-form" className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-stretch">
          {/* LEFT: DIRECT INFO */}
          <div className="lg:col-span-5 rounded-xl bg-surface-raised/70 border border-surface-border p-8 backdrop-blur-md flex flex-col justify-between">
            <div>
              <div className="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-primary/20 border border-primary/30 text-primary text-xs font-mono font-bold uppercase mb-6">
                <Building2 className="w-3.5 h-3.5" />
                <span>Relações Institucionais</span>
              </div>

              <h3 className="font-display font-black text-2xl text-white uppercase mb-4">
                Leve a sua empresa para a arena
              </h3>

              <p className="text-sm text-titanium-300 font-sans leading-relaxed mb-8">
                Estamos prontos para agendar uma reunião técnica presencial com a equipe no CEFET-MG ou virtual com nossa diretoria para alinhar formatos de apoio financeiro ou permuta técnica.
              </p>

              <div className="space-y-4 text-xs font-mono text-titanium-300">
                <div className="flex items-center gap-3 p-3 rounded bg-surface border border-surface-border">
                  <Mail className="w-4 h-4 text-primary shrink-0" />
                  <a href="mailto:equipe@trincabotz.com.br" className="hover:text-white transition-colors">
                    equipe@trincabotz.com.br
                  </a>
                </div>

                <div className="flex items-center gap-3 p-3 rounded bg-surface border border-surface-border">
                  <Phone className="w-4 h-4 text-primary shrink-0" />
                  <span>+55 (31) 97264-2554 (WhatsApp Oficial)</span>
                </div>

                <div className="flex items-start gap-3 p-3 rounded bg-surface border border-surface-border">
                  <MapPin className="w-4 h-4 text-primary shrink-0 mt-0.5" />
                  <span className="leading-relaxed">
                    Av. Amazonas, 7675 - Campus II, Nova Gameleira, Belo Horizonte - MG (DEMAT / NEAC)
                  </span>
                </div>
              </div>
            </div>

            <div className="pt-6 mt-6 border-t border-surface-border flex items-center justify-between text-xs font-mono text-titanium-400">
              <span>CEFET-MG • Desde 2004</span>
              <span className="text-emerald-400">Diretoria Ativa 2025</span>
            </div>
          </div>

          {/* RIGHT: SUBMISSION FORM */}
          <div className="lg:col-span-7 rounded-xl bg-surface border border-surface-border p-8">
            <h4 className="font-display font-bold text-xl text-white uppercase mb-2">
              Envie sua Proposta de Parceria
            </h4>
            <p className="text-xs text-titanium-400 font-sans mb-6">
              Preencha o formulário abaixo para receber o detalhamento das cotas e agendar uma reunião técnica.
            </p>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                    Nome da Empresa *
                  </label>
                  <input
                    type="text"
                    required
                    value={formData.company}
                    onChange={(e) => setFormData({ ...formData, company: e.target.value })}
                    placeholder="Ex: Gerdau, Vallourec, Intel..."
                    className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"
                  />
                </div>

                <div>
                  <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                    Nome do Representante *
                  </label>
                  <input
                    type="text"
                    required
                    value={formData.representative}
                    onChange={(e) => setFormData({ ...formData, representative: e.target.value })}
                    placeholder="Seu nome ou cargo"
                    className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"
                  />
                </div>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                    E-mail Corporativo *
                  </label>
                  <input
                    type="email"
                    required
                    value={formData.email}
                    onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                    placeholder="contato@empresa.com.br"
                    className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"
                  />
                </div>

                <div>
                  <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                    Cota ou Formato de Interesse
                  </label>
                  <select
                    value={formData.interest}
                    onChange={(e) => setFormData({ ...formData, interest: e.target.value })}
                    className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                  >
                    <option value="Cota Diamante">Cota Diamante (A partir de R$ 16k)</option>
                    <option value="Cota Ouro">Cota Ouro (R$ 8k a 16k)</option>
                    <option value="Cota Prata">Cota Prata (R$ 4k a 8k)</option>
                    <option value="Cota Bronze">Cota Bronze (R$ 1.5k a 4k)</option>
                    <option value="Cota Apoio">Cota Apoio (Até R$ 1.5k)</option>
                    <option value="Permuta Materiais">Matéria-Prima (Aço Hardox, Titânio, Alumínio)</option>
                    <option value="Permuta Usinagem">Usinagem CNC & Corte a Laser/Água</option>
                    <option value="Permuta Eletrônica">Componentes, PCBs & Baterias</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                  Mensagem ou Descrição da Parceria *
                </label>
                <textarea
                  rows={4}
                  required
                  value={formData.message}
                  onChange={(e) => setFormData({ ...formData, message: e.target.value })}
                  placeholder="Conte-nos como sua empresa deseja colaborar com a equipe Trincabotz..."
                  className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"
                />
              </div>

              <button
                type="submit"
                disabled={submitting}
                className="w-full py-3.5 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all shadow-[0_0_20px_rgba(236,49,54,0.4)] disabled:opacity-50"
              >
                {submitting ? "Processando..." : "Enviar Proposta de Parceria"}
              </button>
            </form>

            {submitted && (
              <div className="mt-4 p-4 rounded bg-emerald-500/20 border border-emerald-500/40 text-emerald-400 text-xs font-mono text-center">
                Proposta registrada com sucesso! A diretoria do Trincabotz entrará em contato em breve.
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
