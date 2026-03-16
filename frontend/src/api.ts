import axios from "axios";

const SERVER_HOST = "localhost";
const SERVER_PORT = 5000;

export const calculateBacon = async (actor: string) => {
  const response = await axios.post(
    `http://${SERVER_HOST}:${SERVER_PORT}/bacon_distance`,
    {
      actor: actor,
    },
  );
  if (response.data && "error" in response.data) {
    return { error: response.data.error };
  }
  return response.data;
};
