import os

# =========================
# 🔧 Research Metadata
# =========================
PROJECT_NAME = "research-project-2026"
ORCID_ID = "https://orcid.org/0009-0008-6328-3390"  


def initialize_ecosystem():
    print("🚀 Initializing Research Project...")

    # =========================
    # 📁 1. 创建目录结构
    # =========================
    directories = [
        "data/raw",
        "data/processed",
        "scripts",
        "bib",
        "docs"
    ]

    for folder in directories:
        os.makedirs(folder, exist_ok=True)
        print(f"✅ Created: {folder}")

    # =========================
    # 📄 2. 自动生成 README.md
    # =========================
    readme_content = f"""# {PROJECT_NAME}

## 📌 Researcher Information
- **ORCID:** {ORCID_ID}

## 📂 Project Structure
```
├── data/
│   ├── raw/          # 原始数据
│   └── processed/    # 处理后数据
├── scripts/          # 分析脚本
├── bib/              # 参考文献
└── docs/             # 文档
```

## 🚀 Getting Started
1. 将原始数据放入 `data/raw/`
2. 在 `scripts/` 中编写分析代码
3. 运行 `python scripts/main.py`
"""

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("✅ Created: README.md")

    print("🎉 Research project initialized successfully!")


if __name__ == "__main__":
    initialize_ecosystem()