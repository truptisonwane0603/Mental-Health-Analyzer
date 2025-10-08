import React, { useState } from "react";

function Contact(){ 
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    message: ''
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState(null);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    
    // Simulate form submission
    setTimeout(() => {
      setIsSubmitting(false);
      setSubmitStatus('success');
      setFormData({ name: '', email: '', subject: '', message: '' });
    }, 2000);
  };

  return (
    <div className="contact-container fade-in">
      <div className="card">
        <div className="contact-header">
          <h1 className="heading-1">📞 Contact Us</h1>
          <p className="hero-description">
            Have questions, feedback, or need support? We're here to help with your mental health journey.
          </p>
        </div>

        <div className="contact-content">
          <div className="contact-info">
            <div className="info-card">
              <div className="info-icon">📧</div>
              <h3 className="heading-3">Email Support</h3>
              <p className="text-muted">Get help via email</p>
              <a href="mailto:support@mentalhealthanalyzer.com" className="contact-link">
                support@mentalhealthanalyzer.com
              </a>
            </div>

            <div className="info-card">
              <div className="info-icon">⏰</div>
              <h3 className="heading-3">Response Time</h3>
              <p className="text-muted">We typically respond within</p>
              <span className="response-time">24 hours</span>
            </div>

            <div className="info-card">
              <div className="info-icon">🆘</div>
              <h3 className="heading-3">Emergency Support</h3>
              <p className="text-muted">For urgent mental health concerns</p>
              <a href="tel:988" className="emergency-link">
                Call 988 (Suicide & Crisis Lifeline)
              </a>
            </div>
          </div>

          <div className="contact-form-section">
            <h2 className="heading-2">💬 Send us a Message</h2>
            <form onSubmit={handleSubmit} className="contact-form">
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="name" className="form-label">Name</label>
                  <input
                    type="text"
                    id="name"
                    name="name"
                    className="form-input"
                    value={formData.name}
                    onChange={handleChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="email" className="form-label">Email</label>
                  <input
                    type="email"
                    id="email"
                    name="email"
                    className="form-input"
                    value={formData.email}
                    onChange={handleChange}
                    required
                  />
                </div>
              </div>

              <div className="form-group">
                <label htmlFor="subject" className="form-label">Subject</label>
                <input
                  type="text"
                  id="subject"
                  name="subject"
                  className="form-input"
                  value={formData.subject}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="message" className="form-label">Message</label>
                <textarea
                  id="message"
                  name="message"
                  className="form-textarea"
                  rows={6}
                  value={formData.message}
                  onChange={handleChange}
                  placeholder="Tell us how we can help you..."
                  required
                />
              </div>

              <button 
                type="submit" 
                className="btn btn-primary"
                disabled={isSubmitting}
              >
                {isSubmitting ? (
                  <>
                    <span className="spinner"></span>
                    Sending...
                  </>
                ) : (
                  "📤 Send Message"
                )}
              </button>
            </form>

            {submitStatus === 'success' && (
              <div className="alert alert-success">
                <h4>✅ Message Sent Successfully!</h4>
                <p>Thank you for contacting us. We'll get back to you within 24 hours.</p>
              </div>
            )}
          </div>
        </div>
      </div>

      <style jsx>{`
        .contact-container {
          max-width: 1000px;
          margin: 0 auto;
        }
        
        .contact-header {
          text-align: center;
          margin-bottom: 3rem;
        }
        
        .contact-content {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 3rem;
          margin-top: 2rem;
        }
        
        .contact-info {
          display: flex;
          flex-direction: column;
          gap: 1.5rem;
        }
        
        .info-card {
          padding: 2rem;
          background: #f8f9fa;
          border-radius: 12px;
          border: 2px solid #e9ecef;
          text-align: center;
          transition: transform 0.3s ease;
        }
        
        .info-card:hover {
          transform: translateY(-3px);
        }
        
        .info-icon {
          font-size: 2.5rem;
          margin-bottom: 1rem;
        }
        
        .contact-link, .emergency-link {
          color: #667eea;
          text-decoration: none;
          font-weight: 500;
          display: block;
          margin-top: 0.5rem;
        }
        
        .contact-link:hover, .emergency-link:hover {
          color: #5a67d8;
          text-decoration: underline;
        }
        
        .response-time {
          font-size: 1.5rem;
          font-weight: bold;
          color: #10B981;
        }
        
        .contact-form-section {
          padding: 2rem;
          background: #f8f9fa;
          border-radius: 12px;
          border: 2px solid #e9ecef;
        }
        
        .contact-form {
          margin-top: 2rem;
        }
        
        .form-row {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 1rem;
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
        
        @media (max-width: 768px) {
          .contact-content {
            grid-template-columns: 1fr;
            gap: 2rem;
          }
          
          .form-row {
            grid-template-columns: 1fr;
          }
          
          .contact-form-section {
            padding: 1.5rem;
          }
        }
      `}</style>
    </div>
  ); 
}

export default Contact;