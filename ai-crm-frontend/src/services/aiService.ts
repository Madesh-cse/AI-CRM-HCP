import api from "./api";

export interface ChatRequest {
  message: string;
}

export interface AIChatResponse {
  intent: string;

  extracted_data: {
    hcp_name?: string;
    interaction_type?: string;
    interaction_date?: string;
    interaction_time?: string;
    attendees?: string[];
    topics?: string;
    products?: string[];
    materials?: string[];
    notes?: string;
    follow_up_date?: string;
  };

  tool_result: any;

  response: string;
}

export const sendMessage = async (
  message: string
): Promise<AIChatResponse> => {

  const response = await api.post(
    "/ai/chat",
    {
      message,
    }
  );

  return response.data;
};