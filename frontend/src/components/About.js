import React from "react";
import { Container, Stack } from "react-bootstrap";

const About = () => {
    return (
        <>
            <Stack id="about" className="fade-in">
                <Container fluid="xxl" style={{ maxWidth: "800px"}}>
                    <h1>About</h1>
                    <p style={{ color: "white", fontSize: "1.1em"}}>
                        hey I'm Zac
                        <br />
                        <br />
                        welcome to my corner of the internet! im a software engineer with a passion for building things.
                        at work i build software and in my free time i build software. i also enjoy things like hiking, 
                        longboarding, and reading. 
                        <br />
                        <br />
                        im not totally sure what I'll be on next, but will share my journey here.
                    </p>
                </Container>
            </Stack>
        </>

    )
}

export default About;