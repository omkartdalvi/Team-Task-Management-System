// Small client-side helper: confirm before completing/reopening tasks.
document.querySelectorAll('.actions a').forEach(function(link) {
  if (link.textContent.trim() === 'Complete') {
    link.addEventListener('click', function(event) {
      if (!confirm('Mark this task as completed?')) event.preventDefault();
    });
  }
});
