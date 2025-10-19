from gtts import gTTS
import pdfplumber


def get_text():
    file_path="text.pdf"
    with pdfplumber.PDF(open(file_path, mode='rb')) as pdf_file:
        pages = [page.extract_text() for page in pdf_file.pages]
        pages = "".join(pages).replace("\n", " ")
    return pages


def get_audio_file(pages):
    my_text = pages
    language = 'ru'
    phrase = gTTS(text=my_text, lang=language, slow=False)
    phrase.save("welcome.mp3")


def main():
    pages=get_text()
    print(pages)
    get_audio_file(pages)


if __name__ == '__main__':
    main()
