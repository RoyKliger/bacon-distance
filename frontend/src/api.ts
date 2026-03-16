import axios from "axios";

const SERVER_URL = import.meta.env.VITE_SERVER_URL || "http://localhost:5000";

export const calculateBacon = async (actor: string) => {
  const response = await axios.post(`${SERVER_URL}/bacon_distance`, {
    actor: actor,
  });
  if (response.data && "error" in response.data) {
    return { error: response.data.error };
  }
  return response.data;
};
