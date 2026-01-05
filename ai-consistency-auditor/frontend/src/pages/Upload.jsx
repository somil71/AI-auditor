import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { dataService } from '../services/dataService';

const Upload = () => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const navigate = useNavigate();

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      // Validate file type
      if (!selectedFile.name.endsWith('.json')) {
        setError('Please select a JSON file');
        setFile(null);
        return;
      }
      setFile(selectedFile);
      setError(null);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file to upload');
      return;
    }

    setUploading(true);
    setError(null);
    setSuccess(null);

    try {
      const result = await dataService.uploadData(file);
      setSuccess(`Data uploaded successfully! ID: ${result.id}`);
      setFile(null);
      // Reset file input
      document.getElementById('file-input').value = '';
    } catch (err) {
      setError('Upload failed. Please try again.');
      console.error('Upload error:', err);
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="p-6 max-w-2xl mx-auto bg-gray-900 min-h-screen text-white">
      <h1 className="text-2xl font-bold mb-6 text-blue-400">Upload Data</h1>

      {error && (
        <div className="mb-6 p-4 bg-red-900 border border-red-700 text-red-200 rounded">
          {error}
        </div>
      )}

      {success && (
        <div className="mb-6 p-4 bg-green-900 border border-green-700 text-green-200 rounded">
          {success}
        </div>
      )}

      <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-700">
        <h2 className="text-xl font-semibold mb-4 text-white">Upload JSON Data File</h2>

        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Select JSON File
            </label>
            <input
              id="file-input"
              type="file"
              accept=".json"
              onChange={handleFileChange}
              className="w-full border border-gray-600 rounded-md shadow-sm p-2 bg-gray-700 text-white file:bg-gray-600 file:text-white file:border-none file:rounded file:px-3 file:py-1 file:mr-3"
            />
            <p className="text-sm text-gray-400 mt-1">
              Upload a JSON file containing the data state you want to audit.
            </p>
          </div>

          {file && (
            <div className="p-3 bg-gray-700 rounded border border-gray-600">
              <p className="text-sm text-gray-300">
                <strong>Selected file:</strong> {file.name} ({(file.size / 1024).toFixed(2)} KB)
              </p>
            </div>
          )}

          <button
            onClick={handleUpload}
            disabled={uploading || !file}
            className="w-full bg-blue-600 text-white py-3 px-4 rounded-md hover:bg-blue-700 disabled:bg-gray-600 disabled:cursor-not-allowed font-medium"
          >
            {uploading ? 'Uploading...' : 'Upload Data'}
          </button>
        </div>

        <div className="mt-6 p-4 bg-gray-700 rounded border border-gray-600">
          <h3 className="font-medium text-white mb-2">Data Format Requirements</h3>
          <ul className="text-sm text-gray-300 space-y-1">
            <li>• File must be in JSON format</li>
            <li>• Data should represent a snapshot of your AI system's state</li>
            <li>• Include relevant metadata for consistency checking</li>
            <li>• Maximum file size: 10MB</li>
          </ul>
        </div>

        <div className="mt-4 text-center">
          <button
            onClick={() => navigate('/')}
            className="text-blue-400 hover:text-blue-300 underline"
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    </div>
  );
};

export default Upload;