"""
Emotion Analyzer

使用 Hugging Face Transformers 实现情绪分析功能。
"""

from transformers import pipeline
from typing import List, Dict, Any, Optional
import torch
import hashlib
from cache import ModelCache


class EmotionAnalyzer:
    """情绪分析器，使用预训练模型分析文本情绪"""

    def __init__(
        self,
        model_name: str = "j-hartmann/emotion-english-distilroberta-base",
        device: Optional[str] = None
    ):
        """
        初始化情绪分析器

        Args:
            model_name: 模型名称
            device: 设备（cpu/cuda），None 自动选择
        """
        self.model_name = model_name
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")

        print(f"加载情绪分析模型: {model_name}")
        print(f"使用设备: {self.device}")

        self.pipeline = pipeline(
            "text-classification",
            model=model_name,
            device=0 if self.device == "cuda" else -1,
            top_k=None
        )

        # 模型缓存
        self._model_cache = {}

        # 结果缓存
        self._result_cache = ModelCache()

    def _get_cache_key(self, text: str) -> str:
        """
        生成文本的缓存键

        Args:
            text: 要分析的文本

        Returns:
            缓存键
        """
        return hashlib.md5(text.encode()).hexdigest()

    def analyze_message(self, message: str) -> Dict[str, Any]:
        """
        分析单个消息的情绪

        Args:
            message: 要分析的消息

        Returns:
            情绪分析结果
        """
        if not message or not message.strip():
            return {
                "emotion": "neutral",
                "score": 0.0,
                "labels": []
            }

        # 检查缓存
        cache_key = self._get_cache_key(message)
        cached_result = self._result_cache.get_emotion(message)
        if cached_result:
            return cached_result

        # 分析情绪
        results = self.pipeline(message, max_length=512, truncation=True)

        # 提取最高置信度的情绪
        emotion_dict = {}
        for result in results[0]:
            emotion_dict[result['label']] = result['score']

        # 获取最高置信度的情绪
        top_emotion = max(emotion_dict.items(), key=lambda x: x[1])

        result = {
            "emotion": top_emotion[0],
            "score": round(top_emotion[1], 4),
            "labels": {k: round(v, 4) for k, v in emotion_dict.items()}
        }

        # 缓存结果
        self._result_cache.set_emotion(message, result)

        return result

    def analyze_commits(
        self,
        commits: List[Dict[str, Any]],
        batch_size: int = 32
    ) -> List[Dict[str, Any]]:
        """
        批量分析 commits 的情绪

        Args:
            commits: commit 列表
            batch_size: 批量大小

        Returns:
            情绪分析结果列表
        """
        if not commits:
            return []

        results = []
        commit_messages = []

        for commit in commits:
            commit_message = commit.get('commit', {}).get('message', '').strip()
            if commit_message:
                commit_messages.append({
                    'commit': commit,
                    'message': commit_message
                })

        # 批量分析
        for i in range(0, len(commit_messages), batch_size):
            batch = commit_messages[i:i+batch_size]
            batch_messages = [item['message'] for item in batch]

            try:
                batch_results = self.pipeline(
                    batch_messages,
                    max_length=512,
                    truncation=True,
                    batch_size=batch_size
                )

                for item, result in zip(batch, batch_results):
                    commit = item['commit']

                    # 提取最高置信度的情绪
                    emotion_dict = {}
                    for r in result:
                        emotion_dict[r['label']] = r['score']

                    top_emotion = max(emotion_dict.items(), key=lambda x: x[1])

                    result_data = {
                        "commit_sha": commit.get('sha', ''),
                        "commit_message": item['message'][:100] + '...' if len(item['message']) > 100 else item['message'],
                        "emotion": top_emotion[0],
                        "score": round(top_emotion[1], 4),
                        "labels": {k: round(v, 4) for k, v in emotion_dict.items()},
                        "timestamp": commit.get('commit', {}).get('author', {}).get('date', '')
                    }

                    results.append(result_data)

            except Exception as e:
                print(f"批量分析失败: {e}")
                # 单个分析
                for item in batch:
                    commit = item['commit']
                    message = item['message']

                    result = self.analyze_message(message)

                    result_data = {
                        "commit_sha": commit.get('sha', ''),
                        "commit_message": message[:100] + '...' if len(message) > 100 else message,
                        "emotion": result['emotion'],
                        "score": result['score'],
                        "labels": result['labels'],
                        "timestamp": commit.get('commit', {}).get('author', {}).get('date', '')
                    }

                    results.append(result_data)

        return results

    def analyze_messages_batch(self, messages: List[str]) -> List[Dict[str, Any]]:
        """
        批量分析消息列表的情绪

        Args:
            messages: 消息列表

        Returns:
            情绪分析结果列表
        """
        if not messages:
            return []

        results = []

        for i in range(0, len(messages), batch_size):
            batch = messages[i:i+batch_size]

            try:
                batch_results = self.pipeline(
                    batch,
                    max_length=512,
                    truncation=True,
                    batch_size=batch_size
                )

                for result in batch_results:
                    emotion_dict = {}
                    for r in result:
                        emotion_dict[r['label']] = r['score']

                    top_emotion = max(emotion_dict.items(), key=lambda x: x[1])

                    result_data = {
                        "emotion": top_emotion[0],
                        "score": round(top_emotion[1], 4),
                        "labels": {k: round(v, 4) for k, v in emotion_dict.items()}
                    }

                    results.append(result_data)

            except Exception as e:
                print(f"批量分析失败: {e}")
                # 单个分析
                for message in batch:
                    result = self.analyze_message(message)
                    results.append(result)

        return results

    def get_emotion_statistics(
        self,
        emotion_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        获取情绪统计信息

        Args:
            emotion_results: 情绪分析结果列表

        Returns:
            情绪统计信息
        """
        if not emotion_results:
            return {
                'total_analyzed': 0,
                'emotion_distribution': {},
                'avg_score': 0.0,
                'top_emotions': []
            }

        emotion_counts = Counter()
        total_score = 0.0

        for result in emotion_results:
            emotion = result.get('emotion', 'unknown')
            emotion_counts[emotion] += 1
            total_score += result.get('score', 0.0)

        emotion_distribution = {
            emotion: count for emotion, count in emotion_counts.items()
        }

        avg_score = total_score / len(emotion_results) if emotion_results else 0.0

        top_emotions = [
            {'emotion': emotion, 'count': count}
            for emotion, count in emotion_counts.most_common(5)
        ]

        return {
            'total_analyzed': len(emotion_results),
            'emotion_distribution': emotion_distribution,
            'avg_score': round(avg_score, 4),
            'top_emotions': top_emotions
        }

    def clear_cache(self):
        """清空模型缓存"""
        self._model_cache.clear()

    def __del__(self):
        """析构函数，释放资源"""
        try:
            del self.pipeline
        except:
            pass