"use client";
import { useState } from "react";
import { useGenerateExamples } from "@/lib/queries/ai.queries";

export default function AIExamplesPage(){
  const [text, setText] = useState("");
  const gen = useGenerateExamples();
  return (
    <main className="mx-auto max-w-xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">AI 예문 생성</h1>
      <input className="border rounded p-2 w-full" placeholder="관용구 텍스트" value={text} onChange={(e)=> setText(e.target.value)} />
      <button className="bg-black text-white rounded px-4 py-2" onClick={()=> text && gen.mutate({ idiom_text: text })}>생성</button>
      <ul className="list-disc list-inside">
        {gen.data?.examples?.map((ex, i)=> (<li key={i}>{ex}</li>))}
      </ul>
    </main>
  );
}
