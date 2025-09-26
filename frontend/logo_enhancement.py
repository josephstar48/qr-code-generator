from PIL import Image, ImageChops, ImageFilter

# Open image with transparency
img = Image.open("input_imageTwo.png").convert("RGBA")

# Extract alpha channel
mask = img.getchannel("A")

# Create thicker outline (for embroidery)
expanded = mask.filter(ImageFilter.MaxFilter(9))
outline_mask = ImageChops.subtract(expanded, mask)
outline_mask = outline_mask.filter(ImageFilter.GaussianBlur(1))

# Create gold outline image
gold_outline = Image.new("RGBA", img.size, (255, 215, 0, 255))
gold_outline.putalpha(outline_mask)

# Remove original black outline
artwork_no_black = Image.new("RGBA", img.size, (0, 0, 0, 0))
artwork_no_black.paste(img, mask=mask)
data = artwork_no_black.getdata()
new_data = []
for item in data:
    r, g, b, a = item
    if r < 50 and g < 50 and b < 50 and a > 0:
        new_data.append((255, 215, 0, a))
    else:
        new_data.append(item)
artwork_no_black.putdata(new_data)

# Composite gold outline + artwork
final_img = Image.alpha_composite(gold_outline, artwork_no_black)

# Resize canvas for print: 4.5 x 2.25 inches at 300 DPI
dpi = 300
canvas_width = int(4.5 * dpi)
canvas_height = int(2.25 * dpi)

# Calculate a margin to prevent cropping (bleed)
bleed = 20  # pixels for outline margin
canvas = Image.new("RGBA", (canvas_width, canvas_height), (255, 255, 255, 0))

# Scale final image if too big for canvas minus bleed
max_width = canvas_width - 2 * bleed
max_height = canvas_height - 2 * bleed
img_ratio = final_img.width / final_img.height
canvas_ratio = max_width / max_height

if img_ratio > canvas_ratio:
    # image is wider
    new_width = max_width
    new_height = int(max_width / img_ratio)
else:
    new_height = max_height
    new_width = int(max_height * img_ratio)

resized_img = final_img.resize((new_width, new_height), Image.LANCZOS)

# Paste resized image centered
x = (canvas_width - new_width) // 2
y = (canvas_height - new_height) // 2
canvas.paste(resized_img, (x, y), resized_img)

# Save final output
canvas.save("output_gold_embroidery_full.png", format="PNG")
