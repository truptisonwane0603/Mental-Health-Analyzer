// import React, { useState } from "react";

// function Navbar({onNavigate, user, setUser}){
//   const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

//   const handleLogout = () => {
//     setUser(null);
//     onNavigate("home");
//     setIsMobileMenuOpen(false);
//   };

//   const handleNavigation = (route) => {
//     onNavigate(route);
//     setIsMobileMenuOpen(false);
//   };

//   //
// //
//   return (
//     <nav className="navbar">
//       <div className="navbar-brand" onClick={() => onNavigate("home")}>
//         <span className="brand-icon">🧠</span>
//         <span className="brand-text">Mental Health Analyzer</span>
//       </div>
      
//       <div className={`navbar-menu ${isMobileMenuOpen ? 'is-active' : ''}`}>
//         <div className="navbar-links">
//           <button className="navbar-link" onClick={() => handleNavigation("home")}>
//             🏠 Home
//           </button>

          
//           <button className="navbar-link" onClick={() => handleNavigation("about")}>
//             ℹ️ About
//           </button>
//           <button className="navbar-link" onClick={() => handleNavigation("contact")}>
//             📞 Contact
//           </button>
//           <button className="navbar-link" onClick={() => handleNavigation("history")}>
//             📊 History
//           </button>
//         </div>
        
//         <div className="navbar-auth">
//           {user ? (
//             <div className="user-section">
//               <span className="user-greeting">👋 Hi, {user.username}</span>
//               <button className="btn btn-danger btn-sm" onClick={handleLogout}>
//                 🚪 Logout
//               </button>
//             </div>
//           ) : (
//             <div className="auth-buttons">
//               <button className="btn btn-secondary btn-sm" onClick={() => handleNavigation("login")}>
//                 🔑 Login
//               </button>
//               <button className="btn btn-primary btn-sm" onClick={() => handleNavigation("signup")}>
//                 ✨ Sign Up
//               </button>
//             </div>
//           )}
//         </div>
//       </div>
      
//       <button 
//         className={`mobile-menu-toggle ${isMobileMenuOpen ? 'is-active' : ''}`}
//         onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
//         aria-label="Toggle mobile menu"
//       >
//         <span></span>
//         <span></span>
//         <span></span>
//       </button>
      
//       <style jsx>{`
//         .navbar {
//           background: rgba(255, 255, 255, 0.1);
//           backdrop-filter: blur(10px);
//           -webkit-backdrop-filter: blur(10px);
//           border-bottom: 1px solid rgba(255, 255, 255, 0.2);
//           padding: 1rem 2rem;
//           display: flex;
//           justify-content: space-between;
//           align-items: center;
//           position: sticky;
//           top: 0;
//           z-index: 1000;
//         }
        
//         .navbar-brand {
//           display: flex;
//           align-items: center;
//           gap: 0.5rem;
//           cursor: pointer;
//           font-weight: 700;
//           font-size: 1.25rem;
//           color: white;
//           transition: transform 0.3s ease;
//         }
        
//         .navbar-brand:hover {
//           transform: scale(1.05);
//         }
        
//         .brand-icon {
//           font-size: 1.5rem;
//         }
        
//         .navbar-menu {
//           display: flex;
//           align-items: center;
//           gap: 2rem;
//         }
        
//         .navbar-links {
//           display: flex;
//           gap: 1rem;
//         }
        
//         .navbar-link {
//           background: none;
//           border: none;
//           color: white;
//           cursor: pointer;
//           padding: 0.5rem 1rem;
//           border-radius: 8px;
//           transition: all 0.3s ease;
//           font-weight: 500;
//         }
        
//         .navbar-link:hover {
//           background: rgba(255, 255, 255, 0.1);
//           transform: translateY(-2px);
//         }
        
//         .navbar-auth {
//           display: flex;
//           align-items: center;
//           gap: 1rem;
//         }
        
//         .user-section {
//           display: flex;
//           align-items: center;
//           gap: 1rem;
//         }
        
//         .user-greeting {
//           color: white;
//           font-weight: 500;
//         }
        
//         .auth-buttons {
//           display: flex;
//           gap: 0.5rem;
//         }
        
//         .btn-sm {
//           padding: 0.5rem 1rem;
//           font-size: 0.9rem;
//         }
        
//         .mobile-menu-toggle {
//           display: none;
//           flex-direction: column;
//           background: none;
//           border: none;
//           cursor: pointer;
//           padding: 0.5rem;
//         }
        
//         .mobile-menu-toggle span {
//           width: 25px;
//           height: 3px;
//           background: white;
//           margin: 3px 0;
//           transition: 0.3s;
//           border-radius: 2px;
//         }
        
//         .mobile-menu-toggle.is-active span:nth-child(1) {
//           transform: rotate(-45deg) translate(-5px, 6px);
//         }
        
//         .mobile-menu-toggle.is-active span:nth-child(2) {
//           opacity: 0;
//         }
        
//         .mobile-menu-toggle.is-active span:nth-child(3) {
//           transform: rotate(45deg) translate(-5px, -6px);
//         }
        
//         @media (max-width: 768px) {
//           .navbar {
//             padding: 1rem;
//           }
          
//           .navbar-menu {
//             position: fixed;
//             top: 100%;
//             left: 0;
//             right: 0;
//             background: rgba(255, 255, 255, 0.95);
//             backdrop-filter: blur(10px);
//             flex-direction: column;
//             padding: 2rem;
//             gap: 1rem;
//             transform: translateY(-100%);
//             opacity: 0;
//             visibility: hidden;
//             transition: all 0.3s ease;
//           }
          
//           .navbar-menu.is-active {
//             transform: translateY(0);
//             opacity: 1;
//             visibility: visible;
//           }
          
//           .navbar-links {
//             flex-direction: column;
//             width: 100%;
//           }
          
//           .navbar-link {
//             color: #333;
//             text-align: center;
//             padding: 1rem;
//             border-radius: 8px;
//             background: rgba(102, 126, 234, 0.1);
//           }
          
//           .navbar-auth {
//             flex-direction: column;
//             width: 100%;
//           }
          
//           .auth-buttons {
//             flex-direction: column;
//             width: 100%;
//           }
          
//           .user-section {
//             flex-direction: column;
//             text-align: center;
//           }
          
//           .user-greeting {
//             color: #333;
//           }
          
//           .mobile-menu-toggle {
//             display: flex;
//           }
//         }
//       `}</style>
//     </nav>
//   );
// }

// export default Navbar;

/////"""
// "



import React, { useState } from "react";

function Navbar({ onNavigate, user, setUser }) {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const handleLogout = () => {
    setUser(null);
    onNavigate("home");
    setIsMobileMenuOpen(false);
  };

  const handleNavigation = (route) => {
    onNavigate(route);
    setIsMobileMenuOpen(false);
  };

  return (
    <nav className="navbar">
      {/* Brand */}
      <div className="navbar-brand" onClick={() => onNavigate("home")}>
        <span className="brand-icon">🧠</span>
        <span className="brand-text">Mental Health Analyzer</span>
      </div>

      {/* Menu */}
      <div className={`navbar-menu ${isMobileMenuOpen ? "is-active" : ""}`}>
        <div className="navbar-links">
          <button
            className="navbar-link"
            onClick={() => handleNavigation("home")}
          >
            🏠 Home
          </button>

          <button
            className="navbar-link"
            onClick={() => handleNavigation("about")}
          >
            ℹ️ About
          </button>

          <button
            className="navbar-link"
            onClick={() => handleNavigation("contact")}
          >
            📞 Contact
          </button>

          <button
            className="navbar-link"
            onClick={() => handleNavigation("history")}
          >
            🕒 History
          </button>

        

        </div>

        {/* Auth Section */}
        <div className="navbar-auth">
          {user ? (
            <div className="user-section">
              <span className="user-greeting">👋 Hi, {user.username}</span>
              <button
                className="btn btn-danger btn-sm"
                onClick={handleLogout}
              >
                🚪 Logout
              </button>
            </div>
          ) : (
            <div className="auth-buttons">
              <button
                className="btn btn-secondary btn-sm"
                onClick={() => handleNavigation("login")}
              >
                🔑 Login
              </button>
              <button
                className="btn btn-primary btn-sm"
                onClick={() => handleNavigation("signup")}
              >
                ✨ Sign Up
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Mobile Toggle */}
      <button
        className={`mobile-menu-toggle ${
          isMobileMenuOpen ? "is-active" : ""
        }`}
        onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
        aria-label="Toggle mobile menu"
      >
        <span></span>
        <span></span>
        <span></span>
      </button>

      {/* Inline Styling */}
      <style>{`
        .navbar {
          background: rgba(255, 255, 255, 0.1);
          backdrop-filter: blur(10px);
          -webkit-backdrop-filter: blur(10px);
          border-bottom: 1px solid rgba(255, 255, 255, 0.2);
          padding: 1rem 2rem;
          display: flex;
          justify-content: space-between;
          align-items: center;
          position: sticky;
          top: 0;
          z-index: 1000;
        }

        .navbar-brand {
          display: flex;
          align-items: center;
          gap: 0.5rem;
          cursor: pointer;
          font-weight: 700;
          font-size: 1.25rem;
          color: white;
          transition: transform 0.3s ease;
        }

        .navbar-brand:hover {
          transform: scale(1.05);
        }

        .brand-icon {
          font-size: 1.5rem;
        }

        .navbar-menu {
          display: flex;
          align-items: center;
          gap: 2rem;
        }

        .navbar-links {
          display: flex;
          gap: 1rem;
        }

        .navbar-link {
          background: none;
          border: none;
          color: white;
          cursor: pointer;
          padding: 0.5rem 1rem;
          border-radius: 8px;
          transition: all 0.3s ease;
          font-weight: 500;
        }

        .navbar-link:hover {
          background: rgba(255, 255, 255, 0.1);
          transform: translateY(-2px);
        }

        .navbar-auth {
          display: flex;
          align-items: center;
          gap: 1rem;
        }

        .user-section {
          display: flex;
          align-items: center;
          gap: 1rem;
        }

        .user-greeting {
          color: white;
          font-weight: 500;
        }

        .auth-buttons {
          display: flex;
          gap: 0.5rem;
        }

        .btn-sm {
          padding: 0.5rem 1rem;
          font-size: 0.9rem;
        }

        .mobile-menu-toggle {
          display: none;
          flex-direction: column;
          background: none;
          border: none;
          cursor: pointer;
          padding: 0.5rem;
        }

        .mobile-menu-toggle span {
          width: 25px;
          height: 3px;
          background: white;
          margin: 3px 0;
          transition: 0.3s;
          border-radius: 2px;
        }

        .mobile-menu-toggle.is-active span:nth-child(1) {
          transform: rotate(-45deg) translate(-5px, 6px);
        }

        .mobile-menu-toggle.is-active span:nth-child(2) {
          opacity: 0;
        }

        .mobile-menu-toggle.is-active span:nth-child(3) {
          transform: rotate(45deg) translate(-5px, -6px);
        }

        @media (max-width: 768px) {
          .navbar {
            padding: 1rem;
          }

          .navbar-menu {
            position: fixed;
            top: 100%;
            left: 0;
            right: 0;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            flex-direction: column;
            padding: 2rem;
            gap: 1rem;
            transform: translateY(-100%);
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
          }

          .navbar-menu.is-active {
            transform: translateY(0);
            opacity: 1;
            visibility: visible;
          }

          .navbar-links {
            flex-direction: column;
            width: 100%;
          }

          .navbar-link {
            color: #333;
            text-align: center;
            padding: 1rem;
            border-radius: 8px;
            background: rgba(102, 126, 234, 0.1);
          }

          .navbar-auth {
            flex-direction: column;
            width: 100%;
          }

          .auth-buttons {
            flex-direction: column;
            width: 100%;
          }

          .user-section {
            flex-direction: column;
            text-align: center;
          }

          .user-greeting {
            color: #333;
          }

          .mobile-menu-toggle {
            display: flex;
          }
        }
      `}</style>
    </nav>
  );
}

export default Navbar;
