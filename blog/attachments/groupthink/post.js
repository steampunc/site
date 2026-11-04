if (!document.querySelector('meta[name="viewport"]')) {
    const viewport = document.createElement('meta');
    viewport.name = 'viewport';
    viewport.content = 'width=device-width, initial-scale=1';
    document.head.append(viewport);
}

window.addEventListener('message', event => {
    const height = event.data?.chartHeight;
    if (!Number.isFinite(height) || height <= 0) return;
    for (const frame of document.querySelectorAll('.plot iframe')) {
        if (event.source === frame.contentWindow) frame.style.height = height + 'px';
    }
});
