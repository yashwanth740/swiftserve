// SwiftServe main frontend bootstrap
// Ensures Socket.IO client connects and basic UI hooks exist

(function () {
  // Connection status indicator (optional)
  const statusEl = document.createElement('div');
  statusEl.style.position = 'fixed';
  statusEl.style.bottom = '12px';
  statusEl.style.right = '12px';
  statusEl.style.padding = '6px 10px';
  statusEl.style.borderRadius = '6px';
  statusEl.style.fontSize = '12px';
  statusEl.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)';
  statusEl.style.background = '#eef2ff';
  statusEl.style.color = '#1f2937';
  statusEl.style.zIndex = '9999';
  statusEl.textContent = 'Connecting…';
  document.body.appendChild(statusEl);

  try {
    const socket = window.io ? window.io() : null;
    if (!socket) {
      statusEl.textContent = 'Socket client not loaded';
      statusEl.style.background = '#fef3c7';
      statusEl.style.color = '#7a3e00';
      return;
    }

    socket.on('connect', () => {
      statusEl.textContent = 'Connected';
      statusEl.style.background = '#d1fae5';
      statusEl.style.color = '#064e3b';
      console.log('[SwiftServe] Socket connected:', socket.id);
    });

    socket.on('disconnect', (reason) => {
      statusEl.textContent = `Disconnected: ${reason}`;
      statusEl.style.background = '#fee2e2';
      statusEl.style.color = '#7f1d1d';
      console.warn('[SwiftServe] Socket disconnected:', reason);
    });

    // Expose for other scripts
    window.swiftserve = window.swiftserve || {};
    window.swiftserve.socket = socket;
  } catch (err) {
    statusEl.textContent = 'Socket error';
    statusEl.style.background = '#fee2e2';
    statusEl.style.color = '#7f1d1d';
    console.error('[SwiftServe] Error initializing main.js:', err);
  }
})();