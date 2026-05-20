from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from store.models import Category, Product


PRODUCT_ART = {
    "hair-oil.svg": ("#173f2c", "#cba75a", "Hair Oil", "100ml"),
    "hair-serum.svg": ("#315f49", "#d6c7a1", "Hair Serum", "30ml"),
    "face-cream.svg": ("#f7f0de", "#b58b37", "Face Cream", "Glow"),
    "face-serum.svg": ("#e8f0df", "#1f5138", "Face Serum", "Bright"),
}


class Command(BaseCommand):
    help = "Create Peedhambaram categories, products, offers, and demo product images."

    def handle(self, *args, **options):
        self._create_demo_images()

        hair, _ = Category.objects.get_or_create(
            name="Hair Care",
            defaults={"description": "Herbal oils and serums for strong, healthy hair."},
        )
        skin, _ = Category.objects.get_or_create(
            name="Skin Care",
            defaults={"description": "Natural skincare for soft, glowing skin."},
        )
        Category.objects.get_or_create(
            name="Wellness",
            defaults={"description": "Daily herbal rituals for calm, balanced living."},
        )

        products = [
            {
                "name": "Hair Oil",
                "category": hair,
                "description": "Natural herbal oil for hair growth, scalp nourishment, and reducing hair fall.",
                "benefits": "Supports scalp nourishment, helps reduce hair fall, and adds natural shine.",
                "ingredients": "Bhringraj, amla, hibiscus, coconut oil, sesame oil.",
                "usage_instructions": "Massage gently into scalp. Leave for at least 45 minutes or overnight, then wash.",
                "price": 250,
                "offer_text": "5% OFF",
                "image": "products/hair-oil.svg",
                "stock": 30,
            },
            {
                "name": "Hair Serum",
                "category": hair,
                "description": "Lightweight serum for shiny, smooth, and healthy hair.",
                "benefits": "Controls frizz, adds shine, and keeps hair smooth without heaviness.",
                "ingredients": "Aloe vera, argan oil, vitamin E, green tea extract.",
                "usage_instructions": "Apply 2-3 drops on damp or dry hair lengths. Avoid the scalp.",
                "price": 299,
                "offer_text": "Buy 2 Get Free Delivery",
                "image": "products/hair-serum.svg",
                "stock": 25,
            },
            {
                "name": "Face Cream",
                "category": skin,
                "description": "Herbal face cream for glowing, soft, and hydrated skin.",
                "benefits": "Hydrates deeply, softens skin texture, and supports a healthy glow.",
                "ingredients": "Saffron, aloe vera, sandalwood, almond oil, turmeric.",
                "usage_instructions": "Apply a small amount to clean face and neck every morning and evening.",
                "price": 599,
                "offer_text": "10% OFF",
                "image": "products/face-cream.svg",
                "stock": 20,
            },
            {
                "name": "Face Serum",
                "category": skin,
                "description": "Natural face serum for bright and youthful skin.",
                "benefits": "Brightens dull skin, supports even tone, and gives lightweight hydration.",
                "ingredients": "Kumkumadi extract, rose water, licorice, hyaluronic acid.",
                "usage_instructions": "Apply 2-3 drops after cleansing. Follow with moisturizer.",
                "price": 399,
                "offer_text": "Free Mini Sample on Purchase",
                "image": "products/face-serum.svg",
                "stock": 24,
            },
        ]

        for data in products:
            Product.objects.update_or_create(name=data["name"], defaults=data)

        self.stdout.write(self.style.SUCCESS("Peedhambaram sample data is ready."))

    def _create_demo_images(self):
        product_dir = Path(settings.MEDIA_ROOT) / "products"
        product_dir.mkdir(parents=True, exist_ok=True)
        for filename, (primary, accent, title, subtitle) in PRODUCT_ART.items():
            path = product_dir / filename
            path.write_text(
                f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900" viewBox="0 0 900 900">
<defs>
<linearGradient id="bg" x1="0" x2="1" y1="0" y2="1">
<stop stop-color="#fbf7ea"/><stop offset="1" stop-color="#dfe9d6"/>
</linearGradient>
<filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
<feDropShadow dx="0" dy="24" stdDeviation="30" flood-color="#183727" flood-opacity=".22"/>
</filter>
</defs>
<rect width="900" height="900" fill="url(#bg)"/>
<circle cx="168" cy="165" r="82" fill="#d8c792" opacity=".35"/>
<circle cx="742" cy="720" r="118" fill="#8da77b" opacity=".28"/>
<path d="M170 650c86-142 174-230 331-246 92-9 164-54 214-128-4 121-65 235-163 303-107 74-241 95-382 71Z" fill="#7f9d68" opacity=".28"/>
<g filter="url(#shadow)">
<rect x="322" y="165" width="256" height="552" rx="74" fill="{primary}"/>
<rect x="352" y="215" width="196" height="360" rx="45" fill="#fff8e6" opacity=".96"/>
<rect x="374" y="242" width="152" height="70" rx="35" fill="{accent}" opacity=".9"/>
<text x="450" y="390" text-anchor="middle" font-family="Georgia,serif" font-size="48" font-weight="700" fill="{primary}">P</text>
<text x="450" y="450" text-anchor="middle" font-family="Arial,sans-serif" font-size="32" font-weight="700" fill="#173f2c">{title}</text>
<text x="450" y="498" text-anchor="middle" font-family="Arial,sans-serif" font-size="24" fill="#6d6b55">{subtitle}</text>
<rect x="386" y="610" width="128" height="36" rx="18" fill="{accent}"/>
</g>
<path d="M650 170c48 54 54 116 16 185-61-52-70-119-16-185Z" fill="#2f6045" opacity=".55"/>
<path d="M220 250c60 17 95 58 104 123-71-5-111-48-104-123Z" fill="#9caf88" opacity=".7"/>
</svg>""",
                encoding="utf-8",
            )
