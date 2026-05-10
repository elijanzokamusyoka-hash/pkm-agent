from database import SessionLocal, Note
from embedding import get_embedding
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeAgent:

    def __init__(self):
        self.db = SessionLocal()

    def add_note(self, title, content, tags=""):
        note = Note(
            title=title,
            content=content,
            tags=tags
        )

        self.db.add(note)
        self.db.commit()
        self.db.refresh(note)

        return {
            "message": "笔记添加成功",
            "id": note.id
        }

    def get_notes(self):
        notes = self.db.query(Note).all()

        result = []

        for note in notes:
            result.append({
                "id": note.id,
                "title": note.title,
                "content": note.content,
                "tags": note.tags
            })

        return result

    def delete_note(self, note_id):
        note = self.db.query(Note).filter(Note.id == note_id).first()

        if not note:
            return {"error": "笔记不存在"}

        self.db.delete(note)
        self.db.commit()

        return {"message": "删除成功"}

    def semantic_search(self, query, top_k=3):

        notes = self.db.query(Note).all()

        if not notes:
            return []

        query_embedding = get_embedding(query)

        similarities = []

        for note in notes:
            text = note.title + " " + note.content

            note_embedding = get_embedding(text)

            sim = cosine_similarity(
                [query_embedding],
                [note_embedding]
            )[0][0]

            similarities.append((sim, note))

        similarities.sort(reverse=True, key=lambda x: x[0])

        results = []

        for sim, note in similarities[:top_k]:
            results.append({
                "score": float(sim),
                "id": note.id,
                "title": note.title,
                "content": note.content,
                "tags": note.tags
            })

        return results

    def generate_learning_plan(self, topic):

        plan = {
            "topic": topic,
            "steps": [
                f"1. 学习 {topic} 基础概念",
                f"2. 阅读 {topic} 核心资料",
                f"3. 完成 {topic} 实践项目",
                f"4. 总结 {topic} 学习笔记",
                f"5. 进行 {topic} 知识复习"
            ]
        }

        return plan
