import { createSlice } from "@reduxjs/toolkit";
import type { PayloadAction } from "@reduxjs/toolkit";

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  message: string;
}

export interface InteractionState {
  // Form Data
  hcpName: string;
  interactionType: string;
  interactionDate: string;
  interactionTime: string;
  attendees: string[];
  topics: string;
  products: string[];
  materials: string[];
  notes: string;
  followUpDate: string;

  // AI Generated
  aiSummary: string;
  recommendation: string;

  // LangGraph
  detectedIntent: string;
  extractedData: Record<string, any>;

  // Search Result
  interactionId: number | null;

  // Chat
  chatMessages: ChatMessage[];

  // UI
  loading: boolean;
  error: string | null;
}

const initialState: InteractionState = {
  hcpName: "",
  interactionType: "Meeting",
  interactionDate: "",
  interactionTime: "",
  attendees: [],
  topics: "",
  products: [],
  materials: [],
  notes: "",
  followUpDate: "",

  aiSummary: "",
  recommendation: "",

  detectedIntent: "",
  extractedData: {},

  interactionId: null,

  chatMessages: [
    {
      id: crypto.randomUUID(),
      role: "assistant",
      message: "Hello 👋 Tell me about today's HCP interaction.",
    },
  ],

  loading: false,
  error: null,
};

const interactionSlice = createSlice({
  name: "interaction",

  initialState,

  reducers: {
    // ---------------- Form ----------------

    setHCPName(state, action: PayloadAction<string>) {
      state.hcpName = action.payload;
    },

    setInteractionType(state, action: PayloadAction<string>) {
      state.interactionType = action.payload;
    },

    setInteractionDate(state, action: PayloadAction<string>) {
      state.interactionDate = action.payload;
    },

    setInteractionTime(state, action: PayloadAction<string>) {
      state.interactionTime = action.payload;
    },

    setAttendees(state, action: PayloadAction<string[]>) {
      state.attendees = action.payload;
    },

    setTopics(state, action: PayloadAction<string>) {
      state.topics = action.payload;
    },

    setProducts(state, action: PayloadAction<string[]>) {
      state.products = action.payload;
    },

    setMaterials(state, action: PayloadAction<string[]>) {
      state.materials = action.payload;
    },

    setNotes(state, action: PayloadAction<string>) {
      state.notes = action.payload;
    },

    setFollowUpDate(state, action: PayloadAction<string>) {
      state.followUpDate = action.payload;
    },

    // ------------- AI -------------

    setAISummary(state, action: PayloadAction<string>) {
      state.aiSummary = action.payload;
    },

    setRecommendation(state, action: PayloadAction<string>) {
      state.recommendation = action.payload;
    },

    setDetectedIntent(state, action: PayloadAction<string>) {
      state.detectedIntent = action.payload;
    },

    setExtractedData(state, action: PayloadAction<Record<string, any>>) {
      state.extractedData = action.payload;
    },

    setInteractionId(state, action: PayloadAction<number>) {
      state.interactionId = action.payload;
    },

    // ------------ Chat ------------

    addChatMessage(state, action: PayloadAction<ChatMessage>) {
      state.chatMessages.push(action.payload);
    },

    clearChat(state) {
      state.chatMessages = [
        {
          id: crypto.randomUUID(),
          role: "assistant",
          message: "Hello 👋 Tell me about today's HCP interaction.",
        },
      ];
    },

    // ------------ UI ------------

    setLoading(state, action: PayloadAction<boolean>) {
      state.loading = action.payload;
    },

    setError(state, action: PayloadAction<string | null>) {
      state.error = action.payload;
    },

    // -------- Auto Fill Form --------

    fillInteractionForm(state, action: PayloadAction<any>) {
      const data = action.payload;

      state.hcpName = data.hcp_name ?? "";
      state.interactionType = data.interaction_type ?? "Meeting";
      state.interactionDate = data.interaction_date ?? "";
      state.interactionTime = data.interaction_time ?? "";
      state.attendees = data.attendees ?? [];
      state.topics = data.topics ?? "";
      state.products = data.products ?? [];
      state.materials = data.materials ?? [];
      state.notes = data.notes ?? "";
      state.followUpDate = data.follow_up_date ?? "";
    },

    resetInteraction() {
      return initialState;
    },
  },
});

export const {
  setHCPName,
  setInteractionType,
  setInteractionDate,
  setInteractionTime,
  setAttendees,
  setTopics,
  setProducts,
  setMaterials,
  setNotes,
  setFollowUpDate,

  setAISummary,
  setRecommendation,
  setDetectedIntent,
  setExtractedData,
  setInteractionId,

  addChatMessage,
  clearChat,

  setLoading,
  setError,

  fillInteractionForm,

  resetInteraction,
} = interactionSlice.actions;

export default interactionSlice.reducer;