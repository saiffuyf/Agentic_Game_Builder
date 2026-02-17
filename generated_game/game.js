const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const player = {
    x: canvas.width / 2,
    y: canvas.height / 2,
    width: 20,
    height: 20,
    health: 100,
    score: 0
};

const zombies = [];
const zombieCount = 30;
const zombieSpeed = 1;
const bulletSpeed = 5;
const bullets = [];
let keys = {};

function initZombies() {
    for (let i = 0; i < zombieCount; i++) {
        zombies.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            width: 20,
            height: 20
        });
    }
}

function update() {
    // Player movement
    if (keys['w'] && player.y > 0) player.y -= 2;
    if (keys['s'] && player.y < canvas.height - player.height) player.y += 2;
    if (keys['a'] && player.x > 0) player.x -= 2;
    if (keys['d'] && player.x < canvas.width - player.width) player.x += 2;

    // Zombie AI
    zombies.forEach((zombie, index) => {
        if (zombie.x < player.x) zombie.x += zombieSpeed;
        if (zombie.x > player.x) zombie.x -= zombieSpeed;
        if (zombie.y < player.y) zombie.y += zombieSpeed;
        if (zombie.y > player.y) zombie.y -= zombieSpeed;

        // Check collision with player
        if (zombie.x < player.x + player.width &&
            zombie.x + zombie.width > player.x &&
            zombie.y < player.y + player.height &&
            zombie.y + zombie.height > player.y) {
            player.health -= 1;
            if (player.health <= 0) {
                alert('Game Over! You were caught by a zombie.');
                document.location.reload();
            }
        }
    });

    // Shooting bullets
    if (Math.random() < 0.1) {
        bullets.push({
            x: player.x + player.width / 2,
            y: player.y,
            width: 5,
            height: 5
        });
    }

    // Update bullets
    bullets.forEach((bullet, bulletIndex) => {
        bullet.y -= bulletSpeed;
        zombies.forEach((zombie, zombieIndex) => {
            if (bullet.x < zombie.x + zombie.width &&
                bullet.x + bullet.width > zombie.x &&
                bullet.y < zombie.y + zombie.height &&
                bullet.y + bullet.height > zombie.y) {
                zombies.splice(zombieIndex, 1);
                bullets.splice(bulletIndex, 1);
                player.score++;
                if (player.score >= 30) {
                    alert('You win! You defeated 30 zombies!');
                    document.location.reload();
                }
            }
        });
    });
}

function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw player
    ctx.fillStyle = 'green';
    ctx.fillRect(player.x, player.y, player.width, player.height);

    // Draw zombies
    ctx.fillStyle = 'red';
    zombies.forEach(zombie => {
        ctx.fillRect(zombie.x, zombie.y, zombie.width, zombie.height);
    });

    // Draw bullets
    ctx.fillStyle = 'yellow';
    bullets.forEach(bullet => {
        ctx.fillRect(bullet.x, bullet.y, bullet.width, bullet.height);
    });

    // Draw score and health
    ctx.fillStyle = 'white';
    ctx.fillText('Score: ' + player.score, 10, 20);
    ctx.fillText('Health: ' + player.health, 10, 40);
}

function gameLoop() {
    update();
    draw();
    requestAnimationFrame(gameLoop);
}

window.addEventListener('keydown', (e) => {
    keys[e.key.toLowerCase()] = true;
});

window.addEventListener('keyup', (e) => {
    keys[e.key.toLowerCase()] = false;
});

initZombies();
gameLoop();