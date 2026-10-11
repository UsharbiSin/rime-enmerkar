import xml.etree.ElementTree as ET
import urllib.request
import re

OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
OUTPUT_FILE = "enmerkar.dict.yaml"

# 𒈬𒋗𒆪𒌦: ₀₁₂₃₄₅₆₇₈₉ → 0123456789; ₓ → v
SUBSCRIPT_MAP = str.maketrans("₀₁₂₃₄₅₆₇₈₉ₓ", "0123456789v")


def clean_to_safe_ascii(raw_val):
    val = raw_val.lower()

    # 𒈬𒋗𒆪𒌦: ḫ→h; ṣ→c; ṭ→x; š→f; ŋ→j; ʾ→","; ś→o
    val = val.replace('ḫ', 'h')
    val = val.replace('ṣ', 'c')
    val = val.replace('ṭ', 'x')
    val = val.replace('š', 'f')
    val = val.replace('ŋ', 'j')
    val = val.replace('ʾ', ',')
    val = val.replace('ś', 'o')

    # 𒆠𒈠𒁾𒋗𒆪𒌦
    val = val.translate(SUBSCRIPT_MAP)

    # 𒋢𒄴: [^a-z0-9,]
    val = re.sub(r'[^a-z0-9,]', '', val)
    return val


def get_tag_name(elem):
    return elem.tag.split('}')[-1]


def build_dict_from_ogsl():
    print("正在下载并转换 OGSL 数据...")
    try:
        req = urllib.request.Request(OGSL_XML_URL)
        with urllib.request.urlopen(req) as response:
            xml_data = response.read()
    except Exception as e:
        print(f"下载失败: {e}")
        return

    root = ET.fromstring(xml_data)
    rime_entries = set()

    for sign in root.iter():
        if get_tag_name(sign) == 'sign':
            cuneiform_char = ""
            for child in sign:
                if get_tag_name(child) == 'utf8':
                    hex_str = child.get('hex', '')
                    if hex_str:
                        hex_parts = hex_str.split('.')
                        try:
                            cuneiform_char = "".join(
                                [chr(int(p.replace('x', ''), 16)) for p in hex_parts if p])
                        except ValueError:
                            pass
                    break

            if not cuneiform_char:
                continue

            for child in sign:
                if get_tag_name(child) == 'v':
                    raw_val = child.get('n', '')
                    if raw_val:
                        rime_code = clean_to_safe_ascii(raw_val)
                        if rime_code:
                            rime_entries.add(f"{cuneiform_char}\t{rime_code}")

    if len(rime_entries) > 0:
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write(
                "---\nname: enmerkar\nversion: \"4.0 (Crash-Free)\"\nsort: by_weight\nuse_preset_vocabulary: false\n...\n")
            for entry in sorted(rime_entries):
                f.write(entry + "\n")
        print(f"🎉 成功！纯 ASCII 防闪退字典已生成。")


if __name__ == "__main__":
    build_dict_from_ogsl()
