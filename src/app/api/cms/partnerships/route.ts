import { NextResponse } from "next/server";
import { getCmsData, saveCmsData } from "@/lib/cmsStore";

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const currentData = getCmsData() || {};

    const newInquiry = {
      id: "inq_" + Date.now(),
      company: body.company || "Empresa Não Informada",
      representative: body.representative || "",
      email: body.email || "",
      interest: body.interest || "Patrocínio",
      message: body.message || "",
      createdAt: new Date().toISOString(),
      status: "Não Lida",
    };

    const inquiries = Array.isArray(currentData.partnershipInquiries)
      ? [newInquiry, ...currentData.partnershipInquiries]
      : [newInquiry];

    currentData.partnershipInquiries = inquiries;
    saveCmsData(currentData);

    return NextResponse.json({ success: true, inquiry: newInquiry });
  } catch (error) {
    return NextResponse.json({ error: "Failed to save inquiry", details: String(error) }, { status: 400 });
  }
}
