"""
Document parser service for extracting text from uploaded contract files.

Supports PDF (via pdfplumber), DOCX (via python-docx), and plain text files.
Returns structured results with text content, page counts, and metadata.
"""

import os
from datetime import datetime


class DocumentParser:
    """
    Parses uploaded document files and extracts their text content.
    
    Supports the following file formats:
    - PDF (.pdf) — uses pdfplumber for text extraction
    - DOCX (.docx) — uses python-docx for paragraph extraction
    - TXT (.txt) — reads file directly as plain text
    """

    def parse(self, file_path: str, file_type: str) -> dict:
        """
        Parse a document file and extract its text content.
        
        Args:
            file_path: Absolute path to the document file.
            file_type: File extension without dot (e.g., 'pdf', 'docx', 'txt').
            
        Returns:
            dict: Contains 'text' (str), 'pages' (int), and 'metadata' (dict)
                  with file information and parsing details.
                  
        Raises:
            ValueError: If the file type is not supported.
            FileNotFoundError: If the file path does not exist.
            Exception: If parsing fails for any reason, with descriptive message.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_type = file_type.lower().strip(".")
        
        metadata = {
            "file_path": file_path,
            "file_type": file_type,
            "file_size_bytes": os.path.getsize(file_path),
            "parsed_at": datetime.utcnow().isoformat() + "Z"
        }

        if file_type == "pdf":
            return self._parse_pdf(file_path, metadata)
        elif file_type == "docx":
            return self._parse_docx(file_path, metadata)
        elif file_type == "txt":
            return self._parse_txt(file_path, metadata)
        else:
            raise ValueError(
                f"Unsupported file type: '{file_type}'. "
                f"Supported types are: pdf, docx, txt"
            )

    def _parse_pdf(self, file_path: str, metadata: dict) -> dict:
        """
        Extract text from a PDF file using pdfplumber.
        
        Args:
            file_path: Path to the PDF file.
            metadata: Base metadata dict to augment with PDF-specific info.
            
        Returns:
            dict: Parsed result with text, page count, and metadata.
        """
        try:
            import pdfplumber
            
            text_parts = []
            page_count = 0
            
            with pdfplumber.open(file_path) as pdf:
                page_count = len(pdf.pages)
                metadata["pdf_metadata"] = pdf.metadata or {}
                
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)
            
            full_text = "\n\n".join(text_parts)
            
            if not full_text.strip():
                metadata["warning"] = "PDF appears to contain no extractable text (may be scanned/image-based)"
            
            return {
                "text": full_text,
                "pages": page_count,
                "metadata": metadata
            }
            
        except ImportError:
            raise ImportError(
                "pdfplumber is required for PDF parsing. "
                "Install it with: pip install pdfplumber"
            )
        except Exception as e:
            raise Exception(f"Failed to parse PDF file: {str(e)}")

    def _parse_docx(self, file_path: str, metadata: dict) -> dict:
        """
        Extract text from a DOCX file using python-docx.
        
        Args:
            file_path: Path to the DOCX file.
            metadata: Base metadata dict to augment with DOCX-specific info.
            
        Returns:
            dict: Parsed result with text, estimated page count, and metadata.
        """
        try:
            from docx import Document
            
            doc = Document(file_path)
            
            # Extract core properties if available
            try:
                core_props = doc.core_properties
                metadata["docx_metadata"] = {
                    "author": core_props.author or "",
                    "title": core_props.title or "",
                    "created": str(core_props.created) if core_props.created else "",
                    "modified": str(core_props.modified) if core_props.modified else "",
                }
            except Exception:
                metadata["docx_metadata"] = {}
            
            # Extract text from all paragraphs
            paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
            full_text = "\n\n".join(paragraphs)
            
            # Estimate page count (roughly 3000 characters per page)
            estimated_pages = max(1, len(full_text) // 3000 + 1)
            
            return {
                "text": full_text,
                "pages": estimated_pages,
                "metadata": metadata
            }
            
        except ImportError:
            raise ImportError(
                "python-docx is required for DOCX parsing. "
                "Install it with: pip install python-docx"
            )
        except Exception as e:
            raise Exception(f"Failed to parse DOCX file: {str(e)}")

    def _parse_txt(self, file_path: str, metadata: dict) -> dict:
        """
        Read text from a plain text file.
        
        Args:
            file_path: Path to the TXT file.
            metadata: Base metadata dict to augment.
            
        Returns:
            dict: Parsed result with text, estimated page count, and metadata.
        """
        try:
            # Try UTF-8 first, then fall back to latin-1
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    full_text = f.read()
                metadata["encoding"] = "utf-8"
            except UnicodeDecodeError:
                with open(file_path, "r", encoding="latin-1") as f:
                    full_text = f.read()
                metadata["encoding"] = "latin-1"
            
            # Estimate page count
            estimated_pages = max(1, len(full_text) // 3000 + 1)
            
            return {
                "text": full_text,
                "pages": estimated_pages,
                "metadata": metadata
            }
            
        except Exception as e:
            raise Exception(f"Failed to parse TXT file: {str(e)}")
