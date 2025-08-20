# Image Downloader and PDF Converter

This script downloads images from a list of URLs provided in a text file, saves them to a specified folder, and then compiles them into a single PDF document.

## Features

- Download images from a list of URLs.
- Save images in various formats (PNG, JPG, etc.).
- Customize output folder and image filenames.
- Create a PDF from the downloaded images.
- Rotate through different User-Agents to avoid blocking.
- Retry mechanism for failed downloads.

## Installation

1. **Clone the repository or download the files.**

2. **Create a virtual environment:**

    ```bash
    python3 -m venv .venv
    ```

3. **Activate the virtual environment:**

    - On macOS and Linux:

        ```bash
        source .venv/bin/activate
        ```

    - On Windows:

        ```bash
        .venv\Scripts\activate
        ```

4. **Install the required dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1. **Create a `.txt` file** (e.g., `urls.txt`) and add the direct URLs of the images you want to download, with one URL per line.

    **Example `urls.txt`:**

    ```
    https://example.com/image1.jpg
    https://example.com/image2.png
    https://example.com/image3.gif
    ```

2. **Run the script:**

    - On macOS and Linux:

        ```bash
        python3 app.py
        ```

    - On Windows:

        ```bash
        python app.py
        ```

3. **Follow the interactive prompts:**
    - **Enter the name of the .txt file with the URLs:** (e.g., `urls.txt`)
    - **Enter the output folder name:** (e.g., `my_images`, defaults to `images`)
    - **Enter the prefix for image:** (e.g., `vacation_`, defaults to `img`)
    - **Enter the output image format:** (e.g., `jpg`, defaults to `png`)
    - **Enter the output PDF file name:** (e.g., `album.pdf`, defaults to `merged.pdf`)

The script will then download the images and create the PDF in the project directory.

## Example Execution

1. Create a file named `links.txt` with the following content:

    ```
    https://images.unsplash.com/photo-1533450718592-29d45635f0a9
    https://images.unsplash.com/photo-1580477667995-2b94f01c9516
    ```

2. Run the application:

    - On macOS and Linux:

        ```bash
        python3 app.py
        ```

    - On Windows:

        ```bash
        python app.py
        ```

3. Provide input as follows:

    ```
    Enter the name of the .txt file with the URLs: links.txt
    Enter the output folder name: downloaded_pics
    Enter the prefix for image: picture
    Enter the output image format: jpg
    Enter the output PDF file name: my_collection.pdf
    ```

4. **Output:**
    - A folder named `downloaded_pics` will be created.
    - Inside `downloaded_pics`, you will find `picture_1.jpg` and `picture_2.jpg`.
    - A file named `my_collection.pdf` will be created in the root directory, containing both images.
