import React, { useState, useEffect } from "react";
import { Container, Stack, Row, Col } from "react-bootstrap";
import Pages, { Post} from "./Pagination";


function Projects() {
    const [currentPage, setCurrentPage] = useState(1);
    const [totalPages, setTotalPages] = useState(1);
    const [nextPage, setNextPage] = useState(null);
    const [prevPage, setPrevPage] = useState(null);

    useEffect(() => {
        setTotalPages(1)
        setNextPage(null);
        setPrevPage(null);
    }, []);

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
                            onClick={() => window.open('/blog/view/#c2e5c04b-dd11-46df-947a-00ba32ccaecd', '_self')}
                            title="Industrial Automation & Distributed Control Systems - Industrialist (Roblox) Simulation"
                            date={new Date().toISOString()}
                        />
                        <Post
                            onClick={() => window.open('/blog/view/#201bf3b0-3f5c-4742-8afc-e75f9d97c3d1', '_self')}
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