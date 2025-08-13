"use client";
import { useState } from "react";
import api from "@/lib/api/client";
import { toast } from "sonner";

export default function IntegrationsPage(){
  const [key, setKey] = useState("");
  const [db, setDb] = useState("");
  const save = async ()=>{
    await api.put("/settings/integrations/notion", { notion_api_key: key, notion_database_id: db });
    toast.success("Notion 연동 저장됨");
  };
  return (
    <main className="mx-auto max-w-xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">통합 설정</h1>
      <div className="space-y-2">
        <input className="border rounded p-2 w-full" placeholder="Notion API Key" value={key} onChange={(e)=> setKey(e.target.value)} />
        <input className="border rounded p-2 w-full" placeholder="Notion Database ID" value={db} onChange={(e)=> setDb(e.target.value)} />
        <button className="bg-black text-white rounded px-4 py-2" onClick={save}>저장</button>
      </div>
    </main>
  );
}
