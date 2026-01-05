export const formatDate = (dateString) => {
  return new Date(dateString).toLocaleString();
};

export const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 Bytes';
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

export const formatSeverity = (severity) => {
  return severity.charAt(0).toUpperCase() + severity.slice(1).toLowerCase();
};

export const formatViolationCount = (count) => {
  return count === 1 ? '1 violation' : `${count} violations`;
};