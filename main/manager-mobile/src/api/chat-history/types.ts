// Daftar
export interface ChatSession {
  sessionId: string
 createdAtTimestamp: number | string | null // Waktu, 
 /** @deprecated , , createdAtTimestamp */
  createdAt?: string | null
  chatCount: number
  title: string
}

// DaftarRespons
export interface ChatSessionsResponse {
  total: number
  list: ChatSession[]
}

// Pesan
export interface ChatMessage {
 createdAtTimestamp: number | string | null // Waktu, 
 /** @deprecated , , createdAtTimestamp */
  createdAt?: string | null
 chatType: 1 | 2 | 3 // 1Pengguna, 2AI, 3Parameter
  content: string
  audioId: string | null
  macAddress: string
}

// PenggunaPesan(UraiJSON)
export interface UserMessageContent {
  speaker: string
  content: string
}

// AmbilDaftarParameter
export interface GetSessionsParams {
  page: number
  limit: number
}

// Audio
export interface AudioResponse {
 data: string // AudioUnduhID
}
