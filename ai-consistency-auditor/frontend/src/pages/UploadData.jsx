import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { dataService } from '../services/dataService';
import { useData } from '../contexts/DataContext';

const UploadData = () => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState(null);
  const [error, setError] = useState(null);
  const { setDataId, addUploadedData } = useData();

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.type === 'application/json') {
      setFile(selectedFile);
      setError(null);
    } else {
      setError('Please select a valid JSON file');
      setFile(null);
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setUploading(true);
    setError(null);

    try {
      const result = await dataService.uploadData(file);
      setUploadResult(result);
      setDataId(result.data_id);
      addUploadedData(result);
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
    <div className="p-6 max-w-2xl mx-auto">
      <h1 className="text-2xl font-bold mb-6">Upload Data</h1>

      <div className="bg-gray-800 p-6 rounded-lg shadow-md border border-gray-600">
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Select JSON Data File
          </label>
          <input
            id="file-input"
            type="file"
            accept=".json"
            onChange={handleFileChange}
            className="block w-full text-sm text-gray-300 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-600 file:text-white hover:file:bg-blue-700"
          />
          <p className="mt-1 text-sm text-gray-400">
            Upload JSON files containing the data you want to audit
          </p>
        </div>

        {error && (
          <div className="mb-4 p-3 bg-red-900 border border-red-700 text-red-200 rounded">
            {error}
          </div>
        )}

        <button
          onClick={handleUpload}
          disabled={!file || uploading}
          className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
        >
          {uploading ? 'Uploading...' : 'Upload Data'}
        </button>

        {uploadResult && (
          <div className="mt-4 p-4 bg-green-900 border border-green-700 text-green-200 rounded">
            <h3 className="font-bold">Upload Successful!</h3>
            <p>File: {uploadResult.filename}</p>
            <p>Data ID: {uploadResult.data_id}</p>
            <p className="text-sm mt-2">{uploadResult.message}</p>
            <p className="text-sm mt-2">Now you can define rules or run an audit on this data.</p>
            <div className="mt-4 space-x-2">
              <Link
                to="/rules"
                className="inline-block bg-blue-600 text-white py-1 px-3 rounded hover:bg-blue-700"
              >
                Define Rules
              </Link>
              <Link
                to="/"
                className="inline-block bg-gray-600 text-white py-1 px-3 rounded hover:bg-gray-700"
              >
                Go to Dashboard
              </Link>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default UploadData;