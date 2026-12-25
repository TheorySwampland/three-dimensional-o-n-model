# 连续读数时同一份亏损控制对称矩阵和预测偏差

**研究推导，待复核。** 在[磁腿的连续方程](../../saturation/newton/flow.md)与[报告后的空间平方](../../elliptic/layer.md#与单一后验的关系)中保留同一笔接地费用。所得两个同时收取的积分允许对称矩阵的适应投影。下文的试验 (7) 不用求解磁腿的随机方程，能使用混合测试及任意时变的反对称修正。

## 记号

有限连通零场铁磁球面，$N\ge3$，$X,Y,Z$ 三实轴带 $\sqrt2$。本页用原格点单位，$u\ge0$，$M=X_u$，$V_0=\mathbb E M^2$，$\delta=V_0^2-\mathbb E M^4/3$。在 $u_i>0$ 的一组点 $D$ 上读 $dO_i=Y_i\,dt+dW_i$。置
$$
 R_i=\mathbb E[X_iM\mid Y],\quad
 Q_{ij}=\mathbb E[X_i M Z_j Z_u\mid Y],\quad I_i=Q_{ii},\qquad
 r_i=\widehat R_i,\quad \iota_i=\widehat I_i .
$$
其中 $Y$ 为全图真轴，帽号给定报告历史 $\mathcal F_t$。用 $\pi_i$ 表普通桥偏置 $R_i/r_i(0)$，$y^i$ 和 $C^i$ 为 $\pi_i$ 下给定报告的 $Y_D$ 均值及协方差矩阵，$B^i=O-\int y^i\,dt$。它是 $\pi_i$ 下的创新布朗运动。初始矩阵取
$$
                      H_{ij}=\operatorname{Cov}(M^2,Y_iY_j)
                        \qquad(i,j\in D),
$$
是[确定矩阵试验](../../saturation/newton/dual.md#确定矩阵试验)中相应矩阵的两倍。

沿用该文 (3) 的方程，写
$$
 \begin{aligned}
 h_i(t)&=u_i-\int_0^t p_i\,dW_i,\qquad
 L_0=R^\top h -V_0,\qquad p_i=\widehat{L_0 Y_i}/r_i,\\
 v_i&=t^{-1}\int_0^t p_i(s)\,ds,\qquad \sigma_i=p_i-v_i,\\
 D_{ij}&=\widehat{L_0 Y_iY_j}-p_i\widehat{R_i Y_j}
                                  -p_j\widehat{R_j Y_i}.
 \end{aligned}                                                      \tag{1}
$$
$D$ 既作点集也用带下标的 $D_{ij}$ 指矩阵元。未读点 $h_i=u_i$，$p_i$ 只在读点定义。$h_i$ 是给定报告后的仿射磁腿，斜率 $tv_i$。由所引方程 $\widehat{L_0}=0$，$D_{ij}=D_{ji}$，
$$
       dp_i=\sum_j\frac{D_{ij}}{r_i}dB_j^i,\qquad
       d(t\sigma_i)=t\,dp_i .                                      \tag{2}
$$
这里用单轴与给定全部 $N-2$ 根轴的写法相容，因为式中的 $R,Q$ 只作真实 $Y$ 上的条件期望。

## 正的剩余量

定义
$$
 \mathcal D_t=V_0^2-\widehat{h^\top Q h}
                     +t\sum_{i\in D}\iota_i v_i^2,\qquad
 \mathcal R_t=\mathcal D_t-\sum_{i\in D}u_i r_i p_i^2 .
$$
则 $\mathcal R_t\ge0$，且以下过程是初值 $\delta$ 的非负局部鞅，
$$
 \boxed{\qquad
 \mathcal R_t+\int_0^t\left(
       \sum_{i,j\in D}\frac{u_i}{r_i}D_{ij}^2+
                 \sum_{i\in D}\iota_i\sigma_i^2\right)ds .
 \qquad}                                                           \tag{3}
$$
因而两个积分之和即使到无限时间，期望也至多为 $\delta$。

先固定一份报告及仿射系数，用[报告后的平方分解 (4)、(5)](../../elliptic/layer.md#最后一层的旋转)。把外端窗取 $u$，选择末层梯度 $c$ 使 $m_*$ 在当前后验二阶矩下趋于 $\widehat{R^\top h}=V_0$。完成平方时 $t\iota_i v_i^2$ 正是补回项，故
$$
      \mathcal D_t\ge
      \limsup \sum_{i\in D}u_i\widehat{R_i c_i^2}.
$$
该文 (5) 以 $Y_i$ 测试给 $\widehat{R_i c_i}\to\widehat{L_0 Y_i}=r_i p_i$。用 Cauchy 即得非负性。窗有零时先加正底，固定报告、斜率及常数项，使用一般形式把 $V_0$ 换为 $\widehat{R^\top h}$ 并在 $p_i$ 中相应中心化，再令底趋零。此论证对每份仿射系数均成立，无须对每一时刻选择一个共同的 $c$。

计算漂移时，在含真实 $Y$ 的大过滤下 $d(h^\top Qh)$ 的漂移为 $\sum_i I_i p_i^2dt$，故在报告过滤投影后的漂移为 $\sum_i\iota_i p_i^2dt$。可先在报告可测的有界系数区间停止，再由塔式法则取投影。又 $tv_i^2$ 的导数是 $2v_i p_i-v_i^2$，故 $\mathcal D_t$ 漂移为 $-\sum_i\iota_i\sigma_i^2dt$。由 (2) 换律或对 $r_i p_i^2$ 微分，其漂移为 $\sum_j D_{ij}^2/r_i$。各过程连续，$p_i(0)=0$，由此得到 (3)。

特别地 $p_i$ 是 $\pi_i$ 下从零开始、在整条半轴二阶有界的真鞅。因为 (3) 给 $\mathbb E_{\pi_i}[p_i]_\infty\le\delta/(u_i r_i(0))$，此处方括号是二次变差。该加强使下文能完全放开测试的空间和时间截断再取极限。

## 混合协方差的约束

用 $D(t)$ 代表式 (1) 的对称矩阵。由于给定真轴时 $h-u$ 是布朗积分，令
$$
      A_{ij}(t)=\mathbb E[r_i(t) p_i(t) y_j^i(t)].
$$
则
$$
   \mathbb E D(t)=H-A(t)-A(t)^\top,\qquad
           A'_{ij}(t)=\sum_k\mathbb E[D_{ik}(t) C^i_{jk}(t)].         \tag{4}
$$
第一式用[有限时间的可积性](../../saturation/newton/dual.md#有限图上的可积性)消掉 $L_0$ 中的布朗积分。第二式用 $A_{ij}=r_i(0)\mathbb E_{\pi_i}[p_i y_j^i]$，其中两个过程均为二阶鞅，$dy_j^i=\sum_k C^i_{jk}dB_k^i$。

事实上 $\mathbb E D(t)\to0$。由 (3)、$r_i$ 有界及 $u_i>0$，各元在时间上平方可积，而 (4) 及鞅收敛保证其有极限。故 $H=A(\infty)+A(\infty)^\top$。此处只读 $D$，并未在结束时补读盒外真轴。

令 $K(t)$ 为任意确定的连续对称、分段 $C^1$ 矩阵，在某个时刻后为常数。定义随机矩阵
$$
       F_{ik}(t)=-K'_{ik}(t)+2\sum_j K_{ij}(t) C^i_{jk}(t).
$$
将 (4) 与 $K$ 作分部积分得
$$
          \langle H,K(0)\rangle
                     =\int_0^\infty \mathbb E\langle D,F\rangle dt .
                                                                    \tag{5}
$$
内积为逐项相乘求和。无穷端绝对可积由 (3) 及
$\int_0^\infty\mathbb E[r_i\|C^i\|_{\rm HS}^2]dt
\le r_i(0)\mathbb E_{\pi_i}\|Y_D\|^2$ 得到。

## 带适应修正的试验

任取 $D$ 上的有界可预测标量 $g_i(t)$，在确定的有界时间区间以外为零。分别在每个普通桥律下对一份总量作鞅表示，
$$
      \mathbb E_{\pi_i}\left[\int_0^\infty g_i(s)ds\ \middle|\
                             \mathcal F_t\right]
         =\mathrm{const}_i+\sum_k\int_0^t P_{ik}(s)dB_k^i(s).
$$
可用此表示，因为有界时间上报告律与 Wiener 律等价，创新为其换律后的布朗运动。由 (2) 和等距式，
$$
 \int_0^\infty\sum_i\mathbb E[r_i\sigma_i\,t g_i]dt
             =\int_0^\infty \sum_{ik}\mathbb E[D_{ik}\,t P_{ik}]dt . \tag{6}
$$
具体地，左侧在每个桥律下用 $t\sigma_i(t)=\int_0^t s\,dp_i(s)$，把上限换到覆盖 $g_i$ 支撑的确定时间，因为 $g_i(t)$ 已可测。交换时间积分和期望，再与表示式配对。

令 $a_i=r_i/u_i$，$J=F-tP$。以下费用只含普通桥和一访的当前后验，以及由自选 $g_i$ 给定的普通桥鞅表示，
$$
 \boxed{\begin{gathered}
       |\langle H,K(0)\rangle|^2\le\delta\,\mathcal E(K,g),\\
  \mathcal E(K,g)=
    \int_0^\infty\mathbb E\left[
       \sum_i a_i J_{ii}^2+
       \sum_{i<j}\frac{a_i a_j}{a_i+a_j}(J_{ij}+J_{ji})^2
                 +\sum_i\frac{r_i^2}{\iota_i}t^2g_i^2
                                        \right]dt .
 \end{gathered}}                                                    \tag{7}
$$
事实上以 (6) 替换 (5) 中的 $tP$ 部分。其余部分中 $D_{ij}=D_{ji}$，每对非对角元在 (3) 的费用是 $(a_i^{-1}+a_j^{-1})D_{ij}^2$。一次 Cauchy 就得到 (7)。等价地，前两项是 $\sum_{ij} a_i(J_{ij}+S_{ij})^2$ 逐报告、逐时刻对全体反对称 $S$ 的最小值。这一步不要求修正只依赖终点统计量。另可沿任意测试序列取费用下极限。

## 一个只用当前时刻的积分

取 $K$ 为任意常对称矩阵。置 $z_i=\sum_j K_{ij}y_j^i$。有
$$
 \boxed{\qquad
        |\langle H,K\rangle|^2
             \le4\delta\sum_i\int_0^\infty
               \mathbb E\frac{r_i^2 z_i^2}
                     {t(t\iota_i+2u_i r_i)}\,dt .
 \qquad}                                                           \tag{8}
$$
没有选档的对数因子，也没有条件二阶矩。分母在一访特别小的时候仍然保留当前接地项。和只用终值 $Y_i$ 的静态上界相比，这里保留了后验均值的消失。

为证明 (8)，先给出时间算子的估计。在 $\pi_i$ 下暂省下标，对任一有界适应 $e$，先设支撑在远离零的有界时段。令
$$
 Z_t=\mathbb E_{\pi_i}\left[\int_t^\infty e(s)\frac{ds}{s^2}
                                            \ \middle|\mathcal F_t\right],
 \qquad dZ=-e(t)dt/t^2+P_e(t)\,dB^i .
$$
对 $t^2 Z^2$ 用 Itô，两个端点值为零，故
$$
 \mathbb E_{\pi_i}\int_0^\infty t^2|P_e|^2dt
     =\mathbb E_{\pi_i}\int_0^\infty(2Ze-2tZ^2)dt
     \le \tfrac12\mathbb E_{\pi_i}\int_0^\infty e^2\,dt/t.          \tag{9}
$$
特别地，$P_e$ 是把总积分放到 (6) 的鞅表示中得到的系数。

取 $0<l<L$，写 $z^*=z\mathbf1_{[l,L]}$。$z$ 本身为有界鞅，记其布朗系数为 $C_z=\sum_j K_{ij}C^i_{j,\cdot}$。于是由 Fubini
$$
             tP_{z^*}(t)
       =t\left(\frac1{\max(l,t)}-\frac1L\right)_+ C_z(t)
            \longrightarrow C_z(t)
$$
在 $L^2(dt\,d\pi_i)$ 成立，因为乘子有界且 $C_z$ 平方可积。

现在取 $g_i=2\chi_i z_i^*/t^2$，$0\le\chi_i\le1$ 可预测。对 (7) 前两项先放宽为不加反对称修正的费用。除去刚才趋于零的误差，$J_{i,\cdot}$ 就是 $2tP_{(1-\chi_i)z_i^*}$。由 (9)，取极限后总费用至多
$$
    4\sum_i\int_0^\infty\mathbb E\left[
        \left(\frac{r_i}{2u_i t}(1-\chi_i)^2
                      +\frac{r_i^2}{\iota_i t^2}\chi_i^2\right) z_i^2
                               \right]dt .
$$
若此式有限，前述误差与主项的交叉项由二阶范数收敛消失。取逐份最优的 $\chi_i=t\iota_i/(t\iota_i+2u_i r_i)$ 即得 (8)。固定图的最优积分有限，近零时 $z_i$ 从零开始且协方差有界，远处用[有限图 (2)](../../saturation/newton/dual.md#有限图上的可积性)。

## 直接取得同档的创新形式

还有一个更短的论证，且能用预测增量替换 (8) 中的预测。固定 $0<\lambda<1$，则
$$
 \boxed{\quad
       |\langle H,K\rangle|^2\le
        \frac{4\delta}{(1-\lambda)^2}
              \sum_i\int_0^\infty
          \mathbb E\frac{r_i(t)^2\,[z_i(t)-z_i(\lambda t)]^2}
                         {t(t\iota_i(t)+2u_i r_i(t))}\,dt .
 \quad}                                                            \tag{10}
$$
特别是过去的预测误差无需在此后每一档反复计费。

在每个普通桥律下，(2) 和鞅等距给
$$
   2\int_0^\infty\mathbb E_{\pi_i}[\sigma_i(t)^2]\frac{dt}{t}
       =\mathbb E_{\pi_i}\int_0^\infty
                \left(\int_s^\infty 2s^2\,dt/t^3\right)d[p_i]_s
       =\mathbb E_{\pi_i}[p_i]_\infty .
$$
据此 (3) 给出
$$
      \sum_i\int_0^\infty
         \mathbb E[(2u_i r_i/t+\iota_i)\sigma_i^2]dt\le\delta.      \tag{11}
$$
又因 $v_i'=\sigma_i/t$，$v_i(t)$ 在 $\pi_i$ 二阶矩趋于 $p_i(\infty)$，$z_i$ 是有界鞅，有
$$
   \tfrac12\langle H,K\rangle
     =\sum_i r_i(0)\mathbb E_{\pi_i}[p_i(\infty)z_i(\infty)]
     =\sum_i\int_0^\infty\mathbb E[r_i(t)\sigma_i(t)z_i(t)]\,dt/t .
$$
首步用 (4) 的末值。次步可先积有限时间，取极限用 (11) 和 (8) 右侧积分有限。由 $t\sigma_i$ 在桥律下为鞅，上式最后一项中把 $z_i(t)$ 换为 $z_i(\lambda t)$ 后，条件于 $\mathcal F_{\lambda t}$ 再换元，所得恰为原值乘 $\lambda$。相减，用 (11) 作 Cauchy 即证 (10)。取 $\lambda=0$ 就是 (8)。

## 可先逐行停一次

允许任意有界报告停时 $\tau_i$，彼此可不同。以 $\widetilde z_i(t)=z_i(t)-z_i(t\wedge\tau_i)$ 代替 $z_i$，这是从零开始的有界鞅。因此
$$
 \boxed{\begin{aligned}
   |\langle H,K\rangle|/2&\le \sqrt\delta\,
        \big(\sqrt{B_0}+(1-\lambda)^{-1}\sqrt{B_1}\big),\\
 B_0&=\sum_i\frac{r_i(0)}{u_i}
                        \mathbb E_{\pi_i} z_i(\tau_i)^2,\\
 B_1&=\sum_i\int_0^\infty
  \mathbb E\frac{\mathbf1_{\{\tau_i<t\}} r_i(t)^2
            [z_i(t)-z_i(\tau_i\vee\lambda t)]^2}
                    {t(t\iota_i(t)+2u_i r_i(t))}\,dt .
 \end{aligned}}                                                     \tag{12}
$$
读数约定为指示为零时整个被积式取零。确实前段配对为
$\sum_i r_i(0)\mathbb E_{\pi_i}[p_i(\tau_i)z_i(\tau_i)]$，用 (3) 中 $p_i$ 的变差费用和可选停止。后段用 (10) 的证明，取 $\widetilde z_i$ 即得。两次都允许花费 $\delta$，所以右端是两个平方根的和。由此绕过了在反向选档时估计条件选择概率的步骤。没有按 $\iota_i$ 改变普通桥的预测律。

## 三维的直接形式

取[前批模型及大窗](../further/README.md)，可积二荷纪录，$a_i^0=r_i(0)\asymp\sqrt g$，$d_i=\iota_i(0)/a_i^0\asymp b/\sqrt g$。下式仍用原精度，取 $\lambda=1/2$，并写
$$
 \begin{aligned}
   e_i(t)&=\frac{2u_i r_i(t)}{t\iota_i(t)+2u_i r_i(t)},\\
   \mathcal J_i(Z;\tau_i)&=\int_0^\infty
        \mathbb E_{\pi_i}\left[e_i(t)
      \left|Z(t)-Z(t\wedge\tau_i)-Z(t/2)+Z((t/2)\wedge\tau_i)\right|^2
          \right]\frac{dt}{t}.
 \end{aligned}                                                      \tag{13}
$$
这是单次期望，$e_i(t)$ 只取在当前档。对对角 $K$ 优化各对角元，得
$$
 \boxed{\quad
    \frac1n\sum_{i\in D}
        \frac1{\mathbb E_{\pi_i}Z_i(\tau_i)^2+
                            \mathcal J_i(Z_i;\tau_i)}
        \le C\delta,\qquad Z_i(t)=y_i^i(t)/d_i .
 \quad}                                                            \tag{14}
$$
确实 $H_{ii}=-2a_i^0 d_i/N$，而 (12) 两项在第 $i$ 行合计，在固定常数倍内等于
$K_{ii}^2 a_i^0 d_i^2/u_i$ 乘这里的分母。用 $(a+b)^2\le2a^2+2b^2$ 并逐项优化，权为 $u_i a_i^0\asymp1/n$。

例如取[逐行变差时钟](rows.md#按两个密度的变差计时)的 $\tau_i=v_i(U)/(ng)$，这里 $v_i$ 指该页的逆时钟。由其 (3)，首项至多 $C e^{CU}$。因此 $U=c\log(1/\delta)$、$c$ 充分小、$\delta$ 充分小时
$$
 \frac{\#\{i:\mathcal J_i(Z_i;\tau_i)\le H_*\}}{|D|}
                      \le C(\sqrt\delta+\delta H_*).                 \tag{15}
$$
与[逐行选档 (7)](rows.md#费用在哪些时刻以后才可能发散)相比，这里的尾部已回到**原来的连续精度**，没有重复累加过去的任何创新。下截时刻本身仍随机，进度由该页 (8) 控制。

对[混合测试](mixed.md#两个不同的二次型)的 $K=\operatorname{diag}(w)-P_\epsilon$（支撑在 $D_0$），取公共停时 $v(T)/(ng)$，并改用
$$
      Z_i(t)=y_i^i(t)/d_i-(P_\epsilon y^i(t))_i/a_i^0 .
$$
在该页反设及子列上，(12) 给出
$$
   1\le C\delta\left[
         C T\epsilon^{3-2\kappa}+o_{T,\epsilon}(1)
               +\frac1n\sum_{i\in D_0}\mathcal J_i(Z_i;\tau_i)
                                      \right]                       \tag{16}
$$
于每个固定 $T\ge1,\epsilon$ 和充分大 $R$。确实 $|\langle H,K\rangle|\asymp ng$，$z_i=a_i^0 Z_i$，$(a_i^0)^3/u_i\asymp n g^2$，首项用[消去估计 (2)](mixed.md#消去估计)的条件均值版本。

(14) 至 (16) 在所列时钟或确定时间下可传到全格。固定 $R$ 有 $r_i^2/\iota_i\le C_R$ 一致于周期图及时间，由[单点有限能量](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。故原精度大于一时尾部有 $C_R/t^2$ 的可积上界。小于一时用 $e_i\le1$，桥预测是从零出发、布朗系数逐项有界的鞅，故平方增量的期望至多 $C_R t$。停时及各有限时刻的传递同[逐行选时](rows.md#费用在哪些时刻以后才可能发散)，不需给全格引入无限维磁腿方程。

(15)、(16) 尚无独立的尾部上界。特别是从 $t\iota_i(t)$ 相对 $u_i r_i(t)$ 的通常大小不能直接推出 (13) 的期望估计。

## 每点可有自己的实际精度

以下推广只说有限图上的 (10) 至 (12)。允许读
$$
       dO_i(s)=\sqrt{\lambda_i(s)}Y_i\,ds+dW_i(s),\qquad
       t_i(s)=\int_0^s\lambda_i(a)\,da .
$$
速率为任意可预测函数，起初要求 $0<c\le\lambda_i\le C$，两个界可依赖图。记 $s_i(t)$ 为各自的逆函数。**在第 $i$ 行**，(10) 至 (12) 中每个 $r_i(t),\iota_i(t),z_i(t),\sigma_i(t)$ 均改为在 $s_i(t)$ 处的值，$dt$ 仍按本行实际精度积分。停时取各自换时过滤的停时。特别地，(13) 的两个时间读的是本行精度翻倍的两端，在这期间别的根无须以同样比例增加精度。

证明中 (1) 的布朗积分系数换为 $\sqrt{\lambda_i}p_i$，$v_i$ 改成按 $dt_i$ 的历史平均，磁腿斜率 $t_i v_i$。用[适应观测的仿射式](../../saturation/newton/flow.md#在某段时间上加速或停读)，有 $\widehat{L_0}=0$。在 (2) 的第一式每个 $dB_j^i$ 前加入 $\sqrt{\lambda_j}$，第二式左边和右边的 $t$ 均换为 $t_i$。同一份报告逐份完成平方，故 (3) 保留，只须将 $\mathcal D$ 中各 $t$ 换为 $t_i$，两个被积项分别乘 $\lambda_j$ 和 $\lambda_i$。换时后 $p_i$ 仍为桥律下的二阶有界鞅，其变差总量不变。因此 (11) 仍成立。(4) 首式不变，$A_{ij}$ 仍有极限，时间积分中 $\lambda_j\ge c$ 使 $\mathbb E D_{ij}$ 仍在时间上平方可积。于是相同的末值配对成立，逐行在 $s_i(t)$ 处用鞅论证即得。

这个推广本身没有提供最优精度分配。尤其是用[当前磁势控制速率](../next/charges.md#统一估计)时，可以先在有限图上按系数范围截断，若要去截断，还要证明相应费用的尾界，不能把名义时间当成 (13) 的积分变量。

### 当前磁势速率可以在固定图上去截断

取 $\lambda_i=u_i/r_i$。此处横向两实轴带 $\sqrt2$，用[任意荷数估计](../next/charges.md#统一估计)时实轴作共同换算，故需要时给名义时间乘一个只依赖 $N$ 的常数。该估计的速率条件可只在 $D$ 内取等号，$D$ 外为零。于是 $\lambda_i\ge c_{\rm graph}>0$，且由普通腿对数变差的统一界，每个有界名义时段上 $\sup_i\sup_s\lambda_i(s)$ 有任意固定阶矩。这也适用于 $\min(m,u_i/r_i)$，$m$ 大于共同下界。因有限维方程在似然参数紧集上局部 Lipschitz，截断与原过程可在同一自旋和布朗噪声下耦合，直至第一次触及截断。因此逆时钟在任意固定紧实际时段上最终一致，后验也如此。

在 (10) 及 (12) 中，实际精度 $t\ge1$ 时被积量的期望仍至多 $C_{\rm graph}/t^2$，用 $r_i^2/\iota_i\le C_{\rm graph}$。对 $0<t\le1$，$s_i(t)\le t/c_{\rm graph}$，在 $\pi_i$ 下
$$
    \mathbb E_{\pi_i}\sup_{a\le t/c_{\rm graph}}|z_i(a)|^2
       \le C_{\rm graph}\int_0^{t/c_{\rm graph}}
                      \sum_{j\in D}\mathbb E_{\pi_i}\lambda_j(s)\,ds
       \le C'_{\rm graph} t .
$$
首步用预测的有界条件协方差，次步用上段的矩及普通桥密度有固定图上界。故零点附近仍有可积支配，可去截断。停时若用有界的同一读数规则也可如此。这样在本行精度上直接用磁势速度是严格的。留待解决的是图列上的一致上界，固定图常数远远不够。
