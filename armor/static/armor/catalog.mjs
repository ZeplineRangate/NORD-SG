const pager = document.querySelector('.pager')
const size = pager.querySelector('select')
const records = document.querySelectorAll('[data-record]')
const buttons = pager.querySelectorAll('[data-step]')
const results = pager.querySelector('output')

function renderPage() {
    const params = new URLSearchParams(location.search)
    const limit = params.get('per_page')
    size.value = [...size.options].some(option => option.value === limit) ? limit : '10'
    const perPage = Number(size.value)
    const pages = Math.max(1, Math.ceil(records.length / perPage))
    const requested = Number(params.get('page'))
    const page = Number.isInteger(requested) ? Math.max(1, Math.min(requested, pages)) : 1
    const start = (page - 1) * perPage
    const end = Math.min(start + perPage, records.length)

    records.forEach((record, index) => {
        record.hidden = index < start || index >= end
    })
    results.value = records.length ? `${start + 1}–${end} of ${records.length}` : '0 results'
    for (const button of buttons) {
        const target = page + Number(button.dataset.step)
        button.disabled = target < 1 || target > pages
        button.onclick = () => navigate(target)
    }
    pager.hidden = false
}

function navigate(page) {
    const url = new URL(location.href)
    url.searchParams.set('per_page', size.value)
    if (page === 1) url.searchParams.delete('page')
    else url.searchParams.set('page', page)
    url.hash = ''
    history.pushState(null, '', url)
    renderPage()
}

size.addEventListener('change', () => navigate(1))
window.addEventListener('popstate', renderPage)
renderPage()
