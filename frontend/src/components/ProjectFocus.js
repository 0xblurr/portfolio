import React from "react";
import { Container, Stack } from "react-bootstrap";
import ParticleBackground from "./particlesjs";
import Pages from "./Pagination";

const JournalEntry = ({ title, blurb, onClick, isLastEntry }) => {
    let useBorder = true;
    if (isLastEntry) {
        useBorder = false;
    }

    return (
        <>
            <Stack className="justify-content-evenly mt-2" onClick={onClick} style={{ cursor: "pointer", borderBottom: useBorder ? "1px solid rgba(255,255,255,.1)" : "none" }}>
                <Stack direction="horizontal" gap={2} className="justify-content-center">
                    <Stack direction="vertical">
                        <p onMouseEnter={(e) => e.currentTarget.style.color = "#91B7D9"} onMouseLeave={(e) => e.currentTarget.style.color = "white"} style={{ fontWeight: "bold", fontSize: "1rem", transition: "0.2s ease-in-out" }}>{title}</p>
                        <p className="pb-2" style={{ fontWeight: "lighter", fontSize: "0.8rem", color: "rgba(255,255,255,.7)" }}>{blurb}</p>
                    </Stack>
                    <div className="external-link" onMouseEnter={(e) => e.currentTarget.style.scale = "1.3"} onMouseLeave={(e) => e.currentTarget.style.scale = "1"} style={{ transition: "0.1s ease-in-out" }}>
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="rgba(255,255,255,1)" className="bi bi-box-arrow-up-right" viewBox="0 0 16 16">
                            <path fillRule="evenodd" d="M8.636 3.5a.5.5 0 0 0-.5-.5H1.5A1.5 1.5 0 0 0 0 4.5v10A1.5 1.5 0 0 0 1.5 16h10a1.5 1.5 0 0 0 1.5-1.5V7.864a.5.5 0 0 0-1 0V14.5a.5.5 0 0 1-.5.5h-10a.5.5 0 0 1-.5-.5v-10a.5.5 0 0 1 .5-.5h6.636a.5.5 0 0 0 .5-.5" />
                            <path fillRule="evenodd" d="M16 .5a.5.5 0 0 0-.5-.5h-5a.5.5 0 0 0 0 1h3.793L6.146 9.146a.5.5 0 1 0 .708.708L15 1.707V5.5a.5.5 0 0 0 1 0z" />
                        </svg>
                    </div>

                </Stack>

            </Stack>
        </>
    )
}

function ProjectFocus() {
    
    const [loading, setLoading] = React.useState(true);
    const [blogEntries, setBlogEntries] = React.useState([]);
    const [currentPage, setCurrentPage] = React.useState(1);
    const [totalPages, setTotalPages] = React.useState(1);
    const [nextPage, setNextPage] = React.useState(null);
    const [prevPage, setPrevPage] = React.useState(null);

    

    const fetchContent = React.useCallback(async (page = 1) => {
        try {
            setLoading(true);
            const response = await fetch(`/blog/api/posts/?type=Project&project=Industrialist&page=${page}`);
            if (!response.ok) {
                throw new Error(`Unable to fetch project: ${response.status}`);
            }

            const data = await response.json();
            setBlogEntries(data.results || []);
            setTotalPages(Math.ceil(data.count / 5));
            setNextPage(data.next);
            setPrevPage(data.previous);
            setCurrentPage(page);
        } catch (error) {
            console.error('Error fetching blog content:', error);
        } finally {
            setLoading(false);
        }
    }, []);

    React.useEffect(() => {
        fetchContent(currentPage);
    }, [fetchContent, currentPage]);

    const handlePageChange = (page) => {
        fetchContent(page);
    };

    return (
        <>
            <Container className="fade-in project-section" style={{ position: "relative", zIndex: 1 }}>
                <Container style={{ height: "5vh" }} />
                    <div className="aux-border p-3">
                        <p
                            className="p-3 pb-0 text-break"
                            style={{ fontWeight: "bold", fontSize: "1.8rem" }}
                        >
                            {decodeURI(window.location.search.replace("?title=", ""))}
                        </p>
                        <p
                            style={{ fontWeight: "lighter", fontSize: "0.9rem", color: "#91B7D9" }}
                            className="px-3"
                        >
                            Active development · December 2026 - Present
                        </p>
                        <div className="d-flex justify-content-center">
                            <img src="https://images.zheidemann.dev/002/Industrialist%20Thumbnail.jpg" alt="Industrialist Thumbnail" className="img-fluid" />
                        </div>
                        <p className="mt-3" style={{ fontWeight: "bold", fontSize: "1.1rem" }}>Overview</p>
                        <p>A simulated industrial world exploring modular infrastructure, distributed control systems, autonomous resource management, and electrical distribution.</p>
                        <p className="mt-3" style={{ fontWeight: "bold", fontSize: "1.1rem" }}>Technical Areas</p>
                        <Stack direction="horizontal" gap={2} className="my-3 flex-wrap">
                            <button className="badge-secondary">Digital Logic</button>
                            <button className="badge-secondary">Control Systems</button>
                            <button className="badge-secondary">Industrial Automation</button>
                            <button className="badge-secondary">Networking</button>
                            <button className="badge-secondary">Systems Architecture</button>
                        </Stack>
                        <Container className="p-2" style={{ borderBottom: "1px solid rgba(255,255,255,.1)" }} />
                        <Stack className="mt-5">
                            <p className="" style={{ fontWeight: "bold", fontSize: "1.1rem" }}>Technical Journal</p>
                            {!loading && blogEntries.map((entry, index) => (
                                <JournalEntry
                                    key={index}
                                    title={entry.title}
                                    blurb={entry.excerpt}
                                    isLastEntry={index === blogEntries.length - 1}
                                    onClick={() => window.location.href = "/blog/view/" + entry.uuid}
                                />
                            ))}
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
                    </div>
                <Container style={{ height: "10vh" }} />
            </Container>
            <ParticleBackground />
        </>
    );
}

export default ProjectFocus;