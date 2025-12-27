// Disable autocomplete popups everywhere
document.querySelectorAll("input").forEach(inp => {
    inp.setAttribute("autocomplete", "off");
});
