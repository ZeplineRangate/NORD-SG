const controls = document.querySelectorAll('main button, .actions a, .action, #database a')
for (const control of controls) {
    if (control.closest('.delete')) continue

    control.addEventListener('pointerleave', event => {
        const rect = control.getBoundingClientRect()
        const right = event.clientX >= rect.left + rect.width / 2
        control.style.setProperty('--wash-exit', right ? '100%' : '-100%')
    })

    // Return the hidden fill to the left without sweeping back across the button.
    control.addEventListener('transitionend', event => {
        if (event.pseudoElement !== '::before' || control.matches(':hover, :focus-visible')) return
        control.classList.add('wash-reset')
        control.style.removeProperty('--wash-exit')
        getComputedStyle(control, '::before').transform
        control.classList.remove('wash-reset')
    })
}
