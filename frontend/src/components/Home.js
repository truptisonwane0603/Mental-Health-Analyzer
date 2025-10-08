import React, { useState } from "react";

function Home({onAnalyze, user}){
  const [message, setMessage] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    if(!user){
      alert("Please login to analyze your message");
      return;
    }
    if(!message.trim()){
      alert("Please enter a message to analyze");
      return;
    }
    
    setIsLoading(true);
    try{
      const res = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ email: user.email, message })
      });
      const data = await res.json();
      onAnalyze(data);
    }catch(err){
      alert("Error contacting backend: "+err.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="home-container fade-in">
      <div className="hero-section">
        <h1 className="heading-1">🧠 Mental Health Analyzer</h1>
        <p className="hero-description">
          Share your thoughts and feelings with our AI-powered analysis tool. 
          Get insights into your emotional state and track your mental wellness journey.
        </p>
      </div>

      <div className="card">
        <div className="analysis-form">
          <h2 className="heading-2">📝 How are you feeling today?</h2>
          <p className="text-muted">
            Write about your current mood, thoughts, or experiences. Our AI will analyze your emotional state.
          </p>
          
          <form onSubmit={submit} className="form">
            <div className="form-group">
              <label htmlFor="message" className="form-label">
                Share your thoughts and feelings:
              </label>
              <textarea 
                id="message"
                className="form-textarea"
                value={message} 
                onChange={(e)=>setMessage(e.target.value)} 
                placeholder="Describe your mood, thoughts, or how you're feeling today..."
                rows={6}
                required
              />
            </div>
            
            <button 
              type="submit" 
              className="btn btn-primary"
              disabled={isLoading || !message.trim()}
            >
              {isLoading ? (
                <>
                  <span className="spinner"></span>
                  Analyzing...
                </>
              ) : (
                <>
                  🔍 Analyze My Mood
                </>
              )}
            </button>
          </form>
        </div>
      </div>

      {!user && (
        <div className="card">
          <div className="auth-prompt">
            <h3 className="heading-3">🔐 Sign in to get started</h3>
            <p className="text-muted">
              Create an account or sign in to start analyzing your mental health and track your progress over time.
            </p>
            <div className="auth-buttons">
              <button className="btn btn-primary" onClick={() => window.location.reload()}>
                ✨ Get Started
              </button>
            </div>
          </div>
        </div>
      )}

      <style jsx>{`
        .home-container {
          max-width: 800px;
          margin: 0 auto;
        }
        
        .hero-section {
          text-align: center;
          margin-bottom: 3rem;
          padding: 2rem 0;
        }
        
        .hero-description {
          font-size: 1.1rem;
          color: #eeeaeaff;
          max-width: 600px;
          margin: 0 auto;
          line-height: 1.6;
        }
        
        .analysis-form {
          max-width: 600px;
          margin: 0 auto;
        }
        
        .form {
          margin-top: 2rem;
        }
        
        .auth-prompt {
          text-align: center;
          padding: 2rem;
        }
        
        .auth-buttons {
          margin-top: 1.5rem;
        }
        
        .spinner {
          display: inline-block;
          width: 16px;
          height: 16px;
          border: 2px solid #ffffff;
          border-radius: 50%;
          border-top-color: transparent;
          animation: spin 1s ease-in-out infinite;
          margin-right: 0.5rem;
        }
        
        @keyframes spin {
          to { transform: rotate(360deg); }
        }
        
        .btn:disabled {
          opacity: 0.6;
          cursor: not-allowed;
        }
        
        .btn:disabled:hover {
          transform: none;
          box-shadow: none;
        }
      `}</style>
    </div>
  );
}

export default Home;