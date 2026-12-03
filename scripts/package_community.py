"""Export the committed public Kavform skill as a portable ZIP."""
import argparse
import io
import subprocess
import tarfile
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL_TREE = 'HEAD:skills/apple-design-pro'


def build(output: Path) -> None:
    source = subprocess.check_output(
        ['git', 'archive', '--format=tar', SKILL_TREE], cwd=ROOT
    )
    with tarfile.open(fileobj=io.BytesIO(source), mode='r:') as tree:
        members = sorted(tree.getmembers(), key=lambda member: member.name)
        if not any(member.isfile() and member.name == 'SKILL.md' for member in members):
            raise ValueError('The public skill has no root SKILL.md.')
        for member in members:
            if not (member.isfile() or member.isdir()):
                raise ValueError(f'Unsupported entry in public skill: {member.name}')

        # Fixed timestamps, permissions and no compressor-version dependency.
        with ZipFile(output, 'x', compression=ZIP_STORED) as package:
            for member in members:
                if member.isfile():
                    info = ZipInfo(member.name)
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    with tree.extractfile(member) as file:
                        package.writestr(info, file.read())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='New ZIP path; will not overwrite it')
    args = parser.parse_args()
    try:
        build(args.output)
    except FileExistsError:
        parser.exit(1, f'Output already exists: {args.output}\n')
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'Could not export Community: {error}\n')


if __name__ == '__main__':
    main()
