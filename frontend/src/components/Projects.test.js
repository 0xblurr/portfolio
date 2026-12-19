import { render, screen, waitFor, within } from "@testing-library/react";
import Projects from "./Projects";

afterEach(() => {
    jest.restoreAllMocks();
});

test("shows article 002's database creation date", async () => {
    const createdAt = "2026-12-19T17:25:20.256794Z";
    global.fetch = jest.fn().mockResolvedValue({
        ok: true,
        json: async () => ({ created_at: createdAt, updated_at: "2026-12-20T17:25:20Z" }),
    });

    const { container, rerender } = render(<Projects />);
    const cards = container.querySelectorAll(".post-preview");
    expect(cards).toHaveLength(2);
    expect(within(cards[1]).queryByText(/Invalid Date/)).not.toBeInTheDocument();
    expect(await within(cards[1]).findByText(new Date(createdAt).toLocaleDateString())).toBeInTheDocument();
    expect(global.fetch).toHaveBeenCalledWith(
        "/blog/api/posts/201bf3b0-3f5c-4742-8afc-e75f9d97c3d1/",
        expect.objectContaining({ signal: expect.any(AbortSignal) })
    );
    rerender(<Projects />);
    expect(global.fetch).toHaveBeenCalledTimes(1);
});

test("keeps article 002 visible without a date if the API request fails", async () => {
    global.fetch = jest.fn().mockResolvedValue({ ok: false, status: 404 });
    const logError = jest.spyOn(console, "error").mockImplementation(() => {});

    const { container } = render(<Projects />);
    await waitFor(() => expect(logError).toHaveBeenCalled());
    const cards = container.querySelectorAll(".post-preview");
    expect(cards).toHaveLength(2);
    expect(cards[1].querySelector(".post-date")).toBeNull();
    expect(screen.queryByText("Invalid Date")).not.toBeInTheDocument();
});
