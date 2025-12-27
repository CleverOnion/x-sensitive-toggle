# -*- coding: utf-8 -*-
"""生成精美的插件图标"""
from PIL import Image, ImageDraw, ImageFont
import os

# 创建icons目录
os.makedirs('icons', exist_ok=True)

# 尺寸配置
sizes = [16, 32, 48, 128]

def create_icon(size):
    """创建指定尺寸的图标"""
    # 创建带透明通道的图像
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 颜色配置
    bg_color = (29, 161, 242)  # Twitter/X 蓝色
    bg_color_dark = (13, 139, 217)  # 深蓝色
    white = (255, 255, 255, 255)
    accent_color = (0, 186, 124)  # 绿色表示开启

    # 计算边距和尺寸
    margin = max(2, size // 32)
    icon_size = size - 2 * margin

    # 绘制圆角矩形背景
    corner_radius = icon_size // 5

    # 绘制渐变效果的背景（多层圆角矩形）
    for i in range(corner_radius):
        alpha = 255 - i * (150 // corner_radius)
        color = bg_color if i < corner_radius // 2 else bg_color_dark
        rounded_rect(draw, margin, margin, icon_size, icon_size, corner_radius - i,
                    (*color, min(255, alpha + 50)))

    # 主背景
    rounded_rect(draw, margin, margin, icon_size, icon_size, corner_radius, bg_color)

    # 内边距
    inner_margin = size // 8
    content_size = size - 2 * inner_margin

    if size >= 32:
        # 绘制X标志
        x_size = content_size // 2
        x_offset = inner_margin
        x_stroke = max(2, size // 32)

        # X的线条
        draw_x_logo(draw, x_offset, inner_margin, x_size, x_stroke, white)

        # 绘制眼睛图标（表示可见性）
        eye_offset = inner_margin + x_size - content_size // 6
        eye_size = content_size // 3
        draw_eye(draw, eye_offset, size - inner_margin - eye_size, eye_size, white)

        # 绘制切换开关
        if size >= 48:
            toggle_width = content_size // 2
            toggle_height = max(6, size // 16)
            toggle_x = size - inner_margin - toggle_width
            toggle_y = size - inner_margin - toggle_height - 2

            # 开关背景
            rounded_rect(draw, toggle_x, toggle_y, toggle_width, toggle_height,
                        max(3, toggle_height // 2), accent_color)

            # 开关滑块
            knob_size = toggle_height - 2
            knob_x = toggle_x + toggle_width - knob_size - 2
            draw.ellipse([knob_x, toggle_y + 1, knob_x + knob_size, toggle_y + 1 + knob_size],
                        fill=white)
    else:
        # 小尺寸只显示简化的X标志
        x_stroke = max(2, size // 16)
        center = size // 2
        x_half = size // 4
        draw.line([(center - x_half, center - x_half), (center + x_half, center + x_half)],
                 fill=white, width=x_stroke)
        draw.line([(center + x_half, center - x_half), (center - x_half, center + x_half)],
                 fill=white, width=x_stroke)

    return img

def rounded_rect(draw, x, y, width, height, radius, color):
    """绘制圆角矩形"""
    if len(color) == 4:
        # RGBA模式
        draw.rectangle([x + radius, y, x + width - radius, y + height], fill=color)
        draw.rectangle([x, y + radius, x + width, y + height - radius], fill=color)
        draw.pieslice([x, y, x + 2 * radius, y + 2 * radius], 180, 270, fill=color)
        draw.pieslice([x + width - 2 * radius, y, x + width, y + 2 * radius], 270, 360, fill=color)
        draw.pieslice([x, y + height - 2 * radius, x + 2 * radius, y + height], 90, 180, fill=color)
        draw.pieslice([x + width - 2 * radius, y + height - 2 * radius,
                      x + width, y + height], 0, 90, fill=color)
    else:
        # RGB模式
        draw.rectangle([x + radius, y, x + width - radius, y + height], fill=color)
        draw.rectangle([x, y + radius, x + width, y + height - radius], fill=color)
        draw.pieslice([x, y, x + 2 * radius, y + 2 * radius], 180, 270, fill=color)
        draw.pieslice([x + width - 2 * radius, y, x + width, y + 2 * radius], 270, 360, fill=color)
        draw.pieslice([x, y + height - 2 * radius, x + 2 * radius, y + height], 90, 180, fill=color)
        draw.pieslice([x + width - 2 * radius, y + height - 2 * radius,
                      x + width, y + height], 0, 90, fill=color)

def draw_x_logo(draw, x, y, size, stroke, color):
    """绘制X标志"""
    # 使用两条斜线组成X
    center_x = x + size // 2
    center_y = y + size // 2
    half = size // 2

    # 左上到右下
    draw.line([(x, y), (x + size, y + size)], fill=color, width=stroke)
    # 右上到左下
    draw.line([(x + size, y), (x, y + size)], fill=color, width=stroke)

def draw_eye(draw, x, y, size, color):
    """绘制眼睛图标"""
    stroke = max(1, size // 8)

    # 眼睛外框（椭圆）
    eye_bbox = [x, y + size // 4, x + size, y + size * 3 // 4]
    draw.ellipse(eye_bbox, outline=color, width=stroke)

    # 瞳孔
    pupil_size = size // 3
    pupil_bbox = [
        x + size // 2 - pupil_size // 2,
        y + size // 2 - pupil_size // 2,
        x + size // 2 + pupil_size // 2,
        y + size // 2 + pupil_size // 2
    ]
    draw.ellipse(pupil_bbox, fill=color)

# 生成所有尺寸的图标
print("Generating icons...")
for size in sizes:
    img = create_icon(size)
    img.save(f'icons/icon{size}.png', 'PNG')
    print(f"[OK] Generated icon{size}.png")

print("\nAll icons generated successfully!")
print("Location: x-sensitive-toggle/icons/")
