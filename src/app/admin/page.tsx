"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import {
  ShieldAlert,
  Plus,
  Trash2,
  Edit3,
  Save,
  CheckCircle2,
  LogOut,
  ExternalLink,
  Calendar,
  Layers,
  Inbox,
  Gauge,
  Cpu,
  Sparkles,
  Award,
} from "lucide-react";
import { ActionEvent, Robot } from "@/data/teamData";

interface CmsData {
  metrics: { label: string; value: string }[];
  hudStatus: string;
  nextEvent: string;
  actions: ActionEvent[];
  robots: Robot[];
  celeritas: Record<string, unknown>;
  partnershipInquiries: {
    id: string;
    company: string;
    representative: string;
    email: string;
    interest: string;
    message: string;
    createdAt: string;
    status: string;
  }[];
}

export default function AdminDashboardPage() {
  const [data, setData] = useState<CmsData | null>(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState<"actions" | "robots" | "inbox" | "metrics">("actions");
  const [saveStatus, setSaveStatus] = useState<string | null>(null);
  const router = useRouter();

  // EDIT ACTION STATE
  const [editingAction, setEditingAction] = useState<ActionEvent | null>(null);
  const [isNewAction, setIsNewAction] = useState(false);

  // EDIT ROBOT STATE
  const [editingRobot, setEditingRobot] = useState<Robot | null>(null);
  const [isNewRobot, setIsNewRobot] = useState(false);

  // AUTH CHECK & LOAD DATA
  useEffect(() => {
    const isLogged = localStorage.getItem("trincabotz_admin_logged");
    if (!isLogged) {
      router.push("/admin/login");
      return;
    }

    fetchCmsData();
  }, [router]);

  const fetchCmsData = async () => {
    try {
      const res = await fetch("/api/cms");
      if (res.ok) {
        const json = await res.json();
        setData(json);
      }
    } catch (err) {
      console.error("Failed to load CMS data:", err);
    } finally {
      setLoading(false);
    }
  };

  const persistData = async (updatedData: CmsData) => {
    setData(updatedData);
    setSaveStatus("Salvando alterações no site...");
    try {
      const res = await fetch("/api/cms", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(updatedData),
      });

      if (res.ok) {
        setSaveStatus("Alterações salvas com sucesso e ao vivo no site!");
        setTimeout(() => setSaveStatus(null), 3500);
      } else {
        setSaveStatus("Erro ao salvar dados.");
      }
    } catch {
      setSaveStatus("Falha na conexão com o servidor.");
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("trincabotz_admin_logged");
    router.push("/admin/login");
  };

  // --- ACTIONS (AÇÕES & EVENTOS) CRUD ---
  const handleSaveAction = (e: React.FormEvent) => {
    e.preventDefault();
    if (!data || !editingAction) return;

    let updatedActions: ActionEvent[];
    if (isNewAction) {
      const newActionWithId = {
        ...editingAction,
        id: editingAction.id || "acao_" + Date.now(),
      };
      updatedActions = [newActionWithId, ...data.actions];
    } else {
      updatedActions = data.actions.map((a) =>
        a.id === editingAction.id ? editingAction : a
      );
    }

    const updated = { ...data, actions: updatedActions };
    persistData(updated);
    setEditingAction(null);
    setIsNewAction(false);
  };

  const handleDeleteAction = (id: string) => {
    if (!data || !confirm("Tem certeza que deseja excluir esta publicação?")) return;
    const updatedActions = data.actions.filter((a) => a.id !== id);
    persistData({ ...data, actions: updatedActions });
  };

  // --- ROBOTS CRUD ---
  const handleSaveRobot = (e: React.FormEvent) => {
    e.preventDefault();
    if (!data || !editingRobot) return;

    let updatedRobots: Robot[];
    if (isNewRobot) {
      const newRobotWithId = {
        ...editingRobot,
        id: editingRobot.id || "robo_" + Date.now(),
      };
      updatedRobots = [...data.robots, newRobotWithId];
    } else {
      updatedRobots = data.robots.map((r) =>
        r.id === editingRobot.id ? editingRobot : r
      );
    }

    persistData({ ...data, robots: updatedRobots });
    setEditingRobot(null);
    setIsNewRobot(false);
  };

  const handleDeleteRobot = (id: string) => {
    if (!data || !confirm("Tem certeza que deseja remover este robô?")) return;
    const updatedRobots = data.robots.filter((r) => r.id !== id);
    persistData({ ...data, robots: updatedRobots });
  };

  // --- INQUIRIES DELETE ---
  const handleDeleteInquiry = (id: string) => {
    if (!data || !confirm("Excluir esta mensagem de parceria?")) return;
    const updatedInquiries = data.partnershipInquiries.filter((inq) => inq.id !== id);
    persistData({ ...data, partnershipInquiries: updatedInquiries });
  };

  if (loading || !data) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center text-titanium-400 font-mono text-sm">
        Carregando painel de moderação do Trincabotz...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background text-titanium-100 flex flex-col z-20 relative">
      {/* TOP ADMIN BAR */}
      <header className="bg-surface border-b border-surface-border px-6 py-4 flex flex-wrap items-center justify-between gap-4 sticky top-0 z-30">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded bg-primary flex items-center justify-center text-white shadow-[0_0_15px_rgba(236,49,54,0.4)]">
            <ShieldAlert className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="font-display font-black text-lg text-white tracking-wider">
                TRINCABOTZ
              </span>
              <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded bg-primary/20 text-primary border border-primary/40">
                PAINEL ADM
              </span>
            </div>
            <p className="text-[10px] font-mono text-titanium-400 uppercase tracking-widest">
              GESTÃO DE CONTEÚDO E MODERAÇÃO
            </p>
          </div>
        </div>

        {/* SAVE STATUS NOTIFICATION */}
        {saveStatus && (
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-500/20 border border-emerald-500/40 text-emerald-400 text-xs font-mono animate-in fade-in">
            <CheckCircle2 className="w-3.5 h-3.5" />
            <span>{saveStatus}</span>
          </div>
        )}

        <div className="flex items-center gap-3">
          <Link
            href="/"
            target="_blank"
            className="flex items-center gap-1.5 text-xs font-mono text-titanium-300 hover:text-white px-3 py-1.5 rounded bg-surface-raised border border-surface-border transition-colors"
          >
            <span>Ver Site Ao Vivo</span>
            <ExternalLink className="w-3.5 h-3.5" />
          </Link>

          <button
            onClick={handleLogout}
            className="flex items-center gap-1.5 text-xs font-mono text-red-400 hover:text-red-300 px-3 py-1.5 rounded bg-red-500/10 border border-red-500/20 transition-colors"
          >
            <LogOut className="w-3.5 h-3.5" />
            <span>Sair</span>
          </button>
        </div>
      </header>

      {/* DASHBOARD BODY */}
      <div className="max-w-7xl mx-auto w-full px-4 sm:px-6 lg:px-8 py-8 flex-1">
        {/* TABS NAVIGATION */}
        <div className="flex flex-wrap gap-2 border-b border-surface-border pb-4 mb-8">
          <button
            onClick={() => {
              setActiveTab("actions");
              setEditingAction(null);
            }}
            className={`flex items-center gap-2 px-4 py-2.5 rounded-lg text-xs font-mono font-bold uppercase transition-all ${
              activeTab === "actions"
                ? "bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                : "bg-surface border border-surface-border text-titanium-400 hover:text-white"
            }`}
          >
            <Calendar className="w-4 h-4" />
            <span>Ações & Eventos ({data.actions.length})</span>
          </button>

          <button
            onClick={() => {
              setActiveTab("robots");
              setEditingRobot(null);
            }}
            className={`flex items-center gap-2 px-4 py-2.5 rounded-lg text-xs font-mono font-bold uppercase transition-all ${
              activeTab === "robots"
                ? "bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                : "bg-surface border border-surface-border text-titanium-400 hover:text-white"
            }`}
          >
            <Layers className="w-4 h-4" />
            <span>Robôs & Projetos ({data.robots.length})</span>
          </button>

          <button
            onClick={() => setActiveTab("inbox")}
            className={`flex items-center gap-2 px-4 py-2.5 rounded-lg text-xs font-mono font-bold uppercase transition-all relative ${
              activeTab === "inbox"
                ? "bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                : "bg-surface border border-surface-border text-titanium-400 hover:text-white"
            }`}
          >
            <Inbox className="w-4 h-4" />
            <span>Mensagens de Parcerias</span>
            {data.partnershipInquiries?.length > 0 && (
              <span className="px-1.5 py-0.2 rounded-full bg-electric text-black font-mono font-black text-[10px]">
                {data.partnershipInquiries.length}
              </span>
            )}
          </button>

          <button
            onClick={() => setActiveTab("metrics")}
            className={`flex items-center gap-2 px-4 py-2.5 rounded-lg text-xs font-mono font-bold uppercase transition-all ${
              activeTab === "metrics"
                ? "bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                : "bg-surface border border-surface-border text-titanium-400 hover:text-white"
            }`}
          >
            <Gauge className="w-4 h-4" />
            <span>Métricas & HUD</span>
          </button>
        </div>

        {/* TAB 1: AÇÕES & EVENTOS */}
        {activeTab === "actions" && (
          <div>
            {!editingAction ? (
              <div>
                <div className="flex items-center justify-between mb-6">
                  <div>
                    <h2 className="font-display font-black text-2xl text-white uppercase">
                      Gerenciar Ações & Eventos
                    </h2>
                    <p className="text-xs text-titanium-400 font-sans">
                      Publique novas matérias sobre oficinas em escolas públicas, workshops e viagens de torneio.
                    </p>
                  </div>

                  <button
                    onClick={() => {
                      setIsNewAction(true);
                      setEditingAction({
                        id: "",
                        title: "",
                        date: new Date().toLocaleDateString("pt-BR", { day: "2-digit", month: "long", year: "numeric" }),
                        category: "Oficinas Escolares",
                        readTime: "3 min de leitura",
                        summary: "",
                        content: "",
                        impactMetrics: [
                          { label: "Estudantes Atendidos", value: "+100" },
                          { label: "Kits Montados", value: "20" },
                          { label: "Escolas Visitadas", value: "2" },
                        ],
                        image: "https://images.unsplash.com/photo-1581092921461-eab62e97a780?auto=format&fit=crop&w=1200&q=80",
                      });
                    }}
                    className="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                  >
                    <Plus className="w-4 h-4" />
                    <span>Nova Publicação</span>
                  </button>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {data.actions.map((act) => (
                    <div
                      key={act.id}
                      className="rounded-xl bg-surface border border-surface-border p-5 flex flex-col justify-between"
                    >
                      <div>
                        <div className="flex items-center justify-between text-[11px] font-mono text-titanium-400 mb-2">
                          <span className="text-primary font-bold">{act.category}</span>
                          <span>{act.date}</span>
                        </div>
                        <h3 className="font-display font-bold text-lg text-white mb-2 leading-snug">
                          {act.title}
                        </h3>
                        <p className="text-xs text-titanium-400 font-sans line-clamp-3 mb-4">
                          {act.summary}
                        </p>
                      </div>

                      <div className="pt-4 border-t border-surface-border flex items-center justify-between">
                        <button
                          onClick={() => {
                            setIsNewAction(false);
                            setEditingAction(act);
                          }}
                          className="flex items-center gap-1.5 text-xs font-mono text-titanium-300 hover:text-white"
                        >
                          <Edit3 className="w-3.5 h-3.5" />
                          <span>Editar</span>
                        </button>
                        <button
                          onClick={() => handleDeleteAction(act.id)}
                          className="flex items-center gap-1.5 text-xs font-mono text-red-400 hover:text-red-300"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                          <span>Excluir</span>
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              /* FORM DE EDIÇÃO/CRIAÇÃO DE AÇÃO */
              <div className="max-w-3xl bg-surface border border-surface-border rounded-xl p-8">
                <div className="flex items-center justify-between pb-6 mb-6 border-b border-surface-border">
                  <h3 className="font-display font-bold text-xl text-white uppercase">
                    {isNewAction ? "Nova Publicação de Ação/Evento" : "Editar Publicação"}
                  </h3>
                  <button
                    onClick={() => setEditingAction(null)}
                    className="text-xs font-mono text-titanium-400 hover:text-white"
                  >
                    Cancelar
                  </button>
                </div>

                <form onSubmit={handleSaveAction} className="space-y-4">
                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      Título da Ação ou Evento
                    </label>
                    <input
                      type="text"
                      required
                      value={editingAction.title}
                      onChange={(e) => setEditingAction({ ...editingAction, title: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                    />
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Categoria
                      </label>
                      <select
                        value={editingAction.category}
                        onChange={(e) =>
                          setEditingAction({
                            ...editingAction,
                            category: e.target.value as ActionEvent["category"],
                          })
                        }
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                      >
                        <option>Oficinas Escolares</option>
                        <option>Workshops</option>
                        <option>Competições</option>
                        <option>Engenharia</option>
                      </select>
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Data de Realização
                      </label>
                      <input
                        type="text"
                        value={editingAction.date}
                        onChange={(e) => setEditingAction({ ...editingAction, date: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                      />
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Tempo de Leitura
                      </label>
                      <input
                        type="text"
                        value={editingAction.readTime}
                        onChange={(e) => setEditingAction({ ...editingAction, readTime: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      URL da Foto de Capa (Unsplash ou link de imagem)
                    </label>
                    <input
                      type="url"
                      required
                      value={editingAction.image}
                      onChange={(e) => setEditingAction({ ...editingAction, image: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                    />
                  </div>

                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      Resumo Curto (exibido nos cards do feed)
                    </label>
                    <textarea
                      rows={2}
                      required
                      value={editingAction.summary}
                      onChange={(e) => setEditingAction({ ...editingAction, summary: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary"
                    />
                  </div>

                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      Conteúdo Completo (Relato detalhado)
                    </label>
                    <textarea
                      rows={6}
                      required
                      value={editingAction.content}
                      onChange={(e) => setEditingAction({ ...editingAction, content: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-sans"
                    />
                  </div>

                  {/* IMPACT METRICS */}
                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-2">
                      Métricas de Impacto da Ação
                    </label>
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                      {editingAction.impactMetrics.map((met, idx) => (
                        <div key={idx} className="p-3 rounded bg-surface-raised border border-surface-border space-y-1.5">
                          <input
                            type="text"
                            placeholder="Valor (ex: +350)"
                            value={met.value}
                            onChange={(e) => {
                              const updated = [...editingAction.impactMetrics];
                              updated[idx].value = e.target.value;
                              setEditingAction({ ...editingAction, impactMetrics: updated });
                            }}
                            className="w-full px-2 py-1 rounded bg-surface border border-surface-border text-xs text-primary font-bold font-mono"
                          />
                          <input
                            type="text"
                            placeholder="Rótulo (ex: Alunos)"
                            value={met.label}
                            onChange={(e) => {
                              const updated = [...editingAction.impactMetrics];
                              updated[idx].label = e.target.value;
                              setEditingAction({ ...editingAction, impactMetrics: updated });
                            }}
                            className="w-full px-2 py-1 rounded bg-surface border border-surface-border text-[11px] text-titanium-300"
                          />
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="pt-4 flex items-center gap-3">
                    <button
                      type="submit"
                      className="flex items-center gap-2 px-6 py-3 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase"
                    >
                      <Save className="w-4 h-4" />
                      <span>Salvar Publicação</span>
                    </button>
                    <button
                      type="button"
                      onClick={() => setEditingAction(null)}
                      className="px-5 py-3 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-titanium-400 hover:text-white"
                    >
                      Cancelar
                    </button>
                  </div>
                </form>
              </div>
            )}
          </div>
        )}

        {/* TAB 2: ROBÔS & PROJETOS */}
        {activeTab === "robots" && (
          <div>
            {!editingRobot ? (
              <div>
                <div className="flex items-center justify-between mb-6">
                  <div>
                    <h2 className="font-display font-black text-2xl text-white uppercase">
                      Hangar & Robôs de Combate
                    </h2>
                    <p className="text-xs text-titanium-400 font-sans">
                      Atualize o status de combate, armas, blindagens e adicione novos robôs.
                    </p>
                  </div>

                  <button
                    onClick={() => {
                      setIsNewRobot(true);
                      setEditingRobot({
                        id: "",
                        name: "",
                        category: "Lightweight",
                        weight: "27.2 kg",
                        weapon: "",
                        topSpeed: "25 km/h",
                        armor: "Hardox 450",
                        chassis: "Alumínio 7075-T6",
                        power: "Baterias LiPo 6S",
                        status: "Ativo",
                        description: "",
                        image: "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?auto=format&fit=crop&w=1200&q=80",
                        blueprintFeatures: ["Transmissão de alta precisão", "Blindagem balística"],
                      });
                    }}
                    className="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase shadow-[0_0_15px_rgba(236,49,54,0.35)]"
                  >
                    <Plus className="w-4 h-4" />
                    <span>Adicionar Robô</span>
                  </button>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {data.robots.map((r) => (
                    <div
                      key={r.id}
                      className="rounded-xl bg-surface border border-surface-border p-5 flex flex-col justify-between"
                    >
                      <div>
                        <div className="flex items-center justify-between text-[11px] font-mono mb-2">
                          <span className="text-primary font-bold">{r.category}</span>
                          <span
                            className={`px-2 py-0.5 rounded ${
                              r.status === "Campeão" ? "bg-amber-500/20 text-amber-300" : "bg-surface-raised text-titanium-300"
                            }`}
                          >
                            {r.status}
                          </span>
                        </div>
                        <h3 className="font-display font-black text-2xl text-white uppercase tracking-tight mb-1">
                          {r.name}
                        </h3>
                        <p className="text-xs font-mono text-titanium-400 mb-2">
                          Arma: {r.weapon}
                        </p>
                        <p className="text-xs text-titanium-400 font-sans line-clamp-2">
                          {r.description}
                        </p>
                      </div>

                      <div className="pt-4 border-t border-surface-border flex items-center justify-between mt-4">
                        <button
                          onClick={() => {
                            setIsNewRobot(false);
                            setEditingRobot(r);
                          }}
                          className="flex items-center gap-1.5 text-xs font-mono text-titanium-300 hover:text-white"
                        >
                          <Edit3 className="w-3.5 h-3.5" />
                          <span>Editar Ficha</span>
                        </button>
                        <button
                          onClick={() => handleDeleteRobot(r.id)}
                          className="flex items-center gap-1.5 text-xs font-mono text-red-400 hover:text-red-300"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                          <span>Remover</span>
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              /* FORM DE EDIÇÃO DO ROBÔ */
              <div className="max-w-3xl bg-surface border border-surface-border rounded-xl p-8">
                <div className="flex items-center justify-between pb-6 mb-6 border-b border-surface-border">
                  <h3 className="font-display font-bold text-xl text-white uppercase">
                    {isNewRobot ? "Adicionar Novo Robô de Combate" : `Editar Ficha: ${editingRobot.name}`}
                  </h3>
                  <button
                    onClick={() => setEditingRobot(null)}
                    className="text-xs font-mono text-titanium-400 hover:text-white"
                  >
                    Cancelar
                  </button>
                </div>

                <form onSubmit={handleSaveRobot} className="space-y-4">
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Nome do Robô
                      </label>
                      <input
                        type="text"
                        required
                        value={editingRobot.name}
                        onChange={(e) => setEditingRobot({ ...editingRobot, name: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Status de Competição
                      </label>
                      <select
                        value={editingRobot.status}
                        onChange={(e) =>
                          setEditingRobot({
                            ...editingRobot,
                            status: e.target.value as Robot["status"],
                          })
                        }
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      >
                        <option>Ativo</option>
                        <option>Campeão</option>
                        <option>Em Desenvolvimento</option>
                        <option>Legado de Combate</option>
                      </select>
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Categoria
                      </label>
                      <input
                        type="text"
                        required
                        value={editingRobot.category}
                        onChange={(e) => setEditingRobot({ ...editingRobot, category: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Peso Oficial
                      </label>
                      <input
                        type="text"
                        required
                        value={editingRobot.weight}
                        onChange={(e) => setEditingRobot({ ...editingRobot, weight: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Velocidade Máxima
                      </label>
                      <input
                        type="text"
                        value={editingRobot.topSpeed || ""}
                        onChange={(e) => setEditingRobot({ ...editingRobot, topSpeed: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Armamento Principal
                      </label>
                      <input
                        type="text"
                        required
                        value={editingRobot.weapon}
                        onChange={(e) => setEditingRobot({ ...editingRobot, weapon: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>

                    <div>
                      <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                        Blindagem & Materiais
                      </label>
                      <input
                        type="text"
                        required
                        value={editingRobot.armor}
                        onChange={(e) => setEditingRobot({ ...editingRobot, armor: e.target.value })}
                        className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      URL da Foto do Robô
                    </label>
                    <input
                      type="url"
                      value={editingRobot.image || ""}
                      onChange={(e) => setEditingRobot({ ...editingRobot, image: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-mono"
                    />
                  </div>

                  <div>
                    <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                      Descrição Tática
                    </label>
                    <textarea
                      rows={3}
                      required
                      value={editingRobot.description}
                      onChange={(e) => setEditingRobot({ ...editingRobot, description: e.target.value })}
                      className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary font-sans"
                    />
                  </div>

                  <div className="pt-4 flex items-center gap-3">
                    <button
                      type="submit"
                      className="flex items-center gap-2 px-6 py-3 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase"
                    >
                      <Save className="w-4 h-4" />
                      <span>Salvar Ficha Técnica</span>
                    </button>
                    <button
                      type="button"
                      onClick={() => setEditingRobot(null)}
                      className="px-5 py-3 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-titanium-400 hover:text-white"
                    >
                      Cancelar
                    </button>
                  </div>
                </form>
              </div>
            )}
          </div>
        )}

        {/* TAB 3: INBOX DE PARCERIAS */}
        {activeTab === "inbox" && (
          <div>
            <div className="mb-6">
              <h2 className="font-display font-black text-2xl text-white uppercase">
                Caixa de Entrada de Parcerias
              </h2>
              <p className="text-xs text-titanium-400 font-sans">
                Empresas e instituições que enviaram propostas de patrocínio ou apoio pelo formulário do site.
              </p>
            </div>

            {(!data.partnershipInquiries || data.partnershipInquiries.length === 0) ? (
              <div className="p-12 rounded-xl bg-surface border border-surface-border text-center text-titanium-400 font-mono text-xs">
                Nenhuma mensagem de parceria recebida até o momento.
              </div>
            ) : (
              <div className="space-y-4">
                {data.partnershipInquiries.map((inq) => (
                  <div
                    key={inq.id}
                    className="p-6 rounded-xl bg-surface border border-surface-border flex flex-col md:flex-row md:items-start justify-between gap-6"
                  >
                    <div className="space-y-2">
                      <div className="flex items-center gap-2 text-xs font-mono">
                        <span className="font-bold text-white text-sm">{inq.company}</span>
                        <span className="text-primary font-semibold">({inq.interest})</span>
                        <span className="text-titanium-500">• {new Date(inq.createdAt).toLocaleDateString("pt-BR")}</span>
                      </div>

                      <p className="text-xs font-mono text-titanium-300">
                        Representante: <strong className="text-white">{inq.representative}</strong> • E-mail:{" "}
                        <a href={`mailto:${inq.email}`} className="text-electric underline">
                          {inq.email}
                        </a>
                      </p>

                      <p className="text-xs text-titanium-200 font-sans whitespace-pre-line pt-2 border-t border-surface-border/50">
                        "{inq.message}"
                      </p>
                    </div>

                    <div className="shrink-0">
                      <button
                        onClick={() => handleDeleteInquiry(inq.id)}
                        className="p-2 rounded bg-surface-raised border border-surface-border text-red-400 hover:text-red-300 transition-colors"
                        title="Excluir mensagem"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        {/* TAB 4: MÉTRICAS & HUD STATUS */}
        {activeTab === "metrics" && (
          <div className="max-w-2xl bg-surface border border-surface-border rounded-xl p-8">
            <h2 className="font-display font-black text-2xl text-white uppercase mb-2">
              Telemetria Global & HUD
            </h2>
            <p className="text-xs text-titanium-400 font-sans mb-6">
              Altere os dados de impacto exibidos no cabeçalho e na tela inicial do site.
            </p>

            <div className="space-y-5">
              <div>
                <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-1.5">
                  Texto de Status no HUD do Topo
                </label>
                <input
                  type="text"
                  value={data.hudStatus}
                  onChange={(e) => setData({ ...data, hudStatus: e.target.value })}
                  className="w-full px-3.5 py-2.5 rounded bg-surface-raised border border-surface-border text-xs text-white font-mono focus:outline-none focus:border-primary"
                />
              </div>

              <div>
                <label className="block text-[11px] font-mono text-titanium-400 uppercase mb-2">
                  4 Métricas da Seção Principal
                </label>
                <div className="space-y-3">
                  {data.metrics.map((m, idx) => (
                    <div key={idx} className="grid grid-cols-2 gap-3">
                      <input
                        type="text"
                        value={m.label}
                        onChange={(e) => {
                          const updated = [...data.metrics];
                          updated[idx].label = e.target.value;
                          setData({ ...data, metrics: updated });
                        }}
                        className="px-3 py-2 rounded bg-surface-raised border border-surface-border text-xs text-titanium-300 font-mono"
                      />
                      <input
                        type="text"
                        value={m.value}
                        onChange={(e) => {
                          const updated = [...data.metrics];
                          updated[idx].value = e.target.value;
                          setData({ ...data, metrics: updated });
                        }}
                        className="px-3 py-2 rounded bg-surface-raised border border-surface-border text-xs text-primary font-bold font-mono"
                      />
                    </div>
                  ))}
                </div>
              </div>

              <div className="pt-4">
                <button
                  onClick={() => persistData(data)}
                  className="flex items-center gap-2 px-6 py-3 rounded-lg bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase"
                >
                  <Save className="w-4 h-4" />
                  <span>Salvar Configurações Globais</span>
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
