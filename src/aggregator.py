"""
Data Aggregator

聚合特征和情绪分析结果。
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from collections import defaultdict, Counter


class Aggregator:
    """数据聚合器，聚合特征和情绪分析结果"""

    def __init__(self):
        """初始化聚合器"""
        pass

    def aggregate_features(self, extracted_features: Dict[str, Any]) -> Dict[str, Any]:
        """
        聚合提取的特征

        Args:
            extracted_features: 提取的特征字典

        Returns:
            聚合后的特征
        """
        features = {}

        # 时间特征
        if 'time' in extracted_features:
            time_features = extracted_features['time']
            features.update({
                'total_commits': time_features.get('total_commits', 0),
                'days_span': time_features.get('days_span', 0),
                'avg_commits_per_day': time_features.get('avg_commits_per_day', 0),
                'avg_commits_per_week': time_features.get('avg_commits_per_week', 0),
                'avg_commits_per_month': time_features.get('avg_commits_per_month', 0)
            })

        # 消息长度特征
        if 'message_length' in extracted_features:
            length_features = extracted_features['message_length']
            features.update({
                'total_messages': length_features.get('total_messages', 0),
                'avg_length': length_features.get('avg_length', 0),
                'max_length': length_features.get('max_length', 0),
                'min_length': length_features.get('min_length', 0),
                'total_chars': length_features.get('total_chars', 0)
            })

        # 作者信息
        if 'author_info' in extracted_features:
            author_info = extracted_features['author_info']
            features.update({
                'unique_authors': author_info.get('unique_authors', 0),
                'top_authors': author_info.get('authors', [])[:5]
            })

        return features

    def aggregate_emotions(self, emotion_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        聚合情绪分析结果

        Args:
            emotion_results: 情绪分析结果列表

        Returns:
            聚合后的情绪信息
        """
        if not emotion_results:
            return {
                'total_analyzed': 0,
                'emotion_distribution': {},
                'avg_score': 0.0,
                'top_emotions': []
            }

        # 按时间线聚合
        timeline = defaultdict(list)

        for result in emotion_results:
            timestamp = result.get('timestamp', '')
            if timestamp:
                try:
                    dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                    key = dt.strftime('%Y-%m-%d')
                except ValueError:
                    key = 'unknown'
            else:
                key = 'unknown'

            timeline[key].append(result)

        # 计算每个时间点的情绪分布
        timeline_data = []

        for date in sorted(timeline.keys()):
            date_results = timeline[date]

            emotion_counts = Counter()
            total_score = 0.0

            for result in date_results:
                emotion = result.get('emotion', 'unknown')
                emotion_counts[emotion] += 1
                total_score += result.get('score', 0.0)

            date_data = {
                'date': date,
                'total_commits': len(date_results),
                'emotion_distribution': dict(emotion_counts),
                'avg_score': round(total_score / len(date_results), 4) if date_results else 0.0
            }

            timeline_data.append(date_data)

        # 全局统计
        emotion_counts = Counter()
        total_score = 0.0

        for result in emotion_results:
            emotion = result.get('emotion', 'unknown')
            emotion_counts[emotion] += 1
            total_score += result.get('score', 0.0)

        emotion_distribution = dict(emotion_counts)
        avg_score = round(total_score / len(emotion_results), 4) if emotion_results else 0.0

        top_emotions = [
            {'emotion': emotion, 'count': count}
            for emotion, count in emotion_counts.most_common(5)
        ]

        return {
            'total_analyzed': len(emotion_results),
            'emotion_distribution': emotion_distribution,
            'avg_score': avg_score,
            'top_emotions': top_emotions,
            'timeline': timeline_data,
            'timeline_summary': {
                'total_days': len(timeline_data),
                'total_commits': sum(day['total_commits'] for day in timeline_data)
            }
        }

    def generate_summary(self, emotion_results: List[Dict[str, Any]]) -> str:
        """
        生成情绪摘要

        Args:
            emotion_results: 情绪分析结果列表

        Returns:
            摘要文本
        """
        if not emotion_results:
            return "没有可分析的情绪数据。"

        # 获取整体情绪分布
        emotion_distribution = Counter(
            result.get('emotion', 'unknown')
            for result in emotion_results
        )

        # 获取最高频的情绪
        top_emotion = emotion_distribution.most_common(1)[0]

        # 获取平均分数
        avg_score = sum(
            result.get('score', 0.0)
            for result in emotion_results
        ) / len(emotion_results)

        # 生成摘要
        summary = f"""
情绪分析摘要
{'=' * 50}

总分析数量: {len(emotion_results)}
平均情绪分数: {avg_score:.4f}

主要情绪分布:
"""

        for emotion, count in emotion_distribution.most_common(5):
            percentage = (count / len(emotion_results)) * 100
            summary += f"  {emotion}: {count} ({percentage:.1f}%)\n"

        summary += f"\n最常见情绪: {top_emotion[0]} ({top_emotion[1]} 次)"

        return summary.strip()

    def generate_timeline(self, emotion_results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        生成情绪时间线

        Args:
            emotion_results: 情绪分析结果列表

        Returns:
            时间线数据
        """
        if not emotion_results:
            return []

        # 按日期聚合
        daily_data = defaultdict(lambda: {
            'date': '',
            'commits': 0,
            'emotions': Counter(),
            'scores': []
        })

        for result in emotion_results:
            timestamp = result.get('timestamp', '')
            if timestamp:
                try:
                    dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                    date = dt.strftime('%Y-%m-%d')
                except ValueError:
                    continue
            else:
                continue

            day = daily_data[date]
            day['date'] = date
            day['commits'] += 1
            day['emotions'][result.get('emotion', 'unknown')] += 1
            day['scores'].append(result.get('score', 0.0))

        # 转换为列表
        timeline = []

        for date, data in sorted(daily_data.items()):
            avg_score = sum(data['scores']) / len(data['scores']) if data['scores'] else 0.0
            dominant_emotion = data['emotions'].most_common(1)[0][0] if data['emotions'] else 'unknown'

            timeline.append({
                'date': date,
                'commits': data['commits'],
                'dominant_emotion': dominant_emotion,
                'avg_score': round(avg_score, 4),
                'emotion_distribution': dict(data['emotions'])
            })

        return timeline

    def combine_features_and_emotions(
        self,
        extracted_features: Dict[str, Any],
        emotion_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        组合特征和情绪分析结果

        Args:
            extracted_features: 提取的特征
            emotion_results: 情绪分析结果

        Returns:
            组合后的完整分析结果
        """
        return {
            'features': self.aggregate_features(extracted_features),
            'emotions': self.aggregate_emotions(emotion_results),
            'summary': self.generate_summary(emotion_results),
            'timeline': self.generate_timeline(emotion_results)
        }

    def generate_report(self, combined_data: Dict[str, Any]) -> str:
        """
        生成完整报告

        Args:
            combined_data: 组合后的数据

        Returns:
            报告文本
        """
        report = """
Git Emotion Analyzer - 分析报告
{'=' * 60}

"""

        # 基本信息
        features = combined_data.get('features', {})
        emotions = combined_data.get('emotions', {})

        report += "【基本信息】\n"
        report += f"总提交数: {features.get('total_commits', 0)}\n"
        report += f"分析天数: {emotions.get('timeline_summary', {}).get('total_days', 0)}\n"
        report += f"唯一作者: {features.get('unique_authors', 0)}\n"
        report += "\n"

        # 情绪分布
        report += "【情绪分布】\n"
        for emotion, count in emotions.get('emotion_distribution', {}).items():
            percentage = (count / emotions.get('total_analyzed', 1)) * 100
            report += f"  {emotion}: {count} ({percentage:.1f}%)\n"
        report += "\n"

        # 时间线摘要
        report += "【时间线摘要】\n"
        timeline = emotions.get('timeline', [])
        if timeline:
            report += f"  总时间跨度: {len(timeline)} 天\n"
            report += f"  总提交数: {emotions.get('timeline_summary', {}).get('total_commits', 0)}\n"
            report += f"  平均每日提交: {emotions.get('timeline_summary', {}).get('total_commits', 0) / len(timeline):.2f}\n"
        else:
            report += "  暂无时间线数据\n"
        report += "\n"

        # 摘要
        report += "【分析摘要】\n"
        report += combined_data.get('summary', '')

        return report.strip()