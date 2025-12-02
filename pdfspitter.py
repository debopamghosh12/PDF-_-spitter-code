import os
from pypdf import PdfReader, PdfWriter

def split_pdf_by_bookmarks(input_pdf_path, output_folder):
    """
    Splits a PDF into separate files based on its bookmarks (Table of Contents).
    """
    
    # Check if file exists
    if not os.path.exists(input_pdf_path):
        print(f"Hey! Couldn't find the file '{input_pdf_path}'. Please check the path! 😅")
        return

    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")

    try:
        reader = PdfReader(input_pdf_path)
        outlines = reader.outline
        total_pages = len(reader.pages)

        if not outlines:
            print("Oops! This PDF doesn't have any Bookmarks/Table of Contents! 🤦‍♂️ Automation won't work without them.")
            return

        print(f"Total Pages found: {total_pages}. Let's split this beast! 🔥")

        # Extract bookmark titles and their starting page numbers
        bookmarks = []
        
        def process_outline(outline_items):
            for item in outline_items:
                if isinstance(item, list):
                    # Recursive call for nested bookmarks (sub-chapters), optional
                    # process_outline(item) 
                    pass 
                else:
                    # It's a bookmark item
                    page_number = reader.get_destination_page_number(item)
                    if page_number is not None:
                        bookmarks.append((item.title, page_number))

        process_outline(outlines)

        # Sort bookmarks by page number just in case
        bookmarks.sort(key=lambda x: x[1])

        # Loop through bookmarks and split
        for i in range(len(bookmarks)):
            chapter_title, start_page = bookmarks[i]
            
            # Clean title for filename (remove illegal characters)
            safe_title = "".join([c for c in chapter_title if c.isalnum() or c in (' ', '-', '_')]).strip()
            
            # Determine end page
            if i + 1 < len(bookmarks):
                end_page = bookmarks[i+1][1]
            else:
                end_page = total_pages # Last chapter goes to the end

            # Create new PDF writer
            writer = PdfWriter()
            
            # Add pages for this chapter
            for p in range(start_page, end_page):
                writer.add_page(reader.pages[p])

            # Save the file
            output_filename = f"{i+1:02d}_{safe_title}.pdf"
            output_path = os.path.join(output_folder, output_filename)
            
            with open(output_path, "wb") as output_file:
                writer.write(output_file)
            
            print(f"✅ Saved: {output_filename} (Pages {start_page+1} to {end_page})")

        print("\nAll done! All chapters have been split successfully. Enjoy! 🎉")

    except Exception as e:
        print(f"Oh no, something went wrong: {e}")

# --- Configuration ---
# Just change these two lines to match your file details
input_file = "DBMS eBook by Korth 7th Edition.pdf"  # Put your PDF name here
output_dir = "Split_Chapters"    # Where to save the files

if __name__ == "__main__":
    # Let's run it
    split_pdf_by_bookmarks(input_file, output_dir)