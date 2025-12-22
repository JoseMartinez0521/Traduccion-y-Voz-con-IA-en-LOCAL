from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import re

class Translator:
    """
    Traductor usando NLLB-200-distilled-600M.
    Carga lazy del modelo para no consumir RAM hasta que se necesite.
    Maneja textos largos dividiéndolos en chunks.
    """

    MODEL_NAME = "facebook/nllb-200-distilled-600M"
    MAX_CHUNK_LENGTH = 400  # Caracteres por chunk (conservador para evitar cortes)

    LANG_CODES = {
        "es": "spa_Latn",
        "en": "eng_Latn"
    }

    LANG_LABELS = {
        "es": "Español",
        "en": "English"
    }

    def __init__(self):
        self.model = None
        self.tokenizer = None
        self._loading = False

    def _load_model(self):
        """Carga el modelo de forma lazy."""
        if self.model is not None:
            return

        if self._loading:
            return

        self._loading = True
        print(f"[Translator] Cargando modelo {self.MODEL_NAME}...")
        print("[Translator] Primera carga puede tomar varios minutos (descarga ~2.4GB)...")

        self.tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.MODEL_NAME)

        if torch.cuda.is_available():
            self.model = self.model.cuda()
            print("[Translator] Usando GPU para traducción.")
        else:
            print("[Translator] Usando CPU para traducción.")

        self._loading = False
        print("[Translator] Modelo cargado correctamente.")

    def is_loaded(self):
        return self.model is not None

    def get_languages(self):
        return [
            {"code": code, "label": self.LANG_LABELS[code]}
            for code in self.LANG_CODES.keys()
        ]

    def _split_into_chunks(self, text: str) -> list:
        """
        Divide texto largo en chunks manejables por oraciones.
        """
        # Dividir por oraciones
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current_chunk = ""

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            # Si la oración sola es muy larga, dividirla por comas o forzar corte
            if len(sentence) > self.MAX_CHUNK_LENGTH:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = ""

                # Intentar dividir por comas
                parts = sentence.split(', ')
                temp_chunk = ""
                for part in parts:
                    if len(temp_chunk) + len(part) < self.MAX_CHUNK_LENGTH:
                        temp_chunk += (", " if temp_chunk else "") + part
                    else:
                        if temp_chunk:
                            chunks.append(temp_chunk.strip())
                        temp_chunk = part
                if temp_chunk:
                    chunks.append(temp_chunk.strip())
            elif len(current_chunk) + len(sentence) + 1 < self.MAX_CHUNK_LENGTH:
                current_chunk += (" " if current_chunk else "") + sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence

        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks if chunks else [text]

    def _translate_chunk(self, text: str, src_code: str, tgt_code: str) -> str:
        """Traduce un chunk individual."""
        self.tokenizer.src_lang = src_code
        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True
        )

        if torch.cuda.is_available():
            inputs = {k: v.cuda() for k, v in inputs.items()}

        translated_tokens = self.model.generate(
            **inputs,
            forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(tgt_code),
            max_length=1024,
            num_beams=4,
            early_stopping=True
        )

        return self.tokenizer.decode(translated_tokens[0], skip_special_tokens=True)

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Traduce texto del idioma origen al destino.
        Maneja textos largos dividiéndolos en chunks.
        """
        if source_lang not in self.LANG_CODES:
            raise ValueError(f"Idioma origen no soportado: {source_lang}")
        if target_lang not in self.LANG_CODES:
            raise ValueError(f"Idioma destino no soportado: {target_lang}")
        if source_lang == target_lang:
            return text

        self._load_model()

        src_code = self.LANG_CODES[source_lang]
        tgt_code = self.LANG_CODES[target_lang]

        # Preservar estructura de párrafos
        paragraphs = text.split('\n')
        translated_paragraphs = []

        for para in paragraphs:
            para = para.strip()
            if not para:
                translated_paragraphs.append("")
                continue

            # Dividir párrafos largos en chunks
            chunks = self._split_into_chunks(para)
            translated_chunks = []

            for chunk in chunks:
                if chunk:
                    translated = self._translate_chunk(chunk, src_code, tgt_code)
                    translated_chunks.append(translated)

            translated_paragraphs.append(" ".join(translated_chunks))

        return '\n'.join(translated_paragraphs)
