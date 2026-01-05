import React, { createContext, useContext, useState } from 'react';

const DataContext = createContext();

export const useData = () => {
  const context = useContext(DataContext);
  if (!context) {
    throw new Error('useData must be used within a DataProvider');
  }
  return context;
};

export const DataProvider = ({ children }) => {
  const [currentDataId, setCurrentDataId] = useState(null);
  const [uploadedData, setUploadedData] = useState([]);

  const setDataId = (id) => {
    setCurrentDataId(id);
  };

  const addUploadedData = (data) => {
    setUploadedData(prev => [...prev, data]);
  };

  return (
    <DataContext.Provider value={{
      currentDataId,
      setDataId,
      uploadedData,
      addUploadedData
    }}>
      {children}
    </DataContext.Provider>
  );
};