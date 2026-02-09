'use client';

import { useState } from 'react';
import type { Todo } from '@/types/todo';
import TodoForm from './TodoForm';

interface TodoItemProps {
  todo: Todo;
  onUpdate: (id: string, data: { title?: string; description?: string }) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
  onToggleComplete: (id: string, isComplete: boolean) => Promise<void>;
}

export default function TodoItem({ todo, onUpdate, onDelete, onToggleComplete }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const handleUpdate = async (data: { title: string; description?: string }) => {
    setIsLoading(true);
    try {
      await onUpdate(todo.id, data);
      setIsEditing(false);
    } catch (error) {
      console.error('Failed to update todo:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDelete = async () => {
    if (!confirm('Are you sure you want to delete this todo?')) {
      return;
    }

    setIsLoading(true);
    try {
      await onDelete(todo.id);
    } catch (error) {
      console.error('Failed to delete todo:', error);
      setIsLoading(false);
    }
  };

  const handleToggleComplete = async () => {
    setIsLoading(true);
    try {
      await onToggleComplete(todo.id, !todo.is_complete);
    } catch (error) {
      console.error('Failed to toggle todo:', error);
    } finally {
      setIsLoading(false);
    }
  };

  if (isEditing) {
    return (
      <div className="card-shine p-4 rounded-lg shadow-blue-glow">
        <TodoForm
          onSubmit={handleUpdate}
          onCancel={() => setIsEditing(false)}
          initialData={{ title: todo.title, description: todo.description || '' }}
          isLoading={isLoading}
        />
      </div>
    );
  }

  return (
    <div className="card-shine p-4 rounded-lg shadow-blue-glow hover:shadow-blue-glow-lg transition-all">
      <div className="flex items-start space-x-3">
        <input
          type="checkbox"
          checked={todo.is_complete}
          onChange={handleToggleComplete}
          disabled={isLoading}
          className="mt-1 h-5 w-5 text-blue-shine focus:ring-blue-shine border-blue-shine/30 rounded cursor-pointer bg-black-card"
        />
        <div className="flex-1 min-w-0">
          <h3
            className={`text-lg font-medium ${
              todo.is_complete
                ? 'line-through text-gray-500'
                : 'text-blue-glow'
            }`}
          >
            {todo.title}
          </h3>
          {todo.description && (
            <p
              className={`mt-1 text-sm ${
                todo.is_complete ? 'text-gray-600' : 'text-gray-300'
              }`}
            >
              {todo.description}
            </p>
          )}
          <p className="mt-2 text-xs text-gray-500">
            Created {new Date(todo.created_at).toLocaleDateString()}
          </p>
        </div>
        <div className="flex space-x-2">
          <button
            onClick={() => setIsEditing(true)}
            disabled={isLoading}
            className="text-blue-shine hover:text-blue-glow text-sm font-medium disabled:opacity-50 transition-colors"
          >
            Edit
          </button>
          <button
            onClick={handleDelete}
            disabled={isLoading}
            className="text-red-400 hover:text-red-300 text-sm font-medium disabled:opacity-50 transition-colors"
          >
            Delete
          </button>
        </div>
      </div>
    </div>
  );
}
