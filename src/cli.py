"""
Command Line Interface

提供命令行参数解析和输出格式化功能。
"""

import argparse
import json
import csv
import sys
from typing import Dict, Any, List, Optional
from pathlib import Path

from fetcher import GitHubAPI
from extractor import FeatureExtractor
from analyzer import EmotionAnalyzer
from aggregator import Aggregator


class CLI:
    """命令行接口"""

    def __init__(self):
        """初始化 CLI"""
        self.parser = self._create_parser()

    def _create_parser(self) -> argparse.ArgumentParser:
        """创建命令行参数解析器"""
        parser = argparse.ArgumentParser(
            description='Git Emotion Analyzer - 分析 GitHub 仓库的 commit 历史来推测开发者的情绪状态',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
示例用法:
  # 分析 GitHub 仓库（输出 JSON）
  python -m src.cli --owner octocat --repo Hello-World --output results.json

  # 指定时间范围
  python -m src.cli --owner octocat --repo Hello-World --since 2024-01-01 --until 2024-12-31

  # 输出为 CSV 格式
  python -m src.cli --owner octocat --repo Hello-World --output results.csv --format csv

  # 使用本地 Git 仓库
  python -m src.cli --local /path/to/repo --output results.json

  # 生成情绪时间线图表
  python -m src.cli --owner octocat --repo Hello-World --plot --output results.json

环境变量:
  GITHUB_TOKEN: GitHub Personal Access Token（提高 API 限制）
  GIT_PYTHON_GIT_EXECUTABLE: Git 可执行文件路径（可选）
            """
        )

        # GitHub 仓库参数
        repo_group = parser.add_argument_group('GitHub 仓库')
        repo_group.add_argument('--owner', help='GitHub 用户名')
        repo_group.add_argument('--repo', help='仓库名称')

        # 本地仓库参数
        local_group = parser.add_argument_group('本地仓库')
        local_group.add_argument('--local', help='本地 Git 仓库路径')

        # 时间范围
        time_group = parser.add_argument_group('时间范围')
        time_group.add_argument('--since', help='开始日期（YYYY-MM-DD）')
        time_group.add_argument('--until', help='结束日期（YYYY-MM-DD）')

        # 输出参数
        output_group = parser.add_argument_group('输出')
        output_group.add_argument('--output', required=True, help='输出文件路径')
        output_group.add_argument('--format', choices=['json', 'csv', 'table'],
                                   default='json', help='输出格式（默认 json）')

        # 可选参数
        parser.add_argument('--plot', action='store_true', help='生成情绪时间线图表')
        parser.add_argument('--model', default='j-hartmann/emotion-english-distilroberta-base',
                           help='情绪分析模型名称')

        return parser

    def _load_token(self) -> Optional[str]:
        """从环境变量加载 GitHub Token"""
        import os
        return os.environ.get('GITHUB_TOKEN')

    def _validate_arguments(self, args: argparse.Namespace) -> bool:
        """验证命令行参数"""
        if not args.owner and not args.local:
            print("错误: 必须指定 --owner 或 --local 参数")
            return False

        if args.owner and args.local:
            print("错误: --owner 和 --local 不能同时使用")
            return False

        return True

    def _load_commits(self, args: argparse.Namespace) -> List[Dict[str, Any]]:
        """加载 commits"""
        token = self._load_token()

        if args.local:
            # 使用本地 Git 仓库
            try:
                from local_git_fetcher import LocalGitFetcher
                from cache import CommitCache

                fetcher = LocalGitFetcher(repo_path=args.local)
                commits = fetcher.get_commits(
                    since=args.since,
                    until=args.until
                )

                if not commits:
                    print("错误: 未找到 commits")
                    sys.exit(1)

                print(f"成功从本地仓库获取 {len(commits)} 个 commits")
                return commits

            except ImportError:
                print("错误: GitPython 未安装，无法使用本地仓库")
                print("请运行: pip install gitpython")
                sys.exit(1)
            except Exception as e:
                print(f"错误: {e}")
                sys.exit(1)
        else:
            # 使用 GitHub API
            from cache import CommitCache

            # 检查缓存
            cache = CommitCache()
            cache_key = cache._get_cache_key(
                {'owner': args.owner, 'repo': args.repo, 'since': args.since, 'until': args.until},
                'commits'
            )
            cached_commits = cache.get_commits(args.owner, args.repo, args.since, args.until)

            if cached_commits:
                print(f"从缓存获取 {len(cached_commits)} 个 commits")
                return cached_commits

            # 从 GitHub API 获取
            fetcher = GitHubAPI(token=token)
            commits = fetcher.get_commits(
                owner=args.owner,
                repo=args.repo,
                since=args.since,
                until=args.until
            )

            if not commits:
                print("错误: 未找到 commits 或请求失败")
                sys.exit(1)

            # 保存到缓存
            cache.set_commits(args.owner, args.repo, commits, ttl=86400)
            print(f"成功获取 {len(commits)} 个 commits")

            return commits

    def _extract_features(self, commits: List[Dict[str, Any]]) -> Dict[str, Any]:
        """提取特征"""
        extractor = FeatureExtractor()
        features = extractor.extract_all_features(commits)
        print(f"特征提取完成: {len(features)} 个特征类别")
        return features

    def _analyze_emotions(self, commits: List[Dict[str, Any]], model: str) -> List[Dict[str, Any]]:
        """分析情绪"""
        analyzer = EmotionAnalyzer(model_name=model)
        emotion_results = analyzer.analyze_commits(commits)
        print(f"情绪分析完成: {len(emotion_results)} 个 commits")
        return emotion_results

    def _aggregate_data(self, features: Dict[str, Any], emotion_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """聚合数据"""
        aggregator = Aggregator()
        combined = aggregator.combine_features_and_emotions(features, emotion_results)
        print("数据聚合完成")
        return combined

    def _save_json(self, data: Dict[str, Any], filepath: str):
        """保存为 JSON 格式"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _save_csv(self, data: Dict[str, Any], filepath: str):
        """保存为 CSV 格式"""
        # 保存情绪分析结果
        emotion_results = data.get('emotions', {}).get('timeline', [])

        with open(filepath, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)

            # 写入 CSV 头
            writer.writerow([
                'date', 'commits', 'dominant_emotion', 'avg_score',
                'anger', 'disgust', 'fear', 'joy', 'neutral', 'sadness', 'surprise'
            ])

            # 写入数据
            for item in emotion_results:
                row = [
                    item['date'],
                    item['commits'],
                    item['dominant_emotion'],
                    item['avg_score']
                ]

                # 添加所有情绪类别
                for emotion in ['anger', 'disgust', 'fear', 'joy', 'neutral', 'sadness', 'surprise']:
                    row.append(item['emotion_distribution'].get(emotion, 0))

                writer.writerow(row)

    def _save_table(self, data: Dict[str, Any], filepath: str):
        """保存为表格格式"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("Git Emotion Analyzer - 分析结果\n")
            f.write("=" * 80 + "\n\n")

            # 基本信息
            features = data.get('features', {})
            f.write("【基本信息】\n")
            f.write(f"总提交数: {features.get('total_commits', 0)}\n")
            f.write(f"分析天数: {data.get('emotions', {}).get('timeline_summary', {}).get('total_days', 0)}\n")
            f.write(f"唯一作者: {features.get('unique_authors', 0)}\n\n")

            # 情绪分布
            f.write("【情绪分布】\n")
            emotions = data.get('emotions', {}).get('emotion_distribution', {})
            for emotion, count in emotions.most_common(10):
                percentage = (count / emotions.get('total_analyzed', 1)) * 100
                f.write(f"  {emotion}: {count} ({percentage:.1f}%)\n")
            f.write("\n")

            # 时间线摘要
            f.write("【时间线摘要】\n")
            timeline = data.get('emotions', {}).get('timeline', [])
            if timeline:
                f.write(f"  总时间跨度: {len(timeline)} 天\n")
                f.write(f"  总提交数: {data.get('emotions', {}).get('timeline_summary', {}).get('total_commits', 0)}\n")
            else:
                f.write("  暂无时间线数据\n")
            f.write("\n")

            # 摘要
            f.write("【分析摘要】\n")
            f.write(data.get('summary', ''))

    def _save_output(self, data: Dict[str, Any], filepath: str, format_type: str):
        """保存输出"""
        try:
            if format_type == 'json':
                self._save_json(data, filepath)
            elif format_type == 'csv':
                self._save_csv(data, filepath)
            elif format_type == 'table':
                self._save_table(data, filepath)

            print(f"结果已保存到: {filepath}")

        except Exception as e:
            print(f"保存文件失败: {e}")
            sys.exit(1)

    def _generate_plot(self, data: Dict[str, Any], filepath: str):
        """生成情绪时间线图表"""
        try:
            from visualizer import Visualizer
            visualizer = Visualizer()
            visualizer.plot_emotion_timeline(
                emotion_results=data.get('emotions', {}).get('timeline', []),
                output_path=filepath
            )
            print(f"图表已保存到: {filepath}")

        except ImportError:
            print("警告: matplotlib 未安装，无法生成图表")
            print("请运行: pip install matplotlib")
        except Exception as e:
            print(f"生成图表失败: {e}")

    def run(self):
        """运行命令行界面"""
        args = self.parser.parse_args()

        if not self._validate_arguments(args):
            self.parser.print_help()
            sys.exit(1)

        try:
            # 加载 commits
            commits = self._load_commits(args)

            # 提取特征
            features = self._extract_features(commits)

            # 分析情绪
            emotion_results = self._analyze_emotions(commits, args.model)

            # 聚合数据
            combined_data = self._aggregate_data(features, emotion_results)

            # 保存输出
            self._save_output(combined_data, args.output, args.format)

            # 生成图表（可选）
            if args.plot:
                output_dir = Path(args.output).parent
                plot_path = output_dir / f"{Path(args.output).stem}_timeline.png"
                self._generate_plot(combined_data, str(plot_path))

        except KeyboardInterrupt:
            print("\n\n操作已取消")
            sys.exit(0)
        except Exception as e:
            print(f"错误: {e}")
            sys.exit(1)


def main():
    """主函数"""
    cli = CLI()
    cli.run()


if __name__ == '__main__':
    main()