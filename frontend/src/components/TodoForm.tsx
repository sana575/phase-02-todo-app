'use client';

import { useState, FormEvent } from 'react';
import type { CreateTodoRequest } from '@/types/todo';

interface TodoFormProps {
  onSubmit: (data: CreateTodoRequest) => Promise<void>;
  onCancel?: () => void;
  initialData?: CreateTodoRequest;
  isLoading?: boolean;
}

export default function TodoForm({ onSubmit, onCancel, initialData, isLoading }: TodoFormProps) {
  const [title, setTitle] = useState(initialData?.title || '');
  const [description, setDescription] = useState(initialData?.description || '');
  const [error, setError] = useState('');

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setError('');

    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    if (title.length > 200) {
      setError('Title must be 200 characters or less');
      return;
    }

    if (description.length > 1000) {
      setError('Description must be 1000 characters or less');
      return;
    }

    try {
      await onSubmit({
        title: title.trim(),
        description: description.trim() || undefined,
      });
      // Reset form after successful submission
      setTitle('');
      setDescription('');
    } catch (err: any) {
      setError(err.message || 'Failed to save todo');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label htmlFor="title" className="block text-sm font-medium text-blue-shine mb-1">
          Title *
        </label>
        <input
          id="title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          className="w-full px-3 py-2 bg-black-card border border-blue-shine/30 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:border-transparent text-white placeholder-gray-500"
          placeholder="What needs to be done?"
          disabled={isLoading}
          required
          maxLength={200}
        />
      </div>

      <div>
        <label htmlFor="description" className="block text-sm font-medium text-blue-shine mb-1">
          Description
        </label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          className="w-full px-3 py-2 bg-black-card border border-blue-shine/30 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:border-transparent text-white placeholder-gray-500"
          placeholder="Add more details (optional)"
          rows={3}
          disabled={isLoading}
          maxLength={1000}
        />
      </div>

      {error && (
        <div className="text-red-400 text-sm">
          {error}
        </div>
      )}

      <div className="flex space-x-2">
        <button
          type="submit"
          disabled={isLoading}
          className="flex-1 btn-primary text-white py-2 px-4 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:ring-offset-2 focus:ring-offset-black-bg disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Saving...' : initialData ? 'Update' : 'Add Todo'}
        </button>
        {onCancel && (
          <button
            type="button"
            onClick={onCancel}
            disabled={isLoading}
            className="px-4 py-2 border border-blue-shine/30 rounded-md text-blue-shine hover:bg-blue-shine/10 focus:outline-none focus:ring-2 focus:ring-blue-shine disabled:opacity-50 transition-colors"
          >
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}
