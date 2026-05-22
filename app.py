import streamlit as st
import json
import os

st.set_page_config(page_title="AP-Cal New Phase", page_icon="📐")
st.title("📐 AP-Cal 智能导师系统 (New Phase)")

# 1. 配置文件路径定义
BASE_DIR = "/content/drive/MyDrive/AP-cal-new-phase"
SCHEMA_PATH = os.path.join(BASE_DIR, "config/core_schema.json")
CONTROL_PATH = os.path.join(BASE_DIR, "config/unit1_control.json")

st.sidebar.header("🛠️ 语义控制层状态")

# 2. 核心加载与验证函数
def load_semantic_control():
    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema = json.load(f)
        with open(CONTROL_PATH, "r", encoding="utf-8") as f:
            control_dict = json.load(f)
        return schema, control_dict, True
    except Exception as e:
        st.error(f"控制层加载失败: {e}")
        return None, None, False

# 3. 运行验证
schema, control, success = load_semantic_control()

if success:
    st.sidebar.success("✅ 语义控制层激活成功！")
    st.sidebar.info(f"当前激活单元: {control.get('unit_id', '未知')}")
    
    # 在主界面展示当前的控制核心，证明读取闭环已通
    st.subheader("🚀 语义约束已注入模型上下文")
    
    # 模拟展示注入大模型的 System Prompt 边界
    st.markdown("### 📝 当前大模型核心行为手册：")
    rules = control.get("active_rules", {})
    
    st.warning(f"**教学步进约束**：{rules['anti_leap_guidance']['explanation_depth']} (最高单次公式数: {rules['anti_leap_guidance']['response_max_formulas']})")
    st.info(f"**语言纯净度策略**：{rules['bilingual_safety_switch']['mode']}")
    st.error(f"**洛必达法则门槛**：当满足 `{rules['theorem_specific_gateways']['lhopitals_rule']['trigger_condition']}` 时触发强制检查")
    
else:
    st.sidebar.error("❌ 语义控制层未就绪")
    st.write("请检查 Google Drive 中的 config 文件夹及 JSON 文件。")
