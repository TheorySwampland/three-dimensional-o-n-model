# 强场二荷的异常点对不需要排除纯接触

**研究推导，待复核。** 采用[平移一根腿的判别式](../duplicate/shift.md)的记号。在异常点对的估计中，不假设其它尺度的磁极限有非零分离二点。关键是先用初图的行集合给出局部体积上界，再在相应的较小尺度找一批分母合适的点。高阶差分只用于零场多项式系数。

## 结论

三维零场最近邻球面，固定有限整数 $N\ge4$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期极限态，先热力学后格距。取 W 和可积二荷纪录 $b_l\lesssim b_R(R/l)^\rho$，$1<\rho<3/2$。记 $V_{ij}=\langle z_i\bar z_j\rangle_0$，$K_{ij}=\langle z_i^2\bar z_j^2\rangle_0$，$z=s^1+\mathrm i s^2$，$g_R=V_{0,Re_1}$，$b_R^2=K_{0,Re_1}$，$X_r=\sum_{j\in Q_r}V_{0j}$。取[主磁窗](../continuation/weight/apply.md#主窗的收敛) $f\ge0$，支在尺度 $R$ 的立方体内，写 $M=\sqrt2\,s_f^4$，$\mathbb E M^2=1$，
$$
 \begin{gathered}
   g=g_R,\qquad b=b_R,\qquad
   \tau^2=1-\mathbb E M^4/3,\qquad
   a_i=V(i,f),\qquad \pi_i=f_i a_i,\\
   D_{ij}=\tfrac12\langle z_i z_j\bar z_f^2\rangle_0,\qquad
   S_{ij}=1-D_{ij}/(a_i a_j),\qquad
   E_\delta=\{(i,j): S_{ij}>\delta\}.
 \end{gathered}
$$
$\pi$ 是概率，在该盒上 $\pi_i\asymp R^{-3}$、$a_i\asymp\sqrt g$。下标 $u$ 表按 $e^{uM}$ 归一，$K_{ij}(u)=\langle z_i^2\bar z_j^2\rangle_u$。任意固定 $L<\infty$、$\delta>0$ 都有
$$
   \boxed{\qquad
     \lim_R\sup_{u^2\tau\le L}
       \sum_{(i,j)\in E_\delta}\pi_i\pi_j K_{ij}(u)/b^2=0 .
       \qquad}                                                       \tag{1}
$$
允许按任意固定 $R$ 先取充分准确的有限偶周期逼近，所有用于上界的零场有限表先取极限，筛选中的 $\delta$ 可先换成 $\delta/2$。本页不讨论 $E_\delta$ 以外的全部点对。

## 把分母留在零场

写 $H_{vw}(i)=\langle z_i^2\bar z_v\bar z_w\rangle_0$，允许普通腿带非负窗。定义
$$
   P_{ij}=\tfrac12\{\langle z_i^2\bar z_j^2 |z_f|^2\rangle_0-K_{ij}\}.
$$
这是[判别式 (5)](../duplicate/shift.md#用少两根腿的读数限制虚轴上的第一个根)中 $m_{22}$ 的 $u^2$ 系数，因其分子转到第一轴后，只有 $|z_f|^2$ 的中性项存留。
由同文 (4)–(7)，对原盒内点有
$$
 \begin{aligned}
   K_{ij}(u)&\lesssim_L K_{ij}+\tau^{-1}|P_{ij}|+\tau^{-2} b^2,\\
   |P_{ij}|&\lesssim
       \left(\tau+\frac g{V_{ij}}\right) K_{ij}
               +\frac{H_{jf}(i)H_{if}(j)}{V_{ij}} .                 \tag{2}
 \end{aligned}
$$
确实，删去两个分子因子后的余根比在零点的一阶系数为 $O(\tau)$，故原文的非负 $q=P_{ij}+O(\tau K_{ij})$。第一行用该文 (7) 及 $D_{ii}\lesssim b$，第二行用 (6)。第二行也适用于任一固定倍扩大盒内的点，因只需 $V(i,f)\lesssim\sqrt g$。这两个零场上界来自[远端平均](../twoplane/average.md#结论)及[普通盒和](../twoplane/regular.md#结论)，扩大一固定倍只改常数。

以下对 $r\le R$ 作二进分档，$|i-j|_\infty\asymp r$，距离零并入 $r=1$，超过 $R$ 的部分并入末档。固定充分小的 $\epsilon>0$。将证每档可取同一整数 $a\in[1,r]$，使
$$
 \boxed{\begin{aligned}
     X_{Cr}&\lesssim_\epsilon (r/a)^\epsilon a^3g_a,\\
     |P_{ij}|&\lesssim_\epsilon
        \tau B_r^2+(R/a)^\epsilon B_a^2 g/g_a,\qquad
           B_l=b(R/l)^\rho .
 \end{aligned}}                                                     \tag{3}
$$
这里 $C$ 可以预先取为大常数。取不大于 $c_0 r$ 的二进数使 $a^{3-\epsilon}g_a$ 最大，$c_0$ 足够小，空集用一。轴值按二进分档、乘 $l^3$ 求和，再用[滑动红外界](../../continuity/endpoint.md#方差单位和场)放大固定倍数，即得 (3) 第一行。特别
$$
        g_l\lesssim(a/l)^{3-\epsilon}g_a\quad(l\le a).
$$
全局上只用 $g_l\lesssim (R/l)^\lambda g$，可固定 $\lambda=7/4$，由宽纪录的普通增长得出。因而 $g/g_a\gtrsim(a/R)^\lambda$。下文用 $K_{ij}\lesssim B_r^2$，由轴向反射和纪录即得。

## 小盒内选一个分母

暂取二进 $h\le c a$，要求 $g_{\lfloor h/128\rfloor}\le C_* g_h$，$h$ 充分大。以下常数可依赖 $C_*$。在 $Q_{4h}(i)$ 中选 $v$ 使 $V_{vj}$ 最小。在 $v$ 到盒内方向走 $h$ 格的一处轴点周围可以选一座边长 $c h$ 的小盒 $U$，使得
$$
        V_{kv}\asymp g_h,\quad |k-v|_\infty\asymp h,\quad
                      V_{kj}\ge V_{vj}\qquad(k\in U).
$$
确实可在第一坐标往盒心方向走，在另两坐标将小盒略向内移。第一式用[轴点邻域的反射差](../reconnect/product.md#任意两尺度的二荷下界)，取 $c$ 足够小。未用普通二点在非轴位移的逐坐标单调性。

在 $U$ 内至少一半的点同时有
$$
                    H_{vj}(k)\lesssim B_h\sqrt{g_h V_{kj}} .         \tag{4}
$$
为证，从 $v$ 至 $j$ 取总质量 $V_{vj}$ 的普通桥，$T_l$ 为在 $l$ 的实际时间。由[一访](../traceaxis/active.md#普通链的绝对时间)，$\int T_k\,d\mu_{vj}=H_{vj}(k)/2$。而
$$
          \int\left(\sum_{k\in U}T_k\right)^2d\mu_{vj}
                              \lesssim h^6 B_h^2 g_h .
$$
事实上，异点 $k,l$ 的两个次序在实际时间上切开后，保留两枚二荷中心和两根普通端，按[分离高荷的指定配法](../armmass/commonthird.md#结论)至多为
$C g_h B_h^2(h/|k-l|_\infty)^{2\rho}$。普通腿距所有其它位置至少固定倍 $h$，二荷腿的包络可取指数大于 $\rho$，仍用当前内界 $b_d\lesssim B_d$。因 $2\rho<3$ 可求和。同点用 $T_k^2\le1$、$V_{vj}\lesssim g_h$ 和 $h^3 B_h^2\gtrsim1$。以上切口均可先在有限偶周期计算再取上极限。Cauchy 给出 $U$ 内 $H_{vj}$ 平均至多 $C B_h\sqrt{g_h V_{vj}}$，即得 (4)。

令 $k$ 满足 (4)，将 $v$ 关于 $k,j$ 的中点反转到 $w=k+j-v$。则 $H_{kw}(j)=H_{jv}(k)$，$V_{jw}=V_{kv}$。由[单点尺度比较](../../continuity/prediction.md#逐点的尺度比较)，$V_{kj},V_{vw}\lesssim(h/r)g_h$。故取 $h/r$ 充分小，由[四标签及六标签的三角式](../../large-charge/labelexchange.md#三角不等式)，
$$
 \begin{aligned}
   C(k-v+w-j)&\gtrsim g_h^2 ,\\
   K_{kj} C(k-v+w-j)
       &\le 2 V_{kj} C(2k-v-2j+w)+2H_{jv}(k)H_{kw}(j)
                 \lesssim V_{kj} B_h^2 g_h .
 \end{aligned}
$$
$C$ 在这里指带号荷矩。末个六点矩的两个普通点、两个二荷中心互相至少隔固定倍 $h$，仍用分离高荷界。

又有 $H_{vf}(k)\lesssim\sqrt g B_h$，$H_{wf}(j)$ 同样。确实按 $f$ 上一点与 $k$ 的二进距离 $D$ 求和。$D\ge C h$ 用[远端壳平均](../twoplane/average.md#结论)，除掉 $f$ 的上界后合计至多 $C B_h\sum_{D\le C'R}D^3g_{\lfloor D/4\rfloor}\lesssim B_h R^3g$。$D\le C h$ 改用分离标签界。当 $D\ll h$，保留 $v$ 的分离度，单项至多
$$
             C B_D\,g\,(R/D)^{\lambda/2}(R/h)^{\lambda/2}.
$$
$D\asymp h$ 时至多 $C B_h\, g\,(R/d)^\lambda$，其中 $d$ 是普通点对的距离下截一、上截 $h$。重合标签按不计分离费用的附加腿处理，因 $B_1,gR^\lambda\gtrsim1$。由 $\rho+\lambda/2<3$，两种情形合计至多 $C h^3 B_h\,g\,(R/h)^\lambda\lesssim B_h R^3g$。乘回 $\|f\|_\infty$ 即得所称界。

用[三腿的转向链](../../large-charge/tensorhardy.md#一个双荷与两个普通端)在 $k$ 以 $v$ 为中间点，得
$$
 H_{jf}(k)\le
    2\frac{V(k,f)}{V_{kv}}H_{jv}(k)+
    2\frac{V_{kj}}{V_{kv}} H_{vf}(k)
    \lesssim B_h\sqrt{g V_{kj}/g_h}.
$$
同理在 $j$ 用 $w$，由 (2) 并在第一项使用 $K_{kj}\lesssim B_r^2$，推出
$$
       |P_{kj}|\lesssim \tau B_r^2+B_h^2 g/g_h
                   \qquad(k\text{ 在所选的至少半盒上}).               \tag{5}
$$
这一步没有将 $V_{kj}$ 与轴值强行比较。$v$ 只选一次，$w$ 可以逐点选。

## 插入靠近磁腿时

为把 (5) 传回 $i$，先把 $|z_f|^2$ 的两腿都限到 $i,j$ 的 $c a$ 邻域之外，$c>0$ 为小常数。保留 $P_{kj}$ 中的原减项 $-K_{kj}/2$，记所得为 $P^o_{kj}$。对于 $|k-i|_\infty\le c a/4$，
$$
        |P_{kj}-P^o_{kj}|
             \lesssim B_a^2 (a/R)^{3-\lambda/2}
             \lesssim B_a^2 g/g_a.                                  \tag{6}
$$
展开两枚普通磁腿到点 $l,m$。以下全部距离下截一。记
$$
       d_l=\min(|l-k|_\infty,|l-j|_\infty),\quad
       d_m=\min(|m-k|_\infty,|m-j|_\infty),\quad
       d=|l-m|_\infty .
$$
当 $k,j$ 互异，[分离高荷界](../armmass/commonthird.md#结论)给出六点矩上界
$$
   C B_a^2 g
     \prod_{u=l,m}
      \left(1+\frac{a}{d_u}\right)^\rho
      \left(1+\frac R{\min(d,d_u)}\right)^{\lambda/2}.               \tag{7}
$$
这里每个二荷点的距离上截到 $a$。若受到相近磁腿影响，把该损失分给最近的普通腿。两处二荷相距远于 $2a$ 时不会向同一普通腿重复收费。重合仍将该处全部腿放入附加腿。当 $i=j$ 只需对 $a=1$ 使用常数界。

在两枚普通腿上按格点体积 $R^{-6}$ 求和，另有的 $1/g$ 由 (7) 抵消。若 $d\ge\max(d_l,d_m)/2$，乘积可分别用各自 $d_u$，其中至少一枚有 $d_u\lesssim a$。由 $\rho+\lambda/2<3$，该枚至多付 $(a/R)^{3-\lambda/2}$，另一枚付常数。
否则 $d_l\asymp d_m\asymp D\lesssim a$，先对 $d\lesssim D$ 求和，每档代价至多
$C(D/R)^{6-\lambda}(a/D)^{2\rho}$。因 $6-\lambda-2\rho>0$ 可和，即得 (6)。相同计算不限制近腿时给 $|P_{ij}|\lesssim B_a^2$，包括 $a=1$。

对 $P^o_{kj}$ 中 $k$ 的任何固定阶 $m$ 格差有
$$
       |\nabla_k^m P^o_{kj}|
                  \lesssim_m a^{-m} B_a^2 (R/a)^6                 \tag{8}
$$
于上述小盒稍小的范围。给出细节。把已截的 $f$ 分为 $O((R/a)^3)$ 枚边长至多 $c' a$ 的块，$c'$ 足够小。每块磁读数有一致固定阶矩，由非负窗磁矩及方差上界。对两块的任意一对，直接用[局部插入的差分 (2)](../symmetric/chart.md#局部插入的差分)和同页 (3)–(4) 的逐层平滑。仅 $k,j$ 的两个二荷点需要从真点逐层移到尺度 $c'a$。磁块全程只按上述矩界计，两块若相互接近先并为一个局部插入，用 Hölder 控制。它们距二荷点始终有固定倍 $a$ 的空带。在平滑尺度 $s$ 每个二荷点付 $C B_s$，保留 $m$ 阶差分时取额外消矩阶数 $m_0>2\rho$，从 $s$ 移到固定倍 $s$ 的差至多
$C_m a^{-m} (s/a)^{m_0} B_s^2$。按几何级数求和，再加 (8) 中全部有序块对的数目即可。未截的 $K_{kj}$ 本身用同页点差分或同一证明。

## 从半盒回到真点

取 $0<\sigma<\epsilon/(8\rho)$，$\theta=a/R$。可选
$$
   c_1 a\theta^{2\sigma}\le h\le c_2 a\theta^\sigma,\qquad
        g_{\lfloor h/128\rfloor}\le C_*g_h,                          \tag{9}
$$
其中 $c_2$ 足够小，$c_1$ 进一步减小。这里只需在 $a\theta^{2\sigma}$ 超过充分大常数时选取。确实由上端向下每步缩小 $128$ 倍，若每步轴值都增加超过 $C_*$ 倍，那么在下端会超过 $(a/h)^3g_a$，取 $C_*>128^8$ 及 $c_1$ 足够小即可排除。可从二进数开始。若 $a\theta^{2\sigma}$ 未超过门槛，则可将以下插值改成直接使用 (2)。此时由[空背景的标签三角](../../large-charge/labelexchange.md#三角不等式)，$K_{ij}\lesssim V_{ij}^2$，$H_{if}(j)\lesssim V_{ij}\sqrt g$，故 (2) 第二行至多 $C(\tau B_r^2+g)$。用 $B_a\gtrsim a^{-\rho}$ 及 $g_a\lesssim1$ 即有 (3)。

在 (9) 的情形取固定 $m$ 使 $m\sigma>6+\lambda$。由 (8) 和离散 Taylor 公式，在 $Q_{4h}(i)$ 内 $P^o_{kj}$ 可用次数至多 $m-1$ 的多项式逼近，误差至多
$$
     C_m (h/a)^m B_a^2 (R/a)^6\lesssim B_a^2 g/g_a .
$$
可用三个方向的前向差商，在盒的一角展开。壳的宽度均足够容纳所用固定阶差分，选择 (9) 中的门槛时把 $m$ 也计入。

对这种固定次数的多项式，任意占整个盒至少固定正比例的格点子集上的最大模，可控制在 $i$ 的模。确实在缩放到单位盒后，若不成立，按整盒上确界归一化，取系数收敛子列。极限多项式在正测度集上为零，必恒零，矛盾。这里可先将格边长下限取充分大。

在 (5) 的子集上用 (6)，再用这一多项式比较传至 $i$ 并放回近腿。由于 $g_h\ge g_a$ 且 $B_h^2\lesssim\theta^{-4\rho\sigma}B_a^2$，得到 (3) 第二行。

## 异常行的体积

固定 $i$，令 $T_i$ 为 $E_\delta$ 第 $i$ 行中落在当前距离档的点。由[行集合估计](../harmonic/strong.md#大矩阵元的行集合)用的 Gram 性及[单窗比较](../continuation/decay/one.md)，
$$
 \delta^2 \pi(T_i)^2
    \le \sum_{l,m\in T_i}\pi_l\pi_m S_{lm}
    \lesssim \tau\sum_{l,m\in T_i}\pi_l\pi_m
                            \frac{V_{lm}}{a_l a_m}
    \lesssim \tau\pi(T_i)\frac{X_{Cr}}{R^3 g}.
$$
此处 $S_{ii}\le1$，首步把这一行的 Gram 向量与整个集合向量作内积。第二步的测试取 $f\mathbf1_{T_i}$。

故 (2) 第一行和 (3) 合成的上界，在 $E_\delta$ 的这一档中除去 $\tau^{-2} b^2$ 项后，按 $b^2$ 归一的积分至多
$$
 C_{\epsilon,\delta,L}
 \left[\left(\frac rR\right)^{3-2\rho}
    +\left(\frac R a\right)^{2\rho+\epsilon}
                        \frac{X_{Cr}}{R^3 g_a}\right]
 \ \lesssim_{\epsilon,\delta,L}\quad
              (r/R)^{3-2\rho-2\epsilon}.
$$
第一项只用整档体积上界，第二项使用异常行。取 $2\epsilon<3-2\rho$，小档可统一去掉。在 $r\asymp R$ 的各固定档，$a$ 也与 $R$ 可比，因 $X_{Cr}\gtrsim R^3g$，用 (3) 第一行及普通增长即可。由[行集合的平方估计](../harmonic/strong.md#大矩阵元的行集合)，$\pi^{\otimes2}(E_\delta)=o_\delta(\tau^2)$，故这些档用 (2)–(3) 的逐点上界就趋零，同一面积估计还消去了所有档合计的 $\tau^{-2}b^2$ 项。于是 (1) 成立。
