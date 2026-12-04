from config.llm_config import get_llm_config
from ag2.agent import Agent
from agents.writer_agent import create_writer_agent
from agents.reviewer_agent import create_reviewer_agent

from ag2.knowledge import MemoryKnowledgeStore
from workflows.first_multi_agent import create_review_graph

from ag2.network import Hub

import asyncio


async def main():
    # 1. 初始化模型配置
    config = get_llm_config()

    # 2. 创建workflow 启动 agent
    starter_agent = Agent(name="WorkflowStarter", prompt="""
你是工作流任务入口。

你的职责：
1. 接收用户提交的任务。
2. 将任务交给工作流中的 Writer。
3. 不要调用其他工具。
4. 使用中文交流。
""", config=config)

    # 3. 创建业务Agent
    writer_agent = create_writer_agent(config)
    reviewer_agent = create_reviewer_agent(config)

    # 4. 创建 Hub
    hub = await Hub.open(MemoryKnowledgeStore(), ttl_sweep_interval=0, expectation_sweep_interval=0)

    try:
        # 5. 注册Agent
        starter = await hub.register(starter_agent)
        writer = await hub.register(writer_agent)
        reviewer = await hub.register(reviewer_agent)

        print("Agent 注册完成")
        print("Starter:", starter.agent_id)
        print("Writer:", writer.agent_id)
        print("Reviewer:", reviewer.agent_id)

        # 6. 创建转移图
        graph = create_review_graph(starter, writer, reviewer)

        # 7. 创建workflow channel
        channel = await starter.open(type="workflow", target=[writer.agent_id, reviewer.agent_id], knobs={
            "graph": graph.to_dict(),
        }, )

        print("\nWorkflow Channel 创建成功")
        print("Channel ID:", channel.channel_id)
        print("初始状态:", channel.state)

        # 本步骤只验证注册和 Channel 创建。
        # 暂时不发送任务，下一步再启动实际协作。
        await channel.close(reason="setup_check")

    finally:
        await hub.close()


if __name__ == "__main__":
    asyncio.run(main())
