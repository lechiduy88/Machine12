#!/usr/bin/env python3
"""
Script kiểm tra encoding cho hệ thống Equipment Maintenance
Chạy script này để test xem encoding có hoạt động đúng không
"""

import sys
sys.path.insert(0, '.')

from main import app
from database import db
import models

def test_encoding():
    """Test encoding với tiếng Việt và tiếng Trung"""
    
    test_cases = [
        {
            'code': 'ENC-TEST-001',
            'name': 'Máy kiểm tra ĂẮẰẲẴẶ ÊẾỀỂỄỆ',
            'description': 'Test tiếng Việt: áàảãạ êếềểễệ ôốồổỗộ úùủũụ',
        },
        {
            'code': 'ENC-TEST-002',
            'name': '测试设备 機械試験',
            'description': '中文简体: 这是一个测试设备。中文繁体: 這是測試設備。',
        },
        {
            'code': 'ENC-TEST-003',
            'name': 'テスト機械 시험장비',
            'description': '日本語: これはテスト機械です。한국어: 이것은 테스트 장비입니다。',
        },
        {
            'code': 'ENC-TEST-MIX',
            'name': 'Máy CNC 数控机床 シーエヌシー 시엔시',
            'description': 'Hỗn hợp: Tiếng Việt 中文 日本語 한글 English',
        }
    ]
    
    with app.app_context():
        print("=" * 70)
        print("🧪 BẮT ĐẦU KIỂM TRA ENCODING")
        print("=" * 70)
        
        # Xóa dữ liệu test cũ nếu có
        for case in test_cases:
            existing = models.Equipment.query.filter_by(code=case['code']).first()
            if existing:
                db.session.delete(existing)
        db.session.commit()
        print("\n✅ Đã xóa dữ liệu test cũ")
        
        # Test từng case
        all_passed = True
        for i, case in enumerate(test_cases, 1):
            print(f"\n📝 Test Case {i}: {case['code']}")
            print(f"   Input Tên: {case['name']}")
            print(f"   Input Mô tả: {case['description']}")
            
            # Tạo equipment
            equipment = models.Equipment()
            equipment.code = case['code']
            equipment.name = case['name']
            equipment.description = case['description']
            
            db.session.add(equipment)
            db.session.commit()
            
            # Đọc lại
            saved = models.Equipment.query.filter_by(code=case['code']).first()
            
            # So sánh
            if saved.name == case['name'] and saved.description == case['description']:
                print(f"   ✅ PASS - Dữ liệu khớp 100%")
            else:
                print(f"   ❌ FAIL - Dữ liệu KHÔNG khớp!")
                print(f"      Tên mong đợi: {case['name']}")
                print(f"      Tên thực tế:  {saved.name}")
                print(f"      Mô tả mong đợi: {case['description']}")
                print(f"      Mô tả thực tế:  {saved.description}")
                all_passed = False
            
            # Kiểm tra có ký tự ? không
            if '?' in saved.name or '?' in (saved.description or ''):
                print(f"   ⚠️  CẢNH BÁO: Phát hiện ký tự '?' - CÓ THỂ BỊ LỖI ENCODING")
                all_passed = False
        
        print("\n" + "=" * 70)
        if all_passed:
            print("🎉 TẤT CẢ TEST CASE ĐỀU PASS - ENCODING HOẠT ĐỘNG ĐÚNG!")
        else:
            print("❌ CÓ TEST CASE BỊ FAIL - CẦN KIỂM TRA ENCODING")
        print("=" * 70)
        
        # Cleanup
        print("\n🧹 Dọn dẹp dữ liệu test...")
        for case in test_cases:
            equipment = models.Equipment.query.filter_by(code=case['code']).first()
            if equipment:
                db.session.delete(equipment)
        db.session.commit()
        print("✅ Đã xóa tất cả dữ liệu test")
        
        return all_passed

if __name__ == "__main__":
    try:
        result = test_encoding()
        sys.exit(0 if result else 1)
    except Exception as e:
        print(f"\n❌ LỖI: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
