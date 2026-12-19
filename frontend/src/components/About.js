import React, { useEffect } from "react";
import { Container, Stack, Button } from "react-bootstrap";
import ReactGA from 'react-ga';

const About = () => {

    useEffect(() => {
        ReactGA.pageview(window.location.pathname + window.location.search);
    }, []);

    return (
        <>
            <Stack id="about" className="fade-in p-3" style={{ marginTop: "15vh" }}>
                <Container fluid="xxl" className="content-container">
                    <h1>About</h1>
                    <p>
                        Hey, I'm Zac!
                        <br /><br />
                        I'm a software engineer with a passion for understanding complex systems, solving challenging problems, and building things that make a meaningful impact.
                        <br /><br />
                        I began my career in IT before transitioning into software engineering, where I've developed experience across full-stack development, enterprise infrastructure, automation, and systems integration.
                        <br /><br />
                        I hold an Associate of Science in Computer Science from Chandler-Gilbert Community College and am currently pursuing a Bachelor of Science in Computer Science at Western Governors University. I also intend to pursue graduate studies in electrical and computer engineering.
                        <br /><br />
                        My technical interests extend beyond traditional software development into cybersecurity, digital logic, industrial automation, control systems, and computer architecture.
                        <br /><br />
                        I'm currently focused on expanding my engineering knowledge, developing independent technical projects, and preparing for the next chapter of my career. This website serves as a collection of my work, technical explorations, and continued growth as an engineer.
                        <br /><br />
                        If you'd like to connect, feel free to reach out on LinkedIn — I'd love to hear from you!
                    </p>
                </Container>
            </Stack>

            <Stack id="resume" className="fade-in blog-content p-3">
                <Container fluid="xxl" className="content-container my-5 text-center">
                    <h2 className="my-5">Resume</h2>
                    <Button
                        variant="light"
                        href="/resume.pdf"
                        download="Zachary_Heidemann_Resume.pdf"
                        className="mb-5 d-block mx-auto"
                        style={{ maxWidth: "50%", height: "auto" }}
                    >
                        Download PDF
                    </Button>
                    <img src="https://images.zheidemann.dev/001/Resume%20-%20Software%20Engineer%20-%20redacted.png"
                        alt="World overview" />
                </Container>
            </Stack>
        </>

    )
}

export default About;