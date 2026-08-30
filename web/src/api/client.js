const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function parseErrorDetail(response) {
  try {
    const body = await response.json();
    return body.detail || `Error ${response.status}`;
  } catch {
    return `Error ${response.status}`;
  }
}

export async function createJob(url) {
  const response = await fetch(`${BASE_URL}/api/jobs`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url }),
  });
  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }
  return response.json();
}

export async function getJob(jobId) {
  const response = await fetch(`${BASE_URL}/api/jobs/${jobId}`);
  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }
  return response.json();
}
