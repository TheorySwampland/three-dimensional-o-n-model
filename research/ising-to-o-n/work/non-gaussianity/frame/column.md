# 每个真实停法的一访只差一份奇异测度

**研究推导，待复核。** 假设[另开桥的时间切口](fresh.md#真实时间的切口)的三维零场最近邻球面、三四分量、偶周期磁化率端点原温度周期热力学极限、W、宽二荷纪录、向外幂及有效尺度极限。使用同样的 $W,f,\gamma,\nu,p,G$。弱桥以 $\gamma$ 表示，$p$ 仍为它的末图。下面先在这张末图上打开普通桥，随后回到弱桥本身的任意真实停止。

## 在末图的一次时间位置

取 $K\Subset D\Subset\{f>0\}$，$0\le a,b\le f$ 为固定光滑窗，$\ell_x(b)=p_b(x)/p_f(x)$。对任意表 $Q$，用原始时间、格点磁腿 $z_j$ 不放大、普通体积磁窗带 $s^{-3}/\sqrt{g_s}$ 的规范，
$$
       B_j^Q(a,b)=\int T_j\,d\mu^Q_{a,b}
              =\tfrac12\langle z_j^2\bar z_a\bar z_b\rangle_Q .
$$
这里 $Q$ 只作半径表下标，$z$ 含实际长度。令 $\sum_K$ 表对 $j/s\in K$ 求和。则
$$
 \boxed{\qquad
    \int d\nu\,\frac1{m_s}\sum_K
      |B_j^p(a,b)-\ell_{j/s}(a)\ell_{j/s}(b) B_j^p(f,f)|\to0 .
       \qquad}                                                     \tag{1}
$$
总变差保留的是位置和弱桥的所有步列与时间。以下证明只用紧集内的指标，不追踪轨迹出大盒的事件。

在末图的 $u\to f$ 新桥上，$u\le f$ 是固定非负光滑窗，记 $I_t,\zeta$ 为放缩后的位置、寿命，$B$ 为它的实际终点除以 $s$。置
$$
    d\mathbb M=d\nu\,d\mu^p_{u,f}\,\chi(I_t)\mathbf1_{\{0<t<\zeta\}}\,dt
$$
其中非负光滑 $\chi$ 紧支于 $D$，在 $K$ 上为一。照[终点壳](restart.md#只用极限中的二阶壳平均)取向内合格半径 $r\downarrow0$，非负光滑概率窗 $\varphi_r$ 支在距原点 $r$ 至 $2r$ 之间，$I(r)=\int G\varphi_r\asymp G(r)$，定义
$$
                 Z_r(t)=\int_t^\zeta
                     \frac{\varphi_r(I_l-I_t)}{\alpha I(r)}\,dl.
$$
按[有序时间 (6)](fresh.md#可读出的任意阶时间)读 $n=1,2,3$，在一次标记的极限质量 $M=\alpha\int\chi p_u p_f$ 下有
$$
 \begin{gathered}
   \lim_s\int d\mathbb M=M,\qquad
   \lim_{r\to0}\lim_s\int Z_r\,d\mathbb M=M,\qquad
        \sup_r \limsup_s\int Z_r^2\,d\mathbb M<\infty,\\
   \lim_{r\to0}\lim_s\int Z_{r_0}Z_r\,d\mathbb M
                                  =\lim_s\int Z_{r_0}\,d\mathbb M .
 \end{gathered}
$$
确实，固定 $I_t=x$ 后，后续每一枚在 $z$ 都增添 $\alpha G$ 并把最后的 $p_f$ 改在 $z$ 读取。故一次用近似恒等核 $G\varphi_r/I(r)$，平方先对后一枚用 $\|G*\varphi_r\|_\infty\lesssim I(r)$。交叉项在小壳先出现时留下外壳原积分。外壳先出现时两条边都离零有固定距离，贡献为 $O_{r_0}(1/I(r))$。这里先固定半径，以紧集连续函数的张量积逼近所需联合窗，再取极限。

由此可逐次选壳使 $\bar Z_n=n^{-1}\sum_{i=1}^n Z_{r_i}$ 满足
$$
               \lim_n\limsup_s\int|\bar Z_n-1|^2\,d\mathbb M=0.
$$
记 $\chi_b=b(B)/f(B)$，取 $|J_t|\le1$ 为[切口 (1)](fresh.md#真实时间的切口)所允许的历史权。对固定 $r$ 用该式，得
$$
     \limsup_s\left|\int J_t Z_r(t)
                     [\chi_b-\ell_{I_t}(b)]\,d\mathbb M\right|
                              \lesssim r .                         \tag{2}
$$
因为换第二刀的终窗后，右边只剩在 $B$ 上的
$$
  \frac{\varphi_r(B-I_t)}{I(r)}
                     [p_b(B)-\ell_{I_t}(b)p_f(B)] .
$$
方括号有界于 $C r p_f(B)$。放开 $J_t$，对该非负上界再用同一公式，余下就是 $Cr$ 乘一次壳平均。$r$ 充分小时壳在 $D$ 内，$p_f$ 在该区有正底。带 $I_t,B$ 关系的权可先取分离变量的有限和，逼近误差对 $J_t$ 一致，右侧的质量用在此壳支撑邻域为一的终窗和一次时间矩支付。

在 (2) 取所选壳的算术平均，用 Cauchy 消去 $\bar Z_n-1$，即得
$$
             \int J_t[\chi_b-\ell_{I_t}(b)]\,d\mathbb M=o(1).
                                                                    \tag{3}
$$
在 $\gamma$ 给出后，每个位置可在积分前选择符号作 $J_t$。取 $u=a$ 得到 (1) 中第一枚 $b$ 的替换，再用桥反向对称性，以 $u=f$ 换另一端。若换端时要求先换新桥终窗，可将起窗权比作为预先可读的测试。这也表明 (3) 可保留两端的乘积测试。

## 回到弱桥前缀

在 $\nu$ 下读弱桥 $\gamma$。用 $\sigma$ 表任一真实停法，不预读终点和剩余停留。写 $q_\sigma$ 为此刻的半径平方，$\mathbb E_\sigma$ 为条件期望，令
$$
     C_j=\mathbb E_\sigma B_j^p(f,f),\qquad
     m_j(b)=\mathbb E_\sigma [T_j^{>\sigma}\,b(B_0)/f(B_0)],
     \qquad m_j=m_j(f)
$$
其中 $B_0$ 为弱桥真实终点除以 $s$，$T_j^{>\sigma}$ 是未定标的剩余时间。则
$$
   \boxed{\qquad
    \frac1{m_s}\sum_K
      |B_j^{q_\sigma}(a,b)-C_j\ell_{j/s}(a)\ell_{j/s}(b)|
                                \xrightarrow{\Pr}0 .
        \qquad}                                                    \tag{4}
$$
可以对选中的有限张固定光滑窗一起使用。

先在 $a=b=f$ 的场合说明。尾段桥在给定前缀后有一个非负活动端。由[当前点的直接代价 (1)](../traceaxis/charge.md#当前点的直接代价)，每处
$$
                    B_j^{q_\sigma}(f,f)\ge C_j .
$$
给一枚光滑非负 $v$ 在 $K$ 上为一。在两边乘 $v(j/s)$ 求和再除以 $m_s$。右边由[一次标记 (5)](restart.md#多添普通桥)及条件期望趋于 $\alpha\int v p_f^2$。左边有相同的概率极限。为此直接用[一侧二次源的交错 (1)](../overlap/heat.md#结论)，列出更换初图以后的输入。

* 在 $q$ 上 $f$ 的磁四阶亏损趋零，$p$ 的同窗方差和亏损有[均方和一次估计 (3)](../arrival/linear.md#结论)。由[首根缺口 (2)](../spur/lock.md#单腿交错的首根缺口与所有前缀的亏损)在全部前缀恢复同窗方差，故上冲参数趋零。
* 所引交错证明中 (6) 只读末图上固定数目的 $f\to f$ 普通桥，每个至多取一枚标记。由[普通编号的经验平均](restart.md#多添普通桥)，在 $\nu$ 下这些读数的固定系数收敛于所需参考值，取绝对误差及再乘弱桥的全程 $v$ 时间仍成立。弱桥这种全程时间的高矩也在同一处给出。
* 于是可将系数误差放入条件期望，得到该页 (7)。在每张当前图上用有限图的正负活动腿比较，最大根参数的剩余项至多两倍上冲乘弱桥余时的条件均值再加小误差。余时条件均值紧，故这一项趋零。若已经走完，直接读末图即可。

两边非负差的和因而趋零。对任意 $0\le a,b\le f$，差
$$
          B_j^{q_\sigma}(a,b)-\mathbb E_\sigma B_j^p(a,b)
$$
仍逐项非负，且不超过两端都取 $f$ 的差。用 (1) 及条件 Jensen 得 (4)。

## 尚未消去的量

任意固定 $0<L<\infty$ 时，
$$
 \boxed{\qquad
    \mathbb E_\nu\frac1{m_s}\sum_{\substack{j/s\in K\\m_j\le L C_j}}
          |m_j(b)-\ell_{j/s}(b)m_j|\longrightarrow0.
       \qquad}                                                     \tag{5}
$$
若 $\gamma$ 已读完，左边为零。否则 $m_j(b)$ 是当前图一访 $B_j^{q_\sigma}(i,b)$ 除以从活动点 $i$ 到 $f$ 的响应。由[一访的相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)，在 $B_j^{q_\sigma}(f,f)>0$ 时，设
$$
 r_j=\frac{B_j^{q_\sigma}(f,b)}{B_j^{q_\sigma}(f,f)},
 \qquad e_j^2=r_j^2-\frac{B_j^{q_\sigma}(b,b)}{B_j^{q_\sigma}(f,f)} .
$$
则误差至多 $m_j(|r_j-\ell_{j/s}(b)|+e_j)$，$r_j,e_j\in[0,1]$。在 (5) 的区域里，分母为零时 $m_j=0$。由 (4)，按 $C_j/m_s$ 取和后两个误差都依概率趋零。用 $m_j\le L C_j$ 即得所需的概率收敛，弱桥时间高矩和条件 Jensen 给出一致可积性。

也就是说，若要把 (5) 推到全体位置，只须排除一批相对于下述另开桥读数奇异的位置。一个充分条件是对每个紧区和所需停法，
$$
 \lim_{L\to\infty}\limsup_s
       \mathbb E_\nu\frac1{m_s}\sum_{j/s\in K}
                       m_j\mathbf1_{\{m_j>L C_j\}}=0 .              \tag{6}
$$
等价地，在给出报告后可选的格点集上，若 $C_j$ 的归一总和的期望趋零，则 $m_j$ 的也趋零。反向用 $\{m_j>L C_j\}$ 作对角抽取即可。已有的[空间小集界](adjacent.md#结论)用于选定旧桥后，但没有允许按这条新弱桥本身的报告再选小集。

说明 (6) 所接的结论。若对每个停法及紧区都有 (6)，则 $D$ 中全部阶的有序时间位置及物理终点的联合极限为
$$
     \alpha^k h(x_1)\prod_{i<k}G(x_i-x_{i+1})\,G(x_k-z) f(z)
                       \,d\mathbf x\,dz
                      \qquad(k\ge1),                               \tag{7}
$$
其中 $h$ 是弱端响应极限。确实在第 $k-1$ 枚标记处停止，(5) 去掉限制后可以把终点测试 $b/f$ 换成 $\ell_{x_k}(b)$。可先截累计盒内时间到固定整数，再在其上以 Lebesgue 测度读前 $k-1$ 个时刻，用全程时间高矩放开上界。故最后变量必以 $G(x_k-z) f(z)\,dz$ 出现。对 $k=1$ 已有[真实终点 (1)](restart.md#结论)，一般 $k$ 用该页末节的二阶壳平均，按[缩掉最后一枚](../interior/renewal.md#把最后一枚缩到真实终点)归纳。
此处只需壳的二阶界。此前总时间的大值可用其高矩与壳的二阶界先截掉。倒序项限制第 $k-1$ 枚离终点至少 $\delta>0$ 后，壳标记出现在它之前的贡献由[有序二访](restart.md#结论)上控为 $C_\delta/I(r)$。两者过近的部分用一次联合密度、壳二阶界与总时间高矩支付，最后令 $\delta\downarrow0$。在正序项对 $z$ 积分就是近似恒等核除以 $\alpha$，因而得到 (7)。整个推论保留 (6) 为前提。
