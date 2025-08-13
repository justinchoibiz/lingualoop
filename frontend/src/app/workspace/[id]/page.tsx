"use client";
import { useParams } from "next/navigation";
import { useCreateIdiom, useDeleteIdiom, useIdioms, useUpdateIdiom } from "@/lib/queries/workspace.queries";
import type { Idiom } from "@/types/api";
import { useState } from "react";

export default function WorkspaceDetailPage() {
  const params = useParams<{ id: string }>();
  const wsId = params.id;
  const { data } = useIdioms(wsId);
  const createIdiom = useCreateIdiom(wsId);
  const updateIdiom = useUpdateIdiom(wsId);
  const deleteIdiom = useDeleteIdiom(wsId);
  const [text, setText] = useState("");

  const idioms: Idiom[] = data || [];
  return (
    <main className="mx-auto max-w-2xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">관용구</h1>
      <div className="flex gap-2">
        <input className="border rounded p-2 w-full" placeholder="관용구 텍스트" value={text} onChange={(e)=>setText(e.target.value)} />
        <button className="bg-black text-white rounded px-4" onClick={()=> text && createIdiom.mutate({ text })}>추가</button>
      </div>
      <ul className="space-y-2">
        {idioms.map((i) => (
          <li key={i.idiom_id} className="border rounded p-3 flex gap-2 items-center">
            <span className="flex-1">{i.text}</span>
            <a className="text-sm underline" href={`/workspace/${wsId}/idioms/${i.idiom_id}`}>번역</a>
            <button className="text-sm underline" onClick={()=> updateIdiom.mutate({ idiom_id: i.idiom_id, data: { text: i.text + "!" } })}>수정</button>
            <button className="text-sm text-red-600 underline" onClick={()=> deleteIdiom.mutate(i.idiom_id)}>삭제</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
