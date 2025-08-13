export interface Workspace {
  workspace_id: string;
  user_id?: string;
  name: string;
  created_at?: string;
}

export interface Idiom {
  idiom_id: string;
  workspace_id: string;
  text: string;
  formality?: string | null;
  audio_url?: string | null;
  created_at?: string;
}

export interface ReviewQueueItem {
  review_item_id: string;
  srs_level: number;
  next_review_at: string;
  idiom: { id: string; text: string; formality?: string | null };
}

export interface ReviewQueueResponse {
  items: ReviewQueueItem[];
}

export interface CommunityPack {
  pack_id: string;
  title: string;
  description?: string | null;
  price?: number;
  is_public: boolean;
}

export interface PacksResponse {
  packs: CommunityPack[];
}


