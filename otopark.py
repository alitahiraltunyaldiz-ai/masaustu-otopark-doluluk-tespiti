"""Select parking cells automatically and save the occupancy results."""

from argparse import ArgumentParser
from pathlib import Path

import cv2
import numpy as np


FOLDER = Path(__file__).resolve().parent
DEFAULT_PHOTO = "test_6.jpg"
DEFAULT_REFERENCE = "D01_normal"
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")
ROWS = 2
COLUMNS = 3
CELL_SIZE = 200
MARGIN = 10
CANNY_MARGIN = 7
BACKGROUND_THRESHOLD = 0.10
# Measured inside the 200-pixel cells after perspective correction.
CANNY_THRESHOLD = 0.003


def find_photo(path):
    candidates = [path]
    if path.suffix.lower() not in IMAGE_EXTENSIONS:
        candidates.extend(path.with_name(path.name + extension) for extension in IMAGE_EXTENSIONS)

    for folder in (Path.cwd(), FOLDER):
        for candidate in candidates:
            photo = folder / candidate
            if photo.is_file():
                return photo

    raise FileNotFoundError(f"Fotograf bulunamadi: {path}")


def read_image(path):
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
    if image is None:
        raise ValueError(f"Fotograf okunamadi: {path}")
    return image


def find_reference(photo_path):
    suffix = photo_path.stem.rsplit("_", 1)[-1].lower()
    references_by_suffix = {
        "normal": "D01_normal",
        "golge": "D01_golge",
        "deg": "D01_deg",
        "edge": "D01_normal",
        "degedge": "D01_deg",
    }
    reference_name = references_by_suffix.get(suffix, DEFAULT_REFERENCE)

    for folder in (photo_path.parent, FOLDER):
        for extension in IMAGE_EXTENSIONS:
            reference = folder / (reference_name + extension)
            if reference.is_file():
                return reference

    raise FileNotFoundError(f"Bos referans fotografi bulunamadi: {reference_name}")


def rectify_grid(image):
    height, width = image.shape[:2]
    detection_width = min(width, 900)
    detection_height = max(1, round(height * detection_width / width))
    preview = cv2.resize(image, (detection_width, detection_height), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(preview, cv2.COLOR_BGR2GRAY)

    # Connect small breaks in the drawn grid before finding its outline.
    mask = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 8
    )
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    output_width = COLUMNS * CELL_SIZE
    output_height = ROWS * CELL_SIZE
    target = np.float32([
        [0, 0], [output_width - 1, 0],
        [output_width - 1, output_height - 1], [0, output_height - 1],
    ])

    for contour in sorted(contours, key=cv2.contourArea, reverse=True):
        hull = cv2.convexHull(contour)
        if cv2.contourArea(hull) < 0.10 * gray.size:
            continue
        outline = cv2.approxPolyDP(hull, 0.015 * cv2.arcLength(hull, True), True)
        if len(outline) != 4:
            continue

        # The photos show the grid upright, with two corners above the other two.
        corners = outline.reshape(4, 2)
        top, bottom = np.split(corners[corners[:, 1].argsort()], 2)
        source = np.vstack((
            top[top[:, 0].argsort()],
            bottom[bottom[:, 0].argsort()[::-1]],
        )).astype(np.float32)

        transform = cv2.getPerspectiveTransform(source, target)
        rectified = cv2.warpPerspective(preview, transform, (output_width, output_height))
        return rectified, preview, transform

    raise ValueError("Izgaranin dort dis kosesi bulunamadi.")


def prepare_image(path):
    photo = read_image(path)
    try:
        return rectify_grid(photo)
    except ValueError as error:
        raise ValueError(f"{path.name}: {error}") from error


def canny_edges(gray):
    return cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)


def draw_status(image, x, y, number, occupied):
    color = (0, 0, 255) if occupied else (0, 155, 0)
    label = "DOLU" if occupied else "BOS"
    cv2.rectangle(
        image, (x + 2, y + 2), (x + CELL_SIZE - 3, y + CELL_SIZE - 3), color, 2
    )
    cv2.putText(
        image, f"P{number} {label}", (x + 8, y + 23),
        cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2
    )


def draw_selected_cells(preview, transform):
    marked = preview.copy()
    to_photo = np.linalg.inv(transform)
    for row in range(ROWS):
        for column in range(COLUMNS):
            x = column * CELL_SIZE
            y = row * CELL_SIZE
            right = min(x + CELL_SIZE, COLUMNS * CELL_SIZE - 1)
            bottom = min(y + CELL_SIZE, ROWS * CELL_SIZE - 1)
            points = np.float32([[
                (x, y), (right, y), (right, bottom), (x, bottom), (x + 12, y + 27),
            ]])
            projected = cv2.perspectiveTransform(points, to_photo)[0].round().astype(np.int32)
            cv2.polylines(marked, [projected[:4]], True, (255, 175, 0), 3, cv2.LINE_AA)
            label = f"P{row * COLUMNS + column + 1}"
            anchor = tuple(projected[4])
            cv2.putText(marked, label, anchor, cv2.FONT_HERSHEY_SIMPLEX, 0.64,
                        (255, 255, 255), 4, cv2.LINE_AA)
            cv2.putText(marked, label, anchor, cv2.FONT_HERSHEY_SIMPLEX, 0.64,
                        (25, 25, 25), 2, cv2.LINE_AA)
    return marked


def analyze(photo, reference):
    gray = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
    reference_gray = cv2.cvtColor(reference, cv2.COLOR_BGR2GRAY)
    difference = gray.astype(np.int16) - reference_gray.astype(np.int16)
    edge_difference = cv2.absdiff(canny_edges(gray), canny_edges(reference_gray))

    results = []
    for row in range(ROWS):
        for column in range(COLUMNS):
            x = column * CELL_SIZE
            y = row * CELL_SIZE
            interior = np.s_[
                y + MARGIN:y + CELL_SIZE - MARGIN,
                x + MARGIN:x + CELL_SIZE - MARGIN,
            ]
            region = difference[interior]
            # Removing the median compensates for a brightness shift within the cell.
            corrected = np.abs(region - np.median(region))
            background_ratio = float((corrected > 25).mean())
            edge_region = edge_difference[
                y + CANNY_MARGIN:y + CELL_SIZE - CANNY_MARGIN,
                x + CANNY_MARGIN:x + CELL_SIZE - CANNY_MARGIN,
            ]
            edge_ratio = float((edge_region != 0).mean())
            results.append((background_ratio, edge_ratio))

    return results


def show_count(image, empty_count):
    result = cv2.copyMakeBorder(image, 36, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(
        result, f"Bos: {empty_count} / {ROWS * COLUMNS}", (10, 25),
        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (160, 60, 0), 2
    )
    return result


def save_image(path, image):
    success, encoded = cv2.imencode(".png", image)
    if not success:
        raise ValueError(f"Sonuc kaydedilemedi: {path}")
    path.write_bytes(encoded.tobytes())


def occupancy_outputs(photo, reference, stem):
    scores = analyze(photo, reference)
    background = photo.copy()
    canny = photo.copy()
    empty_background = 0
    empty_canny = 0
    for index, (background_ratio, edge_ratio) in enumerate(scores):
        row, column = divmod(index, COLUMNS)
        x = column * CELL_SIZE
        y = row * CELL_SIZE
        number = index + 1
        occupied = background_ratio >= BACKGROUND_THRESHOLD
        occupied_canny = edge_ratio >= CANNY_THRESHOLD
        empty_background += int(not occupied)
        empty_canny += int(not occupied_canny)
        draw_status(background, x, y, number, occupied)
        draw_status(canny, x, y, number, occupied_canny)
        print(
            f"P{number} | Arka plan: {'DOLU' if occupied else 'BOS'} ({background_ratio:.1%})"
            f" | Canny: {'DOLU' if occupied_canny else 'BOS'} ({edge_ratio:.2%})"
        )

    total = ROWS * COLUMNS
    print(f"Arka plan: {empty_background} bos, {total - empty_background} dolu")
    print(f"Canny: {empty_canny} bos, {total - empty_canny} dolu")
    return [
        ("Arka plan", FOLDER / f"otopark_{stem}_arka_plan.png", show_count(background, empty_background)),
        ("Canny", FOLDER / f"otopark_{stem}_canny.png", show_count(canny, empty_canny)),
    ]


def main():
    parser = ArgumentParser(description="Park yerlerini otomatik bulur ve doluluk gorsellerini kaydeder.")
    parser.add_argument(
        "photo", nargs="?", type=Path, default=Path(DEFAULT_PHOTO),
        help=f"Islenecek fotograf (varsayilan: {DEFAULT_PHOTO}).",
    )
    parser.add_argument(
        "--sadece-kutular", action="store_true",
        help="Otomatik secilen kutulari kaydet, doluluk hesaplama.",
    )
    parser.add_argument("--no-show", action="store_true", help="Sonuc pencerelerini acma.")
    args = parser.parse_args()

    try:
        photo_path = find_photo(args.photo)
        photo, preview, transform = prepare_image(photo_path)
        boxes_path = FOLDER / f"otopark_{photo_path.stem}_kutular.png"
        outputs = [("Otomatik secilen park kutulari", boxes_path, draw_selected_cells(preview, transform))]
        if not args.sadece_kutular:
            reference, _, _ = prepare_image(find_reference(photo_path))
            outputs.extend(occupancy_outputs(photo, reference, photo_path.stem))
        for _, path, image in outputs:
            save_image(path, image)
            print(f"Kaydedildi: {path.name}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Hata: {error}\n")

    if not args.no_show:
        for title, _, image in outputs:
            cv2.imshow(title, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
