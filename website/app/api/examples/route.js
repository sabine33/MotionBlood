import { NextResponse } from "next/server";
import { examples } from "@/lib/examples";

export const dynamic = "force-static";

export function GET() {
  return NextResponse.json({ count: examples.length, examples });
}
