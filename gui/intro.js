{
    const intro = document.getElementById("intro");
    const boot = "> booting PROTOCOL HAIL MARY\n> attempts permitted: 4\n> do not look away";
    let i = 0;

    const typing = setInterval(() => {
        document.getElementById("intro-text").textContent = boot.slice(0, ++i);
        if (i === boot.length) clearInterval(typing);
    }, 40);

    const enter = () => {
        document.getElementById("bg-audio")?.play();
        intro.remove();
    };

    intro.addEventListener("click", enter);
    document.addEventListener("keydown", enter, { once: true });
}