'use client';

import { useEffect, useState } from 'react';
import type { Todo } from '@/types/todo';
import TodoItem from './TodoItem';
import { getTodos, updateTodo, deleteTodo, completeTodo, incompleteTodo } from '@/lib/api';

export default function TodoList() {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState('');

  const loadTodos = async () => {
    setIsLoading(true);
    setError('');
    try {
      const data = await getTodos();
      setTodos(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load todos');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    loadTodos();
  }, []);

  const handleUpdate = async (id: string, data: { title?: string; description?: string }) => {
    await updateTodo(id, data);
    await loadTodos();
  };

  const handleDelete = async (id: string) => {
    await deleteTodo(id);
    setTodos(todos.filter(todo => todo.id !== id));
  };

  const handleToggleComplete = async (id: string, isComplete: boolean) => {
    if (isComplete) {
      await completeTodo(id);
    } else {
      await incompleteTodo(id);
    }
    await loadTodos();
  };

  if (isLoading) {
    return (
      <div className="text-center py-8">
        <div className="text-blue-shine">Loading todos...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-8">
        <div className="text-red-400">{error}</div>
        <button
          onClick={loadTodos}
          className="mt-4 text-blue-shine hover:text-blue-glow font-medium transition-colors"
        >
          Try again
        </button>
      </div>
    );
  }

  if (todos.length === 0) {
    return (
      <div className="text-center py-12 card-shine rounded-lg shadow-blue-glow">
        <svg
          className="mx-auto h-12 w-12 text-blue-shine"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
          />
        </svg>
        <h3 className="mt-2 text-lg font-medium text-blue-glow">No todos yet</h3>
        <p className="mt-1 text-sm text-gray-400">
          Get started by creating your first todo!
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {todos.map((todo) => (
        <TodoItem
          key={todo.id}
          todo={todo}
          onUpdate={handleUpdate}
          onDelete={handleDelete}
          onToggleComplete={handleToggleComplete}
        />
      ))}
    </div>
  );
}
