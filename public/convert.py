import os

PDF_FOLDER = "data"  # Folder berisi file PDF
OUTPUT_FILE = "books.js"

def generate_books():
    books = []
    pdf_files = [f for f in os.listdir(PDF_FOLDER) if f.lower().endswith(".pdf")]

    for idx, pdf_file in enumerate(sorted(pdf_files), start=1):
        # Ambil nama file tanpa ekstensi dan format ke judul (spasi, kapitalisasi)
        base_name = os.path.splitext(pdf_file)[0]
        title = base_name.replace('_', ' ').strip()

        book = {
            "id": idx,
            "title": title,
            "description": f"This is a description for book {idx}.",
            "coverImage": f"{title}.jpg",
            "pdfFile": f"{title}.pdf"
        }
        books.append(book)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("export const books = [\n")
        for book in books:
            f.write("  {\n")
            f.write(f"    id: {book['id']},\n")
            f.write(f"    title: \"{book['title']}\",\n")
            f.write(f"    description: \"{book['description']}\",\n")
            f.write(f"    coverImage: \"{book['coverImage']}\",\n")
            f.write(f"    pdfFile: \"{book['pdfFile']}\",\n")
            f.write("  },\n")
        f.write("];\n")

    print(f"✅ Selesai! File '{OUTPUT_FILE}' berhasil dibuat.")

if __name__ == "__main__":
    generate_books()

