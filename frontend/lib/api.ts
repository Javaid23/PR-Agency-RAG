export type ChatMessage = {
  role: "user" | "assistant";
  content: string;
};

export type Profile = {
  id: string;
  name: string;
  email: string;
  profile_link: string;
  summary: string;
  tags: string[];
  past_clients: string[];
};

const API_BASE = "http://localhost:8000";

export async function sendChat(message: string, history: ChatMessage[]) {
  const response = await fetch(`${API_BASE}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, history }),
  });
  if (!response.ok) {
    throw new Error("Failed to fetch chat response");
  }
  return response.json();
}

export async function getProfiles(): Promise<Profile[]> {
  const response = await fetch(`${API_BASE}/api/profiles`);
  if (!response.ok) {
    throw new Error("Failed to load profiles");
  }
  return response.json();
}

export async function createProfile(payload: Omit<Profile, "id">) {
  const response = await fetch(`${API_BASE}/api/profiles`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    throw new Error("Failed to create profile");
  }
  return response.json();
}

export async function updateProfile(id: string, payload: Partial<Omit<Profile, "id">>) {
  const response = await fetch(`${API_BASE}/api/profiles/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    throw new Error("Failed to update profile");
  }
  return response.json();
}

export async function deleteProfile(id: string) {
  const response = await fetch(`${API_BASE}/api/profiles/${id}`, {
    method: "DELETE" },
  );
  if (!response.ok) {
    throw new Error("Failed to delete profile");
  }
  return response.json();
}
