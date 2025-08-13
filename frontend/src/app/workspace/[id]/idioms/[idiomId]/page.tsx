"use client";
import { useParams } from "next/navigation";
import { useAddTranslation, useDeleteTranslation, useTranslations } from "@/lib/queries/translation.queries";
import { useState } from "react";

export default function IdiomTranslationsPage(){
  const params = useParams<{ id: string; idiomId: string }>();
  const idiomId = params.idiomId;
  const { data } = useTranslations(idiomId);
  const add = useAddTranslation(idiomId);
  const del = useDeleteTranslation(idiomId);
  const [lang, setLang] = useState("");
  const [text, setText] = useState("");
  const translations: Array<{ translation_id: string; language_code: string; text: string }> = data || [];
  return (
    <main className="mx-auto max-w-2xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">번역 관리</h1>
      <div className="flex gap-2">
        <input className="border rounded p-2 w-32" placeholder="언어코드" value={lang} onChange={(e)=> setLang(e.target.value)} />
        <input className="border rounded p-2 flex-1" placeholder="번역 텍스트" value={text} onChange={(e)=> setText(e.target.value)} />
        <button className="bg-black text-white rounded px-4" onClick={()=> lang && text && add.mutate({ language_code: lang, text })}>추가</button>
      </div>
      <ul className="space-y-2">
        {translations.map(t => (
          <li key={t.translation_id} className="border rounded p-3 flex justify-between">
            <span>[{t.language_code}] {t.text}</span>
            <button className="text-red-600 underline" onClick={()=> del.mutate(t.translation_id)}>삭제</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
