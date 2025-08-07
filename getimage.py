import os
import re
import config
import downloader
import pdf_generator
import utils

def main():
    """
    Main function to orchestrate the scraping, downloading, and PDF conversion process.
    """
    utils.setup_directories()

    for year in range(config.FIRST_YEAR, config.LAST_YEAR + 1):
        print(f"--- Processing Year: {year} ---")
        year_page_url = config.YEAR_PAGE_URL_TEMPLATE.format(year=year)
        year_page_content = downloader.fetch_page_content(year_page_url)

        if not year_page_content:
            error_msg = f"Failed to fetch main page for year {year} from {year_page_url}. Skipping."
            utils.log_error(error_msg)
            print(error_msg)
            continue

        try:
            year_page_decoded = year_page_content.decode('gb18030')
        except UnicodeDecodeError as e:
            error_msg = f"Could not decode main page for year {year}. Error: {e}. Skipping."
            utils.log_error(error_msg)
            print(error_msg)
            continue

        # The original code used slicing [::2], which suggests duplicate links.
        # Using a set is a more robust way to get unique volume identifiers.
        volume_ids = sorted(list(set(re.findall(r"ebooktime=\d*", year_page_decoded))))

        print(f"Found {len(volume_ids)} volumes for {year}.")

        for volume_id in volume_ids:
            volume_name = volume_id.lstrip('ebooktime=')
            print(f"  Processing Volume: {volume_name}")

            volume_page_url = config.VOLUME_PAGE_URL_TEMPLATE.format(volume=volume_id)
            volume_page_content = downloader.fetch_page_content(volume_page_url)

            if not volume_page_content:
                error_msg = f"Failed to fetch page for volume {volume_name}. Skipping."
                utils.log_error(error_msg)
                print(error_msg)
                continue

            try:
                volume_page_decoded = volume_page_content.decode('gb18030')
            except UnicodeDecodeError as e:
                error_msg = f"Could not decode page for volume {volume_name}. Error: {e}. Skipping."
                utils.log_error(error_msg)
                print(error_msg)
                continue

            # Extract image URLs and titles
            image_urls = re.findall(r"img='/pics/ebook/magazine\d/\d*.jpg|img='/pics/ebook/magazine\d/\d*/\w*\d*.jpg", volume_page_decoded)
            image_titles = re.findall(r"infoTitle='\S*", volume_page_decoded)

            if not image_urls:
                print(f"    No images found for volume {volume_name}. Skipping.")
                continue

            # Create a dedicated folder for this volume's images
            volume_image_path = os.path.join(config.IMAGE_DOCUMENT_PATH, volume_name)
            os.makedirs(volume_image_path, exist_ok=True)

            # Write titles to the list file
            try:
                with open(config.SUBLIST_PATH, 'a', encoding='utf-8') as title_file:
                    for i, title in enumerate(image_titles):
                        clean_title = title.strip("'").lstrip('infoTitle=')
                        title_file.write(f"{volume_name} {i + 1} {clean_title}\n")
            except IOError as e:
                error_msg = f"Could not write to sublist file for volume {volume_name}: {e}"
                utils.log_error(error_msg)
                print(error_msg)

            # Download all images for the volume
            print(f"    Downloading {len(image_urls)} images...")
            for i, img_path_fragment in enumerate(image_urls):
                full_image_url = config.BASE_URL + img_path_fragment.lstrip("img='")
                image_save_path = os.path.join(volume_image_path, f"{i + 1}.jpg")

                if not downloader.download_image(full_image_url, image_save_path):
                    utils.log_error(f"Failed to download image {full_image_url} for volume {volume_name}")

            # Convert downloaded images to a single PDF
            pdf_save_path = os.path.join(config.PDF_DOCUMENT_PATH, f"{volume_name}.pdf")
            pdf_generator.create_pdf_from_images(volume_image_path, pdf_save_path)

            # Clean up the individual image files for the volume
            utils.remove_directory(volume_image_path)
            print(f"  Finished processing volume: {volume_name}")

    print("\n--- All tasks completed. ---")

if __name__ == "__main__":
    main()
