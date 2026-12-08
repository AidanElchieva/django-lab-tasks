document.addEventListener("DOMContentLoaded", function () {
    console.log("Veb sayt uğurla yükləndi!");

    const heading = document.querySelector("header h1");

    if (heading) {
        heading.addEventListener("click", function () {
            alert("Veb saytımıza xoş gəlmisiniz!");
        });
    }
});