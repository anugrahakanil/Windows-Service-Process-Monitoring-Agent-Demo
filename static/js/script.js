// ==============================
// Search Running Processes
// ==============================

function searchProcess() {

    let input = document.getElementById("searchInput");
    let filter = input.value.toLowerCase();

    let table = document.querySelector("table");
    let rows = table.getElementsByTagName("tr");

    for (let i = 1; i < rows.length; i++) {

        let firstColumn = rows[i].getElementsByTagName("td")[0];

        if (firstColumn) {

            let text = firstColumn.textContent || firstColumn.innerText;

            if (text.toLowerCase().includes(filter)) {
                rows[i].style.display = "";
            } else {
                rows[i].style.display = "none";
            }
        }
    }
}


// ==============================
// Save Scroll Position
// ==============================

window.addEventListener("beforeunload", function () {

    sessionStorage.setItem(
        "scrollPosition",
        document.querySelector(".main").scrollTop
    );

});


// ==============================
// Restore Scroll Position
// ==============================

window.addEventListener("load", function () {

    const main = document.querySelector(".main");

    const scroll = sessionStorage.getItem("scrollPosition");

    if (scroll) {

        main.scrollTop = scroll;

    }

});


// ==============================
// Auto Refresh Every 10 Seconds
// (Keeps Scroll Position)
// ==============================

setInterval(function () {

    sessionStorage.setItem(
        "scrollPosition",
        document.querySelector(".main").scrollTop
    );

    location.reload();

},15000);