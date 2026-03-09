const app = document.getElementById('app');
const text = document.getElementById('text');
const subtext = document.getElementById('subtext');

app.addEventListener('click', () => {
    text.style.opacity = '0';
    setTimeout(() => {
        text.innerText = '真正的 brilliance，往往在安静中独自盛放。';
        text.style.opacity = '1';
        subtext.style.opacity = '1';
    }, 1000);
});