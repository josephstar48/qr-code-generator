const QRCode = require('qrcode');
const { createCanvas, loadImage } = require('canvas');
const fs = require('fs');
const path = require('path');

const url = 'https://allstallc.com/';
const canvasSize = 400;
const logoPath = path.join(__dirname, 'logo.png'); // Make sure this file exists

async function generateQRCodeWithLogoAndText() {
    try {
        // Generate QR code as buffer (cast QRCode to any to avoid IDE warnings)
        const qrBuffer = await (QRCode).toBuffer(url, { width: canvasSize, margin: 2 });

        // Create canvas (extra space for bottom text)
        const canvas = createCanvas(canvasSize, canvasSize + 50);
        const ctx = canvas.getContext('2d');

        // Draw QR code
        const qrImage = await loadImage(qrBuffer);
        ctx.drawImage(qrImage, 0, 0, canvasSize, canvasSize);

        // Draw logo in the center
        const logo = await loadImage(logoPath);
        const logoSize = canvasSize * 0.2; // 20% of QR code size
        const logoX = (canvasSize - logoSize) / 2;
        const logoY = (canvasSize - logoSize) / 2;
        ctx.drawImage(logo, logoX, logoY, logoSize, logoSize);

        // Add "Scan Me" text over the logo
        ctx.fillStyle = '#FF0000';
        ctx.font = 'bold 18px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText('Scan Me', canvasSize / 2, canvasSize / 2);

        // Add bottom text ("ALL STAR LLC")
        ctx.fillStyle = '#000000';
        ctx.font = 'bold 20px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillText('ALL STAR LLC', canvasSize / 2, canvasSize + 5);

        // Save as PNG
        const buffer = canvas.toBuffer('image/png');
        fs.writeFileSync('allstar_qr.png', buffer);
        console.log('QR code generated successfully! Check allstar_qr.png');
    } catch (err) {
        console.error('Error generating QR code:', err);
    }
}

// Run the async function properly
generateQRCodeWithLogoAndText();
