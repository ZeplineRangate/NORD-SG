const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)')

for (const row of document.querySelectorAll('tbody tr, article[data-record]')) {
    let wave
    row.addEventListener('pointerenter', event => {
        if (event.pointerType === 'touch' || reducedMotion.matches || !CSS.registerProperty) return

        // Align the wave across sticky cells or the card and its image backdrop.
        const surfaces = row.cells ?? [row, ...row.querySelectorAll('.visual')]
        const bounds = Array.from(surfaces, surface => surface.getBoundingClientRect())
        let radius = 0
        for (const [index, rect] of bounds.entries()) {
            const x = event.clientX - rect.left
            const y = event.clientY - rect.top
            const style = surfaces[index].style
            style.setProperty('--row-x', x + 'px')
            style.setProperty('--row-y', y + 'px')
            radius = Math.max(radius, Math.hypot(Math.max(x, rect.width - x), Math.max(y, rect.height - y)))
        }
        row.classList.add('row-wave')
        wave = row.animate({'--row-radius': ['0px', radius + 'px']},
            {duration: 460, easing: 'ease-out', fill: 'forwards'})
    })
    row.addEventListener('pointerleave', () => {
        wave?.cancel()
        row.classList.remove('row-wave')
    })
}
