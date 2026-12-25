import sys
import fitz  # PyMuPDF

def simulate_fintech_redaction(input_pdf_path, output_pdf_path, sensitive_keywords):
    """
    Demonstrates PDF text layer inspection and sensitive data redaction
    for fintech compliance, as discussed in the article.
    """
    # Open the PDF document
    doc = fitz.open(input_pdf_path)
    print(f"[*] Processing document: {input_pdf_path} (Pages: {len(doc)})")

    redaction_count = 0

    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Extract text layer to check if it's searchable
        text_layer = page.get_text()
        if not text_layer.strip():
            print(f"[!] Warning: Page {page_num + 1} has no text layer (scanned image only).")
            continue

        # Search and redact sensitive keywords (e.g., IBAN, TCNO, amounts)
        for keyword in sensitive_keywords:
            # Find all instances of the sensitive keyword
            areas = page.search_for(keyword)
            for rect in areas:
                # Add a black redaction box over the sensitive data
                page.add_redact_annot(rect, fill=(0, 0, 0))
                redaction_count += 1

        # Apply redactions permanently removing underlying text
        page.apply_redactions()

    # Save the secured archive document
    doc.save(output_pdf_path)
    doc.close()
    print(f"[+] Redaction complete. Total sensitive areas hidden: {redaction_count}")
    print(f"[+] Secured PDF saved to: {output_pdf_path}")

if __name__ == "__main__":
    # Example usage demonstration with dummy text generation
    # If no file is provided, create a quick sample PDF in memory/disk
    sample_input = "sample_archive.pdf"
    sample_output = "secured_archive.pdf"
    
    # Create a dummy PDF for demonstration if none exists
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), "Fintech Customer Archive\nName: Ahmet Yilmaz\nIBAN: TR33 0006 1005 9850 4599 1234 56\nBalance: 125,000 TRY")
    doc.save(sample_input)
    doc.close()

    # Define sensitive keywords to scrub for GDPR/Fintech compliance
    sensitive_data = ["TR33 0006 1005 9850 4599 1234 56", "125,000 TRY"]
    
    simulate_fintech_redaction(sample_input, sample_output, sensitive_data)
