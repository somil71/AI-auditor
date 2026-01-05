import React from 'react';

const ExplanationModal = ({ isOpen, onClose, explanation }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-70 flex justify-center items-center z-50">
      <div className="bg-gray-800 p-6 rounded-lg max-w-md border border-gray-600">
        <h2 className="text-xl font-bold mb-4 text-white">Explanation</h2>
        <p className="text-gray-300">{explanation}</p>
        <button
          onClick={onClose}
          className="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Close
        </button>
      </div>
    </div>
  );
};

export default ExplanationModal;