import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from ..hb_client import client as hibiki_client
from ..config import settings


async def translate_text(text: str, source_lang: str, target_lang: str) -> tuple[str, int]:
    return await hibiki_client.translate_text(text=text, source_lang=source_lang, target_lang=target_lang)


def translate_audio_file_with_moshi(input_file: Path) -> Path:
    """
    Appelle moshi (Python module) en sous-processus pour traduire un fichier audio en anglais.
    Retourne le chemin du fichier WAV de sortie.
    """
    if shutil.which("python") is None:
        raise RuntimeError("Python introuvable dans l'environnement pour exécuter moshi")

    with tempfile.TemporaryDirectory() as tmpdir:
        out_file = Path(tmpdir) / "out_en.wav"
        cmd = [
            "python",
            "-m",
            "moshi.run_inference",
            str(input_file),
            str(out_file),
            "--hf-repo",
            settings.hibiki_hf_repo,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(f"moshi a échoué: {proc.stderr}")
        # Déplacer le fichier dans un emplacement stable (tmp global)
        final_out = Path(tempfile.gettempdir()) / f"hibiki_translated_{next(tempfile._get_candidate_names())}.wav"  # type: ignore[attr-defined]
        shutil.move(str(out_file), final_out)
        return final_out


