"use client";
import { useState } from "react";
import api from "@/lib/api/client";
import { toast } from "sonner";

export default function CreatePackPage(){
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [isPublic, setIsPublic] = useState(true);
  const create = async ()=>{
    const { data } = await api.post("/community/packs", { title, description, is_public: isPublic });
    toast.success("팩이 생성되었습니다");
    if (data?.pack_id) window.location.href = `/community`;
  };
  return (
    <main className="mx-auto max-w-xl p-6 space-y-4">
      <h1 className="text-2xl font-semibold">팩 생성</h1>
      <input className="border rounded p-2 w-full" placeholder="제목" value={title} onChange={(e)=> setTitle(e.target.value)} />
      <textarea className="border rounded p-2 w-full" placeholder="설명" value={description} onChange={(e)=> setDescription(e.target.value)} />
      <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={isPublic} onChange={(e)=> setIsPublic(e.target.checked)} /> 공개</label>
      <button className="bg-black text-white rounded px-4 py-2" onClick={create}>생성</button>
    </main>
  );
}
