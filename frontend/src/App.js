// import React, { useState } from "react";
// import Navbar from "./components/Navbar";
// import Home from "./components/Home";
// import About from "./components/About";
// import Contact from "./components/Contact";
// import History from "./components/History";
// import Login from "./components/Login";
// import Signup from "./components/Signup";
// import Result from "./components/Result";
// import "./App.css";

// function App(){
//   const [route, setRoute] = useState("home");
//   const [user, setUser] = useState(null);
//   const [analysis, setAnalysis] = useState(null);

//   const navigate = (r) => setRoute(r);

//   return (
//     <div className="app">
//       <Navbar onNavigate={navigate} user={user} setUser={setUser} />
//       <main className="main-content">
//         {route==="home" && <Home onAnalyze={(res)=>{ setAnalysis(res); setRoute("result"); }} user={user} />}
//         {route==="about" && <About />}
//         {route==="contact" && <Contact />}
//         {route==="history" && <History user={user} />}
//         {route==="login" && <Login setUser={setUser} onNavigate={navigate} />}
//         {route==="signup" && <Signup setUser={setUser} onNavigate={navigate} />}
//         {route==="result" && <Result analysis={analysis} onNavigate={navigate} />}
//       </main>
//     </div>
//   );
// }


// export default App;

import React, { useState } from "react";
import Navbar from "./components/Navbar";
import Home from "./components/Home";
import About from "./components/About";
import Contact from "./components/Contact";
import History from "./components/History";
import Login from "./components/Login";
import Signup from "./components/Signup";
import Result from "./components/Result";
// import Trends from "./components/Trends"; 

import "./App.css";

function App() {
  const [route, setRoute] = useState("home");
  const [user, setUser] = useState(null);
  const [analysis, setAnalysis] = useState(null);

  const navigate = (r) => setRoute(r);

  return (
    <div className="app">
      {/* 🌟 Background Decorative Icons */}
      <img src="/assets/brain.svg" className="bg-icon icon-1" alt="Brain Icon" />
      <img src="/assets/lotus.svg" className="bg-icon icon-2" alt="Lotus Icon" />
      <img src="/assets/heart.svg" className="bg-icon icon-3" alt="Heart Icon" />
      <img
        src="/assets/meditation.svg"
        className="bg-icon icon-4"
        alt="Meditation Icon"
      />

      {/* Navbar */}
      <Navbar onNavigate={navigate} user={user} setUser={setUser} />

      {/* Main Content */}
      <main className="main-content">
        {route === "home" && (
          <Home
            onAnalyze={(res) => {
              setAnalysis(res);
              setRoute("result");
            }}
            user={user}
          />
        )}
        {route === "about" && <About />}
        {/* {route === "trends" && <Trends user={user} />} */}

        {route === "contact" && <Contact />}
        {route === "history" && <History user={user} />}
        {route === "login" && <Login setUser={setUser} onNavigate={navigate} />}
        {route === "signup" && (
          <Signup setUser={setUser} onNavigate={navigate} />
        )}
        {route === "result" && (
          <Result analysis={analysis} onNavigate={navigate} user={user} />
        )}
      </main>
    </div>
  );
}

export default App;
