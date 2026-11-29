document.documentElement.classList.add('js');

const revealItems = document.querySelectorAll('[data-reveal]');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (reduceMotion || !('IntersectionObserver' in window)) {
    revealItems.forEach((item) => item.classList.add('is-visible'));
} else {
    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.12, rootMargin: '0px 0px -36px 0px' });

    revealItems.forEach((item) => {
        const delay = Number(item.dataset.revealDelay);
        if (Number.isFinite(delay) && delay > 0) {
            item.style.setProperty('--reveal-delay', `${delay}ms`);
        }
        revealObserver.observe(item);
    });
}

const typingElement = document.querySelector('#typing-text');

if (typingElement) {
    const phrases = JSON.parse(typingElement.dataset.phrases);

    if (reduceMotion) {
        typingElement.textContent = phrases[0];
    } else {
        let phraseIndex = 0;
        let characterIndex = 0;

        const typeNextCharacter = () => {
            const phrase = phrases[phraseIndex];

            if (characterIndex <= phrase.length) {
                typingElement.textContent = phrase.slice(0, characterIndex);
                characterIndex += 1;
                window.setTimeout(typeNextCharacter, 82);
            } else {
                window.setTimeout(deleteNextCharacter, 1450);
            }
        };

        const deleteNextCharacter = () => {
            const phrase = phrases[phraseIndex];

            if (characterIndex >= 0) {
                typingElement.textContent = phrase.slice(0, characterIndex);
                characterIndex -= 1;
                window.setTimeout(deleteNextCharacter, 34);
            } else {
                phraseIndex = (phraseIndex + 1) % phrases.length;
                window.setTimeout(typeNextCharacter, 220);
            }
        };

        window.setTimeout(typeNextCharacter, 500);
    }
}
