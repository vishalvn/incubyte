export const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options?.headers || {}) },
    ...options,
  });
  if (!res.ok) throw new Error(await res.text());
  if (res.status === 204) return undefined as T;
  return res.json();
}

export type Employee = {
  id: number; employee_code: string; full_name: string; job_title: string; department: string;
  country: string; city?: string; salary: number; currency: string; employment_type: string;
  manager_name?: string; hire_date?: string;
};

export const api = {
  listEmployees: (params = '') => request<{total:number; page:number; page_size:number; items:Employee[]}>(`/employees${params}`),
  createEmployee: (payload: Partial<Employee>) => request<Employee>('/employees', { method: 'POST', body: JSON.stringify(payload) }),
  updateEmployee: (id: number, payload: Partial<Employee>) => request<Employee>(`/employees/${id}`, { method: 'PATCH', body: JSON.stringify(payload) }),
  deleteEmployee: (id: number) => request<void>(`/employees/${id}`, { method: 'DELETE' }),
  dashboard: () => request<any>('/insights/dashboard'),
  countryInsight: (country: string) => request<any>(`/insights/country/${encodeURIComponent(country)}`),
  jobInsight: (country: string, jobTitle: string) => request<any>(`/insights/country/${encodeURIComponent(country)}/job-title/${encodeURIComponent(jobTitle)}`),
  lookups: () => request<{countries:string[]; job_titles:string[]; departments:string[]}>('/lookups'),
};
