"""
Feature Extractor

从 commit 历史中提取各种特征。
"""

from typing import List, Dict, Any
from datetime import datetime
from collections import defaultdict, Counter


class FeatureExtractor:
    """特征提取器，提取 commit 历史的各种特征"""

    def __init__(self):
        """初始化特征提取器"""
        pass

    def extract_frequency(
        self,
        commits: List[Dict[str, Any]],
        period: str = 'day'
    ) -> Dict[str, int]:
        """
        提取 commit 频率特征

        Args:
            commits: commit 列表
            period: 统计周期（day/week/month）

        Returns:
            {时间点: 提交次数} 字典
        """
        if not commits:
            return {}

        frequency = defaultdict(int)

        for commit in commits:
            commit_date = commit.get('commit', {}).get('author', {}).get('date', '')
            if not commit_date:
                continue

            try:
                dt = datetime.fromisoformat(commit_date.replace('Z', '+00:00'))
            except ValueError:
                continue

            if period == 'day':
                key = dt.strftime('%Y-%m-%d')
            elif period == 'week':
                key = dt.strftime('%Y-W%W')
            elif period == 'month':
                key = dt.strftime('%Y-%m')
            else:
                key = dt.strftime('%Y-%m-%d')

            frequency[key] += 1

        return dict(frequency)

    def extract_time_features(self, commits: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        提取时间特征

        Args:
            commits: commit 列表

        Returns:
            时间特征字典
        """
        if not commits:
            return {
                'total_commits': 0,
                'first_commit_date': None,
                'last_commit_date': None,
                'days_span': 0,
                'avg_commits_per_day': 0,
                'avg_commits_per_week': 0,
                'avg_commits_per_month': 0
            }

        dates = []
        for commit in commits:
            commit_date = commit.get('commit', {}).get('author', {}).get('date', '')
            if not commit_date:
                continue

            try:
                dt = datetime.fromisoformat(commit_date.replace('Z', '+00:00'))
                dates.append(dt)
            except ValueError:
                continue

        if not dates:
            return {
                'total_commits': 0,
                'first_commit_date': None,
                'last_commit_date': None,
                'days_span': 0,
                'avg_commits_per_day': 0,
                'avg_commits_per_week': 0,
                'avg_commits_per_month': 0
            }

        dates.sort()

        first_date = dates[0]
        last_date = dates[-1]
        days_span = (last_date - first_date).days + 1

        total_commits = len(dates)

        avg_commits_per_day = total_commits / days_span if days_span > 0 else 0

        # 计算周数
        weeks_span = (last_date - first_date).days // 7 + 1
        avg_commits_per_week = total_commits / weeks_span if weeks_span > 0 else 0

        # 计算月数
        months_span = (
            (last_date.year - first_date.year) * 12 +
            (last_date.month - first_date.month) +
            1
        )
        avg_commits_per_month = total_commits / months_span if months_span > 0 else 0

        return {
            'total_commits': total_commits,
            'first_commit_date': first_date.isoformat(),
            'last_commit_date': last_date.isoformat(),
            'days_span': days_span,
            'avg_commits_per_day': round(avg_commits_per_day, 2),
            'avg_commits_per_week': round(avg_commits_per_week, 2),
            'avg_commits_per_month': round(avg_commits_per_month, 2)
        }

    def extract_message_length(self, commits: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        提取提交信息长度特征

        Args:
            commits: commit 列表

        Returns:
            提交信息长度统计
        """
        if not commits:
            return {
                'total_messages': 0,
                'avg_length': 0,
                'max_length': 0,
                'min_length': 0,
                'total_chars': 0
            }

        lengths = []
        total_chars = 0

        for commit in commits:
            commit_message = commit.get('commit', {}).get('message', '').strip()
            if commit_message:
                length = len(commit_message)
                lengths.append(length)
                total_chars += length

        if not lengths:
            return {
                'total_messages': 0,
                'avg_length': 0,
                'max_length': 0,
                'min_length': 0,
                'total_chars': 0
            }

        return {
            'total_messages': len(lengths),
            'avg_length': round(sum(lengths) / len(lengths), 2),
            'max_length': max(lengths),
            'min_length': min(lengths),
            'total_chars': total_chars
        }

    def extract_keywords(self, commits: List[Dict[str, Any]], top_n: int = 10) -> Dict[str, int]:
        """
        提取关键词特征（可选）

        Args:
            commits: commit 列表
            top_n: 返回前 N 个关键词

        Returns:
            {关键词: 出现次数} 字典
        """
        if not commits:
            return {}

        keywords = Counter()

        for commit in commits:
            commit_message = commit.get('commit', {}).get('message', '').lower()
            # 简单分词（按空格和标点）
            words = commit_message.split()
            keywords.update(words)

        # 过滤掉短词和常见停用词
        stop_words = {
            'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been',
            'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
            'would', 'could', 'should', 'may', 'might', 'must', 'shall',
            'can', 'need', 'dare', 'ought', 'used', 'it', 'its', 'this',
            'that', 'these', 'those', 'i', 'you', 'he', 'she', 'we', 'they',
            'and', 'or', 'but', 'if', 'because', 'as', 'until', 'while',
            'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between',
            'into', 'through', 'during', 'before', 'after', 'above', 'below',
            'from', 'to', 'in', 'on', 'at', 'by', 'for', 'with', 'about',
            'as', 'into', 'through', 'during', 'before', 'after', 'above',
            'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off',
            'over', 'under', 'again', 'further', 'then', 'once', 'here',
            'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both',
            'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no',
            'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very'
        }

        filtered_keywords = {
            word: count for word, count in keywords.items()
            if len(word) > 3 and word not in stop_words
        }

        return dict(filtered_keywords.most_common(top_n))

    def extract_author_info(self, commits: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        提取作者信息

        Args:
            commits: commit 列表

        Returns:
            作者统计信息
        """
        if not commits:
            return {
                'total_authors': 0,
                'unique_authors': 0,
                'authors': []
            }

        authors = {}
        for commit in commits:
            author = commit.get('commit', {}).get('author', {})
            name = author.get('name', 'Unknown')
            email = author.get('email', 'unknown@example.com')

            if name not in authors:
                authors[name] = {
                    'name': name,
                    'email': email,
                    'commit_count': 0
                }

            authors[name]['commit_count'] += 1

        # 按提交次数排序
        sorted_authors = sorted(
            authors.values(),
            key=lambda x: x['commit_count'],
            reverse=True
        )

        return {
            'total_authors': len(commits),
            'unique_authors': len(authors),
            'authors': sorted_authors
        }

    def extract_all_features(self, commits: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        提取所有特征

        Args:
            commits: commit 列表

        Returns:
            所有特征的字典
        """
        return {
            'frequency': self.extract_frequency(commits),
            'time': self.extract_time_features(commits),
            'message_length': self.extract_message_length(commits),
            'keywords': self.extract_keywords(commits),
            'author_info': self.extract_author_info(commits)
        }