import './App.css';
import Landing from './components/Landing';
import Blog from './components/Blog';
import NavBar from './components/NavBar';
import Footer from './components/Footer';
import About from './components/About';

function App(props) {
  return (
    <div className="App" style={{ backgroundColor: "#141619" }}>
      {props.view === "home" && <Landing />}
      {props.view === "blog" && <Blog />}
      {props.view === "about" && <About />}

      {props.view !== "home" && <NavBar />}
      {props.view === "home" && <Footer />}
    </div>
  );
}

export default App;
