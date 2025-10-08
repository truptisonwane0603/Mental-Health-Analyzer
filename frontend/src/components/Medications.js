import React, { useState, useEffect } from "react";

function Medications({ analysis, user }) {
  const [medications, setMedications] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (analysis && user) {
      fetchMedications();
    }
  }, [analysis, user]);

  const fetchMedications = async () => {
    if (!analysis || !user) return;
    
    setIsLoading(true);
    setError(null);
    
    try {
      const response = await fetch("http://127.0.0.1:5000/medications", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: user.email,
          mental_state: analysis.mental_state || analysis.sentiment,
          intensity: analysis.intensity || 'Moderate',
          user_text: analysis.message || ""
        })
      });
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      setMedications(data);
    } catch (err) {
      console.error("Error fetching medications:", err);
      setError("Failed to load medication recommendations. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const getEffectivenessColor = (effectiveness) => {
    switch (effectiveness.toLowerCase()) {
      case 'critical': return '#DC143C';
      case 'very high': return '#32CD32';
      case 'high': return '#90EE90';
      case 'moderate': return '#FFD700';
      case 'low': return '#FFA500';
      default: return '#6B7280';
    }
  };

  const getTypeColor = (type) => {
    switch (type.toLowerCase()) {
      case 'ssri': return '#667eea';
      case 'snri': return '#764ba2';
      case 'ndri': return '#f093fb';
      case 'benzodiazepine': return '#f5576c';
      case 'anxiolytic': return '#4facfe';
      case 'antihistamine': return '#00f2fe';
      case 'beta-blocker': return '#43e97b';
      case 'nassa': return '#fa709a';
      case 'emergency': return '#ff6b6b';
      case 'professional': return '#4ecdc4';
      case 'lifestyle': return '#45b7d1';
      default: return '#6B7280';
    }
  };

  if (!analysis || !user) {
    return null;
  }

  if (isLoading) {
    return (
      <div className="medications-container">
        <div className="card">
          <div className="loading-container">
            <div className="spinner-large"></div>
            <p className="text-muted">Loading medication recommendations...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="medications-container">
        <div className="card">
          <div className="alert alert-error">
            <h3 className="heading-3">⚠️ Error Loading Recommendations</h3>
            <p>{error}</p>
            <button 
              className="btn btn-primary" 
              onClick={fetchMedications}
            >
              🔄 Try Again
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (!medications) {
    return null;
  }

  return (
    <div className="medications-container fade-in">
      <div className="card">
        <div className="medications-header">
          <h2 className="heading-2">💊 Medication Recommendations</h2>
          <p className="text-muted">
            Based on your analysis, here are some potential treatment options. 
            <strong>Always consult with a healthcare professional before starting any medication.</strong>
          </p>
        </div>

        <div className="medications-content">
          {/* Medications Section */}
          <div className="medications-section">
            <h3 className="heading-3">🏥 Prescription Medications</h3>
            <div className="medications-list">
              {medications.medications.map((med, index) => (
                <div key={index} className="medication-card">
                  <div className="medication-header">
                    <div className="medication-name">
                      <h4 className="heading-4">{med.name}</h4>
                      <span 
                        className="medication-type" 
                        style={{ backgroundColor: getTypeColor(med.type) }}
                      >
                        {med.type}
                      </span>
                    </div>
                    <div className="medication-effectiveness">
                      <span 
                        className="effectiveness-badge"
                        style={{ backgroundColor: getEffectivenessColor(med.effectiveness) }}
                      >
                        {med.effectiveness} Effectiveness
                      </span>
                    </div>
                  </div>
                  
                  <div className="medication-details">
                    <p className="medication-description">{med.description}</p>
                    
                    {med.recommendation_reason && (
                      <div className="recommendation-reason">
                        <span className="reason-label">🤖 AI Recommendation:</span>
                        <span className="reason-text">{med.recommendation_reason}</span>
                      </div>
                    )}
                    
                    {med.similarity_score && (
                      <div className="similarity-score">
                        <span className="similarity-label">🎯 Match Score:</span>
                        <span className="similarity-value">{(med.similarity_score * 100).toFixed(1)}%</span>
                      </div>
                    )}
                    
                    <div className="medication-info-grid">
                      <div className="info-item">
                        <span className="info-label">💊 Dosage:</span>
                        <span className="info-value">{med.dosage}</span>
                      </div>
                      <div className="info-item">
                        <span className="info-label">⏱️ Time to Effect:</span>
                        <span className="info-value">{med.time_to_effect}</span>
                      </div>
                      <div className="info-item">
                        <span className="info-label">⚠️ Side Effects:</span>
                        <span className="info-value">{med.side_effects}</span>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Lifestyle Recommendations */}
          <div className="lifestyle-section">
            <h3 className="heading-3">🌱 Lifestyle Recommendations</h3>
            <div className="lifestyle-list">
              {medications.lifestyle.map((item, index) => (
                <div key={index} className="lifestyle-card">
                  <div className="lifestyle-header">
                    <h4 className="heading-4">{item.name}</h4>
                    <span 
                      className="lifestyle-type" 
                      style={{ backgroundColor: getTypeColor(item.type) }}
                    >
                      {item.type}
                    </span>
                  </div>
                  
                  <div className="lifestyle-details">
                    <p className="lifestyle-description">{item.description}</p>
                    
                    <div className="lifestyle-info-grid">
                      <div className="info-item">
                        <span className="info-label">📅 Frequency:</span>
                        <span className="info-value">{item.dosage}</span>
                      </div>
                      <div className="info-item">
                        <span className="info-label">⏱️ Time to Effect:</span>
                        <span className="info-value">{item.time_to_effect}</span>
                      </div>
                      <div className="info-item">
                        <span className="info-label">✅ Effectiveness:</span>
                        <span className="info-value">{item.effectiveness}</span>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Disclaimer */}
          <div className="disclaimer-section">
            <div className="disclaimer-card">
              <h4 className="heading-4">⚠️ Important Disclaimer</h4>
              <p className="disclaimer-text">{medications.disclaimer}</p>
              <div className="disclaimer-actions">
                <button 
                  className="btn btn-secondary"
                  onClick={() => window.open('https://www.nimh.nih.gov/health/find-help', '_blank')}
                >
                  🏥 Find Mental Health Resources
                </button>
                <button 
                  className="btn btn-secondary"
                  onClick={() => window.open('https://suicidepreventionlifeline.org/', '_blank')}
                >
                  🆘 Crisis Support
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <style jsx>{`
        .medications-container {
          max-width: 1000px;
          margin: 2rem auto 0;
        }
        
        .medications-header {
          text-align: center;
          margin-bottom: 2rem;
        }
        
        .loading-container {
          text-align: center;
          padding: 3rem;
        }
        
        .spinner-large {
          width: 40px;
          height: 40px;
          border: 4px solid #e9ecef;
          border-top: 4px solid #667eea;
          border-radius: 50%;
          animation: spin 1s linear infinite;
          margin: 0 auto 1rem;
        }
        
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
        
        .alert-error {
          background: #f8d7da;
          border: 2px solid #f5c6cb;
          border-radius: 12px;
          padding: 1.5rem;
          text-align: center;
        }
        
        .medications-content {
          display: flex;
          flex-direction: column;
          gap: 2rem;
        }
        
        .medications-section, .lifestyle-section {
          background: #f8f9fa;
          border: 2px solid #e9ecef;
          border-radius: 12px;
          padding: 1.5rem;
        }
        
        .medications-list, .lifestyle-list {
          display: flex;
          flex-direction: column;
          gap: 1.5rem;
          margin-top: 1rem;
        }
        
        .medication-card, .lifestyle-card {
          background: white;
          border: 2px solid #e9ecef;
          border-radius: 12px;
          padding: 1.5rem;
          transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .medication-card:hover, .lifestyle-card:hover {
          transform: translateY(-2px);
          box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }
        
        .medication-header, .lifestyle-header {
          display: flex;
          justify-content: space-between;
          align-items: flex-start;
          margin-bottom: 1rem;
          flex-wrap: wrap;
          gap: 1rem;
        }
        
        .medication-name, .lifestyle-header {
          display: flex;
          align-items: center;
          gap: 1rem;
          flex-wrap: wrap;
        }
        
        .medication-type, .lifestyle-type {
          display: inline-block;
          padding: 0.25rem 0.75rem;
          border-radius: 12px;
          color: white;
          font-size: 0.8rem;
          font-weight: 600;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }
        
        .effectiveness-badge {
          display: inline-block;
          padding: 0.25rem 0.75rem;
          border-radius: 12px;
          color: white;
          font-size: 0.8rem;
          font-weight: 600;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }
        
        .medication-details, .lifestyle-details {
          margin-top: 1rem;
        }
        
        .medication-description, .lifestyle-description {
          color: #495057;
          line-height: 1.6;
          margin-bottom: 1rem;
        }
        
        .medication-info-grid, .lifestyle-info-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
          gap: 1rem;
        }
        
        .info-item {
          display: flex;
          flex-direction: column;
          gap: 0.25rem;
        }
        
        .info-label {
          font-weight: 600;
          color: #6c757d;
          font-size: 0.9rem;
        }
        
        .info-value {
          color: #495057;
          font-size: 0.9rem;
        }
        
        .recommendation-reason {
          background: #e3f2fd;
          border: 1px solid #bbdefb;
          border-radius: 8px;
          padding: 0.75rem;
          margin: 1rem 0;
        }
        
        .reason-label {
          font-weight: 600;
          color: #1976d2;
          font-size: 0.9rem;
          display: block;
          margin-bottom: 0.25rem;
        }
        
        .reason-text {
          color: #424242;
          font-size: 0.9rem;
          line-height: 1.4;
        }
        
        .similarity-score {
          display: flex;
          align-items: center;
          gap: 0.5rem;
          margin: 0.5rem 0;
        }
        
        .similarity-label {
          font-weight: 600;
          color: #6c757d;
          font-size: 0.9rem;
        }
        
        .similarity-value {
          background: linear-gradient(45deg, #667eea, #764ba2);
          color: white;
          padding: 0.25rem 0.75rem;
          border-radius: 12px;
          font-weight: 600;
          font-size: 0.8rem;
        }
        
        .disclaimer-section {
          margin-top: 2rem;
        }
        
        .disclaimer-card {
          background: #fff3cd;
          border: 2px solid #ffeaa7;
          border-radius: 12px;
          padding: 1.5rem;
          text-align: center;
        }
        
        .disclaimer-text {
          color: #856404;
          line-height: 1.6;
          margin-bottom: 1.5rem;
        }
        
        .disclaimer-actions {
          display: flex;
          justify-content: center;
          gap: 1rem;
          flex-wrap: wrap;
        }
        
        @media (max-width: 768px) {
          .medication-header, .lifestyle-header {
            flex-direction: column;
            align-items: flex-start;
          }
          
          .medication-info-grid, .lifestyle-info-grid {
            grid-template-columns: 1fr;
          }
          
          .disclaimer-actions {
            flex-direction: column;
            align-items: center;
          }
        }
      `}</style>
    </div>
  );
}

export default Medications;
