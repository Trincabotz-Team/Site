import { NextResponse } from "next/server";
import { getCmsData, saveCmsData } from "@/lib/cmsStore";

export async function GET() {
  const data = getCmsData();
  if (!data) {
    return NextResponse.json({ error: "Data not found" }, { status: 404 });
  }
  return NextResponse.json(data);
}

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const currentData = getCmsData() || {};

    // Merge or update specific entity
    const updatedData = {
      ...currentData,
      ...body,
    };

    const success = saveCmsData(updatedData);
    if (!success) {
      return NextResponse.json({ error: "Failed to persist data" }, { status: 500 });
    }

    return NextResponse.json({ success: true, data: updatedData });
  } catch (error) {
    return NextResponse.json({ error: "Invalid payload", details: String(error) }, { status: 400 });
  }
}
