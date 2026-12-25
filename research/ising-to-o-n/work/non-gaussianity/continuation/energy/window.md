# 单桥上的方差总变差与二荷增长的必要条件

**研究推导，待复核。** 这里限 $N=3,4$。把[磁窗标准差的总变差](../../slow/variation.md)改成方差本身的总变差，并保留一荷与二荷的乘积。结论的方向值得注意。若二荷增长太慢，则全部磁窗四点必满足渐近 Wick 式。要证明所求非高斯子列，在这两个分量数上就必须先证明或同时推出一个二荷增长下界。以下没有假设 W。

## 有限图结论

取有界度的零场铁磁单位球面图，所有非零边强在固定正紧区间。写 $z=s^1+\mathrm i s^2$，$f\ge0$，归一 $\langle |z_f|^2\rangle=1$。在单桥概率律 $\Pi_1=\mu_{ff}$ 下，按[普通链的实际时间](../../traceaxis/active.md#普通链的绝对时间)读路，$q(t)$ 是当前余图平方半径，$I_t$ 为当前位置，$T$ 为总时长。记
$$
 \begin{gathered}
     \sigma(q)=\langle |z_f|^2\rangle_q,\qquad
     G_i=\langle z_i\bar z_f\rangle,\qquad
     H_i=\langle z_i^2\bar z_f^2\rangle,\qquad
     M=s_f^1/\sqrt{\langle(s_f^1)^2\rangle},\quad
     d=1-\langle M^4\rangle/3.
 \end{gathered}
$$
对任何点集 $D$，
$$
 \boxed{\begin{aligned}
 \int d\Pi_1\int_0^T \mathbf1_{\{I_t\in D\}}
              \left|\frac{d}{dt}\sigma(q(t))\right|dt
 &\lesssim \sum_{i\in D}
        \left(f_i H_i+ H_i^{11/5}G_i^{-6/5}\right)\\
 &\lesssim \sum_{i\in D}\left(f_i H_i+H_i^{8/5}\right).
 \end{aligned}}                                                       \tag{1}
$$
若 $G_i=0$，相应项取零。特别地，
$$
 \boxed{\qquad
 d\ \lesssim\ \Pi_1(\text{访问 }D^c)
                +\sum_{i\in D}\left(f_i H_i+H_i^{8/5}\right).
       \qquad}                                                       \tag{2}
$$
确实 $\sigma(\mathbf1)=1$，$\int\sigma(q(T))d\Pi_1=1-d$，最后一式由在余图续接第二条同窗桥得到。路出 $D$ 时方差的净下降至多一，留在 $D$ 时用 (1)。从第一行到第二行用了 $H_i\le 2G_i^2$，由[同号源负相关](../../reconnect/pin.md#钉点后的同号源)立即得到。

## 单点上的两个不同阶荷

固定 $i$ 及当前余表 $q$，记 $u=q_i$，各余图腿都含实际半径。写
$$
       h=\langle z_i\bar z_f\rangle_q,\qquad
       H=\langle z_i^2\bar z_f^2\rangle_q,\qquad
       K=\langle z_i^3\bar z_f^3\rangle_q,\qquad
       B=\langle z_i^2\bar z_f^2 |z_f|^2\rangle_q.
$$
将用
$$
       \boxed{\qquad
        u^{-2} h H\lesssim
            (u^{-2}H)^{2/5}(u^{-2}B)^{2/5}K^{1/5}.
             \qquad}                                                \tag{3}
$$

给定第一平面的相对平方振幅，帽标表条件 XY 角平均，$\widehat\sigma$ 也取该平均。由[振幅格条件](../../../os/vector/cluster.md#振幅单调差与正链权)，$\widehat h,\widehat H$ 都随该振幅逐点不减，故 $hH\le\mathbb E[\widehat h\widehat H]$。这是本步使用 $N=3,4$ 的地方。给定振幅时由[双角余弦比较](../../slow/angle.md#有限图)有
$$
 \widehat h^4\le \widehat H\,u\widehat\sigma,\qquad
 \widehat H^2\widehat h^2
 \le\widehat K\,\widehat{\langle |z_i|^2 z_i\bar z_f |z_f|^2\rangle}
 \lesssim \widehat K\,u\widehat h\,\widehat\sigma .
$$
具体地，令 $P=z_i\bar z_f$，第二式取 $P^2$ 和 $P$。把各自的荷单项式逐对记为 $a,b$，角矩记为 $C$。用 $C(a)C(b)\le\sqrt{C(a+b)C(a-b)}$ 后按两组非负系数之积求和并作 Cauchy，差荷项正是 $P^2\bar P$。条件图中 $|z_i|^2\le u$ 为常数，余下四腿由[真空抽对](../../../large-charge/labelexchange.md#多标签交换)上控为 $C\widehat h\widehat\sigma$。第一式同理用 $P,P$。

于是 $\widehat h\widehat H$ 既至多 $\widehat H^{5/4}(u\widehat\sigma)^{1/4}$，又至多 $C\widehat K u\widehat\sigma/\widehat H$，零值单独处理。按 $4/5,1/5$ 取几何平均，得
$$
      \widehat h\widehat H\lesssim
        u^{2/5}\widehat H^{2/5}
          (\widehat H\widehat\sigma)^{2/5}\widehat K^{1/5}.
$$
由 XY 余弦 Ginibre，$\widehat H\widehat\sigma\le\widehat B$。这里 $|z_f|^2$ 中正反偶极等权，故和荷、差荷在求和后给出同一项。对振幅用 Hölder，再除以 $u^2$，证得 (3)。

## 在实际停留时间内切开

对每次停留使用[径向导数界 (2)](../../slow/variation.md#径向导数)，
$$
         |\partial_{q_i}\sigma|\lesssim f_i h/u+H/u^2.
$$
切开该次停留，把停留前后两段分别分给前臂和后臂，两次时间积分的 Jacobian 为一。前臂律为未归一 $\mu_{fi}$，余图后臂质量为 $h$。因此 (1) 左侧在点 $i$ 上至多
$$
            C\int (f_i h^2/u+hH/u^2)\,d\mu_{fi}.                    \tag{4}
$$
第一项需要估计 $\int h^2/u$。窗在余图上没有重新归一，不能直接假设 $h\le1$。


设 $F_m=\langle z_i^m\bar z_f^m\rangle$。接回余图中的各腿，有
$$
 \begin{aligned}
   \int h/u\,d\mu_{fi}&\lesssim F_2,\qquad
   \int h^4/u\,d\mu_{fi}\lesssim F_3,\\
   \int u^{-2}(H+B)\,d\mu_{fi}&\lesssim F_3,\qquad
   \int K\,d\mu_{fi}\lesssim F_4 .
 \end{aligned}                                                       \tag{5}
$$
说明各处所用的接合。先在当前图使用[单探针式 (2)](../response/all.md#一条桥以后的一根探针)，$h^4/u\le B$。给前臂的 $i$ 端用正号，$f$ 端用负号，放开指定配对只增大非负项。于是略去逆幂时，$h,H,K$ 分别给 $F_2,F_3,F_4$，而 $B$ 给
$\langle z_i^3 z_f\bar z_f^4\rangle\lesssim F_3$，末步将唯一的 $z_f$ 与真空抽对，所得普通窗方差是一。

为保留逆幂，给定完整配对及各端位置。前臂以外若在 $i$ 仍有 $k$ 根同号腿，则至少还有 $k$ 个接合，因它们不能配给彼此。按[余量的单纯形公式](../../slow/variation.md#逆余量)，$u$ 的 Beta 第一参数至少 $N/2+k$，所需 $k=1,2$ 时的逆 $k$ 次矩至多为当地总次数加一的 $k$ 次幂乘常数。可先放开指定配对再吸收这一个多项式。对平衡复荷表用[局部边重数界](../../replica/through.md#两处剩余半径也可除去)，将 $i$ 相邻各边强放大固定倍数即得。重合的窗腿也允许。由此得到 (5)。

同号源的 Rayleigh 比较给 $F_m/m!$ 对 $m$ 对数凹。确实这是 $\langle e^{\bar z_f+t z_i}\rangle$ 在零处的第 $m$ 阶导数，用前述同号偏导负相关于逐次微分的函数。故
$$
        F_2=H_i\le2G_i^2,\qquad
        F_3\lesssim H_i^2/G_i,\qquad F_4\lesssim H_i^3/G_i^2 .
$$
由 (5) 和 Hölder，
$$
      \int h^2/u\,d\mu_{fi}
         \lesssim F_2^{2/3}F_3^{1/3}\lesssim H_i^{7/6}\lesssim H_i ,
$$
因 $G_i\le1$。在 (4) 余项用 (3) 及 Hölder，至多
$C F_3^{4/5}F_4^{1/5}\lesssim H_i^{11/5}G_i^{-6/5}$。这就证明了 (1)。

## 对全部磁标度极限的限制

取[周期端点及场单位](../scales/README.md#模型与反设)。固定 $3/2<\rho<3$，设
$$
        B_R=\max_{1\le l\le R}(l/R)^\rho b_l .
$$
则对于任意无穷列，
$$
 \boxed{\qquad
    R^3 B_R^{8/5}\longrightarrow0
       \quad\Longrightarrow\quad
    \text{该列的所有标度子列极限四点均满足 Wick 式} .
       \qquad}                                                       \tag{6}
$$
特别地，
$$
 \boxed{\qquad
    p=\limsup_{R\to\infty}\log_R(R^3 b_R)<9/8
               \quad\Longrightarrow\quad \mathrm W .
        \qquad}                                                      \tag{7}
$$
不需要排除纯接触子列。故对 $N=3,4$，若题中要求的截断四点非零子列存在，必有 $p\ge9/8$，更精确地 $\limsup_R R^{15/8}b_R>0$。这没有证明该必要条件实际成立。

为证 (6)，取任意固定 $A>0$，用 $Q_{\lfloor AR\rfloor}$ 的指标除以其复窗标准差为 $f$。按固定 $R$ 再送偶周期体积取极限。对固定的充分大 $C$ 取 $D=Q_{\lfloor CR\rfloor}$。由[一访平均 (2)](../../twoplane/average.md#结论)，
$$
                 \max_{i\in D} H_i\lesssim_{A,C} B_R .
$$
确实用含 $D$ 的大盒指标支配原指标，各项非负，标准差之比有界，且 $b_l$ 轴向不增使 $B_{\lfloor CR\rfloor}\lesssim B_R$。再由 $H_i\le2G_i^2$ 及 $\sum_i f_i G_i=1$，有
$\sum f_i H_i\lesssim_{A,C}\sqrt{B_R}$。由[整条路的六面比较](cost.md#整条路径上的依概率估计)的单桥部分，出盒概率上极限至多 $C_A/C$，指标窗也有该处的总权界。故
$$
                d\le C_A/C+C_{A,C}(\sqrt{B_R}+R^3 B_R^{8/5})
$$
对热力学极限成立。先沿给定列送 $R$ 再送 $C$，每一固定倍率的盒窗亏损均趋零。按[混色四点绝对值 (10)](../ising/other.md#不要求牛顿近似时的转化)在每一固定倍率上应用，盒内任意标签的归一截断四点绝对值和趋零。由紧支测试到 Schwartz 测试用[端点矩界](../../../continuity/endpoint.md#方差单位和场)。这证明 (6)。

若 $p<9/8$，取 $15/8<\lambda<\min(\rho,3-p)$，此处可预先选 $\rho>15/8$，则 $B_R\lesssim R^{-\lambda}$，故 (7) 成立。若只给 $R^{15/8} b_R\to0$，仍可取 $\rho>15/8$，先去掉所有充分大的 $l$ 上的一致小尾，再对有限个 $l$ 取极限，得 $R^{15/8} B_R\to0$。这给所述加强。


## 幂次版本

在 (7) 的假设下，盒窗的单色亏损还满足
$$
               d_R\lesssim_\epsilon R^{-(9-8p)/5+\epsilon}
                              \quad(\epsilon>0).                    \tag{8}
$$
从而[混色四点绝对值 (10)](../ising/other.md#不要求牛顿近似时的转化)的 $V_R$ 也有此界，对数损失吸收到任意小幂中。

取 $\lambda<3-p$ 充分接近 $3-p$，$\rho>\lambda$。有 $15/8<\lambda<2$，用了[时间预算](../../twoplane/budget.md)的 $p\ge1$。在固定倍数盒内按 (6) 的证明。对 $L\ge C_A R$ 的二进壳 $L\le|i|<2L$，两根窗腿离 $i$ 各有 $\asymp L$ 的距离。由[两腿同档的逐点界 (3) 后一段](../../twoplane/average.md#从近端换到一座可平均的盒)，
$$
     H_i\lesssim \|f\|_1^2\,g_{\lfloor L/2\rfloor}B_L
              \lesssim (R/L)L^{-\lambda},
$$
因 $\|f\|_1^2\lesssim R^3/X_R$ 且有[逐点衰减](../../../continuity/prediction.md#逐点的尺度比较)。此处只对无限态的 $H_i$ 估计，先在 (2) 中固定 $D$ 并取周期极限，最后令 $D$ 穷竭，出盒项趋零。远壳的 $H_i^{8/5}$ 之和由
$\sum_L L^3 (R/L)^{8/5}L^{-8\lambda/5}\lesssim R^{3-8\lambda/5}$
控制，加内部同阶及 $O(R^{-\lambda/2})$ 的显式窗腿项即得 (8)。同样的证明适用于固定非负非零光滑体窗。

因此即使在这个分支中逐尺度排除了很慢的四点收敛，也还需要找到与这种快速收敛冲突的独立估计。仅有真实桥上[逐点访问的固定比例压低](many.md#给定旧桥时同时压低逐格预测和保留盒预测)不够，此时 $R^3b_R^2\to0$。
