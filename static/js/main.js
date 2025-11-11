document.addEventListener("DOMContentLoaded", function() {
    const form = document.getElementById("urlForm");
    const urlInput = document.getElementById("urlInput");
    const errorMessage = document.getElementById("errorMessage");

    form.addEventListener("submit", function(event) {
        const url = urlInput.value.trim();
        if (!isValidUrl(url)) {
            event.preventDefault();
            errorMessage.textContent = "Por favor, ingresa una URL válida.";
        } else {
            errorMessage.textContent = "";
        }
    });

    function isValidUrl(string) {
        const res = string.match(/(https?:\/\/[^\s]+)/g);
        return (res !== null);
    }
});