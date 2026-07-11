document.addEventListener("DOMContentLoaded", function () {
  const headers = document.querySelectorAll(".module-header");

  headers.forEach(function (header) {
    header.addEventListener("click", function () {
      const children = header.nextElementSibling;

      if (children && children.classList.contains("module-children")) {
        children.classList.toggle("open");
        header.classList.toggle("open");
      }
    });
  });

  const search = document.getElementById("menuFilter");

  if (search) {
    search.addEventListener("input", function () {
      const q = search.value.toLowerCase();

      document.querySelectorAll(".sidebar-module").forEach(function (module) {
        const text = module.textContent.toLowerCase();
        module.style.display = text.includes(q) ? "" : "none";
      });
    });
  }

  const sidebar = document.getElementById("sidebar");
  const overlay = document.getElementById("sidebarOverlay");
  const openBtn = document.getElementById("sidebarToggle");
  const closeBtn = document.getElementById("sidebarClose");

  if (openBtn) {
    openBtn.addEventListener("click", function () {
      sidebar.classList.add("open");
      overlay.classList.add("active");
    });
  }

  if (closeBtn) {
    closeBtn.addEventListener("click", function () {
      sidebar.classList.remove("open");
      overlay.classList.remove("active");
    });
  }

  if (overlay) {
    overlay.addEventListener("click", function () {
      sidebar.classList.remove("open");
      overlay.classList.remove("active");
    });
  }
});