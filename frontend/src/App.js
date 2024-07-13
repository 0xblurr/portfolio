import './App.css';
import Header from './components/Header';
import NavBar from './components/NavBar';
import { Col, Container, Row } from 'react-bootstrap';

function App(props) {
  return (
    <div className="App" style={{ backgroundColor: "#141619"}}>
      <Container fluid="xxl" className="p-0">
        <Row>
          <NavBar />
        </Row>
        <Row>
          <Header />
        </Row>
        <Row>
          {props.view === "home" && <h1>Home</h1>}
        </Row>
      </Container>

    </div>
  );
}

export default App;
