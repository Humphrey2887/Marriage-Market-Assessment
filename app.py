# ==========================================
# 相亲对象综合价值评估系统 - 粉嫩UI版
# ==========================================
# 作者: AI Assistant
# 功能: 基于多维度评分标准，综合评估相亲对象的匹配价值
# 技术栈: Python + Streamlit
# ==========================================

# 导入 Streamlit 库，用于构建 Web 应用界面
import streamlit as st

# ==========================================
# 第一部分：自定义 CSS 样式注入
# ==========================================
# 定义自定义 CSS 样式字符串，用于美化页面元素
custom_css = """
<style>
    /* ===== 全局字体和页面样式 ===== */
    /* 设置整个应用的基础字体为圆润的无衬线字体 */
    html, body, [class*="css"] {
        font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
    }
    
    /* ===== 主标题样式 ===== */
    /* 让主标题呈现粉色渐变效果，更加柔和可爱 */
    h1 {
        background: linear-gradient(120deg, #FF85A2 0%, #FFB6C1 50%, #FF69B4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
        text-align: center;
        padding: 10px 0;
    }
    
    /* ===== 二级标题样式 ===== */
    /* 二级标题使用深粉色，与主题协调 */
    h2 {
        color: #E91E63;
        border-bottom: 2px solid #FCE4EC;
        padding-bottom: 8px;
    }
    
    /* ===== 三级标题样式 ===== */
    /* 三级标题使用较深的玫瑰色 */
    h3 {
        color: #C2185B;
    }
    
    /* ===== 输入框和选择框样式 ===== */
    /* 为所有输入控件添加圆角边框，使其更加柔和 */
    .stSelectbox > div > div,
    .stMultiselect > div > div,
    .stRadio > div {
        border-radius: 15px !important;
        border: 1px solid #FFB6C1 !important;
    }
    
    /* ===== 按钮样式 ===== */
    /* 让按钮变得圆润可爱，添加悬停效果 */
    .stButton > button {
        border-radius: 25px !important;
        background: linear-gradient(45deg, #FF85A2, #FFB6C1) !important;
        color: white !important;
        border: none !important;
        padding: 10px 30px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(255, 133, 162, 0.4) !important;
        transition: all 0.3s ease !important;
    }
    
    /* 按钮悬停时的效果 */
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(255, 133, 162, 0.6) !important;
    }
    
    /* ===== 展开器样式 ===== */
    /* 风险评估展开器的特殊样式 */
    .streamlit-expanderHeader {
        border-radius: 15px !important;
        background-color: #FFF0F3 !important;
        border: 1px solid #FFB6C1 !important;
    }
    
    /* ===== 指标卡片样式 ===== */
    /* 为 st.metric 组件添加卡片效果 */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem !important;
        color: #E91E63 !important;
        font-weight: 700 !important;
    }
    
    /* ===== 成功/警告/错误提示框样式 ===== */
    /* 让提示框的边角更加圆润 */
    .stAlert {
        border-radius: 15px !important;
    }
    
    /* ===== 侧边栏样式 ===== */
    /* 侧边栏添加淡粉色边框装饰 */
    [data-testid="stSidebar"] {
        border-right: 3px solid #FFB6C1 !important;
    }
    
    /* ===== 主区域容器样式 ===== */
    /* 为主内容区域添加淡粉色阴影效果 */
    .main .block-container {
        padding: 2rem 3rem;
        background: linear-gradient(180deg, #FFFFFF 0%, #FFF5F7 100%);
        border-radius: 20px;
        box-shadow: 0 0 30px rgba(255, 182, 193, 0.3);
    }
    
    /* ===== 复选框样式 ===== */
    /* 让复选框标签更加突出 */
    .stCheckbox > label {
        font-weight: 500;
    }
    
    /* ===== 分割线样式 ===== */
    /* 分割线使用粉色 */
    hr {
        border-color: #FFB6C1 !important;
    }
    
    /* ===== 表情装饰 ===== */
    /* 添加可爱的装饰性元素 */
    .cute-decoration {
        text-align: center;
        font-size: 1.5rem;
        margin: 10px 0;
    }
</style>
"""

# 使用 st.markdown 注入自定义 CSS，unsafe_allow_html=True 允许渲染 HTML
st.markdown(custom_css, unsafe_allow_html=True)

# ==========================================
# 第二部分：评分标准数据定义
# ==========================================

# ----- 风险扣分项定义（男女通用） -----
# 高危红线项目，每项触发扣 70 分
HIGH_RISK_ITEMS = {
    "drug_abuse": "依赖违禁药物 (吸毒)",  # 吸毒是最严重的风险行为
    "gambling": "高风险博彩/赌博"  # 赌博成瘾会严重影响家庭经济
}

# 核心否决项目，每项触发扣 40 分
CORE_VETO_ITEMS = {
    "honesty": "重大诚信问题 (隐瞒婚史/债务)",  # 诚信是婚姻的基础
    "violence": "暴力倾向/情绪失控",  # 家庭暴力风险
    "control": "极端控制欲",  # 控制欲过强影响双方幸福
    "conflict": "核心人生规划冲突"  # 如生育观、定居地等根本分歧
}

# ----- 男士评估标准定义 -----
# 男士房产评分标准（权重 20%）
MALE_PROPERTY_OPTIONS = {
    "主城多套": 10,  # 拥有多套主城区房产，经济实力最强
    "主城独立无房贷": 9,  # 主城区有房且无贷款，经济压力小
    "主城有房有贷": 8,  # 主城区有房但有贷款，经济状况中上
    "远郊有房/有首付能力": 5,  # 有一定购房能力
    "无房": 0  # 无房产，经济基础薄弱
}

# 男士收入评分标准（权重 15%）
MALE_INCOME_OPTIONS = {
    "100w+": 10,  # 年收入百万以上，属于高收入人群
    "50-99w": 9,  # 年收入50-99万，收入优秀
    "30-50w": 7,  # 年收入30-50万，中高收入
    "15-30w": 5,  # 年收入15-30万，中等收入
    "<15w": 2  # 年收入15万以下，收入较低
}

# 男士颜值评分标准（权重 15%）
MALE_APPEARANCE_OPTIONS = {
    "倾国倾城": 10,  # 外貌极其出众
    "较帅": 8,  # 外貌较好
    "小帅": 6,  # 外貌中上
    "大众脸": 4,  # 外貌普通
    "较丑": 2,  # 外貌较差
    "很丑": 0  # 外貌很差
}

# 男士职业评分标准（权重 10%）
MALE_CAREER_OPTIONS = {
    "知名大厂/独角兽": 10,  # 头部企业，发展前景好
    "体制内/高校": 9,  # 稳定性强，社会地位高
    "普通私企": 6,  # 普通企业职员
    "自由职业/不稳定": 4  # 收入不稳定
}

# 男士身高评分标准（权重 10%）
MALE_HEIGHT_OPTIONS = {
    "180-189cm": 10,  # 黄金身高区间
    "190cm+": 8.5,  # 过高可能带来一些不便
    "175-179cm": 8,  # 中等偏上身高
    "170-174cm": 5,  # 中等身高
    "170以下": 2  # 身高偏矮
}

# 男士学历评分标准（权重 10%）
MALE_EDUCATION_OPTIONS = {
    "博士": 10,  # 最高学历
    "985/211/海归硕士": 9,  # 名校硕士
    "普通一本硕士": 7.5,  # 普通硕士
    "普通二本": 5,  # 本科学历
    "普通三本": 4,  # 三本学历
    "大专及以下": 2  # 大专或更低
}

# 男士年龄评分标准（权重 10%）
MALE_AGE_OPTIONS = {
    "27-32岁": 10,  # 最佳婚育年龄
    "33-35岁": 8,  # 年龄适中
    "<24岁": 6,  # 偏年轻，可能不够成熟
    "36-40岁": 5,  # 年龄偏大
    "40+": 0  # 年龄较大
}

# 男士家庭情况评分标准（权重 5%）
MALE_FAMILY_OPTIONS = {
    "父母有退休金/可支持小家": 10,  # 家庭无负担且有支持
    "父母有社保无负担": 8,  # 家庭无负担
    "父母无收入需赡养": 3  # 家庭有负担
}

# 男士身材评分标准（权重 5%）
MALE_BODY_OPTIONS = {
    "有腹肌/不油腻": 10,  # 身材管理好
    "匀称": 8,  # 身材正常
    "偏胖": 4,  # 稍微超重
    "肥胖": 0  # 明显超重
}

# 男士加分项（绝对值加分）
MALE_BONUS_ITEMS = {
    "衣品好": 3,  # 穿着得体加3分
    "独生子": 2,  # 独生子女加2分
    "厨艺好": 2  # 会做饭加2分
}

# 男士评分权重配置（总和 100%）
MALE_WEIGHTS = {
    "property": 0.20,  # 房产权重 20%
    "income": 0.15,  # 收入权重 15%
    "appearance": 0.15,  # 颜值权重 15%
    "career": 0.10,  # 职业权重 10%
    "height": 0.10,  # 身高权重 10%
    "education": 0.10,  # 学历权重 10%
    "age": 0.10,  # 年龄权重 10%
    "family": 0.05,  # 家庭权重 5%
    "body": 0.05  # 身材权重 5%
}

# ----- 女士评估标准定义 -----
# 女士颜值评分标准（权重 15%）
FEMALE_APPEARANCE_OPTIONS = {
    "气质佳/大美女": 10,  # 外貌气质俱佳
    "皮肤好/五官端正": 8,  # 外貌较好
    "大众脸/普通": 5,  # 外貌普通
    "疏于打扮": 3  # 不注重外表
}

# 女士年龄评分标准（权重 15%）
FEMALE_AGE_OPTIONS = {
    "22-26岁": 10,  # 最佳年龄区间
    "27-29岁": 8,  # 年龄适中
    "30-34岁": 5,  # 年龄偏大
    "35岁+": 2  # 年龄较大
}

# 女士婚史评分标准（权重 15%）
FEMALE_MARRIAGE_OPTIONS = {
    "未婚未育": 10,  # 无婚史
    "离异无孩": 6,  # 离异但无子女
    "离异带孩": 2  # 离异且有子女
}

# 女士收入评分标准（权重 15%）
FEMALE_INCOME_OPTIONS = {
    "50w+": 10,  # 高收入
    "30-50w": 9,  # 中高收入
    "20-30w": 8,  # 中等收入
    "10-20w": 6,  # 中低收入
    "10w以下": 4  # 低收入
}

# 女士职业评分标准（权重 10%）
FEMALE_CAREER_OPTIONS = {
    "体制内/教师/医生": 10,  # 稳定且社会地位高
    "国企/央企": 9,  # 稳定性好
    "知名大厂/外企": 8,  # 收入高
    "普通民企": 5  # 普通企业
}

# 女士体态评分标准（权重 10%）
FEMALE_BODY_OPTIONS = {
    "经常健身/有线条": 10,  # 身材管理好
    "匀称/无赘肉": 8,  # 身材正常
    "偏瘦/无运动习惯": 6,  # 偏瘦
    "偏胖": 4  # 稍微超重
}

# 女士学历评分标准（权重 10%）
FEMALE_EDUCATION_OPTIONS = {
    "硕士/985/211": 10,  # 高学历
    "普通本科": 8,  # 本科学历
    "博士": 7,  # 博士（此处设定为7）
    "大专": 5  # 大专学历
}

# 女士身高评分标准（权重 5%）
FEMALE_HEIGHT_OPTIONS = {
    "163-170cm": 10,  # 理想身高
    "158-162cm": 8,  # 中等身高
    "170cm+": 7,  # 偏高
    "155cm以下": 5  # 偏矮
}

# 女士家庭情况评分标准（权重 5%）
FEMALE_FAMILY_OPTIONS = {
    "父母有退休金/可支持小家": 10,  # 家庭无负担且有支持
    "父母有社保无负担": 8,  # 家庭无负担
    "父母无收入需赡养": 3  # 家庭有负担
}

# 女士加分项（绝对值加分）
FEMALE_BONUS_ITEMS = {
    "不抽烟不喝酒": 2,  # 生活习惯好加2分
    "会做饭/做家务": 2,  # 持家能力加2分
    "独生女": 2  # 独生子女加2分
}

# 女士评分权重配置（总和 100%）
FEMALE_WEIGHTS = {
    "appearance": 0.15,  # 颜值权重 15%
    "age": 0.15,  # 年龄权重 15%
    "marriage": 0.15,  # 婚史权重 15%
    "income": 0.15,  # 收入权重 15%
    "career": 0.10,  # 职业权重 10%
    "body": 0.10,  # 体态权重 10%
    "education": 0.10,  # 学历权重 10%
    "height": 0.05,  # 身高权重 5%
    "family": 0.05  # 家庭权重 5%
}

# ==========================================
# 第三部分：核心计算函数
# ==========================================

def calculate_risk_deduction(high_risks: list, core_vetos: list) -> tuple:
    """
    计算风险扣分
    
    参数:
        high_risks: 选中的高危红线项目列表
        core_vetos: 选中的核心否决项目列表
    
    返回:
        tuple: (总扣分, 是否触发高危熔断)
    """
    # 初始化总扣分为 0
    total_deduction = 0
    # 初始化高危熔断标志为 False
    is_critical = False
    
    # 遍历高危红线项目，每项扣 70 分
    for risk in high_risks:
        total_deduction += 70  # 高危项每项扣 70 分
        is_critical = True  # 触发高危熔断
    
    # 遍历核心否决项目，每项扣 40 分
    for veto in core_vetos:
        total_deduction += 40  # 核心否决项每项扣 40 分
    
    # 返回总扣分和是否触发高危熔断
    return total_deduction, is_critical


def calculate_male_score(selections: dict, bonuses: list) -> dict:
    """
    计算男士综合评分
    
    参数:
        selections: 各项基础指标的选择字典
        bonuses: 选中的加分项列表
    
    返回:
        dict: 包含各项得分明细和基础加权分的字典
    """
    # 初始化得分明细字典
    score_details = {}
    # 初始化基础加权分为 0
    weighted_sum = 0
    
    # 计算房产得分：原始分 * 权重
    property_score = MALE_PROPERTY_OPTIONS.get(selections.get("property", "无房"), 0)
    # 将房产得分乘以权重累加到加权总分
    weighted_sum += property_score * MALE_WEIGHTS["property"]
    # 记录房产得分明细
    score_details["房产"] = {"原始分": property_score, "权重": "20%", "加权分": round(property_score * MALE_WEIGHTS["property"], 2)}
    
    # 计算收入得分
    income_score = MALE_INCOME_OPTIONS.get(selections.get("income", "<15w"), 0)
    # 将收入得分乘以权重累加到加权总分
    weighted_sum += income_score * MALE_WEIGHTS["income"]
    # 记录收入得分明细
    score_details["收入"] = {"原始分": income_score, "权重": "15%", "加权分": round(income_score * MALE_WEIGHTS["income"], 2)}
    
    # 计算颜值得分
    appearance_score = MALE_APPEARANCE_OPTIONS.get(selections.get("appearance", "大众脸"), 0)
    # 将颜值得分乘以权重累加到加权总分
    weighted_sum += appearance_score * MALE_WEIGHTS["appearance"]
    # 记录颜值得分明细
    score_details["颜值"] = {"原始分": appearance_score, "权重": "15%", "加权分": round(appearance_score * MALE_WEIGHTS["appearance"], 2)}
    
    # 计算职业得分
    career_score = MALE_CAREER_OPTIONS.get(selections.get("career", "普通私企"), 0)
    # 将职业得分乘以权重累加到加权总分
    weighted_sum += career_score * MALE_WEIGHTS["career"]
    # 记录职业得分明细
    score_details["职业"] = {"原始分": career_score, "权重": "10%", "加权分": round(career_score * MALE_WEIGHTS["career"], 2)}
    
    # 计算身高得分
    height_score = MALE_HEIGHT_OPTIONS.get(selections.get("height", "170-174cm"), 0)
    # 将身高得分乘以权重累加到加权总分
    weighted_sum += height_score * MALE_WEIGHTS["height"]
    # 记录身高得分明细
    score_details["身高"] = {"原始分": height_score, "权重": "10%", "加权分": round(height_score * MALE_WEIGHTS["height"], 2)}
    
    # 计算学历得分
    education_score = MALE_EDUCATION_OPTIONS.get(selections.get("education", "普通二本"), 0)
    # 将学历得分乘以权重累加到加权总分
    weighted_sum += education_score * MALE_WEIGHTS["education"]
    # 记录学历得分明细
    score_details["学历"] = {"原始分": education_score, "权重": "10%", "加权分": round(education_score * MALE_WEIGHTS["education"], 2)}
    
    # 计算年龄得分
    age_score = MALE_AGE_OPTIONS.get(selections.get("age", "27-32岁"), 0)
    # 将年龄得分乘以权重累加到加权总分
    weighted_sum += age_score * MALE_WEIGHTS["age"]
    # 记录年龄得分明细
    score_details["年龄"] = {"原始分": age_score, "权重": "10%", "加权分": round(age_score * MALE_WEIGHTS["age"], 2)}
    
    # 计算家庭得分
    family_score = MALE_FAMILY_OPTIONS.get(selections.get("family", "父母有社保无负担"), 0)
    # 将家庭得分乘以权重累加到加权总分
    weighted_sum += family_score * MALE_WEIGHTS["family"]
    # 记录家庭得分明细
    score_details["家庭"] = {"原始分": family_score, "权重": "5%", "加权分": round(family_score * MALE_WEIGHTS["family"], 2)}
    
    # 计算身材得分
    body_score = MALE_BODY_OPTIONS.get(selections.get("body", "匀称"), 0)
    # 将身材得分乘以权重累加到加权总分
    weighted_sum += body_score * MALE_WEIGHTS["body"]
    # 记录身材得分明细
    score_details["身材"] = {"原始分": body_score, "权重": "5%", "加权分": round(body_score * MALE_WEIGHTS["body"], 2)}
    
    # 计算加分项总分
    bonus_score = 0
    # 遍历选中的加分项
    for bonus in bonuses:
        # 累加每个加分项的分数
        bonus_score += MALE_BONUS_ITEMS.get(bonus, 0)
    
    # 返回得分明细、基础加权分和加分项总分
    return {
        "details": score_details,  # 各项得分明细
        "weighted_sum": round(weighted_sum, 2),  # 基础加权分（满分10）
        "bonus": bonus_score  # 加分项总分
    }


def calculate_female_score(selections: dict, bonuses: list) -> dict:
    """
    计算女士综合评分
    
    参数:
        selections: 各项基础指标的选择字典
        bonuses: 选中的加分项列表
    
    返回:
        dict: 包含各项得分明细和基础加权分的字典
    """
    # 初始化得分明细字典
    score_details = {}
    # 初始化基础加权分为 0
    weighted_sum = 0
    
    # 计算颜值得分
    appearance_score = FEMALE_APPEARANCE_OPTIONS.get(selections.get("appearance", "大众脸/普通"), 0)
    # 将颜值得分乘以权重累加到加权总分
    weighted_sum += appearance_score * FEMALE_WEIGHTS["appearance"]
    # 记录颜值得分明细
    score_details["颜值"] = {"原始分": appearance_score, "权重": "15%", "加权分": round(appearance_score * FEMALE_WEIGHTS["appearance"], 2)}
    
    # 计算年龄得分
    age_score = FEMALE_AGE_OPTIONS.get(selections.get("age", "27-29岁"), 0)
    # 将年龄得分乘以权重累加到加权总分
    weighted_sum += age_score * FEMALE_WEIGHTS["age"]
    # 记录年龄得分明细
    score_details["年龄"] = {"原始分": age_score, "权重": "15%", "加权分": round(age_score * FEMALE_WEIGHTS["age"], 2)}
    
    # 计算婚史得分
    marriage_score = FEMALE_MARRIAGE_OPTIONS.get(selections.get("marriage", "未婚未育"), 0)
    # 将婚史得分乘以权重累加到加权总分
    weighted_sum += marriage_score * FEMALE_WEIGHTS["marriage"]
    # 记录婚史得分明细
    score_details["婚史"] = {"原始分": marriage_score, "权重": "15%", "加权分": round(marriage_score * FEMALE_WEIGHTS["marriage"], 2)}
    
    # 计算收入得分
    income_score = FEMALE_INCOME_OPTIONS.get(selections.get("income", "10-20w"), 0)
    # 将收入得分乘以权重累加到加权总分
    weighted_sum += income_score * FEMALE_WEIGHTS["income"]
    # 记录收入得分明细
    score_details["收入"] = {"原始分": income_score, "权重": "15%", "加权分": round(income_score * FEMALE_WEIGHTS["income"], 2)}
    
    # 计算职业得分
    career_score = FEMALE_CAREER_OPTIONS.get(selections.get("career", "普通民企"), 0)
    # 将职业得分乘以权重累加到加权总分
    weighted_sum += career_score * FEMALE_WEIGHTS["career"]
    # 记录职业得分明细
    score_details["职业"] = {"原始分": career_score, "权重": "10%", "加权分": round(career_score * FEMALE_WEIGHTS["career"], 2)}
    
    # 计算体态得分
    body_score = FEMALE_BODY_OPTIONS.get(selections.get("body", "匀称/无赘肉"), 0)
    # 将体态得分乘以权重累加到加权总分
    weighted_sum += body_score * FEMALE_WEIGHTS["body"]
    # 记录体态得分明细
    score_details["体态"] = {"原始分": body_score, "权重": "10%", "加权分": round(body_score * FEMALE_WEIGHTS["body"], 2)}
    
    # 计算学历得分
    education_score = FEMALE_EDUCATION_OPTIONS.get(selections.get("education", "普通本科"), 0)
    # 将学历得分乘以权重累加到加权总分
    weighted_sum += education_score * FEMALE_WEIGHTS["education"]
    # 记录学历得分明细
    score_details["学历"] = {"原始分": education_score, "权重": "10%", "加权分": round(education_score * FEMALE_WEIGHTS["education"], 2)}
    
    # 计算身高得分
    height_score = FEMALE_HEIGHT_OPTIONS.get(selections.get("height", "158-162cm"), 0)
    # 将身高得分乘以权重累加到加权总分
    weighted_sum += height_score * FEMALE_WEIGHTS["height"]
    # 记录身高得分明细
    score_details["身高"] = {"原始分": height_score, "权重": "5%", "加权分": round(height_score * FEMALE_WEIGHTS["height"], 2)}
    
    # 计算家庭得分
    family_score = FEMALE_FAMILY_OPTIONS.get(selections.get("family", "父母有社保无负担"), 0)
    # 将家庭得分乘以权重累加到加权总分
    weighted_sum += family_score * FEMALE_WEIGHTS["family"]
    # 记录家庭得分明细
    score_details["家庭"] = {"原始分": family_score, "权重": "5%", "加权分": round(family_score * FEMALE_WEIGHTS["family"], 2)}
    
    # 计算加分项总分
    bonus_score = 0
    # 遍历选中的加分项
    for bonus in bonuses:
        # 累加每个加分项的分数
        bonus_score += FEMALE_BONUS_ITEMS.get(bonus, 0)
    
    # 返回得分明细、基础加权分和加分项总分
    return {
        "details": score_details,  # 各项得分明细
        "weighted_sum": round(weighted_sum, 2),  # 基础加权分（满分10）
        "bonus": bonus_score  # 加分项总分
    }


def get_rating_level(score: float, is_critical: bool) -> tuple:
    """
    根据最终得分获取评级等级
    
    参数:
        score: 最终得分
        is_critical: 是否触发高危熔断
    
    返回:
        tuple: (等级名称, 提示类型, 建议)
    """
    # 如果触发高危熔断，直接返回最严重等级
    if is_critical:
        return ("⚫ 高危熔断", "error", "立即止损！发现严重风险因素，强烈建议终止接触。")
    # 得分 >= 80 为优质区
    elif score >= 80:
        return ("🟢 优质区", "success", "建议接触！综合条件优秀，值得深入了解。")
    # 60 <= 得分 < 80 为潜力/考察区
    elif score >= 60:
        return ("🟡 潜力/考察区", "warning", "谨慎接触！有一定潜力，建议进一步考察。")
    # 得分 < 60 为不建议区
    else:
        return ("🔴 不建议区", "error", "风险较大！综合条件欠佳，建议慎重考虑。")


# ==========================================
# 第四部分：页面布局与交互
# ==========================================

# 设置页面标题，使用可爱的表情符号装饰
st.title("💕 相亲对象综合价值评估系统 💕")

# 添加可爱的装饰性分割
st.markdown('<p class="cute-decoration">✨ 科学评估 · 理性择偶 · 幸福起航 ✨</p>', unsafe_allow_html=True)

# 添加分割线
st.divider()

# ----- 侧边栏配置 -----
# 在侧边栏中添加性别选择
with st.sidebar:
    # 侧边栏标题
    st.header("🎀 评估设置")
    # 添加一些装饰性文字
    st.markdown("---")
    # 性别选择单选框
    gender = st.radio(
        "请选择评估对象的性别：",  # 选择框标签
        options=["👨 男士评估", "👩 女士评估"],  # 可选项
        index=0,  # 默认选中第一项
        help="选择要评估的对象性别，男女评估标准不同"  # 帮助提示
    )
    # 添加分割线
    st.markdown("---")
    # 添加说明文字
    st.markdown("""
    ### 📌 使用说明
    1. 选择评估对象性别
    2. 填写基础信息
    3. 勾选加分项（如有）
    4. 检查风险项（重要！）
    5. 查看综合评分结果
    """)
    # 添加版权信息
    st.markdown("---")
    st.markdown("*Made with 💖 by AI*")

# ----- 主区域内容 -----
# 根据性别选择显示不同的评估表单
if gender == "👨 男士评估":
    # 显示男士评估表单
    st.header("👨 男士综合评估")
    
    # 创建两列布局，让表单更紧凑
    col1, col2 = st.columns(2)
    
    # 左侧列：经济相关指标
    with col1:
        # 子标题：经济实力
        st.subheader("💰 经济实力")
        
        # 房产选择下拉框
        m_property = st.selectbox(
            "房产情况",  # 标签
            options=list(MALE_PROPERTY_OPTIONS.keys()),  # 选项列表
            index=2,  # 默认选中"主城有房有贷"
            help="选择对方的房产情况"  # 帮助提示
        )
        
        # 收入选择下拉框
        m_income = st.selectbox(
            "年收入水平",  # 标签
            options=list(MALE_INCOME_OPTIONS.keys()),  # 选项列表
            index=2,  # 默认选中"30-50w"
            help="选择对方的年收入范围"  # 帮助提示
        )
        
        # 职业选择下拉框
        m_career = st.selectbox(
            "职业类型",  # 标签
            options=list(MALE_CAREER_OPTIONS.keys()),  # 选项列表
            index=2,  # 默认选中"普通私企"
            help="选择对方的职业类型"  # 帮助提示
        )
        
        # 子标题：教育背景
        st.subheader("🎓 教育背景")
        
        # 学历选择下拉框
        m_education = st.selectbox(
            "最高学历",  # 标签
            options=list(MALE_EDUCATION_OPTIONS.keys()),  # 选项列表
            index=3,  # 默认选中"普通二本"
            help="选择对方的最高学历"  # 帮助提示
        )
    
    # 右侧列：个人条件
    with col2:
        # 子标题：个人条件
        st.subheader("✨ 个人条件")
        
        # 颜值选择下拉框
        m_appearance = st.selectbox(
            "颜值评价",  # 标签
            options=list(MALE_APPEARANCE_OPTIONS.keys()),  # 选项列表
            index=3,  # 默认选中"大众脸"
            help="对外貌的主观评价"  # 帮助提示
        )
        
        # 身高选择下拉框
        m_height = st.selectbox(
            "身高范围",  # 标签
            options=list(MALE_HEIGHT_OPTIONS.keys()),  # 选项列表
            index=2,  # 默认选中"175-179cm"
            help="选择对方的身高范围"  # 帮助提示
        )
        
        # 年龄选择下拉框
        m_age = st.selectbox(
            "年龄范围",  # 标签
            options=list(MALE_AGE_OPTIONS.keys()),  # 选项列表
            index=0,  # 默认选中"27-32岁"
            help="选择对方的年龄范围"  # 帮助提示
        )
        
        # 身材选择下拉框
        m_body = st.selectbox(
            "身材状况",  # 标签
            options=list(MALE_BODY_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"匀称"
            help="选择对方的身材状况"  # 帮助提示
        )
    
    # 家庭情况（跨列显示）
    st.subheader("👨‍👩‍👦 家庭情况")
    # 家庭选择下拉框
    m_family = st.selectbox(
        "原生家庭状况",  # 标签
        options=list(MALE_FAMILY_OPTIONS.keys()),  # 选项列表
        index=1,  # 默认选中"父母有社保无负担"
        help="选择对方的家庭经济状况"  # 帮助提示
    )
    
    # 添加分割线
    st.divider()
    
    # 加分项区域
    st.subheader("⭐ 加分项")
    # 多选框选择加分项
    m_bonuses = st.multiselect(
        "选择符合的加分项（可多选）",  # 标签
        options=list(MALE_BONUS_ITEMS.keys()),  # 选项列表
        default=[],  # 默认不选中任何项
        help="勾选对方具备的额外优势"  # 帮助提示
    )
    # 显示每个加分项的分值说明
    bonus_text = " | ".join([f"{k}: +{v}分" for k, v in MALE_BONUS_ITEMS.items()])
    st.caption(f"💡 加分说明: {bonus_text}")
    
    # 将所有选择整合到字典中
    male_selections = {
        "property": m_property,  # 房产选择
        "income": m_income,  # 收入选择
        "career": m_career,  # 职业选择
        "education": m_education,  # 学历选择
        "appearance": m_appearance,  # 颜值选择
        "height": m_height,  # 身高选择
        "age": m_age,  # 年龄选择
        "body": m_body,  # 身材选择
        "family": m_family  # 家庭选择
    }
    
    # 计算男士基础得分
    male_result = calculate_male_score(male_selections, m_bonuses)

# 女士评估表单
else:
    # 显示女士评估表单
    st.header("👩 女士综合评估")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    # 左侧列
    with col1:
        # 子标题：个人魅力
        st.subheader("✨ 个人魅力")
        
        # 颜值选择下拉框
        f_appearance = st.selectbox(
            "颜值评价",  # 标签
            options=list(FEMALE_APPEARANCE_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"皮肤好/五官端正"
            help="对外貌气质的主观评价"  # 帮助提示
        )
        
        # 年龄选择下拉框
        f_age = st.selectbox(
            "年龄范围",  # 标签
            options=list(FEMALE_AGE_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"27-29岁"
            help="选择对方的年龄范围"  # 帮助提示
        )
        
        # 婚史选择下拉框
        f_marriage = st.selectbox(
            "婚姻状况",  # 标签
            options=list(FEMALE_MARRIAGE_OPTIONS.keys()),  # 选项列表
            index=0,  # 默认选中"未婚未育"
            help="选择对方的婚姻状况"  # 帮助提示
        )
        
        # 体态选择下拉框
        f_body = st.selectbox(
            "体态状况",  # 标签
            options=list(FEMALE_BODY_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"匀称/无赘肉"
            help="选择对方的体态状况"  # 帮助提示
        )
        
        # 身高选择下拉框
        f_height = st.selectbox(
            "身高范围",  # 标签
            options=list(FEMALE_HEIGHT_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"158-162cm"
            help="选择对方的身高范围"  # 帮助提示
        )
    
    # 右侧列
    with col2:
        # 子标题：经济能力
        st.subheader("💼 经济能力")
        
        # 收入选择下拉框
        f_income = st.selectbox(
            "年收入水平",  # 标签
            options=list(FEMALE_INCOME_OPTIONS.keys()),  # 选项列表
            index=3,  # 默认选中"10-20w"
            help="选择对方的年收入范围"  # 帮助提示
        )
        
        # 职业选择下拉框
        f_career = st.selectbox(
            "职业类型",  # 标签
            options=list(FEMALE_CAREER_OPTIONS.keys()),  # 选项列表
            index=3,  # 默认选中"普通民企"
            help="选择对方的职业类型"  # 帮助提示
        )
        
        # 子标题：教育背景
        st.subheader("🎓 教育背景")
        
        # 学历选择下拉框
        f_education = st.selectbox(
            "最高学历",  # 标签
            options=list(FEMALE_EDUCATION_OPTIONS.keys()),  # 选项列表
            index=1,  # 默认选中"普通本科"
            help="选择对方的最高学历"  # 帮助提示
        )
    
    # 家庭情况（跨列显示）
    st.subheader("👨‍👩‍👧 家庭情况")
    # 家庭选择下拉框
    f_family = st.selectbox(
        "原生家庭状况",  # 标签
        options=list(FEMALE_FAMILY_OPTIONS.keys()),  # 选项列表
        index=1,  # 默认选中"父母有社保无负担"
        help="选择对方的家庭经济状况"  # 帮助提示
    )
    
    # 添加分割线
    st.divider()
    
    # 加分项区域
    st.subheader("⭐ 加分项")
    # 多选框选择加分项
    f_bonuses = st.multiselect(
        "选择符合的加分项（可多选）",  # 标签
        options=list(FEMALE_BONUS_ITEMS.keys()),  # 选项列表
        default=[],  # 默认不选中任何项
        help="勾选对方具备的额外优势"  # 帮助提示
    )
    # 显示每个加分项的分值说明
    bonus_text = " | ".join([f"{k}: +{v}分" for k, v in FEMALE_BONUS_ITEMS.items()])
    st.caption(f"💡 加分说明: {bonus_text}")
    
    # 将所有选择整合到字典中
    female_selections = {
        "appearance": f_appearance,  # 颜值选择
        "age": f_age,  # 年龄选择
        "marriage": f_marriage,  # 婚史选择
        "income": f_income,  # 收入选择
        "career": f_career,  # 职业选择
        "body": f_body,  # 体态选择
        "education": f_education,  # 学历选择
        "height": f_height,  # 身高选择
        "family": f_family  # 家庭选择
    }
    
    # 计算女士基础得分
    female_result = calculate_female_score(female_selections, f_bonuses)

# 添加分割线
st.divider()

# ----- 风险评估区域（男女通用） -----
# 使用展开器包裹风险评估项，默认折叠
with st.expander("⚠️ 点击展开风险评估项（重要！请务必检查）", expanded=False):
    # 添加警示说明
    st.markdown("""
    <div style="background-color: #FFEBEE; padding: 15px; border-radius: 10px; border-left: 4px solid #F44336; margin-bottom: 15px;">
        <strong>⚠️ 风险提示：</strong>以下为关键风险因素，一旦触发将严重影响评分。请如实评估！
    </div>
    """, unsafe_allow_html=True)
    
    # 创建两列布局
    risk_col1, risk_col2 = st.columns(2)
    
    # 左侧列：高危红线项目
    with risk_col1:
        # 高危红线标题
        st.markdown("### ⛔ 高危红线 (每项 -70分)")
        # 初始化高危红线选中列表
        selected_high_risks = []
        # 遍历高危红线项目，为每个创建复选框
        for key, label in HIGH_RISK_ITEMS.items():
            # 创建复选框，选中则添加到列表
            if st.checkbox(f"🚨 {label}", key=f"high_{key}", help="勾选此项将扣除70分"):
                selected_high_risks.append(key)  # 添加选中的高危项
    
    # 右侧列：核心否决项目
    with risk_col2:
        # 核心否决标题
        st.markdown("### 🚫 核心否决 (每项 -40分)")
        # 初始化核心否决选中列表
        selected_core_vetos = []
        # 遍历核心否决项目，为每个创建复选框
        for key, label in CORE_VETO_ITEMS.items():
            # 创建复选框，选中则添加到列表
            if st.checkbox(f"⚠️ {label}", key=f"veto_{key}", help="勾选此项将扣除40分"):
                selected_core_vetos.append(key)  # 添加选中的否决项

# 计算风险扣分
risk_deduction, is_critical = calculate_risk_deduction(selected_high_risks, selected_core_vetos)

# 添加分割线
st.divider()

# ==========================================
# 第五部分：结果展示
# ==========================================
st.header("📊 评估结果")

# 根据性别获取相应的计算结果
if gender == "👨 男士评估":
    result = male_result  # 使用男士评估结果
else:
    result = female_result  # 使用女士评估结果

# 计算最终得分：(基础加权分 * 10) + 加分项 - 扣分项
base_score = result["weighted_sum"] * 10  # 基础加权分转换为百分制
bonus_score = result["bonus"]  # 加分项分数
final_score = base_score + bonus_score - risk_deduction  # 最终得分

# 确保最终得分不低于 0
final_score = max(0, final_score)

# 获取评级等级
rating_level, alert_type, advice = get_rating_level(final_score, is_critical)

# ----- 得分展示 -----
# 创建三列布局展示核心数据
score_col1, score_col2, score_col3 = st.columns(3)

# 左侧列：显示基础得分
with score_col1:
    st.metric(
        label="📈 基础加权分",  # 标签
        value=f"{base_score:.1f}",  # 数值
        help="基于各项指标加权计算的基础分数"  # 帮助提示
    )

# 中间列：显示加减分
with score_col2:
    # 计算净加减分
    net_adjustment = bonus_score - risk_deduction
    # 根据正负显示不同格式
    delta_text = f"+{bonus_score}" if bonus_score > 0 else "0"
    if risk_deduction > 0:
        delta_text += f" / -{risk_deduction}"
    st.metric(
        label="➕➖ 加减分",  # 标签
        value=f"{net_adjustment:+.0f}",  # 数值（带正负号）
        delta=f"加分{bonus_score} | 扣分{risk_deduction}",  # 详细说明
        delta_color="off"  # 不显示颜色
    )

# 右侧列：显示最终得分
with score_col3:
    st.metric(
        label="🎯 最终得分",  # 标签
        value=f"{final_score:.1f}",  # 数值
        help="综合所有因素后的最终评分"  # 帮助提示
    )

# 添加空行
st.markdown("")

# ----- 评级结果展示 -----
# 根据评级类型显示不同颜色的提示框
if alert_type == "success":
    # 绿色成功提示框
    st.success(f"### {rating_level}\n\n{advice}")
elif alert_type == "warning":
    # 黄色警告提示框
    st.warning(f"### {rating_level}\n\n{advice}")
else:
    # 红色错误提示框
    st.error(f"### {rating_level}\n\n{advice}")

# 添加空行
st.markdown("")

# ----- 得分明细展示 -----
# 使用展开器显示详细得分明细
with st.expander("📋 查看得分明细", expanded=True):
    # 创建表格数据
    detail_data = []
    # 遍历得分明细
    for item_name, scores in result["details"].items():
        # 将每项数据添加到列表
        detail_data.append({
            "评估项目": item_name,  # 项目名称
            "原始分": scores["原始分"],  # 原始得分
            "权重": scores["权重"],  # 权重百分比
            "加权分": scores["加权分"]  # 加权后得分
        })
    
    # 使用 st.dataframe 显示表格
    st.dataframe(
        detail_data,  # 数据
        use_container_width=True,  # 使用容器宽度
        hide_index=True  # 隐藏索引列
    )
    
    # 显示计算公式说明
    st.markdown(f"""
    ---
    **📐 计算公式:**
    
    `最终得分 = (基础加权分 × 10) + 加分项 - 扣分项`
    
    `{final_score:.1f} = ({result['weighted_sum']:.2f} × 10) + {bonus_score} - {risk_deduction}`
    """)

# ----- 页脚 -----
st.markdown("---")
# 添加免责声明
st.markdown("""
<div style="text-align: center; color: #888; font-size: 0.8rem; padding: 20px;">
    💕 本系统仅供娱乐参考，真正的爱情无法用分数衡量 💕<br>
    愿每个人都能找到属于自己的幸福 ✨
</div>
""", unsafe_allow_html=True)

