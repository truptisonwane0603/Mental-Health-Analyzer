import React, { useState } from "react";

function Login({setUser, onNavigate}){
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setMsg(null);
    
    try{
      const res = await fetch("http://127.0.0.1:5000/login", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ email, password })
      });
      const data = await res.json();
      if(res.status===200){
        setUser({email: data.email, username: data.username});
        onNavigate("home");
      } else {
        setMsg(data.message || "Login failed");
      }
    }catch(err){
      setMsg("Error: "+err.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="auth-container fade-in">
      <div className="card">
        <div className="auth-header">
          <h2 className="heading-2">🔑 Welcome Back</h2>
          <p className="text-muted">Sign in to your account to continue your mental health journey</p>
        </div>

        <form onSubmit={submit} className="auth-form">
          <div className="form-group">
            <label htmlFor="email" className="form-label">Email Address</label>
            <input 
              type="email" 
              id="email"
              className="form-input"
              placeholder="Enter your email" 
              value={email} 
              onChange={(e)=>setEmail(e.target.value)} 
              required 
            />
          </div>
          
          <div className="form-group">
            <label htmlFor="password" className="form-label">Password</label>
            <input 
              type="password" 
              id="password"
              className="form-input"
              placeholder="Enter your password" 
              value={password} 
              onChange={(e)=>setPassword(e.target.value)} 
              required 
            />
          </div>
          
          <button 
            type="submit" 
            className="btn btn-primary"
            disabled={isLoading}
          >
            {isLoading ? (
              <>
                <span className="spinner"></span>
                Signing In...
              </>
            ) : (
              "🔑 Sign In"
            )}
          </button>
        </form>

        {msg && (
          <div className={`alert ${msg.includes('Error') || msg.includes('failed') ? 'alert-error' : 'alert-info'}`}>
            {msg}
          </div>
        )}

        <div className="auth-footer">
          <p className="text-muted">
            Don't have an account? 
            <button 
              className="link-button" 
              onClick={() => onNavigate("signup")}
            >
              Sign up here
            </button>
          </p>
        </div>
      </div>

      <style jsx>{`
        .auth-container {
          max-width: 400px;
          margin: 0 auto;
          padding: 2rem 0;
        }
        
        .auth-header {
          text-align: center;
          margin-bottom: 2rem;
        }
        
        .auth-form {
          margin-bottom: 1.5rem;
        }
        
        .auth-footer {
          text-align: center;
          margin-top: 1.5rem;
          padding-top: 1.5rem;
          border-top: 1px solid #e1e5e9;
        }
        
        .link-button {
          background: none;
          border: none;
          color: #667eea;
          cursor: pointer;
          text-decoration: underline;
          font-weight: 500;
          margin-left: 0.5rem;
        }
        
        .link-button:hover {
          color: #5a67d8;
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

export default Login;

// <div className="login-container">
//   <h2>Login</h2>
//   <form onSubmit={handleLogin}>
//     <input type="email" placeholder="Email"
//            value={email} onChange={(e) => setEmail(e.target.value)} />
//     <input type="password" placeholder="Password"
//            value={password} onChange={(e) => setPassword(e.target.value)} />
//     <button type="submit">Login</button>
//   </form>
//   {response && <p>{response}</p>}
// </div>

