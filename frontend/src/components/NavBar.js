import React from 'react';
import { Container } from 'react-bootstrap';
import { Nav, Navbar, Image } from 'react-bootstrap';
import avi from '../ai_portrait.JPG';

const NavBar = () => {


    return (
        <Navbar style={{ backgroundColor: "#141619"}}>
            <Container>
                <Navbar.Brand>
                    <Image src={avi} width={50} rounded />
                    <p className="mx-3 portfolio-text" style={{ display: "inline"}}>zheidemann.dev</p>
                </Navbar.Brand>
                <Nav className="me-auto">
                    {/* <Nav.Link href="#home">Home</Nav.Link>
                    <Nav.Link href="#features">Features</Nav.Link>
                    <Nav.Link href="#pricing">Pricing</Nav.Link> */}
                </Nav>
            </Container>
        </Navbar>
    );
}

export default NavBar;