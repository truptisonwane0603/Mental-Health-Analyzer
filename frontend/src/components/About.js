import React from "react";

function About(){ 
  return (
    <div className="about-container fade-in">
      <div className="card">
        <div className="about-header">
          <h1 className="heading-1">🧠 About Mental Health Analyzer</h1>
          <p className="hero-description">
            Empowering individuals to understand and track their mental wellness through AI-powered analysis
          </p>
        </div>

        <div className="about-content">
          <div className="feature-grid">
            <div className="feature-card">
              <div className="feature-icon">🤖</div>
              <h3 className="heading-3">AI-Powered Analysis</h3>
              <p className="text-muted">
                Our advanced AI analyzes your emotional state using natural language processing 
                to provide accurate sentiment analysis.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">📊</div>
              <h3 className="heading-3">Visual Insights</h3>
              <p className="text-muted">
                Get clear, visual representations of your emotional patterns with 
                interactive charts and confidence metrics.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">📈</div>
              <h3 className="heading-3">Progress Tracking</h3>
              <p className="text-muted">
                Monitor your mental health journey over time with detailed history 
                and trend analysis.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">🔒</div>
              <h3 className="heading-3">Privacy First</h3>
              <p className="text-muted">
                Your data is secure and private. We use industry-standard encryption 
                to protect your personal information.
              </p>
            </div>
          </div>

          <div className="about-section">
            <h2 className="heading-2">🎯 Our Mission</h2>
            <p className="text-muted">
              Mental health is a crucial aspect of overall well-being, yet many people struggle 
              to understand and track their emotional patterns. Our Mental Health Analyzer 
              bridges this gap by providing accessible, AI-powered insights into emotional states.
            </p>
            <p className="text-muted">
              Whether you're looking to better understand your daily mood patterns, track 
              your mental wellness journey, or simply gain insights into your emotional 
              well-being, our tool provides the analysis you need in a user-friendly format.
            </p>
          </div>

          <div className="about-section">
            <h2 className="heading-2">🛠️ How It Works</h2>
            <div className="steps-grid">
              <div className="step">
                <div className="step-number">1</div>
                <h4>Share Your Thoughts</h4>
                <p>Write about your current mood, feelings, or experiences</p>
              </div>
              <div className="step">
                <div className="step-number">2</div>
                <h4>AI Analysis</h4>
                <p>Our AI processes your text to determine emotional sentiment</p>
              </div>
              <div className="step">
                <div className="step-number">3</div>
                <h4>Get Insights</h4>
                <p>Receive detailed analysis with confidence metrics and visualizations</p>
              </div>
              <div className="step">
                <div className="step-number">4</div>
                <h4>Track Progress</h4>
                <p>Monitor your emotional patterns over time with our history feature</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <style jsx>{`
        .about-container {
          max-width: 1000px;
          margin: 0 auto;
        }
        
        .about-header {
          text-align: center;
          margin-bottom: 3rem;
        }
        
        .about-content {
          margin-top: 2rem;
        }
        
        .feature-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
          gap: 2rem;
          margin-bottom: 3rem;
        }
        
        .feature-card {
          text-align: center;
          padding: 2rem;
          background: #f8f9fa;
          border-radius: 12px;
          border: 2px solid #e9ecef;
          transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .feature-card:hover {
          transform: translateY(-5px);
          box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
        }
        
        .feature-icon {
          font-size: 3rem;
          margin-bottom: 1rem;
        }
        
        .about-section {
          margin-bottom: 3rem;
          padding: 2rem;
          background: #f8f9fa;
          border-radius: 12px;
          border: 2px solid #e9ecef;
        }
        
        .steps-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
          gap: 2rem;
          margin-top: 2rem;
        }
        
        .step {
          text-align: center;
          padding: 1.5rem;
        }
        
        .step-number {
          width: 40px;
          height: 40px;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: bold;
          font-size: 1.2rem;
          margin: 0 auto 1rem;
        }
        
        .step h4 {
          margin-bottom: 0.5rem;
          color: #2d3748;
        }
        
        .step p {
          color: #718096;
          font-size: 0.9rem;
          line-height: 1.5;
        }
        
        @media (max-width: 768px) {
          .feature-grid {
            grid-template-columns: 1fr;
          }
          
          .steps-grid {
            grid-template-columns: 1fr;
          }
          
          .about-section {
            padding: 1.5rem;
          }
        }
      `}</style>
    </div>
  ); 
}

export default About;