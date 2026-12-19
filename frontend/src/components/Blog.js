import React, { useState, useEffect } from "react";
import { Container, Row, Stack, Col } from "react-bootstrap";
import Pages, { Post } from "./Pagination";
import ParticleBackground from "./particlesjs";

import ReactGA from 'react-ga';


const Blog = () => {
    const [posts, setPosts] = useState([]);
    const [currentPage, setCurrentPage] = useState(1);
    const [totalPages, setTotalPages] = useState(1);
    const [nextPage, setNextPage] = useState(null);
    const [prevPage, setPrevPage] = useState(null);
    const [loading, setLoading] = useState(true);

    const fetchPosts = async (page = 1) => {
        try {
            const response = await fetch(`/blog/api/posts/?page=${page}`);
            const data = await response.json();
            setLoading(false);
            setPosts(data.results);
            setTotalPages(Math.ceil(data.count / 5));
            setNextPage(data.next);
            setPrevPage(data.previous);
            setCurrentPage(page);
        } catch (error) {
            console.error('Error fetching blog posts:', error);
        }
    };

    useEffect(() => {
        fetchPosts();
        ReactGA.pageview(window.location.pathname + window.location.search);
    }, []);

    const handlePageChange = (page) => {
        fetchPosts(page);
    };

    return (
        <>
            <Container fluid="xxl" className="fade-in" style={{ position: "relative", zIndex: 1 }}>
                <Container style={{ height: "10vh" }} />
                <Row>
                    <Col>
                        <h1 className="p-3 pb-5">Blog</h1>
                    </Col>
                </Row>
                <Row>
                    <Stack style={{ justifyContent: "center"}}>
                        { !loading && posts.map(post => (
                            <Post
                                onClick={() => window.open('/blog/view/' + post.uuid, '_self')}
                                title={post.title}
                                date={post.created_at}
                                on
                            />
                        )) }
                        { loading && <div className="loader fade-in my-5" style={{float: "right"}} /> }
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
            <ParticleBackground />
        </>
    )
}

export default Blog;