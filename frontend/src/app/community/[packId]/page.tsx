"use client";
import { useParams } from "next/navigation";
import Link from "next/link";
import { useAddIdiomToPack, useImportPackToWorkspace, usePackDetail, useRemoveIdiomFromPack } from "@/lib/queries/community.queries";
import { useWorkspaces } from "@/lib/queries/workspace.queries";
import { useState } from "react";

export default function PackDetailPage(){
  const { packId } = useParams<{ packId: string }>();
  const { data } = usePackDetail(packId);
  const add = useAddIdiomToPack(packId);
  const remove = useRemoveIdiomFromPack(packId);
  const importPack = useImportPackToWorkspace(packId);
  const { data: workspaces } = useWorkspaces();
  const [idiomId, setIdiomId] = useState("");
  const [targetWs, setTargetWs] = useState("");
  const idioms: Array<{ idiom_id: string; text: string; formality?: string | null }> = data?.idioms ?? [];
  return (
    <main className="mx-auto max-w-3xl p-6 space-y-4">
      <Link className="text-sm underline" href="/community">← 목록</Link>
      <h1 className="text-2xl font-semibold">{data?.title ?? "팩"}</h1>
      <p className="text-gray-600">{data?.description}</p>
      <section className="space-y-2">
        <h2 className="font-medium">관용구</h2>
        <div className="flex gap-2">
          <input className="border rounded p-2 flex-1" placeholder="idiom_id 입력" value={idiomId} onChange={(e)=> setIdiomId(e.target.value)} />
          <button className="bg-black text-white rounded px-4" onClick={()=> idiomId && add.mutate(idiomId)}>추가</button>
        </div>
        <ul className="space-y-2">
          {idioms.map((i)=> (
            <li key={i.idiom_id} className="border rounded p-3 flex justify-between">
              <span>{i.text}</span>
              <button className="text-red-600 underline" onClick={()=> remove.mutate(i.idiom_id)}>삭제</button>
            </li>
          ))}
        </ul>
      </section>
      <section className="space-y-2">
        <h2 className="font-medium">워크스페이스로 가져오기</h2>
        <div className="flex gap-2">
          <select className="border rounded p-2" value={targetWs} onChange={(e: React.ChangeEvent<HTMLSelectElement>)=> setTargetWs(e.target.value)}>
            <option value="">대상 선택</option>
            {((workspaces ?? []) as Array<{ workspace_id: string; name: string }>).map((w)=> (
              <option key={w.workspace_id} value={w.workspace_id}>{w.name}</option>
            ))}
          </select>
          <button className="bg-black text-white rounded px-4" onClick={()=> targetWs && importPack.mutate(targetWs)}>가져오기</button>
        </div>
      </section>
    </main>
  );
}
