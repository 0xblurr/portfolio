import React, { useState } from "react";
import { Container, Stack, Row, Col } from "react-bootstrap";
import Pages, { Post} from "./Pagination";


function Projects() {
    const [currentPage, setCurrentPage] = useState(1);
    const [totalPages, setTotalPages] = useState(1);
    const [nextPage, setNextPage] = useState(null);
    const [prevPage, setPrevPage] = useState(null);

    const handlePageChange = (page) => {
        setCurrentPage(page);
    };

    return (
        <Container fluid="xxl" className="fade-in">
            <Container style={{ height: "10vh" }} />
            <Row>
                <Col>
                    <h1 className="p-3 pb-5">Projects</h1>
                </Col>
            </Row>
            <Row>
                <Stack style={{ justifyContent: "center" }}>
                    <Container>
                        <Post
                            onClick={() => window.open('/blog/view/#' + "ffd4337e-9411-466f-b91f-1ae8053a3dd4", '_self')}
                            title="Industrial Automation & Distributed Control Systems - Industrialist (Roblox) Simulation"
                            date={new Date().toISOString()}
                        />
                    </Container>
                </Stack>
                <div className="d-flex justify-content-center">
                    <Pages
                        currentPage={currentPage}
                        totalPages={totalPages}
                        nextPage={nextPage}
                        prevPage={prevPage}
                        onPageChange={handlePageChange}
                    />
                </div>
            </Row>
            <Container style={{ height: "10vh" }} />
        </Container>
    );
}

export default Projects;