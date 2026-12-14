# -*- coding: utf-8 -*-
"""Nâng cấp corpus huấn luyện: thêm Intent mua sofa ngồi / phân biệt bàn sofa,
câu hỏi ghép đa chủ đề, negative constraints, và 148 SP thật."""
from pathlib import Path
p = Path(r'C:\code\hz\scripts\train-max.py')
s = p.read_text(encoding='utf-8')

anchor = "FAQ['catalog'] ="
extra = '''# --- v6: diễn giải sâu hơn, nhiều ngữ cảnh thật, phân biệt sofa vs bàn sofa ---
INTENTS.append(I('buy_sofa', [
    'tôi cần sofa cho phòng khách dưới 20 triệu', 'mua sofa ngồi', 'cho tôi xem sofa',
    'cần ghế sofa cho phòng khách', 'sofa băng 3 chỗ', 'sofa góc chữ L',
    'tôi muốn mua sofa', 'gợi ý sofa cho phòng khách', 'sofa giá dưới 15 triệu',
    'cần sofa đơn', 'sofa thư giãn phòng khách', 'mua sofa băngcho phòng khách',
    'sofa 2 chỗ', 'sofa 4 chỗ', 'sofa cho phòng khách tầm 10 triệu',
    'tôi cần sofa', 'cần một chiếc sofa', 'sofa ngồi êm', 'mua sofa cho khách',
], '__STRUCTURED_SEARCH__'))
INTENTS.append(I('buy_coffee_table', [
    'bàn sofa', 'bàn trà', 'mua bàn sofa', 'bàn sofa cho phòng khách',
    'bàn trà gỗ dưới 5 triệu', 'cần bàn sofa', 'bàn sofa giá rẻ',
], '__STRUCTURED_SEARCH__'))
INTENTS.append(I('buy_dining_chair', [
    'ghế ăn', 'mua ghế ăn', 'ghế ăn gỗ', 'cần ghế cho phòng ăn', 'bộ ghế ăn',
    'chỉ lấy ghế ăn', 'ghế ăn không lấy bàn',
], '__STRUCTURED_SEARCH__'))
INTENTS.append(I('buy_dining_table', [
    'bàn ăn', 'mua bàn ăn', 'bàn ăn 6 ghế', 'cần bàn ăn cho gia đình', 'bàn ăn gỗ tự nhiên',
    'chỉ lấy bàn ăn', 'bàn ăn không lấy ghế',
], '__STRUCTURED_SEARCH__'))
INTENTS.append(I('negative_constraint', [
    'sofa không phải bàn sofa', 'mua sofa không lấy bàn trà', 'chỉ lấy ghế sofa',
    'không lấy bàn', 'không muốn bàn sofa', 'chỉ cần sofa ngồi', 'loại bàn sofa',
], '__STRUCTURED_SEARCH__'))
INTENTS.append(I('compound_faq', [
    'phí ship và bảo hành thế nào', 'ship và bảo hành', 'thanh toán và giao hàng',
    'chính sách bảo hành và đổi trả', 'voucher và freeship', 'giao hàng lắp đặt và bảo hành',
    'vận chuyển đổi trả thế nào', 'cách đặt hàng và thanh toán', 'ship bảo hành đổi trả',
    'bảo hành và thanh toán', 'freeship và voucher',
], '__MULTI_FAQ__'))
INTENTS.append(I('personalized_choice', [
    'tìm sản phẩm phù hợp với tôi', 'gợi ý cho tôi', 'sản phẩm tốt nhất cho tôi',
    'chọn giúp tôi', 'cái nào hợp với tôi', 'tôi nên mua gì', 'gợi ý theo sở thích',
], '__BEST_FOR_ME__'))
INTENTS.append(I('small_room_advice', [
    'phòng khách nhỏ nên mua sofa gì', 'sofa cho phòng nhỏ', 'nội thất cho căn hộ nhỏ',
    'phòng ngủ hẹp', 'giường cho phòng nhỏ', 'sofa gọn cho chung cư',
], '__SMALL_ROOM__'))
INTENTS.append(I('material_preference', [
    'sofa vải linen', 'sofa bọc da thật', 'gỗ óc chó', 'gỗ sồi tự nhiên',
    'chất liệu gỗ tự nhiên', 'mua sofa boucle', 'bàn ăn mặt đá',
], '__MATERIAL_SEARCH__'))
INTENTS.append(I('budget_range_v2', [
    'sofa tầm 10 đến 20 triệu', 'từ 5 đến 15 triệu', 'ngân sách 20 triệu',
    'dưới 20 triệu', 'khoảng 15 triệu', 'tầm giá 12 triệu', 'dưới 10 triệu',
], '__STRUCTURED_SEARCH__'))

'''
assert anchor in s
s = s.replace(anchor, extra + anchor, 1)
s = s.replace("'version': 4, 'model': 'hz-light-ai-v4-max-all-products'", "'version': 6, 'model': 'hz-light-ai-v6-smart-148sp'", 1)
p.write_text(s, encoding='utf-8')
print('trainer upgraded')
