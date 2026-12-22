import React from "react";
import { Container, Stack, Row, Col, Badge } from "react-bootstrap";
import ParticleBackground from "./particlesjs";

function ProjectCard({ image, alt, category, status, title, description, badges }) {
    return (
        <Stack className="text-center align-items-center mt-3">
            <Container className="aux-border p-3 project-section">
               {image && <img src={image} alt={alt} className="img-fluid mb-3" />}
                <div style={{ textAlign: "left" }}>
                    <p style={{ fontWeight: "lighter", fontSize: "0.9rem", color: "#91B7D9" }}>{category} · {status}</p>
                    <p style={{ fontWeight: "bold", fontSize: "1.3rem" }}>{title}</p>
                    <p>{description}</p>
                </div>
                <Stack direction="horizontal" gap={2} className="mt-3">
                    {badges.map((badge, index) => (
                        <button className="badge-secondary" key={index}>{badge}</button>
                    ))}
                </Stack>
                <div className="d-flex justify-content-left">
                    {!(status == "PLANNED") && (
                        <button className="aux-border-btn mt-3" onClick={() => window.location.href = "/projectfocus?title=" + title}>
                            Explore Project
                        </button>
                    )}
                </div>
            </Container>
        </Stack>
    );
}

function Projects() {
    return (
        <>
            <Container fluid="xxl" className="fade-in" style={{ position: "relative", zIndex: 1 }}>
                <Container style={{ height: "10vh" }} />
                <Row>
                    <Col>
                        <h1 className="p-3" style={{ borderBottom: "1px solid rgba(255, 255, 255, 0.1)" }}>Projects</h1>
                    </Col>
                </Row>
                <Row>
                    <ProjectCard
                        image="https://images.zheidemann.dev/002/Industrialist%20Thumbnail.jpg"
                        alt="Roblox Industrialist Thumbnail"
                        category="SYSTEMS ENGINEERING"
                        status="IN DEVELOPMENT"
                        title="Industrial Automation & Distributed Control Systems"
                        description="An exploration of modular industrial architecture, autonomous control circuits, resource distribution, and electrical infrastructure within a simulated environment."
                        badges={["Digital Logic", "Control Systems", "Automation"]}
                    />
                    <ProjectCard
                        category="COMPUTER SCIENCE"
                        status="PLANNED"
                        title="Digital Logic Simulator"
                        description="An interactive environment for designing, simulating, and embedding digital circuits."
                        badges={["React", "React Flow", "Digital Electronics"]}
                    />
                </Row>
                <Container style={{ height: "10vh" }} />
            </Container>
            <ParticleBackground />
        </>
    );
}

export default Projects;