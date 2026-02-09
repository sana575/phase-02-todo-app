'use client';

import { useState } from 'react';
import TodoList from '@/components/TodoList';
import TodoForm from '@/components/TodoForm';
import { createTodo } from '@/lib/api';
import type { CreateTodoRequest } from '@/types/todo';

export default function TodosPage() {
  const [showForm, setShowForm] = useState(false);
  const [isCreating, setIsCreating] = useState(false);
  const [refreshKey, setRefreshKey] = useState(0);

  const handleCreateTodo = async (data: CreateTodoRequest) => {
    setIsCreating(true);
    try {
      await createTodo(data);
      setShowForm(false);
      // Trigger TodoList refresh by changing key
      setRefreshKey(prev => prev + 1);
    } catch (error) {
      console.error('Failed to create todo:', error);
      throw error;
    } finally {
      setIsCreating(false);
    }
  };

  return (
    <div className="min-h-screen py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold text-blue-glow">My Todos</h1>
          <button
            onClick={() => setShowForm(!showForm)}
            className="btn-primary text-white px-4 py-2 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine"
          >
            {showForm ? 'Cancel' : '+ Add Todo'}
          </button>
        </div>

        {showForm && (
          <div className="mb-6 card-shine p-6 rounded-lg shadow-blue-glow-lg">
            <h2 className="text-xl font-semibold text-blue-glow mb-4">Create New Todo</h2>
            <TodoForm
              onSubmit={handleCreateTodo}
              onCancel={() => setShowForm(false)}
              isLoading={isCreating}
            />
          </div>
        )}

        <TodoList key={refreshKey} />
      </div>
    </div>
  );
}

