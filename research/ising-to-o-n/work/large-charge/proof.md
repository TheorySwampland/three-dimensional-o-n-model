# 三维临界 XY 模型的电荷能隙与扭转刚度

取三维零场最近邻铁磁 XY 模型，临界参数为全格自由态点积磁化率首次发散的 $\beta_\chi$。问题是控制自由侧壁、横截面 $[-4R,4R]^2$、长 $2R+2$、两端各自全固定的相对角曲率 $\mathcal T_R$。本稿为部分证明，**尚未得到** $\sup_R\mathcal T_R<\infty$。以下所有角均用弧度，所有对数均为自然对数。

## 目前最强的比较与缺口

### 原自由柱的逐荷对数下界

令 $m=E_1(R)$，$\Delta_{0,+}$ 是荷零、关于角反射偶的第一激发相对真空的能量，记
$$
 b=Rm,\qquad T=\mathcal T_R,\qquad U=1+\sqrt{T/(R\Delta_{0,+})}.
$$
对每个 $R$ 及每个非零整数荷，[中性硬端的松弛时间 (1)–(6)](relaxation.md)给出
$$
 \boxed{\qquad
      \frac{R E_q(R)}{|q|}\ge c\left[b+
                \frac{\log(1+bU |q|)}{U}\right].
 \qquad}
$$
此处 $R$ 无需创纪录。先在长度 $N\asymp R U$ 处压低中性硬端谱矩，再用一荷传递到长度 $2N$，此时固定端曲率至多 $4/(Nm)$。把接线比较用于这一长度，估计角分布的整个尾部。小 $Nm$ 时反过来用原长度上的 $m(2R+2)T\gtrsim1$，从而消去对小能量取对数的损失。

若在临界点 $\liminf_R b>0$ 且 $U$ 有界，则先固定正整数荷取 $R\to\infty$ 的下极限，得 $c'\log(1+q)$ 的增益，再送 $q\to\infty$。两项条件都尚未证明。沿无界纪录有 $bT\asymp1$ 或 $R\Delta_{0,+}\le C T/\log^2(2+bT)$。在其中 $b\ge b_0>0$ 的部分，再用[软端阈值 (1)–(4)](threshold.md)对不同长度反复减半场强，可同时得到
$$
 R\Delta_{0,+}\le C_{b_0}\min\left\{
 \frac{T}{\log^2(2+T)},\frac{\log(2R)}{\log(2+T)}\right\}.
$$
特别地，若还有 $T\ge R^\alpha$，$\alpha>0$ 固定，则中性偶隙至多为 $C_{\alpha,b_0}/R$。此结论不要求全格二点有非接触的极限。

### 同一正场上的全部距离和全部矩

取齐次纵场 $h>0$，先取全格自由极限，写 $M=\langle\cos\theta_0\rangle_h$，$K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h$，$\chi=M/h=\sum_xK_h(x)$。在下面的估计中 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$。定义
$$
 V_h(t)=h^2\sum_x K_h(x)(1-\cos(t x_1)),\qquad
 d_p(h)^p=\chi^{-1}\sum_x |x_1|^p K_h(x),\quad
 \rho(h)=h^2\chi d_2(h)^2/2 .
$$
对所有充分大的纪录半径，只要 $R^3 hM\le T$ 或 $R^3V_h(1/R)\le\epsilon T$，就有
$$
 \boxed{\qquad K_h(n e_1)\ge c R^{-2} e^{-C n/R},\qquad
 \sum_{n\le |x|_\infty\le C R e^{Cn/R}} K_h(x)\ge c R e^{-C n/R}
                 \quad(n\ge1).\qquad}
$$
常数仅依赖模型。[有限横宽 (3)](aperture.md)在两带上取得虚角下界。[保留强带 (1)–(10)](guard.md)给新增的齐次场安排恒定角度的邻域，使短距对只有齐次场贡献。远过带宽的部分用整个环带的曲率支付，再将横向三角权对应的慢谱平移到指定距离。这样消去了磁化率损失和指数中含 $\log R$ 的附加项。

设 $L=(hM)^{-1/3}$。在 $n\le\lceil BL\log(2L)\rceil$ 内，[有限平均 (1)–(4)](nearby.md)将逐点下界保持到 $R/L\le\min(c_B T,c'R^{1/7})$。反过来，若某个 $B>0,\alpha\in(0,1]$ 及所有充分小场满足
$$
        L^2 K_h(\lceil B L\log(2L)\rceil e_1)
                       \le C\exp[-c_1(\log(2L))^\alpha],
$$
则[单频响应 (7)](reach.md)给 $\mathcal T_R\le C'(\log(2R))^{1-\alpha}$。端点 $\alpha=1$ 足以闭合，尚未由 $\beta_\chi$ 推出。

在每个充分大的纪录取 $R^3 V_h(1/R)=\epsilon T$。由[同时取矩 (1)–(5)](momentwindow.md)，同一个场满足
$$
        T\le C R\rho(h),\qquad
        \chi\, d_p(h)^p\ge c R(c p R)^p\qquad (2\le p<\infty).
$$
因此只须证明
$$
 \sup_{0<h<h_0}\rho(h)\inf_{2\le p<\infty}
                 \left[\chi(d_p(h)/p)^p\right]^{1/(p+1)}<\infty .
$$
这个上界尚缺。若只假定某个固定 $p\ge2$ 的 $hM d_p^3$ 有界，则存在 $0<\eta<1/2$，令 $\alpha=(1-\eta)/(p+2-\eta)$，有
$$
 \mathcal T_R\le C R^\alpha,\qquad
 E_q(R)\ge c |q| (|q|/|B_R|)^{1/(2-\alpha)}
                       \quad (1\le |q|\le |B_R|).
$$
较[原固定阶估计 (4)](order.md)去掉了对数因子。固定阶仍有尺寸幂损失。

### 开路与 Ising 换源的差别

[强带开路的阶乘矩](factorial.md)在 $R^3 hM\le T$ 给出两块相距常数倍 $R$、边长也为常数倍 $R$ 的长方体。对每个 $1\le q\le cT$，给每块各插入 $q$ 条求和的横向外腿，只保留全部跨块配对，所得权仍至少是 $q!(cR^4)^q$。这个下界容许 Wick 配对的阶乘量级，尚不能排除高斯性。

[幽灵点折叠 (1)–(5)](ghostfold.md)在同一份随机径向削弱 $D_i=1-t_i$ 上给出 $\mathbb E D_i=m_i^2$ 和 $|\operatorname{Cov}(D_i,D_j)|\le 5m_im_jK_{ij}$，其中 $m_i$ 为局部磁化。Ising 双流的幽灵簇指示有相应方差恒等式。XY 要另外保留四腿均不通幽灵点的直连权，才能消去短距离的裸平方项。

还有一条针对 $Q=hM\xi^3$ 有界时剩余困难的路径结论。设 $\xi=d_2/\sqrt2$，$m_T(h)$ 为正场横向指数质量，$v=1/(m_T(h)L)$。若此时刚度无界，就有 $v\to\infty$ 的场列。[首达整带](invisibility.md)、[撤场后补探针](localprobe.md)、[稀疏集合](patchprobe.md)及[零场荷矩](cavitymoment.md)可用于同一段受削弱的轨迹。[收缩盒 (2)](shrinkingprobe.md)在 $r=\lfloor L v^{-2/5}\rfloor$ 给出自由半空间边界原点的零场局部磁化率与全格对应量之比至多 $Cv^{-14/15}$。[整段贯穿 (1)–(2)](corridor.md)还迫使一条连续轨迹各点的局部响应很小，即使恢复根附近的普通边也一样，而周围同尺度大盒的二点总亏损却很小。尚未证明两者不能共存。

### 正场窗口给出的刚度上界

沿第一自旋分量加齐次场 $h>0$，先取全格自由极限，写
$$
 M(h)=\langle\cos\theta_0\rangle_h,\qquad
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 \chi_h=\sum_x K_h(x)=M(h)/h,
$$
$$
 \xi_h^2=\frac{1}{2\chi_h}\sum_x x_1^2K_h(x),\quad
 Q(h)=hM(h)\xi_h^3,\quad A(h)=M(h)^3/h .
$$
在本节取小的固定 $h_0>0$，令 $U_R=1+\sup_{R^{-4}\le h\le h_0}Q(h)$、$D_R=1+\sup_{R^{-10}\le h\le h_0}A(h)$，空上确界取零。对原自由截面、真实转移和全部半径，[按损失重选弱场盒 (1)–(2)](loss.md)证明
$$
 \boxed{\qquad \mathcal T_R\le C U_R^2 D_R^{4/3},\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^3 U_{1/|\mu|}^2 D_{1/|\mu|}^{4/3}.\qquad}
$$
压强界用于充分小的非零 $|\mu|$。这个比较本身不对两个上确界作假设。与[原有限场窗口界](fieldenvelope.md)相比，磁化因子的幂从 $4$ 降到 $4/3$。困难集中在控制 $Q$ 及避免为很大的 $M^3/h$ 付费。

这里有三个关键步骤。

1. [连续标记 (1)–(5)](clock.md)把一次径向削弱连续展开，任一中间状态的剩余磁化损失逐点受终点分布控制。对任意不依赖场值的路径事件 $E$ 及 $H\ge h>0$，有 $\mathbb P_H(E)\ge\mathbb P_h(E)^{H/h}$，从而横向指数质量满足 $m_T(H)\le(H/h)m_T(h)$。这一步不限于临界点。
2. [访问集中](cluster.md)和[远处增场](holes.md)将远端开路上磁化高的位置分组。[整段损失 (7)](loss.md)进一步在每次选中心时固定一组仅在盒外增大的场。只在累计损失达到一或遇到远处的高磁化位置时重选。低磁化部分则用立即吸收概率支付代价。
3. [缓变实场 (1)–(4)](smoothfield.md)对齐次正场 $H$ 的有限支撑修改 $a_{j,y}=H+f_j(y)\in[h,H]$，用全格反射转移控制对数配分。各层首值之和与实际对数增量之差至多为
$$
                   \chi_h\xi_h^2\sum_{j,y}|f_j(y)-f_{j-1}(y)|^2 .
$$
这使中心附近可沿时间方向缓慢过渡到强场，而在其余整层使用强场的奇通道谱隙。

**条件性结论。** 若 $Q(h)$ 有界且零场全格点积 $G(x)\le C(1+|x|_\infty)^{-3/2}$，则 $A(h)$ 也有界。事实上半径 $C\xi_h$ 内至少有半数横向质量，$2K_h\le G$ 给 $\chi_h\lesssim \xi_h^{3/2}$，用 $Q$ 即得 $M^3\lesssim h$。由此或直接由[去掉全部对数的证明](endpoint.md)，有
$$
 \boxed{\quad \sup_R\mathcal T_R<\infty,\qquad
 g_{\beta_\chi}(\mu)=O(|\mu|^3),\qquad
 E_q(R)\ge c |q|^{3/2}/\sqrt{|B_R|}\quad (1\le |q|\le |B_R|).\quad}
$$
末式先固定整数 $q>0$ 再送 $R\to\infty$ 给 $\liminf R E_q(R)/q\ge c'\sqrt q$。这些假设尚未从 $\beta_\chi$ 推出。临界性用于磁化下界 $M\gtrsim h^{1/3}$ 和自由态红外界。较早的[远端磁化](farfield.md)有对数损失。若只给较慢的二点衰减，[非端点优化](armgain.md)和[两次使用立即吸收](localtime.md)另给出依赖衰减率的幂次，例如 $Q$ 有界、$G(x)\lesssim(1+|x|)^{-5/4}$ 时 $\mathcal T_R\lesssim R^{3/17}$。

### 只需一个格点的另一条路线

令 $L=(hM(h))^{-1/3}$。固定某个 $B>0,\epsilon>0$。若对所有充分小的正场都有
$$
              K_h(\lceil B L\log(2L)\rceil e_1)\le C L^{-2-\epsilon},
$$
则也得到上面方框内的全部结论，**不需要**另设 $Q$ 或 $A$ 有界。[单点证明 (A)、(6)–(11)](site.md)将两个软带的虚角对称地放在零两侧，使极远项只付半角的放大。改变场值把单点界转成远区幂律，再对慢谱平移，补上短距离处无法直接使用单点界的部分。该点态上界仍待证明。

若有发散的纪录 $T=\mathcal T_R=\max_{r\le R}\mathcal T_r$，[整段正场](fieldrange.md)和[可积亏损](fieldcost.md)给出区间 $\max(2,R/T)\le L\le R$ 上的低质量谱权必要条件。去掉两端各 $b$ 的对数宽度后，该文的归一化谱亏损的对数积分至多为 $Ce^{-b/2}$。另有[温度变化与谱底原子 (1)](atom.md)，固定 $h>0$ 时指数长度平方的增加量由温度区间内谱底原子的贡献控制。

### 原自由柱中的近线性谱

令 $m=E_1(R)$，$\delta=\min(1,\Delta_{0,+})$，$\Delta_{0,+}$ 是与真空正交的中性角反射偶空间的最低相对能量。$\Pi_s$ 是所有荷的能量不超过 $s$ 的投影，$z_x=e^{\mathrm i\omega_x}$。对每个固定 $a\ge1$，存在一个固定整数 $q_0>2a$ 及 $c_a,C_a,\eta_a>0$ 使
$$
 \boxed{\quad E_{q_0}(R)\le a q_0 m\quad\Longrightarrow\quad
 \max_{x\in B_R}\|\Pi_{\eta_a\delta} z_x\Pi_{\eta_a\delta}\|^2
                  \le C_a m e^{-c_a\delta/m}.\quad}
$$
[整带谱权 (2)–(6)](residuegap.md)用同时经过正负荷的两列 Ginibre 插入向上递推同一个一荷振幅。[小盒相对熵](plan3.md)与[中间尺度 (1)–(3)](mesoscopic.md)再将其传到全格。若发散纪录上 $\liminf Rm>0$ 且 $R\delta/\sqrt{T\log(2+T)}\to\infty$，则在所有 $\delta d\to\infty$、$d\sqrt{T\log(2+T)}/R\to0$ 的尺度上，规范化二点测度只能留下接触项。尚未排除这种退化，也未排除 $Rm\to0$ 或中性激发足够低。

还有两个无需假定幂律的估计。[首态相位跃迁](phasejump.md)和[整条路径的变差下尾](variation.md)从各荷能量约束圆周相位。[实场配对](fieldpair.md)与[任意阶张量 (1)–(3)](fieldtensor.md)在纪录 $T\ge1$ 上取 $hM(h)=T/R^3$，对能量不超过 $C_0 T/R$ 的带内任意两个单位向量 $\phi,\psi$ 及 $k\ge1$ 给出
$$
 \sum_{\mathbf x\in B_R^k}\left|\left\langle\phi,
           \prod_{j=1}^k z_{x_j}\psi\right\rangle\right|^2
       \le [C R^2 M(h)^2]^k .
$$
这里的上界不含一荷能隙分母。仅有能量低尚未推出足够强的反向矩阵元下界。

以下保留各阶段的有限尺度估计及其推导。相同前提下的带对数界已由上面的条件定理加强。

## 自由柱上的排斥与正场的两个长度

### 无条件估计

写 $m_r=E_1(r)$，$L_r=\log(2r)$。在题设自由侧壁和原传递核下，
$$
 \boxed{\begin{aligned}
 m_r-m_{3r}&\ge c r^{-7/2}L_r^{-5/2},\\
 E_q(r)-|q|m_r&\ge c (|q|-1) r^{-131/3}L_r^{-31/2}\qquad(|q|\ge2).
 \end{aligned}}
$$
首式见[整壁振幅 (1)](wallsum.md)。普通单份桥改换终点时保留当前位置的振幅，再用双副本的条件访问矩控制三次和。次式见[两处插入 (1)–(5)](twoexit.md)。在首态间插入两个同号自旋，把两个插入的时间错开。分别通过两个不同的中间点用三角不等式，两个误差的几何平均消掉未知的单荷振幅比。于是可直接对两处插入作首次越出，依次将它们移出四个角区。首式用于控制越出的时间尾。第二式是同一截面的排斥余量，尚远小于固定荷所需的 $1/r$ 量级。

对第 $q$ 次增量 $d_q=E_q-E_{q-1}$，写 $a_x=\langle\psi_q,e^{\mathrm i\omega_x}\psi_{q-1}\rangle$。$F$ 为截面的一整条边。[真空与带荷混合访问](wallcharge.md)、[两种核](twokernel.md)及[有向双访的时间平均 (3)](stripmoment.md)给出
$$
 \sum_{x\in F} a_x^2\ge
 \frac{c\sum_{x\in B_r}a_x^2}{q r^3[1+\log(1+rd_q)]}
 \ge\frac{c}{q r^3[1+\log(1+rd_q)]}.
$$
在假想近线性窗 $r d_q\le C$ 内没有尺度对数。这里对完整时间段作反射来比较带荷核的两个方向。

另取正场 $h$ 后作全格自由穷竭，令 $m=m_T(h)$ 为横向指数质量，$\xi^2=\sum x_1^2 K_h(x)/(2\chi_h)$，$Q=hM(h)\xi^3$。记 $G$ 为零场全格自由点积，$D(b)=1+\max_{1\le k\le 2b} k^{3/2}G(ke_1)$。由[随机中心指数矩](selfrepel.md)和[两长度比较 (1)–(2)](length.md)，有
$$
 1\le (m\xi)^{-1}\le C D(\lceil\xi\rceil)^2\log(2+\xi),\qquad
 \mathcal T_R\le C Q(h)/(m\xi)
    \quad\text{在充分大的纪录处取 }m=c_*/R.
$$
第二式先用近线性荷窗给压强下界，再对带场平面谱中每个双侧几何分布求和。另见[有限距离输入 (1)](horizon.md)，以 $J=\lceil1/m\rceil$ 计，可将第一式右侧换成 $C D(\lfloor J/\log^2(2J)\rfloor)^2\log(2J)$。还有[整层质量估计 (1)](sparsefield.md)给出 $m\sqrt{\log(2/h)}/h^{3/4}\to\infty$。

### 条件性推论和缺口

若 $Q$ 在正场零点附近有界，且 $G(x)\le C(1+|x|)^{-3/2}$，则
$$
 \mathcal T_R\le C\log(2R),\qquad
 E_q(R)\ge\frac{c|q|^{3/2}}{\sqrt{|B_R|\log(2|B_R|/|q|)}}
 \qquad(1\le |q|\le |B_R|).
$$
这两项假设尚未得到。即使在该条件下，尺寸对数也不能在固定 $q$ 后放大 $R$ 时丢掉。对较慢的幂次衰减，见[截断与全距离比较 (4)](horizon.md)。沿正场方向，只要在纪录对应的 $m=c_*/R$ 上证明 $Q(h)/(m\xi)$ 一致有界就够。下节的低质量谱权判据允许有更慢的模。

在有限自由盒内，另有[平移远壁](planar.md)及[中心二次型的行列式矩界 (3)](plan2.md)。后者适用于任意有限零场铁磁 XY 图和实对称的带符号点积权，应用到长短不同的柱时只需未钉扎自由端配分的对数余量。该余量的一般线性上界还不足以改进下文一荷能量的 $5/3$ 次幂。对[单边削弱反例](../lee/mirror.md)所涉及的镜面比较，不能假定逐条首达路径上的剩余图都保持较强一侧的点积更大。

## 纪录刚度与正场低质量谱

令 $T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$。先在固定正场 $h$ 取全格自由极限，写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \chi_h=\sum_x K_h(x),\quad A(h)=hM(h)=h^2\chi_h ,
$$
$M(h)$ 为纵向磁化。以概率 $\pi_h$ 表示轴向平面谱，
$$
 \sum_{x_1=j}K_h(x)
 =\chi_h\int\frac{1-e^{-E}}{1+e^{-E}}e^{-E|j|}\,d\pi_h(E),\qquad
 \mathcal S_h(v)=\chi_h\,\pi_h\{E\le v\}.
$$

### 无条件的谱权下界

在充分大的纪录上选 $A(h_R)=T/R^3$。[长平板定理](tail.md)在这个场值对所有 $a\ge1$ 同时给出
$$
 \boxed{\qquad
 \mathcal S_{h_R}\!\left(\frac C R\left(1+\frac{\log R}a\right)\right)
       \ge c R e^{-C a}.
 \qquad}
$$
因此若 $T\to\infty$，质量低于 $C T^{-1/6} A(h_R)^{1/3}$ 的部分就必须承担至少 $cR\exp[-C(\log R)/T^{1/6}]=R^{1-o(1)}$ 的磁化率。原题只需证明存在某个固定 $\delta>0,\ 0<\epsilon<1$ 使
$$
 \mathcal S_h(\delta A(h)^{1/3})\le C A(h)^{-(1-\epsilon)/3}
 \qquad (h\downarrow0).
$$
这里允许任意小的质量及发散的低质量磁化率。**该上界尚未证明。**

先由自由柱的近线性谱得 $g(b/R)\ge D T/R^3$，其中 $D$ 可任意预定，$b$ 随之选定。用压强在长约 $aR$ 的平板读取虚角增量。由[分组扭矩](terminal.md)，撤去一端时的损失受加场后两端的直接横向响应控制。用[相邻两层切割和体积平均](casimir.md)把两硬端换成宽约 $R$ 的软带。[虚角放大](amplify.md)证明了任意图上的比较
$$
 B(u,v;z+s+t)\ge B(u\cosh s,v\cosh t;z),\qquad z,s,t\ge0 ,
$$
其中 $B$ 是相对虚角下的对数配分，扣除两单场的对数配分并加回真空。因而能以附加 $O(a+\log R)$ 的角度降到 $h_R$。在长柱上只需 $O((1+\log R/a)/R)$ 的斜率，快速谱在正场开路上界中的贡献可吸收，余下慢谱给出所示下界。临界输入及极限次序见[长平板证明](tail.md)。

### 一个随场值选择的矩

记 $d_p(h)^p=\chi_h^{-1}\sum_x |x_1|^p K_h(x)$，此处 $d_p(h)$ 是长度。由[高阶矩推论](order.md)，若存在某个 $\lambda>0$，对每个充分小的 $h$ 只在 $p=\lceil\lambda\log(1/h)\rceil$ 有
$$
 d_p(h)\le C p\,A(h)^{-1/3},
$$
则 $\sup_R\mathcal T_R<\infty$，且先固定正整数 $q$ 再放大截面有 $\liminf_R R E_q(R)/q\ge c\sqrt q$。若只在某个固定 $p>2$ 有 $A(h)d_p(h)^3\le C_p$，则 $\mathcal T_R\le C R^\alpha\log^2(2R)$，其中 $\alpha=(1-\eta)/(p+2-\eta)$，$\eta>0$ 来自[严格降幂](exponent.md)。这两个正场假设均待证。

### 原截面的逐荷投影

在 $B_R$ 自由侧壁上从真空出发连续 $w\asymp R$ 层施加齐次场 $h$，所得向量除以真空重叠，记作 $g_h$。令 $H=C_*\sqrt T/R^2$。由[端场导数与选带](star.md)，可选 $w$，使所有 $0<h\le H,\ |q|\le cT$ 同时有
$$
 \left\|\mathbf1_{\{Q=q,\ E\le C(T+|q|\log(H/h))/R\}}g_h\right\|^2
 \ge \tfrac12 e^{-Cq^2/T-2|q|\log(H/h)} .
$$
这里 $E=-\log(K_R/\lambda_0)$ 仍是原零场算子，$Q$ 是旋转荷。关键是合并相邻两荷的两份流后，在同一端上各场腿对相邻荷系数比的对数导数非负且总和至多一。于是 $h=h_R$ 时在能量 $CT/R$ 以下有 $e^{-CT}$ 的投影下界，荷窗到 $cT/(1+\log(H/h_R))$。尚缺把这一窗扩到 $cT$ 的估计。另由[中性谱替代](casimir.md)，在亚临界峰值及固定临界下降纪录上，即使把两端换成指定的趋零体积场向量，激发能量的集中仍然存在。

### 首态四阶矩与边导数

写 $m=E_1(R)$，$f=\psi_1/\psi_0$，概率为 $\psi_0^2 d\omega$。[一步四次增量](lowband.md)给出 $\int|f|^4\le 2+O(m)$。若 $\varepsilon=m+(2-\int|f|^4)_+$ 趋零，则每个 $|q|+2k\le c\log(1/\varepsilon)$，$k$ 为非负整数，在荷 $q$ 中有真实本征能量满足 $|E/m-(|q|+2k)|\le\varepsilon^{1/16}$，而 $Rm$ 有界时 $Rm\,\mathcal T_R\gtrsim\log(1/\varepsilon)$。另若一荷空间有 $N$ 个计重能级在 $[m,(1+\delta)m]$，则当 $\delta+m+1/N$ 充分小时，[近简并估计](crowd.md)给短柱对数热迹及刚度至少为 $c(\delta+m+1/N)^{-1/2}$。这些是对假想低能态的限制，近线性首值本身还没有推出所需的波函数性质。

[温度导数的 Gram 下界](disorder.md)和[整组目标点投影](ratio.md)则对任意荷给出开迹条件访问概率的变化上界。其六次方范数平方由该边的负荷能导数控制，临界常数与荷、柱宽无关。这里仍缺从净荷量推出访问概率变化的下界。

## 同一自由截面上的新限制

以下先把靠近题设极限顺序的结论列在一起。每项所需的额外条件分别标出。

### 低荷的二次谱

在题设原核上令 $m=E_1(R)$，$\Delta_{0,+}$ 为荷零、角反射偶空间内相对真空的第一激发能，$\delta=\min(1,\Delta_{0,+})$，$M=(8R+1)^2$，$L=2R+2$，$T=\mathcal T_R$。置
$$
 B^2=\max\left\{1,\frac{\delta}{m\log(2M)},
       \min\left(\frac1{(Lm)^2},\frac{\delta}{L m^2 T}\right)\right\}.
$$
[中性偶谱比较](distinct.md)和[二次窗定理](quadratic.md)在所有固定正逆温度给出
$$
 \boxed{\begin{aligned}
 0\le 2m-\gamma_q &\le C m q^2/B^2,\\
 0\le m q^2-E_q(R)&\le C m q^2(q^2-1)/B^2.
 \end{aligned}}
$$
这里 $\gamma_q=E_{q+1}+E_{q-1}-2E_q$。双层定向和反射配对给出 $\Delta_{0,+}+E_{2q}\le4 E_q+2\Delta_q$，其中 $\Delta_q$ 是同荷首态到次态的能隙。因此每个扇区的非首态相对真空都有 $\Delta_{0,+}/2$ 下界。从负荷首态出发，按时间分散地插入可选的单荷算子，所得荷系数来自负实根多项式。中心对数曲率控制方差，再比较两种柱长，消去首投影振幅，得到上述曲率误差。

这直接给出
$$
 E_q(R)\ge c\,m |q|\min\{|q|,B\}.
$$
事实上先取 $1\le q\le c_0B$ 使相对误差至多一半，再用 $E_q/q$ 不减，$B$ 有界时只用 $E_q\ge m|q|$。若 $\liminf_R Rm>0$ 且 $B\to\infty$，先固定 $q$ 令 $R\to\infty$ 就有 $\liminf_R R E_q(R)/q\ge c q$，足够推出目标。当前没有这两项临界输入。特别是 $Rm\to0$ 时，二次窗的系数本身可能太小。

另有[单份物理流的删迹分解](erosion.md)。在长 $n$ 的有限柱将 $p+k$ 条同向贯穿迹中的 $k$ 条删去。每点按删去的配对数抽取 Beta 参数 $t_z$，剩余 $p$ 荷流的边权精确变成 $J'_{xy}=J_{xy}\sqrt{t_xt_y}$。超可加余量 $E_{p+k}-E_p-E_k$ 是路径相对熵与剩余荷自由能损失之和除以 $n$ 的极限。这里先固定截面和电荷。取 $p=k=1$ 得到只涉及同一份二荷流中有向共访的曲率下界，尚缺共访时净方向不相消的估计。

### 同一个临界温度的谱集中

[周长误差](rim.md)、[双长度谱夹逼](bracket.md)和[固定临界温度定理](critical.md)给出以下加强。用 $t_n(B_R)$ 表示自由横截面 $B_R$、端面距离为 $n$ 的扭转曲率，令 $s_n=\lim_{R\to\infty}t_n(B_R)/M$，$a_n=n s_n$，$x_n=n a_n$。这里 $M=(8R+1)^2$。在 $x_n$ 创二进纪录时，
$$
 (1-Cn/(8R+1))M s_n\le t_n(B_R)\le M s_n\qquad(8R+1\ge4n,\ n\ge32).
$$
把底面分成内区和边带，再把隔离内区的侧壁锁到顶面角。分别在边带和侧壁分片，误差只按周长增长。另对任一截面、$n>k\ge2$ 有
$$
 E_q\le\frac{q^2}{2(n-k)t_n}+\frac{D_k-D_n}{n-k},
 \qquad D_j=\log\frac{Z_j(0)}{\lambda_0^j|\psi_0(\mathbf0)|^2}.
$$
这里把虚角增压对任意实参数的二次下界取凸对偶，保留中性归一化损失。反向可在另一个长度逐荷接线。

按[临界零剩余刚度](../continuity/onset.md)这一待复核研究稿输入，若临界刚度无界，则在 $\beta=\beta_\chi$ 本身可选二进纪录 $n$、自由截面 $B_R$，使
$$
 X=x_n\to\infty,\quad A=R/n\in[1,C\log(2+X)(\log\log(10+X))^2],
 \qquad Y=M a_n/R\asymp AX.
$$
同一列上，所有整数荷满足
$$
 c\min\{q^2/Y,A|q|\}\le R E_q(R)\le C(|q|+q^2/Y).
$$
若 $A\to\infty$，还可在 $|q|/Y\to\infty$、$|q|/(AY)\to0$ 时得到 $E_q(R)\sim q^2/(2M a_n)$。这个二次区间不能用于固定荷极限。

在此截面上，对能量 $e_i$、单位本征函数 $\phi_i$ 以 $|\phi_i(\mathbf0)|^2 e^{-m e_i}$ 在荷 $q$ 内归一化为概率 $\Pr_{q,m}$。则对所有 $|q|\le\eta Y$ 及 $c_0 n\le m\le2c_0 n$ 同时成立
$$
 \boxed{\quad\Pr_{q,m}\{cY/R\le e_i-E_q\le C A^2Y/R\}
                       \ge 1-C e^{-cX}.\quad}
$$
这里 $A$ 为长宽比较中的半径与长度之比，即[该文](critical.md)的 $L$。当平板剩余刚度缓慢趋零时，选取相邻两次相对降幅可比的长度，用 $n/2,n,2n$ 三个长度的倾斜谱矩凸性得到中性损失。只要对上述候选列证明某个所列时间的荷零反射偶低能谱权 $\Pr_{0,m}\{e_i\le o(Y/R)\}\ge \exp[-o(X)]$ 就足够。此步仍未解决。

### 亚临界峰值的固定长宽比结论

若临界上界失败，可以取 $\beta_j\uparrow\beta_\chi$ 及相应的全局最大半径 $R$，使 $T=\mathcal T_R(\beta_j)=\max_r\mathcal T_r(\beta_j)\to\infty$。这里亚临界自由关联指数衰减保证最大值存在，临界处每根有限柱的连续性保证可取到任意大峰值。

按[峰值定理](peak.md)，对所有 $|q|\le\eta T$ 和整数 $L/3\le n\le L/2$，按荷 $q$ 本征态在全零端的振幅模方乘 $e^{-ne}$ 归一成概率，其中 $e$ 为相对真空的能量。则
$$
 \boxed{\qquad
 \Pr_{q,n}\{c T/R\le e-E_q\le C T/R\}\ge1-C e^{-cT}.
 \qquad}
$$
同一截面同时满足 $c |q|^{3/2}/(R\sqrt T)\le E_q\le C |q|/R$，并且
$$
 R\Delta_{0,+}\le C\min\{T,\sqrt T\log(2R)\}.
$$
证明在固定小虚角 $A$ 下比较整柱的 $A^2T/2$ 增量下界和半柱中体压强至多 $C A^3T$ 的贡献，两者的差必须由中性谱矩的衰减承担。接线串接使此衰减传到整段正负荷。因此仅在这些峰值截面的中性偶空间，给某个所列 $n$ 证明低于 $o(T/R)$ 的固定端谱权至少为 $\exp[-o(T)]$ 就足够。这里还没有这样的下界，且峰值列改变了温度，不能直接用于固定临界点的双极限。

### 平板与全格正场

固定长度 $N$ 后取横截面趋于全平面，令 $s_N$ 为固定端曲率除以面积的极限。对全格自由极限的正场横向核记 $V_h(t)=h^2\sum_x\langle\sin\theta_0\sin\theta_x\rangle_h(1-\cos(tx_1))$。由[任意步长的平板比较](shift.md)和[相邻长度的迭代](decade.md)，在 $\beta_\chi$ 及所有充分小的 $\mu>0$ 上有
$$
 \begin{gathered}
 N=\lfloor1/\mu\rfloor,\qquad L_N=1+\log(s_{\lfloor N/2\rfloor}/s_N),\\
 g(\mu)\le C L_N V_{L_N\sqrt{\mu g(\mu)}}(\mu)
        \le C L_N^3 V_{\sqrt{\mu g(\mu)}}(\mu).
 \end{gathered}
$$
无需 $\mu$ 创纪录。另有对所有充分小正场的改进
$$
 \boxed{\quad
 \rho(h)\ge V_h(\sqrt h)/h\ge c\sqrt h/\log^{3/2}(1/h).
 \quad}
$$
关键在于同时平移两个辅助固定面，比较相距任意 $10d$ 层的两个长度。在半长到全长之间至少有一步的曲率比不超过二。临界串联下界保证只需至多对数级的步数。这些是正场响应的下界，原题仍需要相应频率的上界。

### 有场低能谱的数目

在下文的同一临界纪录截面上，取 $H M(H)=T/R^3$、$hM(h)=R^{-3}$，$\epsilon=h/H\in[1/T,1/\sqrt T]$，其中 $M(h)$ 是全格磁化。按[平均荷](mean.md)将化学势选成 $v(p)$，使平均荷为 $p\in I=[\alpha T,2\alpha T]$。令 $m_k(p)$ 是该有场传递按重数排列的第 $k$ 激发能，基态编号零。由[相位试探](multiplicity.md)及[实偏移与相位的联合试探](grid.md)，
$$
 \frac1{|I|}\int_I (R m_1(p))\min\{R m_k(p),\epsilon T\}\,dp
 \le C k\epsilon .
$$
进一步，[相邻平均荷的截断首态](packet.md)去掉了对第一激发能的下界要求。对任意固定 $0<\eta<1$，除去至多 $\eta|I|$ 的长度后，同时有
$$
 \boxed{\quad
 Rm_k(p)\le C_\eta(k\sqrt\epsilon+k^2/T)
 \quad(1\le k\le c_\eta T),\qquad
 \#\{j\ge1:m_j(p)\le1/R\}\ge c'_\eta T^{1/4}.
 \quad}
$$
计数包括重数。关键是给定相邻割面荷之差后，单面荷生成多项式的根随差值逐级交错。在截断到窄荷段时，试探态的能量分子与范数平方获得同一个局部概率因子。把邻近偏移的首态各自截到互不相交的荷段，再移回同一个算子，便可同时试探许多能级。这里改变的只有偏移，侧壁和截面完全相同。若能在固定正比例的平均荷上将所列计数上界压到 $o(T^{1/4})$，就能排除无界纪录。

[固定时间面截断](mask.md)给出零场整带单点及直线上的振幅上界，[端荷平摊](drift.md)把估计转到不同化学势下的两个带。[弱场交叉](resonance.md)给出整带对零场整数荷的定位，并证明偏移带和未偏移带间对改荷不超过小常数乘 $T$ 的算子有 $C e^{-cT\log T}$ 的范数抑制。[中心化荷尾](narrow.md)还在偏移的例外集外给出慢带的 $O(T^{3/8})$ 荷宽，例外集按偏移长度及均方隙贡献控制。尚不能据此排除大量慢能级。

在贯穿路方向，[后缀线性估计](congestion.md)限制了各档访问的空间集中。[横向四点分解](defect.md)把真正的命中项精确写成两条指定端点腿的配对质量，并给出必须分离二荷背景的两点反例。该文 (4) 仍是待证的修正估计。

## 零场扇区和带场第二能级

以下结果都在题设的自由侧壁上。$N=|B_R|$，时间方向先取无限长。$K_R$ 是两层各计半层内权的原格点核，$\lambda_p$ 为荷 $p$ 扇区首值，$\psi_p$ 是 Fourier 系数严格正的单位首向量。能量和电荷曲率记为
$$
 E_p=\log(\lambda_0/\lambda_p),\qquad
 \gamma_p=E_{p+1}+E_{p-1}-2E_p .
$$

### 零场的严格谱比较

对任意整数 $p$，记 $\Delta_p$ 为 $K_R$ 限制到荷 $p$ 扇区后首值与次大值之比的对数。则
$$
 \boxed{\qquad
 \Delta_p>\gamma_p,\qquad \Delta_0>2E_1 .
 \qquad}
$$
[四端切换](gap.md)把两个相邻 Fourier 配置间的二阶子式写成 $p+1,p-1$ 双流中两种端点置换的质量之差。首投影相消后，用配置的连通性读出整个扇区的非首谱。[时间块中的相遇](strict.md)给出严格增量。拆去块中心的配对，若没有绕过中心的贯穿弧，且左右各有两条弧连至中心，则两种置换等权相消。同一事件在检验荷凸性时至少阻断一半贯穿。在 $p\ge0$ 且 $R(E_{p+2}-E_{p+1})\le A\log(2R)$ 的窗口中，有
$$
 \Delta_p\ge [1+(2R)^{-C_A}]\gamma_p .
$$
这些比较给 $\Delta_p$ 下界，方向上还不能反推 $\gamma_p$。[异号脉冲](multiplet.md)从另一个方向限制近线性谱。若连续荷间的平滑插入可由首态近似，且其间的曲率乘传播时间趋零，则相邻荷跃迁振幅的平方在固定长度荷窗上趋于凹二次式，精确误差与所需非首谱控制见该文 (1)–(7)。

### 中性激发与二荷首态

中性扇区可以进一步加强。在任意有限连通自由截面有 $\Delta_0>E_2>2E_1$。在题设的临界自由方截面，有模型常数 $C$ 使
$$
 \boxed{\qquad \Delta_0\ge E_2+(2R)^{-C} .\qquad}
$$
[中性谱证明](neutral.md)把二阶子式改由一份二荷流和一份真空流控制。两条开迹在同一点相遇时的置换相消给严格增量。临界性通过窄柱的低荷振幅和曲率下界进入增量的估计。

相应的有限图比较有[与背景荷无关的常数一](minor.md)。在自由零场铁磁图上记 $C(l)=\langle e^{\mathrm i(l,\theta)}\rangle$，$l$ 是任意总和为零的整数荷，$x,y,u,v$ 为四个不同点的单位荷。则
$$
 |C(l+x-y-u+v)C(l)-C(l+x-y)C(l-u+v)|\le C(x+y-u-v).
$$
关键是对两份定向同向的边集归纳，消去所有额外背景荷，再用定向数的平方三角不等式。该上界还不能给出 $E_2-2E_1$ 在 $1/R$ 尺度上的一致正下界。

### 镜像自由柱的能量差

令 $m_r=E_1(r)$、$L=\log(2r)$，$F$ 为 $B_r$ 的一条完整侧边，写
$$
 S_q=\sum_{w\in F}|\langle\psi_q,z_w\psi_{q-1}\rangle|^2,\qquad
 A'_q=L^{-1}\left(S_q^2/r+S_q\sqrt{m_r/r}\right).
$$
对 $r,q\ge1$，在 $\beta_\chi$ 已得
$$
 \boxed{\begin{aligned}
 m_r-m_{3r}&\ge c\,r^{-23/4}L^{-5/2},\\
 E_q(r)+E_{q-1}(r)-E_{2q-1}(3r)&\ge c A'_q,\\
 2E_q(r)-E_{2q}(3r)+\tfrac12\gamma_q(r)&\ge c(A'_q+A'_{q+1}),\\
 A'_q&\ge c r^{-19/3}L^{-5/4}.
 \end{aligned}}
$$
[一荷比较](ribbon.md)将两柱沿侧壁连接约 $1/m_r$ 层，直接微分归一化跨柱二点，用四点行列式与 Simon 截断控制交换。[全荷比较](exchange.md)利用未连接的两种荷分配 $(q,q-1),(q-1,q)$ 等能，在更长的时间段累加一次交换，再按壁上各点振幅分配边强。两者只对不同时间段之间的中性压强误差作稀疏处理，延长接缝不必增加段与段之间的空步阶数。临界性用于红外界和侧壁振幅估计。偶数荷一式中，尚不能单独控制跨截面降幅，故没有从中得到同一截面的曲率下界。

### 同一个纪录截面上的慢谱

记 $T=\mathcal T_R$ 是截至 $R$ 的最大值，取 $T$ 充分大。用全格自由磁化 $M$ 选正场 $h_R M(h_R)=R^{-3}$，但仍在**原截面**取
$$
 A_{v,h}=e^{hX/2}e^{vQ_{\rm rot}}K_R e^{hX/2},\qquad
 W(v,h)=\log(\|A_{v,h}\|/\lambda_0).
$$
这里 $X$ 是层余弦和，$Q_{\rm rot}$ 是整层荷。记 $m(v,h)$ 为该算子最大、次大特征值之比的对数。[有场子式的符号](visible.md)证明层正弦和与割面总荷都看得到完整第二能级。

存在模型常数 $\alpha>0$，在整段平均净荷 $p\in I=[\alpha T,2\alpha T]$，令 $v(p)$ 解 $\partial_v W(v,h_R)=p$。则 $v(p)\asymp 1/R$，且
$$
 \boxed{\qquad
 \frac1{|I|}\int_I [R m(v(p),h_R)]^2\,dp\le C T^{-1/2}.
 \qquad}
$$
[平均荷定理](mean.md)还给出同一组化学势上零场能量的线性插值与 $pv(p)-W(v(p),h_R)$ 的差在 $[0,C\sqrt T/R]$。每个这样的偏移下，至少一半净流由源端时间差超过 $cR\sqrt T$ 的开路承担。这里 $p$ 是实数，均方估计没有限制到整数点。正场使不同荷扇区耦合，不能将 $m$ 与零场某个 $\Delta_p$ 等同。

### 三次增压的谱矩判据

在任意 $0<\mu\le1$ 取 $h M(h)=\mu^3$。置 $D_N(v,h)=[W(v,h)-W(0,h)]/N$，$D_N=D_N(\mu,h)$。在齐次 $v,h$ 的无限时间平稳态中，$\nu_v$ 是居中割面总荷在传递能量上的谱测度除以 $N$。定义
$$
 \mathcal D_N(dE)=\int_0^\mu(\mu-v)\coth(E/2)\,d\nu_v(E)\,dv,\qquad
 S_N=\frac1{D_N}\int4\sinh^2(E/2)\,d\mathcal D_N(E).
$$
[净荷涨落](growth.md)给出 $\mathcal D_N$ 总量为 $D_N$，并由实根移动约束均荷与方差的变化。[精确谱二阶矩](speed.md)用倾斜柱的整体旋转 Ward 恒等式和联合凸性证明
$$
 \boxed{\qquad
 g(\mu)=O(\mu^3)\quad\Longleftrightarrow\quad
 \liminf_{\mu\downarrow0}\liminf_{R\to\infty} S_N/\mu^2>0 .
 \qquad}
$$
更具体地，若 $T_\mu=g(\mu)/\mu^3\ge4$，则对一切充分大的自由截面，$S_N\le C\mu^2/\sqrt{T_\mu}$，至少一半增压由 $E\le 3\mu T_\mu^{-1/4}$ 承担。[单份流的距离估计](distance.md)给承担一半净流的时间尺度下界 $c\sqrt{T_\mu}/\mu$。这两条都无需纪录性或正场体积上界。相应的[单层相对熵](interface.md)、[混合化学势的割线恒等式](crossing.md)和[任意自由截面的交界估计](independent.md)还给出两种首态间的重叠及交界附近净荷的变化。

这些必要条件主要来自有限图谱结构，在一般正逆温度也有效。剩余缺口是用 $\beta_\chi$ 的临界性质排除上述慢谱集中。例如，只需在 $h_R$ 上给所示纪录截面的均方值一个正常数下界，或者在 $hM(h)=\mu^3$ 上证明谱矩判据右边。下文另有直接使用临界红外界的无条件零场能量下界。

## 直接面向刚度的估计

设 $T=\mathcal T_R$ 是截至 $R$ 的最大值。全格自由穷竭取齐次纵场 $h>0$，记
$$
 K_h(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_h,\quad
 V_h(t)=h^2\sum_x K_h(0,x)(1-\cos(t x_1)),\quad
 A(h)=h\langle\cos\theta_0\rangle_h,\quad
 \rho(h)=V_h''(0)/2,\quad Q(h)^2=\rho(h)^3/A(h).
$$
$Q=A\xi^3$ 采用横向二阶矩长度。以下常数与半径及荷一致。正场只用于估计零场模型，未改变能隙定义。

### 无条件的单频率下界与反向限制

对每个充分大的纪录半径和任意 $h>0$，
$$
 \boxed{\quad R^3 V_h(1/R)\ge c\min\{T,h^2 R^4\},\qquad
 T\le C R^{1/4} Q(\sqrt T/R^2).\quad}
$$
见[中间两层切割](frequency.md)。在 $g(\mu)/\mu^3\ge1$ 且该比值为 $[\mu,1]$ 上最大值的充分小正 $\mu$，还有
$$
 g(\mu)\le C V_{\sqrt{\mu g(\mu)}}(\mu).
$$
由[尺度比求和](lower.md)另得全尺度 $\rho(h)\ge V_h(\sqrt h)/h\ge c_\epsilon h^{1/2+\epsilon}$，对任意 $\epsilon>0$ 和充分小的正场成立。后一个结论使用临界全尺度扭角下界，不要求纪录性。

证明的有限图起点是[四腿双定向比较](derivative.md)。对任意非负纵场 $b=u+v+w$ 和普通边 $ij$，有
$$
 \partial_{J_{ij}}(u^\mathsf T K_b v)
 \le (K_bu)_i(K_bv)_j+(K_bu)_j(K_bv)_i .
$$
它同时保留两端在全部场下的响应。[固定盒的嵌套](budget.md)把新增场的逐点约束放宽为总量 $hR^3$。在中间相邻两层集中这笔总量，横向加边成环使两个响应逐点可控，然后把层间全部时间边降至零。由此迫使所示频率的响应至少达到给定大小。比较的起点是原自由柱，环面只用于有限图上的上界。

[谱权二择一](plateau.md)保留大虚角。写 $h_*=\sqrt T/R^2$，$s=\max(1,\sqrt{h_*/h})$，$\pi_h$ 为正场横向平面和按磁化率归一的几何谱。或有 $R^3 V_h(1/R)\ge c T/s^2$，或有 $A(h)R^3 \pi_h\{E\le Cs/R\}\ge c T e^{-Cs}$。

### 任意位置的减弱与条件谱界

令 $N=\max(1,\sup_{1\le R^3 A(h)\le\max(1,T^3)}Q(h))$，$H=\max(1,T/N)$，$b=\lceil R/H\rceil$，$Z_b=X_b/b^2$，其中 $X_b$ 是零场全格点积在半径 $b$ 立方体中的和。[分批选择普通边](adaptive.md)证明
$$
 H^4\le C R Z_b,\qquad
 \sum_{e\ {\rm 每步}}\Delta_e\le c H^4/Z_b
 \quad\Longrightarrow\quad
 R E_q(\beta_\chi-\Delta)\le C q\quad(1\le q\le\lfloor T\rfloor).
$$
第一式独立成立。第二式中允许完全删边，沿时间重复，横截面与自由侧壁不变。只在原柱中央长度约为 $R$ 的一段中实施减弱时，甚至允许总体任意分布的 $c R H^4/Z_b$ 减量，原长柱曲率仍至少 $T/2$。方法是先处理两端响应都小的边，每批至少完成一半剩余减量，改换场值及分布后的误差可求和。

**若另假设** $Q$ 在零附近有界，则由[轴向谱单步降幅](exponent.md)及[单频率估计 (4)](frequency.md)，有某个 $0<\eta<1/2$，令 $\alpha=(1-\eta)/(4-\eta)<1/4$，则
$$
 \boxed{\quad
 \mathcal T_R\le C R^\alpha,\qquad
 g(\mu)\le C|\mu|^{3-\alpha},\qquad
 E_q(R)\ge c|q|\left(\frac{|q|}{|B_R|}\right)^{1/(2-\alpha)}
 \quad(1\le |q|\le |B_R|).
 \quad}
$$
常数可依赖附加上界。适用于全部半径和充分小的化学势。这加强了下文较早的 $3/11$ 次界，但固定荷时的尺寸分母幂仍大于 $1$。假想无界纪录上，还可用[倾斜场可见谱](dispersion.md)限制同时有实场和化学势时的慢模。

以 $P(h)$ 表示实场增压。[相对熵比较](entropy.md)给 $g(\mu)\ge(2/27)\mu^2\rho(h)-[hM(h)-P(h)]$。[正场温度变化](thermal.md)、[逐边平方表示](harmonic.md)和[二荷响应下界](companion.md)给出降低逆温度时可保留的刚度和质量估计。仍缺排除慢衰减的亚临界质量下界。

另由[贯穿前段上的响应](enhancement.md)，在 $Q$ 有界的假设下，只计软场增压损失小于任意给定正常数的历史，仍可得 $T^{7-\eta}\le C R^{1-\eta}\Lambda^2$。这里 $\Lambda$ 是该文定义的后缀响应的归一化均方根，尚无足以改善上面幂次的一致上界。

### 有限长柱中指定两份净荷

在对齐端面的两份独立流中，第二份反向后在内点均匀配对。令 $C_x$ 为经过中央点 $x$ 的不同左右贯穿迹数。对每个固定 $A_0<\infty$，在充分大的纪录值 $T$ 上，有一个预先指定的中央点，对所有整数 $|q|\le A_0 T$ 同时有
$$
 \Pr(C_x\ge2\mid q_1=q+1,\ q_2=q-1)
 \ge \exp\{-C_{A_0}[\log(2R)+T^{1/3}\log^{2/3}(2R)]\}.
$$
[单点直角投影](orthogonal.md)和[总荷抽取](canonical.md)先处理恰有两条贯穿迹的情形。[高偶荷小扭角](meeting.md)去掉贯穿数条件。若 $T/\log(2R)\to\infty$，相遇事件中可同时要求贯穿数介于 $cT,CT$。这一步仍需转入固定截面的长柱极限并控制沿时间的累积，才能用于下文的谱曲率。

## 临界估计与缺口

令 $M_B=|B_R|=(8R+1)^2$，能量采用下文的 $K$ 及 $E_q=\log(\lambda_0/\lambda_q)$。全格自由态加纵场 $h>0$，记 $M(h)=\langle\cos\theta_0\rangle_h$，$\chi_T=M(h)/h$，$m_T$ 为横向二点函数 $\langle\sin\theta_0\sin\theta_x\rangle_h$ 的轴向指数矩收敛半径。写
$$
 g(\mu)=\sup_{R\ge1}M_B^{-1}\sup_{j\in\mathbb Z}(\mu j-E_j(R)).
$$
下列常数均可只取决于临界模型。

**自由柱的全尺度结论。** 写 $\gamma_q=E_{q+1}+E_{q-1}-2E_q$。对每个 $R\ge1$ 有
$$
 \boxed{\displaystyle
 E_1(R)\ge \frac{c}{R^{5/3}\sqrt{\log(2R)}},\qquad
 \gamma_1(R)=E_2(R)-2E_1(R)\ge c(2R)^{-C}.}
$$
由整数荷凸性，对每个 $|q|\ge1$ 同时得到
$$
 E_q(R)\ge |q| E_1(R)+c(|q|-1)(2R)^{-C}.
$$
第一项比按面积均摊虚角的 $c q^2/R^2$ 在 $1\le|q|\ll R^{1/3}/\sqrt{\log(2R)}$ 占优。第二项是在同一自由柱上直接估计出的严格余量。两者都未达到固定大荷所需的超线性下界。

一荷证明从[零场两点开路](passage.md)的共同前段出发。记真实传递核的一荷、零荷单位首向量为 $\psi_1,\psi_0$，$a_x=\langle\psi_1,e^{\mathrm i\omega_x}\psi_0\rangle$、$a_*=\max_x a_x$、$S=\sum a_x^2$。以 $G_{\rm cyl}$ 表示无限自由柱的点积。固定截面，先作柱体自由穷竭，再送两个相反端点的时间距离到无穷。改换终点得到[任意非负权估计](profile.md)
$$
 \min_i\sum_y G_{\rm cyl}((0,i),(0,y)) f_y
 \le C a_*\left(\sum_y f_y a_y\right)S\log(2R).
$$
其中 $S\ge c$。取 $k=\lfloor1/E_1\rfloor$，$H=kG_\infty(k e_1)$，$G_\infty$ 为全格自由态点积。只须处理 $k\ge 10R$。临界红外界及一荷首投影给出 $H\le C$、$a_*^2\le C H E_1$。[双重滑动折叠](slide.md)及[保留内部终点的软截断](transfer.md)给出同一 $H$ 所约束的自由盒下界。在零层取 $f_y$ 等于到最外圈距离加一的 $-2/3$ 次幂，左侧至少 $c H^{2/3}$。右侧至多 $C R^{10/3} a_*^4\log(2R)$，得所述结果，见[自选尺度证明](scale.md)。另有[多盒平方矩界](window.md)保留了实际的刚度损失。[有序访问矩](visit.md)在附加条件 $G_\infty(x)\lesssim(1+|x|)^{-3/2}$ 下给 $E_1\gtrsim1/[R\log^{4/3}(2R)]$。正文不假设这个衰减。

二荷证明利用[镜像连接](split.md)和[全尺度排斥](repulsion.md)，得到
$$
 E_1(r)-E_1(3r)\ge\frac{c}{r^{21/2}\log^2(2r)}.
$$
连接两个相同柱，带荷对称组合在连接强度的一阶已有增益，中性配分代价由两份临界二点的乘积控制到二阶。若 $\gamma_1$ 很小，前两个荷增量就都低于角区的一荷能隙。用[越出子区域的估计](escape.md)把单荷插入的大值点连到角区外，沿[双落点矩阵的三角式](lorentz.md)只累加路径长度。最后在角区外用一次[自由面下界](face.md)，再由[分隔取样](landing.md)得第一处曲率的逆幂下界。

**整段电荷的子列。** 有只依赖模型的 $C$。每次先固定 $p\ge1$，存在无穷多个共同半径 $R$ 满足
$$
 \gamma_q(R)\ge R^{-C q\log(2p)}\qquad(1\le q\le p).
$$
[平铺证明](packing.md)给出更一般的可变窗口版。该证明的半径从一荷能量的尺度降幅选取。后续并行稿[横放窄柱 (1)–(3)](../lee/tube.md)已去掉这一尺度限制，且在近线性窗口得到 $\gamma_q\ge(2R)^{-Cq}$。这个下界仍不足以使 $R\gamma_q$ 在固定荷有正下极限。另由[跨时三角比较](slow.md)，若前一处曲率有逆幂下界而当前曲率比任意逆幂还小，则同一扇区内两次单荷插入可见的激发能隙也比任意逆幂还小。

**正场与自由柱。** [单点删减 (1)–(2)](deletion.md)给出
$$
 \chi_T m_T\ge \frac{c M(h)^{-1/3}}{\sqrt{\log(2/M(h))}},\qquad
 E_q(R)\ge\frac{c h|q|}{M(h)^{4/3}\sqrt{\log(2/M(h))}}
                   -\frac{M_B h M(h)}6
$$
对所有充分小的 $h$ 和所有 $q,R$ 同时成立。第二式是在 $g(\mu)\le hM(h)/6$ 的允许区间端点取 $\mu$ 与 $q$ 同号。可以在给定 $q,R$ 后优化 $h$。证明从[吸收过程](absorption.md)开始，按过去实际削弱格点的次序，对每一步只计访问该点的正场开路。以条件终点概率计算损失，用[辅助温度的单层下界](history.md)保留有限距离内的临界信息。先固定 $h$，随后选远层和有限盒，最后才送 $h$ 趋零。对照[屏蔽判据](../lee/screen.md)，尚需 $\chi_T m_T\gtrsim(\chi_T M(h))^{2/3}$ 才能沿此法闭合。另有[半空间读数](renewal.md)、[首达后的局域磁化率](detector.md)、[逐层损失](thin.md)和[线性密度历史](density.md)等比较。最后两页中有关质量发散因子的附加条件已由单点删减消去。

**正场上极限。** 在上述正场记号下，[重访与终点鞅](repeated.md)及[球内访问估计](occupation.md)还证明，对每个 $p<16/25$ 有 $\limsup_{h\downarrow0}M(h)^p\chi_T(h)m_T(h)=\infty$。这里只取上极限。

**其余电荷曲率与切缝。** 对所有 $q\ge1$，由[全体共访点](hazard.md)和[两条末段的落点](landing.md)，直接在自由侧壁有
$$
 \gamma_q(R)\ge {c\over M_B}\exp[-Cq\log^2(2R)].
$$
关键是从右端首次到达同层后的两段反转，给出 $\sum_{x\le y}|\langle\psi_{q+1},z_x z_y\psi_{q-1}\rangle|^2\ge1$，随后稀疏地取层控制逆向段。此处先固定截面和荷取无限长柱，最终常数对两者一致。周期侧壁的幂次余量不能直接转移给自由侧壁的 $\gamma_q$。[自由角点](corner.md)给出了用有限盒厚环磁化率改进损失的条件。[同层接回](bridge.md)可在两份初始荷差很大时一次处理多对端头。[内区比较](integrate.md)扩大了整批低能荷的切缝稳定区间，[完全切断](finite.md)给出扣除中性基态后的二次误差，但对整缝仍过大。

[三角图估计](triangle.md)允许按位置选择减弱量。[沿时间平滑减弱](taper.md)则在刚度纪录上给出下列结论。记 $X_R=\sum_{|x|_\infty\le R}G_\infty(x)$。对每层横边和通往下一层的边分别减去 $\Delta_e\in[0,\beta_\chi]$，沿时间重复。若总减量不超过 $A\min\{R^2/X_R,\sqrt{\mathcal T_R}\}$，则减弱后仍有 $R E_p\le C_A p$ 对 $1\le p\le\lfloor\mathcal T_R\rfloor$ 一致成立。$A$ 可以是任意固定常数。这允许每层完全删去任意固定条数的边。对集中在整缝上的改动，[完全切开](partition.md)进一步允许每层删去总长度 $O(R)$、连通分支数有界的切口，仍有 $R E_p\le C p$ 同时对 $1\le p\le\lfloor T\rfloor$ 成立。其证明把电荷分配给保留下来的独立小柱，允许重选荷态。[凸对偶面积](coarea.md)给出在同一大测度缝强度集合上对全部这些荷成立的 $2/3$ 次变化界。切开后的能量上界尚不能反推原荷态中不同迹的相遇概率。

采用并行研究稿 [临界零剩余刚度 (2)](https://github.com/TheorySwampland/three-dimensional-o-n-model/blob/f8ab10483ce13b92e8e09542e2f5d5759cad0de0/research/ising-to-o-n/work/continuity/onset.md) 的 $g(\mu)=o(\mu^2)$，另有
$$
 \lim_{|q|/M_B\to0,\ q\ne0}\frac{M_B E_q(R)}{q^2}=+\infty .
$$
事实上对任意固定 $b>0$ 代入 $\mu=bq/M_B$，比值至少为 $b-b^2 g(\mu)/\mu^2$，先令密度趋零再送 $b$ 趋于无穷。这个推论提高了虚角均摊的系数，但分母中的面积仍不能换成线性尺寸。原题须先固定 $q$ 令 $R\to\infty$，再增大 $q$。例如只要 $\sum_{q\ge1}\liminf_R R\gamma_q(R)=\infty$，由二阶差分求和就已足够。

**中性力。** [单温度平板公式](slab.md)把问题等价改写为 $\rho=0$ 和 $\sup_n n^3\Pi_n<\infty$。前一项可用上述并行研究稿，后一项有以下更弱的充分条件。令 $s_n$ 为固定长度 $n$ 的扭角曲率除以面积再取横向极限，$x_n=n^2s_n$，$d_n$ 为同向端点配分扣除中性首态贡献后的单位面积对数，$\Pi_n=d_n-d_{n+1}$。只须对 $n=2^j$ 中 $x_n$ 创严格纪录、且纪录值足够大的点，证明对某个 $\epsilon>0$ 有
$$
 n^2(d_{n/16}-d_n)\le
       \frac{C x_n}{(\log x_n)(\log\log x_n)^{3+\epsilon}} .
$$
[纪录判据](record.md)用传递谱的长度凸性和相对角零点的解析界证明此归约。缺少这个相对损失上界。[实扭角的中层密度](cross.md)给出再利用一个实边界读数时对对数因子的改进。另见[凸共轭比较](conjugate.md)中热力学压强对周期柱每个绕数原子的约束。

## 纪录尺度上的大荷与正场

称 $T=\mathcal T_R\ge\max_{1\le j\le R}\mathcal T_j$ 时 $R$ 为纪录半径。以下两组估计分别跟踪原荷态和正场响应。沿假想无界纪录取 $p=\lfloor T\rfloor$ 只用于推出必要条件。原谱问题仍是先固定整数荷，后放大截面，再增大整数荷。

### 原荷态中的不同贯穿迹

取 $T\ge2$。按下文的两份流表示，分别取荷 $p$ 和 $0$，第二份箭头反向，均匀配对入边与出边。先固定 $R,p$ 取得平稳长柱。记 $V_t(S)$ 为 $p$ 条贯穿迹中至少一次访问 $\{t\}\times S$ 的不同迹数，包含折返后的访问，同一条迹只计一次。对任意确定集合 $S\subset B_R$，有
$$
 \boxed{\quad
 \left(\frac{\mathbb E V_0(S)}p\right)^2
 \le \frac{C |S| X_R^{1/4}}{R^{3/2}}
 \le \frac{C|S|}{R},\qquad
 X_R=\sum_{|x|_\infty\le R}G_\infty(x).
 \quad}
$$
这里 $G_\infty$ 为零场全格自由态点积。[两层反转](spread.md)只在选中的 $k$ 条迹各自的两次到访之间交换流，保留长柱两端的荷。[保留真空配对](fraction.md)在原零荷那份保留 $k$ 对跨层收缩，在原带荷那份用固定边界比较，再对层距求和。若下述 $Q$ 有界，右端还可换成 $C|S|/(R[p\log(2+p)]^{1/3})$。

[有限长交替插入](chain.md)进一步给出无条件界。对 $1\le a=|S|\le R$，
$$
 \frac{\mathbb E V_0(S)}p\le
 C\left[\frac aR\log\frac{2R}{a}
    +\left(\frac aR\right)^{2/3}\left(\frac{\log(2p)}p\right)^{1/3}\right]
 \le C'(a/R)^{2/3}.
$$
在固定端面的另一种双流中，[多点访问恒等式](ghost.md)还给出贯穿数的均值 $2T$、方差至多 $2T$，以及不同开迹各取一次标记的精确矩公式。该双流未指定两副本净荷。

[可选择的窗口](concentration.md)给出另一无条件结论。对任意固定 $\epsilon>0$ 和有限 $A>0$，每个 $R$ 预先给出至多 $R^A$ 个大小不超过 $R^{1-\epsilon}$ 的集合。沿任何 $T\to\infty$ 的纪录序列，
$$
 \mathbb E\left[\max_{S}\frac{V_0(S)}p\right]\longrightarrow0 .
$$
最大值可在看过全部流及配对后取，无须 $T$ 有任何指定的发散速度。此结论排除了在单层小区域内聚集正比例的迹。它仍容许不同迹分散通过，未给出下文所需的相遇下界。

### 两个正场与原柱曲率

全格自由穷竭后，记 $A(h)=hM(h)$，令
$$
 \xi^2(h)=\frac{1}{2\chi_T(h)}
     \sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \rho(h)=A(h)\xi^2(h),\qquad Q(h)=A(h)\xi^3(h).
$$
在每个纪录半径置
$$
 B'_R=1+\sum_{j=1}^R G_\infty(je_1),\qquad
 N=\max\{1,\ \sup_{1\le R^3 A(h)\le\max(1,T^3)} Q(h)\}.
$$
有无条件的[有限尺度反向估计](volume.md)
$$
 \boxed{\quad T^{11}[1+\log_+^2(T/N)]\le C R^3(B'_R)^3 N^{14}.\quad}
$$
证明中，[混合扭角](arm.md)把虚角全放在弱场一侧，用两份整数流的下界和反射比较，在较小场限制全固定边界下的中心磁化。再取较大场使 $R\rho(h)$ 略小于 $T$。由[固定端贯穿](penetration.md)及[正场层内截断](layer.md)，在有场的中间带仍保留至少 $cT$ 的直接贯穿权重，改换终点时只收取分离面附近的历史损失。[加权访问](mesh.md)给出保留每个距离壳层零场读数的加强版。临界输入包括 $T=o(R)$ 及全格自由态的滑动红外估计，后者还给出 $B'_R\le C\log(2R)$。

若**另假设** $\sup_{0<h\le1} Q(h)<\infty$，则对全部半径和充分小的 $|\mu|>0$ 有
$$
 \mathcal T_R\le C R^{3/11}\log^{1/11}(2R),\qquad
 g(\mu)\le C|\mu|^{30/11}\log^{1/11}(2/|\mu|).
$$
因此若 $1\le|q|\le M_B$，则
$$
 E_q(R)\ge c |q|\left(\frac{|q|}{M_B}\right)^{11/19}
              \log^{-1/19}(2M_B/|q|).
$$
常数还可依赖所假设的上界。该假设尚未证明，固定荷时尺寸幂次 $22/19$ 仍大于一。另见[方向偏置](bias.md)对指数质量版本 $A/m_T^3$ 的充分条件。该量与 $Q$ 在论证中不可互换。

### 标记一步后的温度窗口

令 $W$ 为原临界模型在半径 $\lfloor R/8\rfloor$ 的立方体外全固定零角时的中心磁化。把一层横边和通往下一层的时间边分别减弱 $\Delta_e\in[0,\beta_\chi]$，沿时间重复 $J_e=\beta_\chi-\Delta_e$，允许完全删除。对充分大的纪录半径置 $n=2\lfloor R/2\rfloor$。以下任一条件均足以推出
$$
 \boxed{\qquad
 t_n(J)\ge T/2,\qquad R E_q(J)\le Cq\quad(1\le q\le\lfloor T\rfloor).
 \qquad}
$$
$t_n(J)$ 用同一横截面、长度 $n$、自由侧壁及固定端面。$E_q(J)$ 用同一改动下的原格点时间传递算子。三个充分条件分别是
$$
 \begin{aligned}
 &\sum_e\Delta_e\le c\,T/(R W^2),\\
 &\max_e\Delta_e\le c\,h/W
       \quad\text{对某个满足 } R\rho(h)\le c_0 T\text{ 的 }h>0,\\
 &\max_e\Delta_e\le c R^{-2}
        \max\{1,(T/N)^{7/3}[1+\log_+^2(T/N)]^{1/6}\}.
 \end{aligned}
$$
$c,c_0,C$ 与位置、荷数及半径一致。第一项容许任意位置总减量 $c' R^2/X_R$，无须另取 $\sqrt T$ 截断。若另有 $Q$ 在零附近有界，则可以每层完全删掉任意 $c'[T\log(2+T)]^{2/3}$ 条边，也可以把全部边同时减弱 $c'T^{7/3}\log^{1/3}(2+T)/R^2$。这两种用法可分别成立，常数可依赖该附加界。

[中段切割](mark.md)只标记横向核开路上的一步。若 $u,v$ 是两端的源，$w$ 是新增场，$U=K_{u+v+w}u$，则普通边 $ij$ 的直接贯穿权重导数至多为 $U_i m_j(v)+U_j m_i(v)$。只在中段减弱，随后将中段两头分别锁到原标签，得到短柱曲率下界。[正场补偿](shield.md)在中段放 $w=h$，让同一个 $u^\mathsf T K_{u+v+w}w$ 同时控制加场和减弱损失。删去辅助场后才取零场谱。于是若 $T\to\infty$，就需要在上述整段温度范围内都能维持近线性谱。缺少足以排除这种行为的亚临界质量下界，且尚须处理 $N$ 和 $T$ 同阶或更大的情形。

### 整带估计与压强的缺口

写 $P=K_R/\lambda_0$，$\mathcal P_p$ 为 $-\log P$ 在 $[0,E_p]$ 的谱投影，$z_x=e^{\mathrm i\omega_x}$。[交替插入](band.md)和[张量收缩](tensor.md)给出任意 $1\le k\le 2p$ 的无条件估计
$$
 \left\|\mathcal P_p\left(\prod_{\nu=1}^k z_{x_\nu}\right)
                  \mathcal P_p\right\|^2
 \le [C E_p(1+\log_+(p^2/k))]^k.
$$
[时间键的高斯平移](commutator.md)控制去掉输出投影后的磁化二阶矩。[将实场分配到相邻格层](power.md)还给出任意阶矩。例如在上述 $Q$ 有界的附加条件下，$f$ 支撑于至多 $d^2$ 点时，对 $E\ge0$、$k\ge1$ 有
$$
 \left\|(\sum_x f_x z_x)^k \mathbf1_{[0,E]}(-\log P)\right\|^{2/k}
 \le C d[\sqrt k+(Ed)^{1/3}]\|f\|_2^2.
$$
[有限时段的正场](pulse.md)从真空出发控制整批大荷低能态的投影，仍缺反向的谱权重。

[倾斜磁化](detachment.md)、[特征线](characteristic.md)及[净流读数](inference.md)研究同一障碍的压强形式。即使 $Q$ 有界，仍须排除少数轴向位移很大的开路承载几乎全部倾斜净流。以下给出其余结论及共同的格点基础。

## 贯穿迹的表示

由[折返概率公式与逐步探索估计](return.md)可从两份同荷流读出曲率。在长为 $n$ 的自由柱，取两份荷均为 $q$ 的独立流。反向第二份流的箭头，在两个源点各补一入一出两条外腿，各点均匀配对入出半边。记 $\mathcal A$ 为两条左腿均接到右端的事件。则

$$
 E_{q+1}+E_{q-1}-2E_q
   =\lim_{n\to\infty}-n^{-1}\log\mathbb P_{q,q}(\mathcal A)
   \ \ge\ \mathcal L_q(R)\ \ge\ f_q(R).
$$

$\mathcal L_q$ 为在荷 $q+1,q-1$ 的两条贯穿迹上计算的累计折返损失的指数矩增长率，详见末节。$f_q$ 只计两条迹首次到达每层时停在同一点的事件，按该点半度的倒数加权，取单位长度期望的上极限。前者还允许回访和自适应探索。固定 $R$ 与 $q$ 时，即使 $f_q$ 也严格正。事实上可强制某内层前后两割仅在同一位置有 $q+1$ 条红箭头和 $q-1$ 条蓝箭头，原向均向前，内层无横向箭头。两个首次抵达点必然重合，半度为 $2q$。如同[固定图样的投影证明](collision.md)，两份流各自指定的两步算子分别在相应首向量上有正期望，故此图样有正的单位长度频率。这里 $q\ge1$，频率依赖截面。

对大荷一次分裂，还有[相遇的熵增益](collision.md)。把净荷为 $p,0$ 的两份流合并，依据无向资料逐次揭示部分入出配对，直到剩下的段形成有向无环图。入度 $d$ 的保留点计 $\lfloor d/2\rfloor$ 次相遇，取期望、优化揭示规则、除以柱长再取长柱上极限，记为 $\rho_p(R)$。则

$$
 E_p-E_{p-k}-E_k\ge
 \frac{2k(p-k)\log 2}{p(p-1)}\,\rho_p(R),\qquad 1\le k<p.
$$

每个固定截面及 $p\ge2$ 有 $\rho_p(R)>0$。末节证明，若刚度无界，则不但在临界点，而且在一段由平方泡图决定的温度区间及一段缝强度区间内，这些相遇的加权和必须保持有界。所缺的是能在这些区间之一内排除这种情形的下界。

其余结论按证明依赖分列如下。

* [局域磁化矩](moment.md)利用端点求导的零点交错，以 $4p$ 倍真空二阶矩控制任意荷 $p\ge1$。由此得到[多荷开迹指数矩与温度响应](trajectory.md)和[相邻扇区的切缝估计](seam.md)。在 $R(E_p-E_{p-1})$ 有界时，整条缝上边际能量导数的界为 $O(p\log(2p))$，无截面尺寸损失。
* 本页 (1)–(9) 证明任意尺度的边际能隙上界及反向压强估计。[中性剩余力](force.md)再把临界目标等价改写为亚临界同向平板压强差的一致 $O(n^{-3})$ 界。[单点条件扭矩](torque.md)给出这一条件的局域形式。
* [同尺度的压强判据](mass.md)证明若 $R^3g(s/R)$ 有界且标度极限高斯，则极限二点的时间谱除接触项外支撑于 $[s,\infty)$。因此任意二点非纯接触的高斯子列都在同一列上迫使某个固定 $s$ 的压强比发散。该页也给出无条件的 $\mathcal T_R X_R^2\ge cR^3$，$X_R$ 为半径 $R$ 的全格点积磁化率。
* [正场质量比较](screening.md)给出 $m_T(\beta_\chi,h)\ge m_{\rm ax}(\beta_\chi e^{-cP(h)})+cP(h)$。这里 $P(h)$ 为外场增压，$m_T$ 为正场横向质量，$m_{\rm ax}$ 为零场轴向质量。这仍达不到压强路线所需的 $P(h)^{1/3}$ 量级。

## 自由柱的边际能隙

取零场最近邻 XY，单边权为 $\exp(\beta\cos(\theta_x-\theta_y))$，$0<\beta<\infty$，单点参考测度为圆周 Haar 概率。固定有限连通自由截面 $B\subset\mathbb Z^2$，记 $M=|B|$。令

$$
 U(\omega)=\beta\sum_{x\sim y\text{ in } B}\cos(\omega_x-\omega_y),\qquad
 K(\omega,\omega')=
 \exp\left(\frac{U(\omega)+U(\omega')}2+
      \beta\sum_{x\in B}\cos(\omega_x-\omega'_x)\right)
$$

（横向每边一次）。在 $f(\omega+\alpha)=e^{iq\alpha} f(\omega)$ 的扇区取范数 $\lambda_q$，置

$$
 E_q=\log(\lambda_0/\lambda_q),\qquad
 d_q=E_q-E_{q-1}\quad(q\ge1).
$$

两端各层全固定，$Z_n(\varphi)=K^n(\mathbf0,\boldsymbol\varphi)$，$t_n=-(\log Z_n)''(0)$。端层计半权只差与角无关的常数。存在绝对常数 $c_0,C_0>0$ 和只依赖 $\beta$ 的 $c_\beta>0$，对所有 $n>k\ge2$、整数 $q\ge1$ 有

$$
 \boxed{t_n\le C_0(q-1)+C_0 e^{-c_\beta(n-k)d_q}t_k.} \tag{1}
$$

特别地，当 $q=1$ 或 $q-1\le c_0 t_n$ 时，

$$
 \boxed{\frac{E_q}{q}\le d_q\le
 \frac{C_\beta}{n-k}\left(1+\log\frac{t_k}{t_n}\right).} \tag{2}
$$

这一估计还有一项加强。记 $H_B(s)=\sup_{m\in\mathbb Z}(sm-E_m)$。对任意 $A>0$ 及上述 $n,k$，

$$
 b(A)t_n\le (n-k)H_B\!\left(\frac A{n-k}\right)+2\log(2)t_k,\qquad
 b(A)=4\log\cosh(A/2). \tag{3}
$$

对比[原谱估计 (5)–(6)](../lee/spectrum.md)，(2) 在所有半径直接控制边际能隙，尤其允许前一尺度的刚度远大于当前刚度。(3) 则不必先选出一个荷。

## 谱与相对角的输入

引用以下研究稿在 [ba72157 的版本](https://github.com/TheorySwampland/three-dimensional-o-n-model/tree/ba72157b49a02edb5ee75df99ff90eace83f0373/research/ising-to-o-n/work)。所需事实及其适用理由如下。

* [相对角分解](../lee/phase/angle.md)给 $Z_n(\varphi)/Z_n(0)$ 为 $\prod_i(1-p_i+p_i\cos\varphi)$ 的复紧集一致极限，$0\le p_i\le1/2$，$\sum_i p_i\to t_n$。删去端层后只是内部第一、末层上的两组强度 $\beta$ 的非负场，$n=2$ 时允许重合。
* [传递谱 (3)–(4)](../lee/spectrum.md)给 Fourier 系数 $b_m(n)\ge0$、$b_m(n)\le\lambda_m^{n-k}b_m(k)$，以及
  $$
   0\le D_n:=\log\frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2}
          \le 2\log(2)t_n ,
  $$
  其中 $\psi_0$ 为正单位基态。该论证只用截面有限连通。具体地，卷积的 Bessel 系数严格正，层内半权有非负 Fourier 系数，故每个扇区最大特征向量可取 Fourier 系数非负，在全零层取正值。谱矩给出 $b_m(n)^{1/n}\to\lambda_m$，且 $D_n\ge0$。在无限自由柱中对两层作正交钉扎得到 $Z_n(\pi/2)\le\lambda_0^n\psi_0(\mathbf0)^2$，用角分解即得上界。各三点质量 $(p_i/2,1-p_i,p_i/2)$ 对数凹，卷积及逐点极限保留对数凹，取 $n$ 次根给出 $E_m$ 偶且整数凸。正核最大本征值单重，故 $d_q\ge d_1>0$。
* [相位 Rayleigh 单调性](../lee/phase/rayleigh.md)给 $t_n\le t_k$。在长柱中把第 $k$ 层也锁到右端，右半段即贡献与角无关的因子。该操作可先加到右标签的有限铁磁边再送至无穷。沿时间均分角差并丢弃得分的方差还给 $t_k\le\beta M/k$。有限正耦合有 $t_n>0$，例如保留一条纵链即可。

## 在虚角上同时使用上下界

记 $\Delta=n-k$。对 $0\le p\le1/2$，凹函数 $\log(1+p(\cosh A-1))$ 不小于连接区间端点的弦。因此

$$
 \log\frac{Z_n(-iA)}{Z_n(0)}
 \ge 2t_n\log\frac{1+\cosh A}{2}=b(A)t_n .
$$

另一方面按荷求和，

$$
 \frac{Z_n(-iA)}{Z_n(0)}
 \le e^{D_k-D_n}\sum_m
       \frac{b_m(k)}{Z_k(0)} e^{A m-\Delta E_m}
 \le \exp\{D_k-D_n+\Delta H_B(A/\Delta)\}.
$$

有限柱的角配分在每个有界复带上有界，故上述 Fourier 求和绝对收敛。代入 $D$ 的界得到 (3)。由整数凸性，若 $\Delta d_q\ge A$，则 $m\ge q$ 时 $E_m\ge (m-q+1)d_q$，$m<q$ 时用 $E_m\ge0$ 即可，因而

$$
 t_n\le \frac{A}{b(A)}(q-1)+\frac{2\log2}{b(A)}t_k. \tag{4}
$$

固定 $A=4$，写 $\rho=2\log(2)/b(4)<1$。以步长 $\ell=\lceil4/d_q\rceil$ 连用 (4) 共 $j=\lfloor\Delta/\ell\rfloor$ 次，余长用单调性。得

$$
 t_n\le \frac4{b(4)(1-\rho)}(q-1)+\rho^j t_k . \tag{5}
$$

若 $q-1\ge t_n/2$，(1) 已成立。其余情形 $q\le1+\beta M/2$。在独立的 $M$ 条时间链上分配 $2q$ 个单位荷，各链荷 $m_x\le\lceil2+\beta\rceil$。在两端分别接线成两个自由角的有限柱中，第 $2q$ 个余弦矩为 $b_{2q}(n)/b_0(n)$，由 Ginibre 不等式随横向增边不减。独立链的分子至少包含所选分配的乘积，分母在取 $n$ 次根后趋于 $I_0(\beta)^M$。因此

$$
 (q+1)d_q\le E_{2q}
 \le\sum_x\log\frac{I_0(\beta)}{I_{m_x}(\beta)}
 \le 2q\max_{1\le m\le\lceil2+\beta\rceil}
                 \log\frac{I_0(\beta)}{I_m(\beta)}.
$$

这里 $I_m$ 为修正 Bessel 函数。于是 $\ell\le (4+C_\beta)/d_q$，(5) 给 (1)。取 $c_0\le1/(2C_0)$，把第一项移至左边即得 (2)。

## 临界尺度与压强

现在 $B=B_R=[-4R,4R]^2\cap\mathbb Z^2$，$L=2R+2$，$\mathcal T_R=t_L$。按[短柱分片](../lee/spectrum.md)，$R\ge16$ 时 $t_{L/2}\le C\mathcal T_{\lfloor R/8\rfloor}$。由 (2) 得

$$
 R d_q(R)\le C_\beta\left(1+
     \log_+\frac{\mathcal T_{\lfloor R/8\rfloor}}{\mathcal T_R}\right)
 \quad(q-1\le c_0\mathcal T_R). \tag{6}
$$

记 $g_\beta(s)=\sup_R H_{B_R}(s)/|B_R|$。有跨尺度估计，对 $R\ge16$ 成立

$$
 c R^3 g_\beta(1/R)\le \mathcal T_R
 \le C R^3\sum_{j=0}^{J-1}
 \frac{\rho^j}{(j+1)^2}
 g_\beta\!\left(\frac{32(j+1)^2}{R}\right)
     + C\beta R \rho^J,\qquad J=\lfloor\sqrt{R/4}\rfloor. \tag{7}
$$

左边用[化学势压强 (5)](../lee/potential.md)取柱长 $8R$。右边从 $n_0=L$ 向前递推 $n_{j+1}=n_j-\Delta_j$，其中 $\Delta_j=\lfloor R/(4(j+1)^2)\rfloor$。在 $j<J$ 有 $R/(8(j+1)^2)\le\Delta_j\le R/(4(j+1)^2)$，且 $\sum_j\Delta_j\le\pi^2 R/24<R$。逐步用 (3) 取 $A=4$，用 $H_B\le M g_\beta$ 与 $g_\beta$ 在非负轴不减，末段用 $t_{n_J}\le\beta M/R$。这就给出 (7)。

因此对任意固定 $\alpha\ge0$，零附近 $g_\beta(s)=O(|s|^3(1+\log(1/|s|))^\alpha)$ 与 $\mathcal T_R=O((1+\log R)^\alpha)$ 等价。右推左用 (7) 左边及单调性，左推右在和中用 $\sum_j\rho^j(j+1)^4<\infty$，自变量超过小常数的部分由 $g_\beta(s)\le\beta(\cosh s-1)$ 在 $[0,8]$ 有界及指数尾处理。对任意 $2\le a\le3$，同理 $g_\beta(s)=o(|s|^a)$ 等价于 $\mathcal T_R=o(R^{3-a})$，将小参数部分除以 $R^{3-a}$ 后用可和支配即可。

最后固定 $\beta=\beta_\chi$，即全格自由态点积磁化率首次发散的逆温度。此处用[接线串联 (4)](../lee/series.md)的临界输入 $\mathcal T_R\ge c_*>0$。取 $q=1$ 对 (6) 的原始对数形式沿 $R_i=8^i$ 求和。由于 $t_{L/2}\le C\mathcal T_{R_{i-1}}$，对任意 $b\ge a\ge2$ 有

$$
 \sum_{i=a}^b R_i E_1(R_i)
 \le C_\beta\left(b-a+1+\log\frac{\mathcal T_{R_{a-1}}}{c_*}\right). \tag{8}
$$

特别地从 $a=2$ 开始，$R_i E_1(R_i)$ 的算术平均一致有界。在至少一半的这些尺度上 $R_i E_1(R_i)\le C'_\beta$，因而取 $s_i=(C'_\beta+1)/R_i$ 得 $g_\beta(s_i)\ge c_\beta s_i^3$。这把已有的无界子列下界加强为几何尺度中的正下密度下界。

还可直接控制小压强的对数测度。令 $m_R=E_1(R)$，由一荷两端接线矩随横截面扩大而上升，取长柱极限知 $m_R$ 不增。按八进区间分组，(8) 给 $\sum_{R\le N}m_R\le C_\beta\log(2N)$。写 $r(s)=\min\{R:m_R\le s/2\}$。上式与单调性给 $m_R\le C_\beta\log(2R)/R$，故 $r(s)\le C_\beta s^{-2}$（$0<s\le1$）。用 $g_\beta(s)\ge s/(2|B_{r(s)}|)$ 以及 $r(s)=1+\sum_{R\ge1}\mathbf1_{\{s<2m_R\}}$，有

$$
 \int_\epsilon^1\sqrt{\frac{s^3}{g_\beta(s)}}\,\frac{ds}{s}
 \le C\int_\epsilon^1r(s)\,ds
 \le C\left(1+2\sum_{R\le r(\epsilon)}m_R\right)
 \le C_\beta\log(2/\epsilon). \tag{9}
$$

从而 $g_\beta(s)<\delta s^3$ 的上对数密度至多 $C_\beta\sqrt\delta$，这里的密度将 $(\epsilon,1)$ 中的 $ds/s$ 测度除以 $\log(1/\epsilon)$ 再取上极限。

(1)–(7) 在有序相也适用。它们控制给定刚度时的谱与压强，(8) 控制一荷能隙偏大的频率。尚缺对固定大荷的反向估计，尤其在 $\mathcal T_R$ 大而与较短尺度同阶时，(6) 仍允许线性谱。不能据此推出非高斯性。


## 假想近线性谱所强迫的相遇上界

对任意一套允许的耦合，用 $\rho_p(R;J)$ 标记[相遇计数](collision.md)。该文逐图计数与正谱投影适用于按时间平移不变的任意正耦合 $J$。假设 $\mathcal T_R$ 在 $\beta_\chi$ 无界。取创纪录半径 $R\to\infty$，并取整数 $P_R\to\infty$ 满足 $P_R\asymp\mathcal T_R$ 且 $P_R-1\le c_0\mathcal T_R$。由 (6)，原模型在 $p\le P_R$ 同时有 $R E_p\le C p$。

记 $H_R=(R^3\mathcal B_3(R))^{1/2}$，其中 $\mathcal B_3(R)$ 是[多荷开迹估计](trajectory.md)定义的临界平方泡图。固定任意 $A<\infty$。可先令所有边的耦合改为 $\beta_\chi e^{-t/H_R}$，$0\le t\le A$。再把任一条沿时间重复的横向直缝的边强度减少 $v/(R\sqrt{\log(2R)\mathcal B_2(R)})$，$0\le v\le A$。记所得耦合为 $J(t,v)$。充分大 $R$ 时所有耦合仍有统一正下界，第二次改变的对数幅度至多 $C A/(R\sqrt{\log(2R)\mathcal B_2(R)})$。连续两次使用[开迹响应 (3)](trajectory.md)，有

$$
 \sup_{0\le t,v\le A}\ \max_{1\le p\le P_R}
 \frac{R E_p(R;J(t,v))}{p}\le C_A .
$$

取 $m_R=\lfloor\log_2 P_R\rfloor$（仅在本节使用这个记号）。由[二进荷分裂 (8)](collision.md)，必有

$$
 \boxed{\displaystyle
 \sup_{0\le t,v\le A}\sum_{j=1}^{m_R}
       \frac{R\rho_{2^j}(R;J(t,v))}{2^j}
 \le \frac{2C_A}{\log 2}.}                                             \tag{10}
$$

[边际能隙比较 (3)](seam.md)最初只能对固定荷把缝强度减少到幅度 $A/R$。现在可以直接把 (10) 的参数集合替换成任意已证有整窗能量上界的正耦合集合，例如上面的中段切割与正场补偿范围，取 $P_R\le\lfloor T\rfloor$。因为此处只用同一背景上 $R E_{P_R}/P_R$ 的上界，(11) 同理。

举例说明足够的下界及极限次序。即使只在未改变的临界模型下，若有非负数 $b_j$ 满足
$\liminf_{R\to\infty}R\rho_{2^j}(R)/2^j\ge b_j$ 且 $\sum_{j\ge1} b_j=\infty$，则先固定 $m$，用有限和下极限得

$$
 \liminf_{R\to\infty} R E_{2^m}(R)/2^m
 \ge \tfrac12(\log2)\sum_{j=1}^m b_j.
$$

再令 $m\to\infty$ 即得所求超线性。要直接反驳 (10)，还可以用温度与缝参数的平均相遇数替代逐个参数的下界。整个证明没有把普通几何交点都计入熵增益。无向揭示时可能消去相遇，当前的开迹长度上界也未保证保留下来的相遇密度。这是本路线仍缺少的临界格点估计。


## 只用两条迹的必要界

在上述扰动窗口内还可不做二进分组。固定 $q\ge1$，在[折返公式 (4)](return.md)中取 $a=q+1,b=q-1,k=1$。从荷 $q+1,q-1$ 的两份流及其差方向配对出发，等概率选一条贯穿迹反向。探索每步只看已经公开的资料。若两端头同处一点，该步折返概率为剩余半度的倒数，否则为零，记为 $u_i$。定义

$$
 \mathcal L_q(R;J)=
 \limsup_{n\to\infty}\frac1n\sup_\pi
 \log\mathbb E\prod_i(1-u_i)^{-1}.
$$

其中 $\pi$ 是该页允许的探索规则，反向后的样本全都成功，故各分母均正。由 (4) 和二阶差分的望远镜公式，对任意 $P\ge2$ 有

$$
 \sum_{q=1}^{P-1}(1-q/P)\mathcal L_q(R;J)
 \le E_P(R;J)/P-E_1(R;J).
$$

取 $P=P_R$ 得到与 (10) 平行的必要界

$$
 \boxed{\displaystyle
 \sup_{0\le t,v\le A}
 \sum_{q=1}^{\lfloor P_R/2\rfloor} R\mathcal L_q(R;J(t,v))
 \le 2C_A .}                                                         \tag{11}
$$

(11) 先在每个截面、每个荷求长柱极限或上极限，随后才求和。因每项均非负，若仅在原临界点证明 $\sum_{q\ge1}\liminf_{R\to\infty}R\mathcal L_q(R)=\infty$，则取任意固定 $M$，对 $P\ge 2M$ 先保留 $q\le M$ 再令 $R\to\infty$，便得到 $\liminf_R R E_P/P\ge \tfrac12\sum_{q\le M}\liminf_R R\mathcal L_q$。这足以推出目标。更弱地，只须沿假想纪录尺度在允许的参数内使 (11) 的和无界。当前严格正性的证明使用了整层指定图样，随截面扩大可能极其稀少，不能给出这样的结论。
