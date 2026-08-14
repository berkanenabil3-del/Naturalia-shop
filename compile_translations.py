import os
import polib

def compile_language(lang_code, translations_dict):
    locale_dir = os.path.join(os.getcwd(), 'locale', lang_code, 'LC_MESSAGES')
    os.makedirs(locale_dir, exist_ok=True)

    po = polib.POFile()
    po.metadata = {
        'Project-Id-Version': '1.0',
        'Report-Msgid-Bugs-To': 'you@example.com',
        'POT-Creation-Date': '2023-01-01 12:00+0000',
        'PO-Revision-Date': '2023-01-01 12:00+0000',
        'Last-Translator': 'you <you@example.com>',
        'Language-Team': f'{lang_code} <yourteam@example.com>',
        'MIME-Version': '1.0',
        'Content-Type': 'text/plain; charset=utf-8',
        'Content-Transfer-Encoding': '8bit',
        'Language': lang_code
    }

    for msgid, msgstr in translations_dict.items():
        entry = polib.POEntry(msgid=msgid, msgstr=msgstr)
        po.append(entry)

    po_path = os.path.join(locale_dir, 'django.po')
    po.save(po_path)

    mo_path = os.path.join(locale_dir, 'django.mo')
    po.save_as_mofile(mo_path)
    print(f"Successfully compiled {lang_code} translations to {mo_path}")

fr_translations = {
    "سلة المشتريات": "Panier d'achat",
    "راجع المنتجات التي قمت باختيارها.": "Revoyez les produits que vous avez sélectionnés.",
    "المنتج": "Produit",
    "الكمية": "Quantité",
    "السعر": "Prix",
    "الإجمالي": "Total",
    "تحديث": "Mettre à jour",
    "ملخص الطلب": "Résumé de la commande",
    "الإجمالي الكلي": "Total général",
    "متابعة الدفع": "Procéder au paiement",
    "مواصلة التسوق": "Continuer les achats",
    "سلة المشتريات فارغة": "Le panier est vide",
    "لم تقم بإضافة أي منتجات إلى سلتك بعد.": "Vous n'avez pas encore ajouté de produits à votre panier.",
    "تسوق الآن": "Acheter maintenant",
    "تسوقي الآن": "Acheter maintenant",
    "الرئيسية": "Accueil",
    "المنتجات": "Produits",
    "متجر الطبيعة": "Boutique Nature",
    "منتجاتنا": "Nos produits",
    "تسوقي منتجاتنا الطبيعية": "Achetez nos produits naturels",
    "نقدم لك أفضل ما في الطبيعة للعناية بجمالك.": "Nous vous offrons le meilleur de la nature pour vos soins de beauté.",
    "التصنيفات": "Catégories",
    "عرض الكل": "Voir tout",
    "التفاصيل": "Détails",
    "أضف للسلة 🛒": "Ajouter au panier 🛒",
    "نفذت الكمية": "Rupture",
    "الوصف": "Description",
    "متوفر في المخزون": "En stock",
    "غير متوفر حالياً": "Rupture de stock",
    "أضف إلى السلة": "Ajouter au panier",
    "اكتشفي سر الجمال الطبيعي": "Découvrez le secret de la beauté naturelle",
    "زيوت طبيعية، ومستحضرات تجميل خالية من المواد الكيميائية لبشرة وشعر أكثر صحة وجمالاً.": "Des huiles naturelles et des cosmétiques sans produits chimiques pour une peau et des cheveux plus sains et plus beaux.",
    "طبيعي 100%": "100% Naturel",
    "جميع منتجاتنا مستخلصة من الطبيعة الخالصة.": "Tous nos produits sont extraits de la nature pure.",
    "جودة عالية": "Haute qualité",
    "نضمن لكِ أفضل المنتجات بأعلى معايير الجودة.": "Nous vous garantissons les meilleurs produits selon les normes de qualité les plus élevées.",
    "توصيل سريع": "Livraison rapide",
    "شحن سريع وآمن إلى باب منزلك.": "Expédition rapide et sécurisée à votre porte."
}

en_translations = {
    "سلة المشتريات": "Shopping Cart",
    "راجع المنتجات التي قمت باختيارها.": "Review the products you have selected.",
    "المنتج": "Product",
    "الكمية": "Quantity",
    "السعر": "Price",
    "الإجمالي": "Total",
    "تحديث": "Update",
    "ملخص الطلب": "Order Summary",
    "الإجمالي الكلي": "Grand Total",
    "متابعة الدفع": "Proceed to Checkout",
    "مواصلة التسوق": "Continue Shopping",
    "سلة المشتريات فارغة": "Your cart is empty",
    "لم تقم بإضافة أي منتجات إلى سلتك بعد.": "You haven't added any products to your cart yet.",
    "تسوق الآن": "Shop Now",
    "تسوقي الآن": "Shop Now",
    "الرئيسية": "Home",
    "المنتجات": "Products",
    "متجر الطبيعة": "Nature Store",
    "منتجاتنا": "Our Products",
    "تسوقي منتجاتنا الطبيعية": "Shop our natural products",
    "نقدم لك أفضل ما في الطبيعة للعناية بجمالك.": "We offer you the best of nature for your beauty care.",
    "التصنيفات": "Categories",
    "عرض الكل": "View All",
    "التفاصيل": "Details",
    "أضف للسلة 🛒": "Add to Cart 🛒",
    "نفذت الكمية": "Out of Stock",
    "الوصف": "Description",
    "متوفر في المخزون": "In Stock",
    "غير متوفر حالياً": "Out of Stock",
    "أضف إلى السلة": "Add to Cart",
    "اكتشفي سر الجمال الطبيعي": "Discover the secret of natural beauty",
    "زيوت طبيعية، ومستحضرات تجميل خالية من المواد الكيميائية لبشرة وشعر أكثر صحة وجمالاً.": "Natural oils and chemical-free cosmetics for healthier and more beautiful skin and hair.",
    "طبيعي 100%": "100% Natural",
    "جميع منتجاتنا مستخلصة من الطبيعة الخالصة.": "All our products are extracted from pure nature.",
    "جودة عالية": "High quality",
    "نضمن لكِ أفضل المنتجات بأعلى معايير الجودة.": "We guarantee you the best products with the highest quality standards.",
    "توصيل سريع": "Fast delivery",
    "شحن سريع وآمن إلى باب منزلك.": "Fast and secure shipping to your doorstep."
}

compile_language('fr', fr_translations)
compile_language('en', en_translations)
