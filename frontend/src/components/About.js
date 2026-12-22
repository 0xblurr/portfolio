import { useEffect } from "react";
import { Container, Stack, Button, Row, Col } from "react-bootstrap";
import ParticleBackground from "./particlesjs";
import ReactGA from 'react-ga';

const About = () => {

    useEffect(() => {
        ReactGA.pageview(window.location.pathname + window.location.search);
    }, []);

    return (
        <Container>
            <Row md={12} className="mb-5">
                <Col sm={12}>
                    <Stack id="about" className="fade-in mt-5" style={{ position: "relative", zIndex: 1 }}>
                        <Container fluid="xxl" className="content-container aux-border p-5">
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
                                If you'd like to connect, feel free to reach out on LinkedIn <a href="https://www.linkedin.com/in/zac-h-345549188/" target="_blank" rel="noopener noreferrer">here</a>.
                            </p>
                        </Container>
                    </Stack>
                    <Stack id="resume" className="fade-in blog-content mt-4 overflow-hidden" style={{ position: "relative", zIndex: 1, alignItems: "center" }}>
                        <Container fluid="xxl" className="fade-in content-container text-center">
                            <h2 className="mb-1 mt-1">Resume</h2>
                            <Button
                                variant="light"
                                href="https://images.zheidemann.dev/001/Zachary%20Heidemann%20-%20Full-Stack%20Software%20Engineer%20Resume%20(Public).pdf"
                                download="Zachary Heidemann - Resume - Software Engineer - redacted.pdf"
                                className="mb-3"
                            >
                                Download
                            </Button>
                            <img src="https://images.zheidemann.dev/001/Resume%20-%20Software%20Engineer%20-%20redacted.png"
                                alt="Preview of Zachary Heidemann's resume"
                                className="img-fluid d-block mx-auto"
                                style={{ marginLeft: "auto", marginRight: "auto", maxWidth: "100%", width: "auto" }} />

                        </Container>
                    </Stack>
                </Col>
                <ParticleBackground />
            </Row>
        </Container>
    )
}

export default About;