import requests
import json
import time

def get_khanoumi_products(page_number=1, cat_id='27', page_size='24'):
    """
    دریافت محصولات از API خانومی
    """
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,fa;q=0.8',
        'baggage': 'sentry-environment=production,sentry-release=toad%404.128.2,sentry-public_key=dcc23665cd2c7570508b32c4cc92bd51,sentry-trace_id=e17425f625b9472c933d7e590e171a16,sentry-sample_rate=0.001,sentry-sampled=false',
        'cache-control': 'max-age=0',
        'priority': 'u=1, i',
        'referer': f'https://www.khanoumi.com/categories/skincare?page_number={page_number}',
        'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sentry-trace': 'e17425f625b9472c933d7e590e171a16-ac09dc6efc227538-0',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    }

    params = {
        'page_number': str(page_number),
        'cat_id': str(cat_id),
        'analytics_tag': 'CategoryPLP',
        'ut': '1cbaf37b-f189-46f6-b9d8-f12a64e29bae',
        'page_size': str(page_size),
    }

    try:
        print(f"در حال دریافت محصولات از صفحه {page_number}...")
        response = requests.get('https://www.khanoumi.com/api/ntl/v1/products', 
                              params=params, 
                              headers=headers,
                              timeout=30)
        
        print(f"کد وضعیت: {response.status_code}")
        
        if response.status_code == 200:
            try:
                data = response.json()
                print("✅ درخواست موفق بود!")
                print(f"تعداد محصولات: {len(data.get('data', {}).get('products', []))}")
                return data
            except json.JSONDecodeError as e:
                print(f"❌ خطا در تجزیه JSON: {e}")
                print(f"محتوای پاسخ: {response.text[:500]}...")
                return None
        else:
            print(f"❌ خطا در درخواست: {response.status_code}")
            print(f"پیام خطا: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        print("❌ درخواست زمان‌بر شد")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ خطا در اتصال به اینترنت")
        return None
    except Exception as e:
        print(f"❌ خطای غیرمنتظره: {e}")
        return None

def main():
    """
    تابع اصلی برنامه
    """
    print("=== اسکریپت دریافت محصولات خانومی ===\n")
    
    # دریافت محصولات از صفحه 2
    products_data = get_khanoumi_products(page_number=2, cat_id='27', page_size='24')
    
    if products_data:
        print("\n📊 اطلاعات محصولات:")
        print(json.dumps(products_data, indent=2, ensure_ascii=False))
    else:
        print("\n❌ دریافت محصولات ناموفق بود")

if __name__ == "__main__":
    main()
