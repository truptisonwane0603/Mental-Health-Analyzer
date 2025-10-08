import React, { useEffect, useState } from "react";

function History({user}){
  const [history, setHistory] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(()=>{
    const fetchHistory = async () => {
      if(!user) return;
      setIsLoading(true);
      try{
        const res = await fetch(`http://127.0.0.1:5000/history?email=${encodeURIComponent(user.email)}`);
        const data = await res.json();
        setHistory(data.history || []);
      }catch(err){
        console.error(err);
      } finally {
        setIsLoading(false);
      }
    };
    fetchHistory();
  }, [user]);

  const getMentalStateColor = (state) => {
    switch(state.toLowerCase()) {
      case 'depression': return '#8B0000';
      case 'anxiety': return '#FF6B35';
      case 'panic': return '#DC143C';
      case 'irritability': return '#FF4500';
      case 'numbness': return '#708090';
      case 'overwhelm': return '#FF1493';
      case 'confusion': return '#9370DB';
      case 'euphoria': return '#32CD32';
      case 'loneliness': return '#4169E1';
      case 'gratitude': return '#228B22';
      case 'hope': return '#FFD700';
      case 'well-being': return '#00FF7F';
      case 'distress': return '#FF6347';
      case 'neutral': return '#6B7280';
      default: return '#667eea';
    }
  };

  const getMentalStateEmoji = (state) => {
    switch(state.toLowerCase()) {
      case 'depression': return '😢';
      case 'anxiety': return '😰';
      case 'panic': return '😱';
      case 'irritability': return '😠';
      case 'numbness': return '😐';
      case 'overwhelm': return '😵';
      case 'confusion': return '😕';
      case 'euphoria': return '🤩';
      case 'loneliness': return '😔';
      case 'gratitude': return '🙏';
      case 'hope': return '🌟';
      case 'well-being': return '😊';
      case 'distress': return '😟';
      case 'neutral': return '😐';
      default: return '🤔';
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if(!user) {
    return (
      <div className="card">
        <div className="alert alert-info">
          <h3 className="heading-3">🔐 Authentication Required</h3>
          <p>Please login to view your analysis history.</p>
        </div>
      </div>
    );
  }

  if(isLoading) {
    return (
      <div className="card">
        <div className="loading-container">
          <div className="spinner-large"></div>
          <p className="text-muted">Loading your history...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="history-container fade-in">
      <div className="card">
        <div className="history-header">
          <h1 className="heading-1">📊 Your Analysis History</h1>
          <p className="text-muted">
            Track your mental health journey and see patterns in your emotional well-being over time.
          </p>
        </div>

        {history.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">📝</div>
            <h3 className="heading-3">No Analysis Yet</h3>
            <p className="text-muted">
              Start your mental health journey by analyzing your first message. 
              Your history will appear here once you begin.
            </p>
          </div>
        ) : (
          <div className="history-content">
            <div className="history-stats">
              <div className="stat-card">
                <div className="stat-number">{history.length}</div>
                <div className="stat-label">Total Analyses</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">
                  {history.filter(h => (h.mental_state || h.sentiment).toLowerCase() === 'well-being').length}
                </div>
                <div className="stat-label">Well-being</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">
                  {history.filter(h => (h.mental_state || h.sentiment).toLowerCase() === 'depression').length}
                </div>
                <div className="stat-label">Depression</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">
                  {history.filter(h => (h.mental_state || h.sentiment).toLowerCase() === 'anxiety').length}
                </div>
                <div className="stat-label">Anxiety</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">
                  {history.filter(h => (h.intensity || 'moderate').toLowerCase() === 'crisis').length}
                </div>
                <div className="stat-label">Crisis</div>
              </div>
            </div>

            <div className="history-list">
              {history.map((entry, idx) => (
                <div key={idx} className="history-item">
                  <div className="history-item-header">
                    <div className="sentiment-badge" style={{backgroundColor: getMentalStateColor(entry.mental_state || entry.sentiment)}}>
                      <span className="sentiment-emoji">{getMentalStateEmoji(entry.mental_state || entry.sentiment)}</span>
                      <span className="sentiment-text">{entry.mental_state || entry.sentiment}</span>
                    </div>
                    <div className="intensity-info">
                      <span className="intensity-badge" style={{backgroundColor: entry.intensity === 'Crisis' ? '#DC143C' : entry.intensity === 'Severe' ? '#FF6347' : entry.intensity === 'Moderate' ? '#FFD700' : '#90EE90'}}>
                        {entry.intensity || 'Moderate'}
                      </span>
                      <span className="confidence-score">
                        {entry.confidence}% confidence
                      </span>
                    </div>
                    <div className="entry-date">
                      {formatDate(entry.timestamp || new Date().toISOString())}
                    </div>
                  </div>
                  
                  <div className="history-item-content">
                    <p className="entry-message">"{entry.message}"</p>
                    <div className="confidence-bar">
                      <div 
                        className="confidence-fill" 
                        style={{
                          width: `${entry.confidence}%`,
                          backgroundColor: getMentalStateColor(entry.mental_state || entry.sentiment)
                        }}
                      ></div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      <style jsx>{`
        .history-container {
          max-width: 1000px;
          margin: 0 auto;
        }
        
        .history-header {
          text-align: center;
          margin-bottom: 3rem;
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
        
        .empty-state {
          text-align: center;
          padding: 4rem 2rem;
        }
        
        .empty-icon {
          font-size: 4rem;
          margin-bottom: 1rem;
        }
        
        .history-stats {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
          gap: 1rem;
          margin-bottom: 3rem;
        }
        
        .stat-card {
          background: #f8f9fa;
          border: 2px solid #e9ecef;
          border-radius: 12px;
          padding: 1.5rem;
          text-align: center;
        }
        
        .stat-number {
          font-size: 2rem;
          font-weight: bold;
          color: #667eea;
          margin-bottom: 0.5rem;
        }
        
        .stat-label {
          color: #6c757d;
          font-size: 0.9rem;
          font-weight: 500;
        }
        
        .history-list {
          display: flex;
          flex-direction: column;
          gap: 1.5rem;
        }
        
        .history-item {
          background: #f8f9fa;
          border: 2px solid #e9ecef;
          border-radius: 12px;
          padding: 1.5rem;
          transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .history-item:hover {
          transform: translateY(-2px);
          box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }
        
        .history-item-header {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 1rem;
          flex-wrap: wrap;
          gap: 1rem;
        }
        
        .sentiment-badge {
          display: flex;
          align-items: center;
          gap: 0.5rem;
          padding: 0.5rem 1rem;
          border-radius: 20px;
          color: white;
          font-weight: 500;
        }
        
        .sentiment-emoji {
          font-size: 1.2rem;
        }
        
        .intensity-info {
          display: flex;
          flex-direction: column;
          align-items: flex-end;
          gap: 0.5rem;
        }
        
        .intensity-badge {
          display: inline-block;
          padding: 0.25rem 0.5rem;
          border-radius: 8px;
          color: white;
          font-size: 0.7rem;
          font-weight: 600;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }
        
        .confidence-score {
          color: #6c757d;
          font-size: 0.9rem;
          font-weight: 500;
        }
        
        .entry-date {
          color: #6c757d;
          font-size: 0.9rem;
        }
        
        .history-item-content {
          margin-top: 1rem;
        }
        
        .entry-message {
          font-style: italic;
          color: #495057;
          line-height: 1.6;
          margin-bottom: 1rem;
        }
        
        .confidence-bar {
          width: 100%;
          height: 6px;
          background: #e9ecef;
          border-radius: 3px;
          overflow: hidden;
        }
        
        .confidence-fill {
          height: 100%;
          transition: width 0.5s ease;
        }
        
        @media (max-width: 768px) {
          .history-item-header {
            flex-direction: column;
            align-items: flex-start;
          }
          
          .history-stats {
            grid-template-columns: repeat(2, 1fr);
          }
        }
      `}</style>
    </div>
  );
}

export default History;