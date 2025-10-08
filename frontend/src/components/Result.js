import React from "react";
import { Pie } from "react-chartjs-2";
import { Chart, ArcElement, Tooltip, Legend } from "chart.js";
import Medications from "./Medications";
Chart.register(ArcElement, Tooltip, Legend);

function Result({analysis, onNavigate, user}){
  if(!analysis) return (
    <div className="card">
      <div className="alert alert-info">
        <h3 className="heading-3">No analysis to show</h3>
        <p>Please analyze a message first to see results.</p>
      </div>
    </div>
  );

  // Fallback navigation function
  const handleNavigate = () => {
    if (onNavigate) {
      onNavigate("home");
    } else {
      // Fallback to browser history
      window.history.back();
    }
  };

  const mentalState = analysis.mental_state || analysis.sentiment; // Fallback for old data
  const intensity = analysis.intensity || 'Moderate'; // Fallback for old data
  const confidence = analysis.confidence;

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

  const getIntensityColor = (intensity) => {
    switch(intensity.toLowerCase()) {
      case 'mild': return '#90EE90';
      case 'moderate': return '#FFD700';
      case 'severe': return '#FF6347';
      case 'crisis': return '#DC143C';
      default: return '#6B7280';
    }
  };

  const data = {
    labels: [mentalState, "Other"],
    datasets: [
      {
        data: [confidence, Math.max(0, 100-confidence)],
        backgroundColor: [getMentalStateColor(mentalState), "#E5E7EB"],
        borderWidth: 0,
        hoverOffset: 4
      }
    ]
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom',
        labels: {
          padding: 20,
          usePointStyle: true,
          font: {
            size: 14,
            weight: '500'
          }
        }
      },
      tooltip: {
        backgroundColor: 'rgba(0, 0, 0, 0.8)',
        titleColor: 'white',
        bodyColor: 'white',
        borderColor: getMentalStateColor(mentalState),
        borderWidth: 2,
        cornerRadius: 8,
        displayColors: false,
        callbacks: {
          label: function(context) {
            return `${context.label}: ${context.parsed}%`;
          }
        }
      }
    }
  };

  return (
    <div className="result-container fade-in">
      <div className="card">
        <div className="result-header">
          <h2 className="heading-2">📊 Analysis Results</h2>
          <p className="text-muted">Your emotional state has been analyzed</p>
        </div>

        <div className="result-content">
          <div className="message-section">
            <h3 className="heading-3">💭 Your Message</h3>
            <div className="message-box">
              <p>"{analysis.message}"</p>
            </div>
          </div>

          <div className="analysis-section">
            <div className="sentiment-display">
              <div className="sentiment-icon">
                {getMentalStateEmoji(mentalState)}
              </div>
              <div className="sentiment-info">
                <h3 className="sentiment-label">{mentalState}</h3>
                <div className="intensity-badge" style={{backgroundColor: getIntensityColor(intensity)}}>
                  {intensity} Intensity
                </div>
                <div className="confidence-bar">
                  <div 
                    className="confidence-fill" 
                    style={{
                      width: `${confidence}%`,
                      backgroundColor: getMentalStateColor(mentalState)
                    }}
                  ></div>
                </div>
                <p className="confidence-text">{confidence}% confidence</p>
              </div>
            </div>

            <div className="chart-container">
              <Pie data={data} options={options} />
            </div>
          </div>
        </div>

        <div className="result-actions">
          <button 
            className="btn btn-primary"
            onClick={handleNavigate}
          >
            🔄 Analyze Another Message
          </button>
          <button 
            className="btn btn-secondary"
            onClick={() => onNavigate ? onNavigate("home") : window.history.back()}
            style={{marginLeft: '1rem'}}
          >
            🏠 Back to Home
          </button>
        </div>
      </div>

      {/* Medications Section */}
      <Medications analysis={analysis} user={user} />

      <style jsx>{`
        .result-container {
          max-width: 800px;
          margin: 0 auto;
        }
        
        .result-header {
          text-align: center;
          margin-bottom: 2rem;
        }
        
        .result-content {
          margin-bottom: 2rem;
        }
        
        .message-section {
          margin-bottom: 2rem;
        }
        
        .message-box {
          background: #f8f9fa;
          border: 2px solid #e9ecef;
          border-radius: 12px;
          padding: 1.5rem;
          margin-top: 1rem;
        }
        
        .message-box p {
          font-style: italic;
          color: #495057;
          line-height: 1.6;
          margin: 0;
        }
        
        .analysis-section {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 2rem;
          align-items: center;
        }
        
        .sentiment-display {
          display: flex;
          align-items: center;
          gap: 1rem;
          padding: 1.5rem;
          background: #f8f9fa;
          border-radius: 12px;
          border: 2px solid #e9ecef;
        }
        
        .sentiment-icon {
          font-size: 3rem;
          line-height: 1;
        }
        
        .sentiment-info {
          flex: 1;
        }
        
        .sentiment-label {
          font-size: 1.5rem;
          font-weight: 600;
          margin-bottom: 0.5rem;
          text-transform: capitalize;
        }
        
        .intensity-badge {
          display: inline-block;
          padding: 0.25rem 0.75rem;
          border-radius: 12px;
          color: white;
          font-size: 0.8rem;
          font-weight: 600;
          margin-bottom: 0.75rem;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }
        
        .confidence-bar {
          width: 100%;
          height: 8px;
          background: #e9ecef;
          border-radius: 4px;
          overflow: hidden;
          margin-bottom: 0.5rem;
        }
        
        .confidence-fill {
          height: 100%;
          transition: width 0.5s ease;
        }
        
        .confidence-text {
          font-size: 0.9rem;
          color: #6c757d;
          margin: 0;
        }
        
        .chart-container {
          height: 300px;
          display: flex;
          align-items: center;
          justify-content: center;
        }
        
        .result-actions {
          text-align: center;
          padding-top: 2rem;
          border-top: 1px solid #e9ecef;
          display: flex;
          justify-content: center;
          gap: 1rem;
          flex-wrap: wrap;
        }
        
        @media (max-width: 768px) {
          .analysis-section {
            grid-template-columns: 1fr;
            gap: 1.5rem;
          }
          
          .sentiment-display {
            flex-direction: column;
            text-align: center;
          }
          
          .chart-container {
            height: 250px;
          }
        }
      `}</style>
    </div>
  );
}

export default Result;