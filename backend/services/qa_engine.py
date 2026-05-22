"""
RAG-based Q&A engine for contract document querying.

Uses ChromaDB for vector storage, OpenAI embeddings for text vectorization,
and GPT-4 for generating cited answers from retrieved document chunks.
"""

from typing import Optional
from openai import OpenAI


class QAEngine:
    """
    Retrieval-Augmented Generation (RAG) engine for contract Q&A.
    
    Indexes document text into ChromaDB collections, retrieves relevant
    chunks based on semantic similarity, and generates answers using GPT-4
    with source citations.
    """

    def __init__(self, api_key: str):
        """
        Initialize the QA engine with OpenAI API key and ChromaDB client.
        
        Args:
            api_key: Valid OpenAI API key for embeddings and GPT-4 access.
        """
        self.client = OpenAI(api_key=api_key)
        self.api_key = api_key
        self.collections = {}  # doc_id -> ChromaDB collection
        self._chroma_client = None

    def _get_chroma_client(self):
        """
        Lazily initialize the ChromaDB client.
        
        Returns:
            chromadb.Client: In-memory ChromaDB client instance.
        """
        if self._chroma_client is None:
            import chromadb
            self._chroma_client = chromadb.Client()
        return self._chroma_client

    def _get_embeddings(self, texts: list) -> list:
        """
        Generate embeddings for a list of text strings using OpenAI.
        
        Args:
            texts: List of text strings to embed.
            
        Returns:
            list: List of embedding vectors.
        """
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=texts
        )
        return [item.embedding for item in response.data]

    def index_document(self, doc_id: str, text: str) -> None:
        """
        Index a document's text for later retrieval.
        
        Splits the text into overlapping chunks using RecursiveCharacterTextSplitter,
        generates embeddings using text-embedding-3-small, and stores them in
        an in-memory ChromaDB collection.
        
        Args:
            doc_id: Unique identifier for the document.
            text: Full text content of the document to index.
            
        Raises:
            ValueError: If text is empty.
            Exception: If embedding generation or ChromaDB storage fails.
        """
        if not text or not text.strip():
            raise ValueError("Cannot index empty document text.")

        try:
            from langchain_text_splitters import RecursiveCharacterTextSplitter

            # Split text into chunks
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50,
                length_function=len,
                separators=["\n\n", "\n", ". ", " ", ""]
            )
            chunks = splitter.split_text(text)

            if not chunks:
                raise ValueError("Text splitting produced no chunks.")

            # Generate embeddings
            embeddings = self._get_embeddings(chunks)

            # Store in ChromaDB
            chroma_client = self._get_chroma_client()
            
            # Delete existing collection for this doc if it exists
            collection_name = f"doc_{doc_id.replace('-', '_')}"
            try:
                chroma_client.delete_collection(name=collection_name)
            except Exception:
                pass

            collection = chroma_client.create_collection(
                name=collection_name,
                metadata={"doc_id": doc_id}
            )

            # Add chunks to collection
            ids = [f"{doc_id}_chunk_{i}" for i in range(len(chunks))]
            collection.add(
                documents=chunks,
                embeddings=embeddings,
                ids=ids,
                metadatas=[{"chunk_index": i, "doc_id": doc_id} for i in range(len(chunks))]
            )

            self.collections[doc_id] = collection

        except ImportError as e:
            raise ImportError(
                f"Required dependency not found: {str(e)}. "
                f"Install with: pip install langchain-text-splitters chromadb"
            )
        except Exception as e:
            raise Exception(f"Failed to index document {doc_id}: {str(e)}")

    def query(self, question: str, doc_id: Optional[str] = None) -> dict:
        """
        Answer a question about indexed documents using RAG.
        
        Retrieves the top-4 most relevant text chunks from ChromaDB,
        sends them to GPT-4 along with the question, and generates
        an answer with source citations.
        
        Args:
            question: The user's natural language question.
            doc_id: Optional specific document ID to query. If None,
                    queries all indexed documents.
                    
        Returns:
            dict: Contains:
                - answer (str): GPT-4 generated answer
                - sources (list[dict]): Source chunks with text and metadata
                - confidence (str): Confidence level ('high', 'medium', 'low')
                
        Raises:
            ValueError: If no documents have been indexed.
            Exception: If retrieval or generation fails.
        """
        if not self.collections:
            raise ValueError(
                "No documents have been indexed yet. "
                "Please upload and analyze a document first."
            )

        try:
            # Determine which collections to search
            if doc_id and doc_id in self.collections:
                collections_to_search = {doc_id: self.collections[doc_id]}
            elif doc_id:
                raise ValueError(f"Document '{doc_id}' has not been indexed.")
            else:
                collections_to_search = self.collections

            # Generate embedding for the question
            question_embedding = self._get_embeddings([question])[0]

            # Retrieve relevant chunks from all target collections
            all_results = []
            for search_doc_id, collection in collections_to_search.items():
                results = collection.query(
                    query_embeddings=[question_embedding],
                    n_results=min(4, collection.count()),
                    include=["documents", "metadatas", "distances"]
                )

                if results and results["documents"] and results["documents"][0]:
                    for i, doc_text in enumerate(results["documents"][0]):
                        distance = results["distances"][0][i] if results["distances"] else 0
                        metadata = results["metadatas"][0][i] if results["metadatas"] else {}
                        all_results.append({
                            "text": doc_text,
                            "doc_id": search_doc_id,
                            "chunk_index": metadata.get("chunk_index", i),
                            "distance": distance
                        })

            # Sort by distance (lower is better) and take top 4
            all_results.sort(key=lambda x: x["distance"])
            top_results = all_results[:4]

            if not top_results:
                return {
                    "answer": "I could not find relevant information in the indexed documents to answer your question.",
                    "sources": [],
                    "confidence": "low"
                }

            # Build context from retrieved chunks
            context_parts = []
            sources = []
            for i, result in enumerate(top_results):
                context_parts.append(f"[Source {i+1}]: {result['text']}")
                sources.append({
                    "text": result["text"],
                    "doc_id": result["doc_id"],
                    "chunk_index": result["chunk_index"],
                    "relevance_score": round(1 - result["distance"], 3) if result["distance"] else 1.0
                })

            context = "\n\n".join(context_parts)

            # Generate answer using GPT-4
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a legal contract analysis assistant. Answer the user's "
                            "question based ONLY on the provided contract excerpts. "
                            "Cite your sources using [Source N] notation. "
                            "If the provided context does not contain enough information "
                            "to answer the question, clearly state that. "
                            "Be precise, professional, and thorough in your analysis."
                        )
                    },
                    {
                        "role": "user",
                        "content": (
                            f"Based on the following contract excerpts, please answer "
                            f"this question: {question}\n\n"
                            f"Contract Excerpts:\n{context}"
                        )
                    }
                ],
                temperature=0.2,
                max_tokens=1000
            )

            answer = response.choices[0].message.content

            # Determine confidence based on relevance scores
            avg_relevance = sum(s.get("relevance_score", 0) for s in sources) / len(sources) if sources else 0
            if avg_relevance > 0.7:
                confidence = "high"
            elif avg_relevance > 0.4:
                confidence = "medium"
            else:
                confidence = "low"

            return {
                "answer": answer,
                "sources": sources,
                "confidence": confidence
            }

        except ValueError:
            raise
        except Exception as e:
            raise Exception(f"Query failed: {str(e)}")
