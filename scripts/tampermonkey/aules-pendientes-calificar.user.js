// ==UserScript==
// @name         Aules - Insignia de tareas pendientes de calificar
// @namespace    https://dlopezcastellote.dev/informatica-eso-bat
// @version      1.0.0
// @description  Muestra una insignia en cada tarea de la página principal del curso de Aules indicando cuántos alumnos quedan por calificar de las tareas entregadas.
// @author       dlopez
// @match        https://aules.edu.gva.es/*/course/view.php*
// @match        https://aules.edu.gva.es/*/course/section.php*
// @icon         https://aules.edu.gva.es/favicon.ico
// @grant        none
// @run-at       document-idle
// ==/UserScript==

(function () {
    'use strict';

    const CONFIG = {
        maxConcurrentRequests: 3,
        requestDelayMs: 100,
        observerRootMargin: '400px 0px',
    };

    const STYLE_ID = 'aules-grading-badges-style';
    const queue = [];
    let activeRequests = 0;

    // Registro de actividades inicializadas: cmid -> { itemEl, assignUrl, gradingUrl, wrapEl, badgeEl, refreshBtn, state }
    const trackedActivities = new Map();
    // Tareas abiertas recientemente para refrescarlas al volver a la pestaña
    const recentlyOpened = new Set();

    function injectStyles() {
        if (document.getElementById(STYLE_ID)) return;

        const style = document.createElement('style');
        style.id = STYLE_ID;
        style.textContent = `
            .aules-grading-badge-wrap {
                display: inline-flex;
                align-items: center;
                gap: 5px;
                margin-top: 5px;
                position: relative;
                z-index: 2;
                align-self: flex-start;
                flex-wrap: wrap;
            }

            .aules-grading-badge {
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 2px 10px;
                border-radius: 999px;
                font-size: 0.78rem;
                font-weight: 600;
                line-height: 1.45;
                text-decoration: none !important;
                border: 1px solid transparent;
                transition: filter 0.15s ease, box-shadow 0.15s ease;
                cursor: pointer;
                white-space: nowrap;
            }

            .aules-grading-badge:hover {
                filter: brightness(0.96);
                box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
            }

            .aules-grading-badge__dot {
                width: 7px;
                height: 7px;
                border-radius: 50%;
                flex-shrink: 0;
                background: currentColor;
            }

            .aules-grading-badge--loading {
                background-color: #f1f3f5;
                color: #6c757d;
                border-color: #dee2e6;
                cursor: default;
            }

            .aules-grading-badge--loading .aules-grading-badge__dot {
                animation: aules-grading-pulse 1.1s ease-in-out infinite;
            }

            .aules-grading-badge--pending {
                background-color: #fef2f2;
                color: #b91c1c;
                border-color: #fca5a5;
            }

            .aules-grading-badge--pending .aules-grading-badge__dot {
                background-color: #dc2626;
            }

            .aules-grading-badge--done {
                background-color: #ecfdf5;
                color: #047857;
                border-color: #a7f3d0;
            }

            .aules-grading-badge--empty {
                background-color: #f8f9fa;
                color: #6c757d;
                border-color: #dee2e6;
                font-weight: 500;
            }

            .aules-grading-badge--error {
                background-color: #fff7ed;
                color: #9a3412;
                border-color: #fdba74;
            }

            .aules-grading-refresh {
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 22px;
                height: 22px;
                padding: 0;
                border-radius: 50%;
                border: 1px solid #dee2e6;
                background-color: #ffffff;
                color: #6c757d;
                font-size: 0.78rem;
                line-height: 1;
                cursor: pointer;
                opacity: 0.55;
                transition: opacity 0.15s ease, background-color 0.15s ease, color 0.15s ease;
            }

            .aules-grading-refresh:hover {
                opacity: 1;
                background-color: #f1f3f5;
                color: #212529;
            }

            .aules-grading-refresh:disabled {
                cursor: wait;
                opacity: 0.35;
            }

            @keyframes aules-grading-pulse {
                0%, 100% { opacity: 0.25; }
                50% { opacity: 1; }
            }
        `;
        document.head.appendChild(style);
    }

    function normalizeText(text) {
        return (text || '')
            .normalize('NFD')
            .replace(/[\u0300-\u036f]/g, '')
            .replace(/\s+/g, ' ')
            .trim()
            .toLowerCase();
    }

    function cleanLabelText(cell) {
        const clone = cell.cloneNode(true);
        clone.querySelectorAll('.accesshide, .visually-hidden, .sr-only, a.btn, button').forEach((el) => el.remove());
        return normalizeText(clone.textContent);
    }

    /**
     * Extrae los contadores de la tabla .gradingsummary de mod/assign/view.php.
     * Compatible con valenciano/catalán, castellano e inglés en Moodle 4.x / 5.x.
     */
    function parseGradingSummary(html) {
        const doc = new DOMParser().parseFromString(html, 'text/html');
        const summaryEl = doc.querySelector('.gradingsummary');
        if (!summaryEl) return null;

        const rows = summaryEl.querySelectorAll('table tr');
        if (!rows.length) return null;

        let participants = null;
        let isGroupSubmission = false;
        let drafts = null;
        let submitted = null;
        let needsGrading = null;
        let fallbackGradingCandidate = null;

        rows.forEach((row) => {
            const cells = row.querySelectorAll('th, td');
            if (cells.length < 2) return;

            const label = cleanLabelText(cells[0]);
            const rawValue = (cells[1].textContent || '').trim();
            if (!/^\d+$/.test(rawValue)) return;

            const value = parseInt(rawValue, 10);

            // 1. Pendientes de calificar (se comprueba primero para no confundir con "Trameses")
            const hasGradeWord = /(qualific|calific|grad)/.test(label);
            const hasPendingWord = /(pendent|pendient|necesit|need|\bpor\b|\bper\b|\bcal\b|s'han de|\bsin\b|\bsense\b)/.test(label);

            if (hasGradeWord && hasPendingWord) {
                needsGrading = value;
                return;
            }
            if (hasGradeWord && fallbackGradingCandidate === null) {
                fallbackGradingCandidate = value;
                return;
            }

            // 2. Borradores
            if (/(esborrany|borrador|draft)/.test(label)) {
                drafts = value;
                return;
            }

            // 3. Entregadas / Trameses
            if (/(trames|enviad|enviat|entregad|entregu|lliurad|lliurat|submitted)/.test(label)) {
                submitted = value;
                return;
            }

            // 4. Participantes o Grupos
            if (/participan/.test(label)) {
                participants = value;
                return;
            }
            if (/\b(grups|grupos|groups)\b/.test(label)) {
                participants = value;
                isGroupSubmission = true;
            }
        });

        if (needsGrading === null && fallbackGradingCandidate !== null) {
            needsGrading = fallbackGradingCandidate;
        }

        if (needsGrading === null && submitted === null) {
            return null;
        }

        return {
            participants,
            isGroupSubmission,
            drafts,
            submitted,
            needsGrading,
        };
    }

    function buildGradingUrl(assignUrl) {
        const url = new URL(assignUrl, window.location.origin);
        url.searchParams.set('action', 'grading');
        return url.toString();
    }

    function setBadgeContent(badgeEl, variant, text, title, href) {
        badgeEl.className = `aules-grading-badge aules-grading-badge--${variant}`;
        badgeEl.textContent = '';

        const dot = document.createElement('span');
        dot.className = 'aules-grading-badge__dot';
        dot.setAttribute('aria-hidden', 'true');

        const label = document.createElement('span');
        label.textContent = text;

        badgeEl.appendChild(dot);
        badgeEl.appendChild(label);

        if (title) {
            badgeEl.title = title;
        } else {
            badgeEl.removeAttribute('title');
        }

        if (href) {
            badgeEl.href = href;
        } else {
            badgeEl.removeAttribute('href');
        }
    }

    function formatSubmitted(count) {
        return `${count} ${count === 1 ? 'entregada' : 'entregadas'}`;
    }

    function renderSummary(record, summary) {
        const { badgeEl, wrapEl, refreshBtn, gradingUrl, assignUrl } = record;

        if (!summary) {
            // El usuario no tiene permisos de calificación en esta tarea (p. ej. rol estudiante)
            wrapEl.remove();
            return;
        }

        refreshBtn.disabled = false;
        refreshBtn.style.display = 'inline-flex';

        const { participants, isGroupSubmission, drafts, submitted, needsGrading } = summary;
        const unitLabel = isGroupSubmission ? 'Grupos' : 'Participantes';

        const tooltipParts = [];
        if (participants !== null) tooltipParts.push(`${unitLabel}: ${participants}`);
        if (submitted !== null) tooltipParts.push(`Entregadas: ${submitted}`);
        if (drafts !== null && drafts > 0) tooltipParts.push(`Borradores: ${drafts}`);
        if (needsGrading !== null) tooltipParts.push(`Pendientes de calificar: ${needsGrading}`);
        tooltipParts.push('Haz clic para abrir la tabla de calificaciones');
        const tooltip = tooltipParts.join(' · ');

        if (needsGrading !== null && needsGrading > 0) {
            const text = submitted !== null
                ? `${needsGrading} por calificar (de ${formatSubmitted(submitted)})`
                : `${needsGrading} por calificar`;
            setBadgeContent(badgeEl, 'pending', text, tooltip, gradingUrl);
        } else if (submitted !== null && submitted > 0) {
            const text = `Todo calificado (${formatSubmitted(submitted)})`;
            setBadgeContent(badgeEl, 'done', text, tooltip, gradingUrl);
        } else if (submitted === 0) {
            const text = participants !== null
                ? `Sin entregas (0/${participants})`
                : 'Sin entregas';
            setBadgeContent(badgeEl, 'empty', text, tooltip, assignUrl);
        } else {
            setBadgeContent(badgeEl, 'done', 'Todo calificado', tooltip, gradingUrl);
        }
    }

    function renderLoading(record) {
        record.refreshBtn.disabled = true;
        setBadgeContent(
            record.badgeEl,
            'loading',
            'Comprobando entregas...',
            'Consultando entregas pendientes de calificar en Aules',
            record.gradingUrl
        );
    }

    function renderError(record) {
        record.refreshBtn.disabled = false;
        record.refreshBtn.style.display = 'inline-flex';
        setBadgeContent(
            record.badgeEl,
            'error',
            'No se pudo comprobar (reintentar)',
            'Error al consultar la tarea. Haz clic para reintentar.',
            null
        );
    }

    async function fetchActivityStatus(record) {
        record.state = 'loading';
        renderLoading(record);

        try {
            const response = await fetch(record.assignUrl, {
                credentials: 'same-origin',
                cache: 'no-store',
                headers: {
                    Accept: 'text/html,application/xhtml+xml',
                },
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}`);
            }

            // Si la sesión expiró y redirigió al login, no mostrar error ruidoso
            if (response.url && response.url.includes('/login/')) {
                record.wrapEl.remove();
                record.state = 'done';
                return;
            }

            const html = await response.text();
            const summary = parseGradingSummary(html);
            record.state = 'done';
            renderSummary(record, summary);
        } catch (err) {
            console.warn('[Aules Grading Badges] Error al consultar tarea:', record.assignUrl, err);
            record.state = 'error';
            renderError(record);
        }
    }

    function enqueueFetch(record, prioritize = false) {
        if (record.state === 'queued' || record.state === 'loading') return;
        record.state = 'queued';
        renderLoading(record);

        if (prioritize) {
            queue.unshift(record);
        } else {
            queue.push(record);
        }
        processQueue();
    }

    function processQueue() {
        while (activeRequests < CONFIG.maxConcurrentRequests && queue.length > 0) {
            const record = queue.shift();
            if (!record || !document.contains(record.itemEl)) continue;

            activeRequests++;
            fetchActivityStatus(record).finally(() => {
                setTimeout(() => {
                    activeRequests--;
                    processQueue();
                }, CONFIG.requestDelayMs);
            });
        }
    }

    const visibilityObserver = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (!entry.isIntersecting) return;
                const cmid = entry.target.dataset.aulesGradingCmid;
                const record = trackedActivities.get(cmid);
                if (record && record.state === 'idle') {
                    visibilityObserver.unobserve(entry.target);
                    enqueueFetch(record);
                }
            });
        },
        {
            rootMargin: CONFIG.observerRootMargin,
        }
    );

    function initAssignmentItem(itemEl) {
        if (!itemEl || itemEl.dataset.aulesGradingInit === '1') return;

        const linkEl = itemEl.querySelector('a[href*="/mod/assign/view.php"]');
        if (!linkEl || !linkEl.href) return;

        let parsedUrl;
        try {
            parsedUrl = new URL(linkEl.href, window.location.origin);
        } catch {
            return;
        }
        if (parsedUrl.origin !== window.location.origin) return;

        const cmid = itemEl.dataset.id || parsedUrl.searchParams.get('id');
        if (!cmid) return;

        // Evitar duplicados si el nodo ya contiene la insignia
        if (itemEl.querySelector('.aules-grading-badge-wrap')) {
            itemEl.dataset.aulesGradingInit = '1';
            return;
        }

        const mountTarget =
            itemEl.querySelector('.activity-name-area') ||
            itemEl.querySelector('.activity-instance') ||
            itemEl.querySelector('.activity-grid') ||
            itemEl;

        itemEl.dataset.aulesGradingInit = '1';
        itemEl.dataset.aulesGradingCmid = cmid;

        const assignUrl = parsedUrl.toString();
        const gradingUrl = buildGradingUrl(assignUrl);

        const wrapEl = document.createElement('div');
        wrapEl.className = 'aules-grading-badge-wrap';

        const badgeEl = document.createElement('a');
        badgeEl.className = 'aules-grading-badge aules-grading-badge--loading';
        badgeEl.href = gradingUrl;

        const refreshBtn = document.createElement('button');
        refreshBtn.type = 'button';
        refreshBtn.className = 'aules-grading-refresh';
        refreshBtn.title = 'Actualizar estado de entregas';
        refreshBtn.setAttribute('aria-label', 'Actualizar estado de entregas');
        refreshBtn.textContent = '↻';
        refreshBtn.style.display = 'none';

        wrapEl.appendChild(badgeEl);
        wrapEl.appendChild(refreshBtn);
        mountTarget.appendChild(wrapEl);

        const record = {
            cmid,
            itemEl,
            assignUrl,
            gradingUrl,
            wrapEl,
            badgeEl,
            refreshBtn,
            state: 'idle',
        };

        badgeEl.addEventListener('click', (event) => {
            if (record.state === 'error') {
                event.preventDefault();
                enqueueFetch(record, true);
                return;
            }
            if (record.state === 'loading' || record.state === 'queued') {
                // Permitir abrir el enlace de calificación incluso si aún está cargando
                recentlyOpened.add(cmid);
                return;
            }
            recentlyOpened.add(cmid);
        });

        refreshBtn.addEventListener('click', (event) => {
            event.preventDefault();
            event.stopPropagation();
            enqueueFetch(record, true);
        });

        // También marcar como abierta si el docente entra por el enlace principal de la tarea
        linkEl.addEventListener('click', () => {
            recentlyOpened.add(cmid);
        });

        trackedActivities.set(cmid, record);
        setBadgeContent(
            badgeEl,
            'loading',
            'Pendiente de comprobar...',
            'Se comprobará al desplazarse hasta esta tarea',
            gradingUrl
        );

        visibilityObserver.observe(itemEl);
    }

    function scanAssignments(root = document) {
        const items = root.querySelectorAll('li.activity.assign.modtype_assign, li.modtype_assign');
        items.forEach(initAssignmentItem);
    }

    function refreshRecentlyOpened() {
        if (recentlyOpened.size === 0) return;
        const cmids = Array.from(recentlyOpened);
        recentlyOpened.clear();

        cmids.forEach((cmid) => {
            const record = trackedActivities.get(cmid);
            if (record && document.contains(record.itemEl)) {
                enqueueFetch(record, true);
            }
        });
    }

    function observeCourseMutations() {
        const target = document.querySelector('#region-main, .course-content') || document.body;
        const mutationObserver = new MutationObserver((mutations) => {
            for (const mutation of mutations) {
                for (const node of mutation.addedNodes) {
                    if (!(node instanceof HTMLElement)) continue;
                    if (node.matches('li.activity.assign.modtype_assign, li.modtype_assign')) {
                        initAssignmentItem(node);
                    } else if (node.querySelector) {
                        scanAssignments(node);
                    }
                }
            }
        });

        mutationObserver.observe(target, { childList: true, subtree: true });
    }

    function init() {
        injectStyles();
        scanAssignments();
        observeCourseMutations();

        // Refrescar automáticamente las tareas que el docente acaba de abrir al volver a esta pestaña o con "Atrás"
        document.addEventListener('visibilitychange', () => {
            if (document.visibilityState === 'visible') {
                refreshRecentlyOpened();
            }
        });

        window.addEventListener('pageshow', (event) => {
            if (event.persisted) {
                refreshRecentlyOpened();
            }
        });
    }

    init();
})();
