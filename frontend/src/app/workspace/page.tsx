"use client";
import { useState } from "react";
import Link from "next/link";
import { useCreateWorkspace, useWorkspaces } from "@/lib/queries/workspace.queries";
import type { Workspace } from "@/types/api";

export default function WorkspacePage() {
  const { data } = useWorkspaces();
  const createWs = useCreateWorkspace();
  const [name, setName] = useState("");
  const workspaces: Workspace[] = data || [];
  return (
    <main className="mx-auto max-w-2xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">워크스페이스</h1>
      <div className="flex gap-2">
        <input className="border rounded p-2 w-full" placeholder="새 워크스페이스 이름" value={name} onChange={(e)=>setName(e.target.value)} />
        <button className="bg-black text-white rounded px-4" onClick={()=> name && createWs.mutate({ name })}>추가</button>
      </div>
      <ul className="space-y-2">
        {workspaces.map(ws => (
          <li key={ws.workspace_id} className="border rounded p-3 flex justify-between">
            <span>{ws.name}</span>
            <Link className="underline" href={`/workspace/${ws.workspace_id}`}>열기</Link>
          </li>
        ))}
      </ul>
    </main>
  );
}
