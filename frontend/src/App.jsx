import React, { useState } from 'react';
import axios from 'axios';

function App(){
  const [projectId, setProjectId] = useState('proj-001');
  const [overview, setOverview] = useState(null);
  const [file, setFile] = useState(null);
  const [uploadResult, setUploadResult] = useState(null);

  const fetchOverview = async () => {
    try{
      const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const res = await axios.get(`${API}/api/projects/${projectId}/overview`);
      setOverview(res.data);
    }catch(err){
      console.error(err);
    }
  };

  const uploadImage = async (e) => {
    e.preventDefault();
    if(!file) return;
    const formData = new FormData();
    formData.append('file', file);
    formData.append('project_id', projectId);
    try{
      const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const res = await axios.post(`${API}/api/uploads/image`, formData, {
        headers: {'Content-Type': 'multipart/form-data'}
      });
      setUploadResult(res.data);
    }catch(err){
      console.error(err);
    }
  };

  return (
    <div style={{fontFamily:'sans-serif', padding:20}}>
      <h1>Smart Project AI Hub - Dashboard & Upload</h1>
      <div style={{marginBottom:20}}>
        <label>Project ID: </label>
        <input value={projectId} onChange={e => setProjectId(e.target.value)} />
        <button onClick={fetchOverview}>Load Overview</button>
        {overview && (
          <div style={{marginTop:10, padding:10, border:'1px solid #ccc'}}>
            <h3>Overview for {overview.project_id}</h3>
            <p>Progress: {overview.progress}%</p>
            <p>Estimated Cost: {overview.estimated_cost}</p>
            <p>Issues Count: {overview.issues_count}</p>
          </div>
        )}
      </div>
      <div>
        <h3>Upload Site Image</h3>
        <form onSubmit={uploadImage}>
          <input type="file" onChange={e => setFile(e.target.files[0])} />
          <button type="submit">Upload</button>
        </form>
        {uploadResult && (
          <div style={{marginTop:10, padding:10, border:'1px solid #ccc'}}>
            <p>Status: {uploadResult.status}</p>
            <p>Filename: {uploadResult.filename}</p>
            <p>Detected Issues: {uploadResult.issues.length ? uploadResult.issues.join(', ') : 'None'}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
