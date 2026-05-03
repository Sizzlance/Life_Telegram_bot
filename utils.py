from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import os

def calculate_life_stats(birth_date: datetime) -> dict:
    today = datetime.now()
    delta = today - birth_date

    days = delta.days
    weeks = days // 7
    months = days // 30
    years = days // 365

    life_percentage = min(100, (days / (90 * 365)) * 100)

    return {
        "days": days,
        "weeks": weeks,
        "months": months,
        "years": years,
        "percentage": round(life_percentage, 2)
    }


def generate_life_calendar(birth_date: datetime) -> str:
    try:
        cell_size = 14
        border_width = 1
        cols = 52
        rows = 90
        left_margin = 50
        right_margin = 30
        top_margin = 90
        bottom_margin = 60
        width = cols * cell_size + left_margin + right_margin + 20
        height = rows * cell_size + top_margin + bottom_margin

        img = Image.new("RGB", (width, height), "#FFFFFF")
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arial.ttf", 14)
            font_bold = ImageFont.truetype("arialbd.ttf", 32)
        except:
            font = ImageFont.load_default()
            font_bold = font

        title = "A 90-Year Human Life in Weeks"
        draw.text((width // 2, 20), title, fill="#0066CC", font=font_bold, anchor="mt")  # Moved up

        week_labels = [1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
        for week in week_labels:
            x = left_margin + (week - 1) * cell_size + cell_size // 2
            y = top_margin - 1
            draw.text((x, y), str(week), fill="#000000", font=font, anchor="mb")

        draw.text((120, top_margin - 20),
                  "Week of the Year",
                  fill="#000000", font=ImageFont.truetype("arial.ttf", 18), anchor="mb")

        year_labels = [0] + list(range(5, 86, 5))


        for year in year_labels:
            x = left_margin - 5
            y = top_margin + year * cell_size + cell_size // 2
            draw.text((x, y), str(year), fill="#000000", font=font, anchor="rm")

        draw.text((803, 1343), '90', fill="#FF0000", font=ImageFont.truetype("arialbd.ttf", 18), anchor="rm")
        age_label_x = left_margin - 34
        age_label_y = top_margin

        age_text = "Age"
        bbox = draw.textbbox((0, 0), age_text, font=ImageFont.truetype("arial.ttf", 20))
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        text_image = Image.new("RGBA", (text_width, text_height), (153, 102, 204, 0))
        text_draw = ImageDraw.Draw(text_image)
        text_draw.text((0, 0), age_text, fill="#000000", font=font)
        rotated_text = text_image.rotate(90, expand=True)
        img.paste(rotated_text, (age_label_x, age_label_y), rotated_text)


        for year in range(rows):
            for week in range(cols):
                x = left_margin + week * cell_size
                y = top_margin + year * cell_size

                week_num = year * cols + week
                weeks_passed = (datetime.now() - birth_date).days // 7
                is_lived = week_num < weeks_passed

                color = "#4CAF50" if is_lived else "#F5F5F5"

                draw.rectangle(
                    [x, y, x + cell_size - border_width, y + cell_size - border_width],
                    fill=color,
                    outline="#E0E0E0",
                    width=border_width
                )


        os.makedirs("temp", exist_ok=True)
        filename = f"temp/life_calendar_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        img.save(filename, quality=100)
        return filename

    except Exception as e:
        print(f"[ERROR] Failed to generate calendar: {e}")
        raise
