const barre = document.querySelector(".barre-site");
if (barre) {
    const boutonMenu = barre.querySelector(".menu-bascule");
    const navigation = barre.querySelector("#navigation-principale");
    if (boutonMenu && navigation) {
        const menuOuvert = () => boutonMenu.getAttribute("aria-expanded") === "true";
        const ouvrirMenu = ouvert => boutonMenu.setAttribute("aria-expanded", String(ouvert));

        boutonMenu.hidden = false;
        boutonMenu.addEventListener("click", () => ouvrirMenu(!menuOuvert()));
        navigation.addEventListener("click", evenement => {
            if (evenement.target.closest("a") && !evenement.ctrlKey && !evenement.metaKey
                && !evenement.shiftKey && !evenement.altKey) {
                ouvrirMenu(false);
            }
        });
        barre.addEventListener("focusout", evenement => {
            if (menuOuvert() && !barre.contains(evenement.relatedTarget)) {
                ouvrirMenu(false);
            }
        });
        barre.addEventListener("keydown", evenement => {
            if (evenement.key === "Escape" && menuOuvert() && boutonMenu.getClientRects().length) {
                evenement.preventDefault();
                ouvrirMenu(false);
                boutonMenu.focus();
            }
        });
    }

    const ajusterMarge = () => {
        document.documentElement.style.setProperty("--hauteur-menu", `${barre.offsetHeight}px`);
    };
    ajusterMarge();
    if ("ResizeObserver" in window) {
        new ResizeObserver(ajusterMarge).observe(barre);
    }
}

function ouvrirProposition(ancre) {
    if (!ancre.startsWith("#proposition-")) return;
    const panneau = document.getElementById(ancre.slice(1));
    if (panneau instanceof HTMLDetailsElement) panneau.open = true;
}

ouvrirProposition(window.location.hash);
window.addEventListener("hashchange", () => ouvrirProposition(window.location.hash));
document.querySelectorAll('a[href^="#proposition-"]').forEach(lien => {
    lien.addEventListener("click", () => ouvrirProposition(lien.hash));
});

if (window.matchMedia("(prefers-reduced-motion: no-preference)").matches && "IntersectionObserver" in window) {
    const apparition = new IntersectionObserver((entrees, observateur) => {
        for (const entree of entrees) {
            if (!entree.isIntersecting) continue;
            entree.target.classList.add("photo-apparue");
            observateur.unobserve(entree.target);
        }
    }, { threshold: 0.2 });
    document.querySelectorAll("[data-apparition]").forEach(photo => apparition.observe(photo));
}
