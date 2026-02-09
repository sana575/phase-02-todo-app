// Frontend API client for communicating with the backend.

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

/**
 * Custom error class for API errors
 */
export class APIError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public errorCode?: string,
    public details?: any
  ) {
    super(message);
    this.name = 'APIError';
  }
}

/**
 * Make an authenticated API request
 */
async function fetchAPI<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;

  // Get auth token from localStorage (Better Auth will manage this)
  const token = typeof window !== 'undefined'
    ? localStorage.getItem('auth_token')
    : null;

  // Set up headers
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options.headers as Record<string, string>),
  };

  // Add auth token if available
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  // Make the request
  const response = await fetch(url, {
    ...options,
    headers,
  });

  // Handle error responses
  if (!response.ok) {
    let errorData;
    try {
      errorData = await response.json();
    } catch {
      errorData = { message: 'An error occurred' };
    }

    throw new APIError(
      errorData.message || 'Request failed',
      response.status,
      errorData.error,
      errorData.details
    );
  }

  // Parse and return response
  if (response.status === 204) {
    return {} as T;
  }

  return response.json();
}

/**
 * API client methods
 */
export const api = {
  /**
   * GET request
   */
  get: <T>(endpoint: string, options?: RequestInit): Promise<T> => {
    return fetchAPI<T>(endpoint, { ...options, method: 'GET' });
  },

  /**
   * POST request
   */
  post: <T>(endpoint: string, data?: any, options?: RequestInit): Promise<T> => {
    return fetchAPI<T>(endpoint, {
      ...options,
      method: 'POST',
      body: data ? JSON.stringify(data) : undefined,
    });
  },

  /**
   * PUT request
   */
  put: <T>(endpoint: string, data?: any, options?: RequestInit): Promise<T> => {
    return fetchAPI<T>(endpoint, {
      ...options,
      method: 'PUT',
      body: data ? JSON.stringify(data) : undefined,
    });
  },

  /**
   * PATCH request
   */
  patch: <T>(endpoint: string, data?: any, options?: RequestInit): Promise<T> => {
    return fetchAPI<T>(endpoint, {
      ...options,
      method: 'PATCH',
      body: data ? JSON.stringify(data) : undefined,
    });
  },

  /**
   * DELETE request
   */
  delete: <T>(endpoint: string, options?: RequestInit): Promise<T> => {
    return fetchAPI<T>(endpoint, { ...options, method: 'DELETE' });
  },
};

/**
 * Store auth token (called after successful login)
 */
export function setAuthToken(token: string): void {
  if (typeof window !== 'undefined') {
    localStorage.setItem('auth_token', token);
  }
}

/**
 * Clear auth token (called on logout)
 */
export function clearAuthToken(): void {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('auth_token');
  }
}

/**
 * Get current auth token
 */
export function getAuthToken(): string | null {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('auth_token');
  }
  return null;
}

// Authentication API functions
import type { AuthResponse, SignupRequest, SigninRequest } from '@/types/user';

/**
 * Sign up a new user
 */
export async function signup(data: SignupRequest): Promise<AuthResponse> {
  const response = await api.post<AuthResponse>('/auth/signup', data);
  setAuthToken(response.token);
  return response;
}

/**
 * Sign in an existing user
 */
export async function signin(data: SigninRequest): Promise<AuthResponse> {
  const response = await api.post<AuthResponse>('/auth/signin', data);
  setAuthToken(response.token);
  return response;
}

/**
 * Sign out the current user
 */
export async function signout(): Promise<void> {
  await api.post('/auth/signout');
  clearAuthToken();
}

// Todo API functions
import type { Todo, CreateTodoRequest, UpdateTodoRequest } from '@/types/todo';

/**
 * Get all todos for the authenticated user
 */
export async function getTodos(): Promise<Todo[]> {
  return api.get<Todo[]>('/todos');
}

/**
 * Create a new todo
 */
export async function createTodo(data: CreateTodoRequest): Promise<Todo> {
  return api.post<Todo>('/todos', data);
}

/**
 * Update a todo
 */
export async function updateTodo(id: string, data: UpdateTodoRequest): Promise<Todo> {
  return api.put<Todo>(`/todos/${id}`, data);
}

/**
 * Delete a todo
 */
export async function deleteTodo(id: string): Promise<void> {
  await api.delete(`/todos/${id}`);
}

/**
 * Mark a todo as complete
 */
export async function completeTodo(id: string): Promise<Todo> {
  return api.patch<Todo>(`/todos/${id}/complete`);
}

/**
 * Mark a todo as incomplete
 */
export async function incompleteTodo(id: string): Promise<Todo> {
  return api.patch<Todo>(`/todos/${id}/incomplete`);
}
