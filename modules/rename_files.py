import os
import re
import shutil

def rename_files(
    dir: str,
    pattern: str,
    new_pattern: str | None = None,
    sample_names: dict[str, str] | None = None,
    to_replace: bool = False
) -> None:
    """
    Rename or copy files using regular expressions and sample name mappings.

    Args:
        dir (str): Path to the directory containing files.
        pattern (str): Regular expression used to select files.
        new_pattern (str | None): Replacement pattern for matching filenames.
        sample_names (dict[str, str] | None): Dictionary for replacing sample names.
        to_replace (bool): If True, rename original files; otherwise, copy them.
    """
    for filename in os.listdir(dir):
        file_path = os.path.join(dir, filename)

        if not os.path.isfile(file_path):
            continue

        if not re.search(pattern, filename):
            continue

        new_name = filename

        if new_pattern is not None:
            new_name = re.sub(pattern, new_pattern, new_name, count=1)

        if sample_names is not None:
            for old_name, new_sample_name in sample_names.items():
                new_name = new_name.replace(old_name, new_sample_name)

        new_file = os.path.join(dir, new_name)

        if new_file == file_path:
            continue

        if os.path.exists(new_file):
            raise FileExistsError(f"File already exists: {new_file}")

        if to_replace:
            os.rename(file_path, new_file)
        else:
            shutil.copy(file_path, new_file)