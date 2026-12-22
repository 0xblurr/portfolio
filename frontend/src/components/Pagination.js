import Pagination from 'react-bootstrap/Pagination';
import { Container, Stack } from "react-bootstrap";

const Pages = ({ currentPage, totalPages, nextPage, prevPage, onPageChange }) => {
    return (
        <Pagination className="custom-pagination" data-bs-theme="dark">
            <Pagination.First onClick={() => onPageChange(1)} disabled={currentPage === 1} />
            <Pagination.Prev onClick={() => onPageChange(currentPage - 1)} disabled={!prevPage} />
            {[...Array(totalPages)].map((_, index) => (
                <Pagination.Item key={index + 1} active={index + 1 === currentPage} onClick={() => onPageChange(index + 1)}>
                    {index + 1}
                </Pagination.Item>
            ))}
            <Pagination.Next onClick={() => onPageChange(currentPage + 1)} disabled={!nextPage} />
            <Pagination.Last onClick={() => onPageChange(totalPages)} disabled={currentPage === totalPages} />
        </Pagination>
    );
}

export default Pages;

export const Post = ({ title, date, onClick, type }) => {
    return (
        <>
            <Container fluid="xxl" className="my-2 post-preview" style={{ cursor: "pointer" }} onClick={onClick}>
                <Stack direction="horizontal" className="justify-content-between">
                <Stack gap={3} className="justify-content-evenly">
                    <div style={{ width: "100%" }}>
                        <h5 className="post-title">{title}</h5>
                        {date && <h5 className="post-date">{new Date(date).toLocaleDateString()}</h5>}
                    </div>
                </Stack>
                {type && <div className="aux-border-btn">{type}</div>}
                </Stack>
                <hr />
            </Container>
        </>
    )
}