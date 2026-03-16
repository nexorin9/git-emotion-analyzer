#!/usr/bin/env python3
"""
示例使用脚本

展示如何使用 Git Emotion Analyzer 的各个组件。
"""

import sys
import json
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.fetcher import GitHubAPI
from src.extractor import FeatureExtractor
from src.analyzer import EmotionAnalyzer
from src.aggregator import Aggregator


def example_1_load_commits():
    """示例 1: 从 GitHub API 加载 commits"""
    print("=" * 60)
    print("示例 1: 从 GitHub API 加载 commits")
    print("=" * 60)

    try:
        # 创建 GitHub API 客户端（使用 token 提高限制）
        token = "your_github_token_here"  # 替换为你的 token
        api = GitHubAPI(token=token)

        # 获取 commits
        commits = api.get_commits(
            owner="octocat",
            repo="Hello-World",
            since="2024-01-01",
            until="2024-12-31"
        )

        print(f"成功获取 {len(commits)} 个 commits\n")

        # 显示前 3 个 commits
        for i, commit in enumerate(commits[:3], 1):
            message = commit.get('commit', {}).get('message', '')[:60]
            sha = commit.get('sha', '')[:7]
            print(f"{i}. {sha} - {message}...")

    except Exception as e:
        print(f"错误: {e}")


def example_2_extract_features():
    """示例 2: 提取特征"""
    print("\n" + "=" * 60)
    print("示例 2: 提取特征")
    print("=" * 60)

    # 加载示例数据
    with open('../examples/sample_commits.json', 'r', encoding='utf-8') as f:
        commits = json.load(f)

    # 提取特征
    extractor = FeatureExtractor()
    features = extractor.extract_all_features(commits)

    print(f"特征类别数: {len(features)}\n")
    print("时间特征:")
    print(json.dumps(features['time'], indent=2, ensure_ascii=False))
    print("\n消息长度特征:")
    print(json.dumps(features['message_length'], indent=2, ensure_ascii=False))
    print("\n作者信息:")
    print(json.dumps(features['author_info'], indent=2, ensure_ascii=False))


def example_3_analyze_emotions():
    """示例 3: 分析情绪"""
    print("\n" + "=" * 60)
    print("示例 3: 分析情绪")
    print("=" * 60)

    # 加载示例数据
    with open('../examples/sample_commits.json', 'r', encoding='utf-8') as f:
        commits = json.load(f)

    # 分析情绪
    analyzer = EmotionAnalyzer()
    emotion_results = analyzer.analyze_commits(commits)

    print(f"成功分析 {len(emotion_results)} 个 commits\n")

    # 显示前 3 个结果
    for i, result in enumerate(emotion_results[:3], 1):
        print(f"{i}. {result['commit_sha'][:7]} - {result['emotion']} ({result['score']:.4f})")
        print(f"   消息: {result['commit_message']}\n")


def example_4_aggregate_data():
    """示例 4: 聚合数据"""
    print("\n" + "=" * 60)
    print("示例 4: 聚合数据")
    print("=" * 60)

    # 加载示例数据
    with open('../examples/sample_commits.json', 'r', encoding='utf-8') as f:
        commits = json.load(f)

    # 提取特征
    extractor = FeatureExtractor()
    features = extractor.extract_all_features(commits)

    # 分析情绪
    analyzer = EmotionAnalyzer()
    emotion_results = analyzer.analyze_commits(commits)

    # 聚合数据
    aggregator = Aggregator()
    combined = aggregator.combine_features_and_emotions(features, emotion_results)

    print("聚合结果:")
    print(json.dumps(combined, indent=2, ensure_ascii=False))


def example_5_generate_report():
    """示例 5: 生成报告"""
    print("\n" + "=" * 60)
    print("示例 5: 生成报告")
    print("=" * 60)

    # 加载示例数据
    with open('../examples/sample_commits.json', 'r', encoding='utf-8') as f:
        commits = json.load(f)

    # 提取特征
    extractor = FeatureExtractor()
    features = extractor.extract_all_features(commits)

    # 分析情绪
    analyzer = EmotionAnalyzer()
    emotion_results = analyzer.analyze_commits(commits)

    # 聚合数据
    aggregator = Aggregator()
    combined = aggregator.combine_features_and_emotions(features, emotion_results)

    # 生成报告
    report = aggregator.generate_report(combined)
    print(report)


def example_6_use_cli():
    """示例 6: 使用 CLI"""
    print("\n" + "=" * 60)
    print("示例 6: 使用 CLI")
    print("=" * 60)
    print("\n命令行使用示例:")
    print("\n1. 从 GitHub API 分析（需要 token）:")
    print("   python -m src.cli --owner octocat --repo Hello-World --output results.json")
    print("\n2. 指定时间范围:")
    print("   python -m src.cli --owner octocat --repo Hello-World --since 2024-01-01 --until 2024-12-31 --output results.json")
    print("\n3. 输出 CSV 格式:")
    print("   python -m src.cli --owner octocat --repo Hello-World --output results.csv --format csv")
    print("\n4. 生成图表:")
    print("   python -m src.cli --owner octocat --repo Hello-World --output results.json --plot")
    print("\n5. 使用本地 Git 仓库:")
    print("   python -m src.cli --local /path/to/repo --output results.json")


if __name__ == '__main__':
    print("\nGit Emotion Analyzer - 使用示例\n")

    # 运行示例
    # 注意: 示例 1 需要 GitHub token，示例 3 需要 GPU 或较长时间
    # 取消注释以运行示例

    # example_1_load_commits()
    example_2_extract_features()
    example_3_analyze_emotions()
    example_4_aggregate_data()
    example_5_generate_report()
    example_6_use_cli()

    print("\n" + "=" * 60)
    print("示例运行完成")
    print("=" * 60)