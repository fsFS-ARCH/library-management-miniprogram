<template>
  <div class="privacy-container">
    <div class="privacy-card">
      <div class="privacy-header">
        <el-button :icon="ArrowLeft" @click="router.push('/login')">返回</el-button>
        <h2>隐私政策</h2>
      </div>
      <div class="privacy-content">
        <p class="update-date">最后更新日期：2026年6月2日</p>
        <p class="intro">
          欢迎使用二级学院图书管理系统（以下简称"本系统"）。我们深知个人信息对您的重要性，并将按照法律法规的规定，保护您的个人信息及隐私安全。本隐私政策旨在向您说明我们如何收集、使用、存储、共享和保护您的个人信息，以及您可以如何管理您的个人信息。请您在使用本系统前，仔细阅读并充分理解本隐私政策的全部内容。
        </p>

        <h3>一、信息收集范围</h3>
        <p>在您使用本系统的过程中，我们会收集以下类型的个人信息：</p>
        <ol>
          <li><strong>手机号码</strong>：用于账号注册、身份验证、登录确认及重要通知推送。</li>
          <li><strong>学号/工号</strong>：用于标识您的身份，关联您在学院内的学籍或教职工信息。</li>
          <li><strong>真实姓名</strong>：用于身份核实、借阅凭证生成及相关服务提供。</li>
          <li><strong>微信OpenID</strong>：在您通过微信授权登录时收集，用于实现微信快捷登录及消息推送功能。</li>
          <li><strong>头像</strong>：用于个人资料展示及身份识别，您可自主选择是否上传。</li>
          <li><strong>角色身份（学生/教师/管理员）</strong>：用于确定您的系统权限及可使用的功能范围。</li>
          <li><strong>借阅记录</strong>：包括借阅书籍信息、借阅时间、归还时间等，用于图书借阅管理及逾期提醒。</li>
          <li><strong>预约记录</strong>：包括预约书籍信息、预约时间、取消记录等，用于图书预约管理及资源调配。</li>
          <li><strong>反馈记录</strong>：包括您提交的意见反馈、问题报告及处理状态，用于改进系统服务质量。</li>
        </ol>

        <h3>二、信息使用目的</h3>
        <p>我们收集上述信息仅用于以下目的：</p>
        <ol>
          <li><strong>身份验证与登录</strong>：确认您的身份，保障账号安全，防止未授权访问。</li>
          <li><strong>图书借阅与预约管理</strong>：处理您的借阅、归还、续借及预约请求，维护图书馆藏资源的有序流转。</li>
          <li><strong>逾期提醒与通知推送</strong>：在借阅即将到期或已逾期时，通过系统通知、短信或微信消息等方式及时提醒您，避免产生逾期记录。</li>
          <li><strong>数据统计与分析</strong>：对借阅数据、预约数据等进行统计分析，优化图书采购决策和资源配置，提升图书馆运营效率。</li>
          <li><strong>用户服务优化</strong>：基于您的使用行为和反馈意见，持续改进系统功能和服务体验。</li>
        </ol>

        <h3>三、信息存储与保护</h3>
        <p>我们采取多种技术和管理措施，保障您的个人信息安全：</p>
        <ol>
          <li><strong>加密存储</strong>：用户密码采用bcrypt算法进行单向加密存储，确保即使数据泄露也无法还原明文密码；系统采用JWT Token机制进行身份认证，Token设有有效期限，过期后需重新登录验证。</li>
          <li><strong>访问权限控制</strong>：实行基于角色的访问控制（RBAC），严格限制不同角色对用户数据的访问权限，仅授权人员可在必要范围内访问用户信息，所有访问操作均留有日志记录。</li>
          <li><strong>数据保留期限</strong>：您的个人信息将在您的账号存续期间予以保留。账号注销后，我们将在30天内删除或匿名化处理您的个人信息，法律法规另有规定的除外。</li>
          <li><strong>安全传输</strong>：本系统所有数据传输均采用HTTPS加密协议，防止数据在传输过程中被窃取或篡改。</li>
        </ol>

        <h3>四、信息共享</h3>
        <p>我们郑重承诺：</p>
        <ol>
          <li>我们不会向任何第三方共享、出售、出租或交易您的个人信息。</li>
          <li>仅在以下例外情况下，我们可能需要共享您的个人信息：
            <ul>
              <li>法律法规要求：根据相关法律法规、法律程序、诉讼或政府主管部门的强制性要求，我们可能需要披露您的个人信息。</li>
              <li>保护公共利益：为保护本系统及其他用户的合法权益、公共安全或公共利益，在合理必要的情况下，我们可能需要披露相关信息。</li>
              <li>经您事先同意：在获得您明确同意后，我们可能会与指定第三方共享您的个人信息。</li>
            </ul>
          </li>
        </ol>

        <h3>五、用户权利</h3>
        <p>我们尊重并保障您对个人信息的以下权利：</p>
        <ol>
          <li><strong>查询个人信息</strong>：您有权随时登录本系统查看您的个人资料及账户信息。</li>
          <li><strong>更正不准确信息</strong>：如发现我们持有的您的个人信息有误，您有权要求我们更正，您可通过系统设置自行修改或联系管理员协助更正。</li>
          <li><strong>删除账号及关联数据</strong>：您有权申请注销账号，账号注销后我们将在30天内删除您的个人信息及关联的借阅记录、预约记录等数据。</li>
          <li><strong>撤回授权同意</strong>：您有权撤回此前给予的授权同意。撤回同意不影响撤回前基于您同意已进行的个人信息处理活动的效力。</li>
          <li><strong>获取个人信息副本</strong>：您有权获取您的个人信息副本，可联系管理员导出您的个人数据。</li>
        </ol>

        <h3>六、未成年人保护</h3>
        <p>我们对未满18周岁的未成年人信息采取特别的保护措施：</p>
        <ol>
          <li>若您为未满18周岁的未成年人，应在您的监护人仔细阅读本隐私政策并同意后，方可使用本系统。</li>
          <li>我们对未成年人信息的收集范围进行严格限制，仅收集为提供基本服务所必需的信息，不会收集额外的不必要信息。</li>
          <li>我们对未成年人的个人信息采取加密存储、严格访问控制等强化保护措施，确保信息安全。</li>
          <li>如我们发现在未获得监护人同意的情况下收集了未成年人的个人信息，将尽快删除相关信息。</li>
          <li>监护人均有权查询、更正、删除未成年人的个人信息，请联系管理员处理。</li>
        </ol>

        <h3>七、隐私政策更新</h3>
        <p>我们可能会适时修订本隐私政策：</p>
        <ol>
          <li>隐私政策更新后，我们将通过系统公告或站内通知的方式告知您，确保您及时了解政策的变更内容。</li>
          <li>对于重大变更（如信息收集范围扩大、信息使用目的变更等），我们将重新获取您的明确同意。</li>
          <li>若您在隐私政策更新后继续使用本系统，即视为您同意受修订后的隐私政策约束。</li>
          <li>若您不同意修订后的隐私政策，您有权停止使用本系统并申请注销账号。</li>
        </ol>

        <h3>八、联系方式</h3>
        <p>如您对本隐私政策有任何疑问、意见或建议，或需要行使您的个人信息权利，请通过以下方式联系我们：</p>
        <ul class="contact-list">
          <li>联系邮箱：<strong>library-admin@college.edu.cn</strong></li>
          <li>联系电话：<strong>0571-88888888</strong></li>
          <li>办公地址：二级学院图书馆管理办公室</li>
        </ul>
        <p>我们将在收到您的请求后15个工作日内予以回复。</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ArrowLeft } from '@element-plus/icons-vue'

const router = useRouter()
</script>

<style scoped>
.privacy-container {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.privacy-card {
  max-width: 800px;
  width: 90%;
  padding: 40px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
}

.privacy-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 20px;
}

.privacy-header h2 {
  margin: 0;
  color: #303133;
  font-size: 22px;
}

.privacy-content {
  max-height: calc(100vh - 120px);
  overflow-y: auto;
  padding-right: 10px;
  line-height: 1.8;
  color: #606266;
  font-size: 14px;
}

.privacy-content::-webkit-scrollbar {
  width: 6px;
}

.privacy-content::-webkit-scrollbar-thumb {
  background: #c0c4cc;
  border-radius: 3px;
}

.privacy-content::-webkit-scrollbar-track {
  background: transparent;
}

.update-date {
  color: #909399;
  font-size: 13px;
  margin-bottom: 16px;
}

.intro {
  margin-bottom: 24px;
  text-indent: 2em;
}

.privacy-content h3 {
  color: #303133;
  font-size: 16px;
  font-weight: 700;
  margin: 28px 0 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #ebeef5;
}

.privacy-content ol,
.privacy-content ul {
  padding-left: 20px;
  margin: 8px 0;
}

.privacy-content ol li,
.privacy-content ul li {
  margin-bottom: 8px;
}

.privacy-content ol li strong,
.privacy-content ul li strong {
  color: #303133;
}

.privacy-content ul ul {
  margin-top: 6px;
  padding-left: 18px;
}

.privacy-content ul ul li {
  margin-bottom: 6px;
  list-style-type: disc;
}

.contact-list {
  list-style: none !important;
  padding-left: 0 !important;
}

.contact-list li {
  margin-bottom: 8px;
}

.contact-list li strong {
  color: #409eff;
}
</style>
