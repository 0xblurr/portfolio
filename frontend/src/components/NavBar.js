import React from 'react';
import Container from 'react-bootstrap/Container';
import Nav from 'react-bootstrap/Nav';
import Navbar from 'react-bootstrap/Navbar';

function NavBar() {
  return (
    <>
      <Navbar 
      data-bs-theme="dark" 
      style={{ 
        backgroundColor: "#141619", 
        borderTop: "solid", 
        borderColor: "rgba(255, 255, 255, 0.5)",
        borderWidth: "1px",
        }}>
        <Container>
          <Navbar.Brand id="nav-brand" className="me-3" href="/">/zheidemann.dev</Navbar.Brand>
          <Nav className="me-auto">
            <Nav.Link id="nav-link" className="mx-1" href="/blog">Blog</Nav.Link>
            <Nav.Link id="nav-link" className="mx-1" href="/about">About</Nav.Link>
          </Nav>
        </Container>
      </Navbar>
    </>
  );
}

export default NavBar;