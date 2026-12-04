from config.llm_config import get_llm_config
from ag2.agent import Agent
from agents.writer_agent import create_writer_agent
from agents.reviewer_agent import create_reviewer_agent

from ag2.knowledge import MemoryKnowledgeStore
from workflows.first_multi_agent import create_review_graph

from ag2.network import Hub

import asyncio

from ag2.network import (EV_CHANNEL_CLOSED, EV_TEXT, EV_PACKET)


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
        # await channel.close(reason="setup_check")

        # 8.创建事件接收队列，避免遗漏快速返回事件
        starter.ensure_channel_inbox(channel.channel_id)

        # 9. 启动workflow，发送真实任务
        print("\n 开始执行workflow.....")

        await channel.send(
            """
            请编写一份中国象棋数字员工系统的需求说明。
        
            本次是一次审核返工测试。
        
            第一版请故意不要包含悔棋功能，
            这是本次测试人为设置的缺陷。
        
            其他要求：
            1. 说明系统的核心功能。
            2. 说明主要功能模块。
            3. 说明用户如何进行棋盘操作。
            4. 内容完整、结构清晰。
        
            如果 Reviewer 指出问题，
            请根据审核意见修改，并重新输出完整版本。
            """
        )

        print("任务发送成功，等待 Workflow 执行结束...")

        # 10. 等待workflow关闭事件
        close_event = await starter.wait_for_channel_event(channel_id=channel.channel_id, predicate=lambda
            event: event.event_type == EV_CHANNEL_CLOSED, timeout=360)

        print("\nworkflow 已结束")
        print("结束原因:", close_event.event_data.get("reason"))

        # 11. 读取 Workflow 完整执行记录
        print("\n========== Workflow 执行记录 ==========")

        for event in await hub.read_wal(channel.channel_id):

            if event.event_type == EV_TEXT:
                print("\n[消息]")
                print(event.event_data.get("text", ""))

            elif event.event_type == EV_PACKET:
                body = event.event_data.get("body", "")
                if body:
                    print("\n[Agent 执行结果]")
                    print(body)

        print("\n========== Workflow 执行完毕 ==========")

    finally:
        await hub.close()


if __name__ == "__main__":
    asyncio.run(main())
