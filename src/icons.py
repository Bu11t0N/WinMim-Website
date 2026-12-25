"""Small inline icons, sized by the surrounding text."""
paths = {
    'download': 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
    'up': 'M5 19 18 6M6 6h12v12',
    'right': 'M4 12h16m-7-7 7 7-7 7',
    'prev': 'm15 5-7 7 7 7',
    'next': 'm9 5 7 7-7 7',
    'menu': 'M3 6h18M3 12h18M3 18h18',
    'close': 'M5 5l14 14m0-14L5 19',
    'expand': 'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5',
    'screen': 'M3 4h18v13H3zM12 17v3m-4 0h8',
    'world': 'M3 12h18M12 2.5a9.5 9.5 0 1 0 0 19 9.5 9.5 0 1 0 0-19M12 2.5c-5.3 4.7-5.3 14.3 0 19 5.3-4.7 5.3-14.3 0-19',
    'restore': 'M4 4v6h6M4 10a8.6 8.6 0 1 1 1.5 7',
    'info': 'M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20M12 11v5M12 7.5v.1'
}

def icon(key):
    if key == 'github':
        body = '<path fill="currentColor" stroke="none" d="M12 .7a11.6 11.6 0 0 0-3.66 22.61c.58.1.79-.25.79-.56v-2.17c-3.22.7-3.9-1.37-3.9-1.37-.52-1.34-1.29-1.7-1.29-1.7-1.06-.72.08-.71.08-.71 1.16.08 1.77 1.2 1.77 1.2 1.04 1.77 2.71 1.26 3.38.96.1-.75.4-1.26.74-1.55-2.57-.29-5.28-1.29-5.28-5.73 0-1.27.45-2.3 1.2-3.12-.12-.29-.52-1.47.12-3.07 0 0 .98-.31 3.19 1.19a11 11 0 0 1 5.81 0c2.22-1.5 3.19-1.19 3.19-1.19.64 1.6.24 2.78.12 3.07.74.82 1.19 1.85 1.19 3.12 0 4.45-2.71 5.43-5.3 5.72.42.36.79 1.07.79 2.16v3.19c0 .31.21.67.8.56A11.6 11.6 0 0 0 12 .7Z"/>'
    else:
        body = f'<path d="{paths[key]}"/>'
    return f'<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
