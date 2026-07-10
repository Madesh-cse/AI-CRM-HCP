import api from "./api";

export interface InteractionRequest {
  hcp_name: string;
  interaction_type: string;
  interaction_date: string;
  interaction_time: string;
  attendees: string[];
  topics: string;
  products: string[];
  materials: string[];
  notes: string;
  follow_up_date: string | null;
}

export const createInteraction = async (
  data: InteractionRequest
) => {
  const response = await api.post("/interactions", data);
  return response.data;
};

export const updateInteraction = async (
  id: number,
  data: Partial<InteractionRequest>
) => {
  const response = await api.put(
    `/interactions/${id}`,
    data
  );

  return response.data;
};

export const getInteraction = async (
  id: number
) => {
  const response = await api.get(
    `/interactions/${id}`
  );

  return response.data;
};

export const getAllInteractions = async () => {
  const response = await api.get(
    "/interactions"
  );

  return response.data;
};

export const deleteInteraction = async (
  id: number
) => {
  const response = await api.delete(
    `/interactions/${id}`
  );

  return response.data;
};