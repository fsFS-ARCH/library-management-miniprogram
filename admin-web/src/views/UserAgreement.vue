<template>
  <div class="agreement-page">
    <div class="agreement-card">
      <div class="agreement-header">
        <el-button :icon="ArrowLeft" @click="goBack" text class="back-btn">返回</el-button>
        <h1 class="agreement-title">用户协议</h1>
      </div>
      <div class="agreement-meta">最后更新日期：2026年6月2日</div>
      <el-divider />
      <div class="agreement-content">
        <h2>一、服务内容与范围</h2>
        <p>本系统为二级学院图书管理系统（以下简称"本系统"），旨在为学院师生提供便捷、高效的图书管理与服务。本系统提供的服务内容包括但不限于：</p>
        <p><strong>1. 图书借阅服务：</strong>用户可通过本系统查询馆藏图书信息、办理图书借阅与归还手续，实时查看个人借阅记录及应还日期。</p>
        <p><strong>2. 图书预约服务：</strong>当所需图书已被借出时，用户可在线预约该图书，系统将在图书归还后按预约顺序通知用户，预约图书将在指定位置保留三日供用户取阅。</p>
        <p><strong>3. 图书漂流与捐赠：</strong>用户可通过本系统参与图书漂流活动，将个人闲置图书捐赠至图书馆，供其他读者借阅流转，促进知识共享与图书资源循环利用。</p>
        <p><strong>4. 丢损报修：</strong>用户发现图书存在破损、缺页等问题时，可通过本系统进行报修登记；图书遗失时可通过系统申报丢失并按相关赔偿规定处理。</p>
        <p><strong>5. 消息通知：</strong>系统将通过站内消息、短信或邮件等方式向用户发送借阅到期提醒、预约到馆通知、系统公告等重要信息，用户应保持联系方式畅通。</p>
        <p><strong>6. 数据统计：</strong>系统为用户提供个人借阅统计、阅读偏好分析等功能，同时为管理员提供馆藏利用率、借阅趋势等数据报表，辅助图书采购与管理决策。</p>
        <p><strong>7. 意见反馈：</strong>用户可通过本系统提交对图书馆服务、馆藏建设、系统功能等方面的意见与建议，图书馆将及时处理并回复。</p>

        <h2>二、用户账号</h2>
        <p>1. 用户注册本系统账号时，须提供真实、准确、完整的个人信息，包括但不限于真实姓名、学号/工号、手机号码等。因提供虚假信息导致的一切后果由用户自行承担。</p>
        <p>2. 用户应妥善保管账号及密码，不得将账号出借、转让或以任何方式允许他人使用。因账号保管不善导致的图书丢失、信息泄露等问题，由账号持有人承担全部责任。</p>
        <p>3. 用户如发现账号被盗用、存在异常登录或遭受未经授权的访问，应立即通知系统管理员并采取必要措施保护账号安全。</p>
        <p>4. 用户毕业、离职或因其他原因离校时，应归还所有借阅图书并结清相关费用，图书馆有权在用户离校后冻结或注销其账号。</p>

        <h2>三、用户行为规范</h2>
        <p>1. 用户不得恶意占用图书资源，包括但不限于：大量借阅后长期不归还、反复借阅同一图书以阻止他人使用、利用系统漏洞绕过借阅限制等行为。</p>
        <p>2. 用户不得在系统中填写虚假借阅信息，不得伪造借阅记录或归还记录，不得冒用他人账号办理借阅手续。</p>
        <p>3. 用户不得利用本系统从事任何违反中华人民共和国法律法规的活动，包括但不限于传播违法信息、侵犯他人知识产权、进行商业推广等。</p>
        <p>4. 用户不得对本系统进行攻击、破坏或干扰，包括但不限于：尝试非法入侵系统服务器、传播计算机病毒、利用技术手段获取未授权数据、恶意刷量或进行拒绝服务攻击等。</p>
        <p>5. 用户应遵守图书馆各项规章制度，爱护图书及馆内设施，保持良好的阅读秩序，尊重图书馆工作人员及其他读者。</p>

        <h2>四、借阅规则</h2>
        <p>1. 借阅期限：学生读者单次借阅期限为15天，教师读者单次借阅期限为30天，自借阅之日起计算。</p>
        <p>2. 续借规则：用户可在借阅到期前申请续借。学生读者每次续借延长7天，教师读者每次续借延长15天，每位用户每本图书最多续借2次。已逾期的图书不可续借。</p>
        <p>3. 逾期费用：图书逾期未还的，按每本每天0.1元的标准收取逾期费，逾期费累计计算，直至图书归还为止。逾期费用从用户押金中扣除或由用户另行缴纳。</p>
        <p>4. 预约规则：用户预约图书后，系统将在图书归还时通知预约用户，预约图书将在指定取书地点保留3天。逾期未取的，预约自动取消，图书将重新上架或流转至下一位预约用户。</p>
        <p>5. 借阅数量：学生读者同时借阅上限为5册，教师读者同时借阅上限为10册。</p>

        <h2>五、丢损赔偿</h2>
        <p>1. 图书丢失：用户借阅期间造成图书丢失的，应按图书原价全额赔偿。如该图书为绝版或难以采购的珍贵图书，图书馆有权要求用户按原价的2至5倍赔偿。</p>
        <p>2. 图书损坏：用户借阅期间造成图书损坏的，根据损坏程度进行赔偿。轻微损坏（如少量涂写、折页）赔偿原价的10%至30%；中度损坏（如缺页、严重污渍）赔偿原价的50%至80%；严重损坏导致图书无法继续流通的，按丢失处理。</p>
        <p>3. 赔偿金额由图书馆管理员根据实际损坏情况核定，用户对核定结果有异议的，可向图书馆主管领导申请复核。</p>
        <p>4. 用户在赔偿后如找到原图书且图书仍可正常使用，可在赔偿后30日内凭赔偿凭证申请退还赔偿款（扣除逾期费用）。</p>

        <h2>六、免责声明</h2>
        <p>1. 因不可抗力（包括但不限于自然灾害、战争、政府行为、疫情等）导致本系统服务中断或数据丢失的，本系统不承担赔偿责任，但将尽最大努力减少用户损失并尽快恢复服务。</p>
        <p>2. 本系统因日常维护、功能升级等原因需要暂停服务的，将提前通过系统公告、短信或邮件等方式通知用户，因紧急情况无法提前通知的除外。</p>
        <p>3. 因用户自身原因（包括但不限于密码泄露、账号出借、设备安全等）导致个人信息泄露或账号被盗用的，本系统不承担责任。</p>
        <p>4. 本系统中可能包含指向第三方网站或服务的链接，本系统对第三方网站的内容、隐私政策及服务质量不承担任何责任。</p>
        <p>5. 本系统不对因网络延迟、系统故障等技术原因导致的借阅操作失败或数据差异承担责任，但将积极协助用户解决相关问题。</p>

        <h2>七、协议变更</h2>
        <p>1. 本系统有权根据法律法规变化、业务发展需要等原因对本协议进行修订，修订后的协议将通过系统公告的方式通知用户。</p>
        <p>2. 协议变更通知发布后，用户继续使用本系统服务的，视为接受变更后的协议内容。</p>
        <p>3. 对于涉及用户重大权益的协议变更（如借阅规则调整、费用标准变更等），本系统将要求用户重新确认后方可继续使用相关服务。</p>
        <p>4. 用户不同意变更后协议的，有权停止使用本系统服务，并应在此之前归还所有借阅图书及结清相关费用。</p>

        <h2>八、争议解决</h2>
        <p>1. 本协议的订立、效力、解释、履行及争议解决均适用中华人民共和国法律。</p>
        <p>2. 因本协议或本系统服务引起的或与之相关的任何争议，双方应首先通过友好协商方式解决。</p>
        <p>3. 协商不成的，任何一方均有权向图书馆所在地有管辖权的人民法院提起诉讼。</p>
        <p>4. 在争议解决期间，双方应继续履行本协议中不涉及争议的其他条款。</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ArrowLeft } from '@element-plus/icons-vue'

const router = useRouter()

const goBack = () => {
  router.push('/login')
}
</script>

<style scoped>
.agreement-page {
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
  box-sizing: border-box;
}

.agreement-card {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  max-width: 800px;
  width: 100%;
  padding: 40px;
  box-sizing: border-box;
}

.agreement-header {
  display: flex;
  align-items: center;
  gap: 16px;
}

.back-btn {
  font-size: 14px;
  color: #667eea;
}

.back-btn:hover {
  color: #764ba2;
}

.agreement-title {
  font-size: 24px;
  font-weight: 700;
  color: #303133;
  margin: 0;
}

.agreement-meta {
  margin-top: 12px;
  font-size: 13px;
  color: #909399;
}

.agreement-content {
  max-height: calc(100vh - 120px);
  overflow-y: auto;
  padding-right: 8px;
}

.agreement-content::-webkit-scrollbar {
  width: 6px;
}

.agreement-content::-webkit-scrollbar-thumb {
  background: #c0c4cc;
  border-radius: 3px;
}

.agreement-content::-webkit-scrollbar-track {
  background: transparent;
}

.agreement-content h2 {
  font-size: 18px;
  font-weight: 700;
  color: #303133;
  margin-top: 28px;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #ebeef5;
}

.agreement-content h2:first-child {
  margin-top: 0;
}

.agreement-content p {
  font-size: 14px;
  color: #606266;
  line-height: 1.8;
  margin: 8px 0;
  text-align: justify;
}

.agreement-content strong {
  color: #303133;
}
</style>
