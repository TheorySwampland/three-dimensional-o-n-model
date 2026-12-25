# 二次幂临界处的跨距比较与缺少二荷纪录的次数

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维最近邻零场铁磁单位球面模型，权为 $\exp(\beta\sum_{x\sim y}s_x\cdot s_y)$，无向边计一次。取[偶周期端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。端点为
$$
 \beta_*=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}\chi_L(\beta)=\infty\}.
$$
这里 $\chi_L$ 为偶周期盒的点积磁化率。以下不用自发磁化阈值，也不假定磁场极限高斯。写
$$
 z=s^1+\mathrm i s^2,\quad G(x)=\langle z_0\bar z_x\rangle,
 \quad g_r=G(re_1),\quad b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,
 \qquad X_r=\sum_{x\in Q_r}G(x)
$$
及 $Q_r=[-r,r]^3\cap\mathbb Z^3$。常数可依赖 $N$。

## 结论

令 $R_j=2^j$，$M_j\asymp\sum_{i\ge0}\tau^{|i-j|} R_i g_{R_i}$ 为[递减磁振幅](../arrival/radial.md#结论)，$\tau<1$ 固定充分接近一。取 $1<\rho_0<3/2$。存在固定 $C_0$，使
$$
 D(0,J)=\#\{0\le j\le J:\exists\,1\le l\le R_j,\quad
                   b_l>C_0(R_j/l)^{\rho_0} b_{R_j}\}
       \ \lesssim\ (1+\log(M_0/M_J))^2.                              \tag{1}
$$
因此在一般有限分量下，由[缺纪录次数的必要下界 (6)](../reconnect/gap.md#按缺少二荷纪录的次数计费)，对充分大的 $R$ 有
$$
 \boxed{\qquad Rg_R+R^{-2}X_R\ \lesssim\
                    \exp(-c\sqrt{\log\log\log R}) .\qquad}          \tag{2}
$$
确实 (1) 使 $\log\log(3+J)\lesssim(1+\log(M_0/M_J))^2$，再用 $R_Jg_{R_J}+R_J^{-2}X_{R_J}\lesssim M_J$ 及轴向单调性。最后的盒和界只需 $G(x)\le g_{|x|_\infty}$ 和 $\tau>1/4$。三、四分量另有[严格幂次增益](../summable/strict.md)，强于 (2)。

关键在于[按距离保留两次访问](../arrival/apart.md)的估计在指数二恰好不能按几何级数求和。下面用可增长的时间矩阶数，把代价压到缺少较窄纪录的区间长度的固定幂，再把宽纪录和较窄纪录分别计数。

## 任意距离表的常数

写 $D_i=\sqrt{g_{\lfloor d_i/4\rfloor}}$，$B(d)=\max_{1\le l\le d}(l/d)^2 b_l$。取 $n$ 个中心，各放一枚普通标签或一对同号标签。$d_i$ 为距其它中心的最小最大模距离，下截为一，允许分中心再向下截至任一正整数。$C(P)$ 为这份标签乘积的期望，正负标签分别给 $z,\bar z$，同点异号也不约去。则
$$
     C(P)\le (C n)^{C n}
            \prod_{\rm 普通} D_i \prod_{\rm 二荷} B(d_i).             \tag{3}
$$
这是[逐腿估计](../twoplane/envelope.md#分离多点)的常数改进。[共同辅助距离](../tensor/coarse.md#先选同一辅助距离)曾给出类似的阶数控制，这里要保留每个中心自己的距离和 $B$ 的准确幂次。

只在二荷中选长中心，其条件是 $d_i\ge C_*n^2$，$C_*$ 固定充分大。其余二荷拆为两枚普通标签，各付一，因 $B(d_i)\ge b_1/d_i^2$ 只损失 $n$ 的固定幂。这些短中心以下也写 $D_i=1$。对每个长中心取二进辅助距离 $h_i\le d_i/64$，$v_i=x_i+h_i e_1$，写 $A_i=g_{h_i},\ B_i=b_{h_i/64}$。可要求
$$
   g_{h_i/16}\le C A_i,\qquad A_i\ge K n^2D_i^2,\qquad
            B_i D_i/\sqrt{A_i}\le C_K n^4 B(d_i).                    \tag{4}
$$
$K$ 先取足够大的固定常数。具体在[首次倍增 (2)–(4)](../twoplane/envelope.md#分离多点)取 $h_{i,0}\asymp c d_i/(K n^2)$，由逐点尺度比较使 $g_{h_{i,0}}\ge K n^2D_i^2$。逐次除以 $16$ 直至首次倍增，倍增常数取大于 $16^4$ 并覆盖最下的有限段。每次失败使 $\sqrt{A_i}$ 向内放大超过 $16^2$，故末项所付只有 $C(d_i/h_{i,0})^2$。增大 $C_*$ 使 $h_{i,0}\ge64$。

### 背景质量比

在长中心任选 $p_i-m_i=x_i-v_i$ 或其反号。令 $Q_I$ 为子集 $I$ 中这些偶极的拼接，记
$$
 L^I_{uv}=\frac{C(Q_I+u-v)}{C(Q_I)},\qquad
     e_i(I)=\begin{cases}
       B_i/\sqrt{A_i},&i\in I,\\
       D_i,&i\notin I .
     \end{cases}
$$
对于不同组 $i,j$，$u$ 在 $i$ 组、$v$ 在 $j$ 组。组内允许原点和辅助点。若 $i\in I$ 只用 $u=p_i$，若 $j\in I$ 只用 $v=m_j$。有统一的 $C_1$ 使
$$
 L^I_{p_i m_i}\ge A_i/2\quad(i\notin I\text{ 的长中心}),\qquad
      \sqrt{L^I_{uv}}\le C_1\sqrt{e_i(I)e_j(I)}\quad(i\ne j).         \tag{5}
$$

先看第二式的 $I\subset\{i,j\}$。无背景时用 $G(u-v)\le D_iD_j$。一枚偶极时由[一枚二荷和两根普通腿 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，分子至多 $C B_i\sqrt{A_i}D_j$ 或交换两组。两枚时分子由[一对带辅助腿二荷 (9)](../../large-charge/tensorhardy.md#反射一对带辅助腿的双荷)至多 $C B_i B_j\sqrt{A_i A_j}$，该证明以各组的二荷为中心，辅助位移取反不变。两偶极的分母至少 $A_i A_j/2$，因为空背景四标签三角中交叉配对开根至多 $D_iD_j$。以上常数与 $K,n$ 无关。

按 $|I|$ 归纳。由较小集合上的首式可先保证 $C(Q_I)>0$。删除一枚不在目标组上的偶极 $k$，置 $J=I\setminus\{k\}$。由[背景三角式 (1)](../../large-charge/labelexchange.md#三角不等式)
$$
    |\sqrt{L^I_{uv}}-\sqrt{L^J_{uv}}|
       \le \sqrt{L^J_{u m_k} L^J_{p_k v}/L^J_{p_k m_k}} .
$$
在不同组时右侧至多 $\sqrt2 C_1^2\sqrt{e_i(I)e_j(I)}D_k/\sqrt{A_k}$。检验首式时两目标都不在背景，右侧至多 $\sqrt2 C_1^2 D_i D_k/\sqrt{A_k}$。逐次删至只剩目标组的背景，至多 $n$ 次，每步均可用较小集合的归纳界。先令 $C_1$ 至少为上述初值常数的两倍，再取 $K$ 充分大使 $\sqrt2 C_1^2/\sqrt K<1/4$。用 $D_i\le\sqrt{A_i}$ 即得 (5)。

### 交换时的费用

仿照[平方根交换 (1)](../tensor/coarse.md#平面标签的根式交换)及该页逐次去掉二荷的证明。长中心的权按下表取，单腿、双腿指原位置剩余的标签，辅助标签始终与原位置异号。

| 原位置 | 无辅助 | 有一枚辅助 |
|---|---:|---:|
| 空 | $1$ | $D_i$ |
| 单腿 | $D_i$ | $A_i$ |
| 双腿 | $B_i D_i/\sqrt{A_i}$ | $B_i\sqrt{A_i}$ |

交换时如有必要将全表共轭，取一枚正二荷 $i$。第二份用 $i$ 处的 $x_i-v_i$ 和每个负二荷 $j$ 处的 $v_j-x_j$。冻结共有标签后交换第一份在 $i$ 处的另一枚正腿。以下比较**开根以前**第一份换表后的权比乘第二份换表后的质量比。

* $i$ 处权比为 $\sqrt{A_i}/B_i$。若一同转移负二荷 $j$ 的一腿，该处同理。第二份的质量比由 (5) 支付这两项的倒数乘常数。
* 若一同转移背景外普通负腿 $j$，该组权比至多 $1/D_j$，第二份质量比至多 $C_1^2(B_i/\sqrt{A_i})D_j$。
* 若从第二份移回 $v_j$ 处的正腿，第一份原来在该处没有辅助，权比为 $A_j/D_j$。此时第二份的质量比为 $L^{I-j}_{x_i x_j}/L^{I-j}_{v_j x_j}$，至多 $2C_1^2(B_i/\sqrt{A_i})D_j/A_j$。

每种结果仍有上表所列形状，至多一枚辅助，二荷数严格减少。无二荷时用平方根交换与真空逐次抽普通对，组内配对付 $A_i$，跨组配对各付 $D_i$，均在表内费用以内。每步有 $O(n)$ 种选择，总深度 $O(n)$，平方根界平方后仍只付 $(C n)^{C n}$。代回 (4) 得 (3)。

## 时间矩和二次幂的端点

固定 $\rho_1=5/2$。下称 $a$ 为窄纪录，若 $\rho_0 a+\log_2 b_{R_a}$ 在 $[0,a]$ 的整数下标达到最大值。把 $\rho_0$ 换为 $\rho_1$ 则称宽纪录。定义
$$
 U_i=2i+\log_2 b_{R_i},\qquad E_i=\max_{0\le h\le i} U_h-U_i .
$$
取窄纪录 $a$、宽纪录 $i$ 和 $j$ 满足 $a\le i\le j$，写 $r=R_i,s=R_j$。只要求外端 $X_s\lesssim s^3g_s$，常数预先固定。令 $p\ge 16$ 为整数，$p\ge j-a$。有
$$
 \boxed{\quad
 \log_2\frac{b_r}{b_s}\le
       \frac2\theta\log_2\frac{g_r}{g_s}
        +\left(\frac4\theta-1\right)E_i+C\log_2 p ,
       \qquad \theta=\frac{p-2}{p-1}.
       \quad}                                                       \tag{6}
$$
特别地，若 $i$ 本身为窄纪录，$E_i=0$，可取 $a=i$，$p=\lceil 16+j-i+\log_2(g_r/g_s)\rceil$，从而
$$
    b_s\gtrsim b_r (g_s/g_r)^2
              [2+\log(s/r)+\log(g_r/g_s)]^{-C}.                    \tag{7}
$$

有界的 $s/r$ 用[宽纪录的固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)。以下取 $s/r$ 充分大，照[一访与两访 (2)–(3)](../arrival/apart.md#有限图上保留位置对)用 $\lambda,f$ 分别为 $Q_r,Q_{C r}$ 上的均匀概率，$W$ 为 $3s e_1+Q_{\delta s}$ 的均匀概率除以 $\sqrt{g_s}$。$C$ 固定充分大，$\delta$ 固定充分小。沿用该页下标 $x,y$ 的
$$
 B_{xy}=\tfrac12\langle z_x^2\bar z_y^2\rangle,\qquad
 D_{xy}=\tfrac12\int T_x T_y\, d\mu_{WW},
$$
$T_x$ 是普通桥在点 $x$ 的实际时间，$\mu_{WW}$ 以普通二点为总质量，$T(\lambda)=\sum_x\lambda_x T_x$。有
$$
  b_r^2 g_s\lesssim g_r\sum_{x,y}\lambda_x\lambda_y
          (\sqrt{B_{xy}D_{xy}}+D_{xy}),\qquad
      \int T(\lambda)\,d\mu_{WW}\lesssim b_s .                     \tag{8}
$$
这些输入只用宽纪录。的确第一式左侧来自
$\sum_x\lambda_x\langle z_x^2\bar z_f\bar z_W\rangle\gtrsim b_r\sqrt{g_s}$
的平方，用[内外磁窗](../arrival/distant.md#内外磁窗)中的一访矩阵和[厚壳下界 (2)](../twoplane/regular.md#结论)。用宽纪录时 $V(f,f)\lesssim g_r$ 仍由普通增长给出。第二式对 $x$ 与两枚 $W$ 之间的镜面反射即得。以上也适用于有界小 $r$，将常数按有限个 $r$ 增大即可。具体地一访矩阵中内窗的 $H_x(f,f),V(x,f)$ 都有依赖这有限段的正下界，而 $V(x,W)\asymp\sqrt{g_s}$ 只需外端条件。时间不等式均可先取充分大偶周期，再对固定位置、固定次数取热力学上极限。

### 控制阶数增长

对 $Q_r$ 内边长 $l$ 的格胞 $J$，$T_J=\sum_{x\in J}T_x$。有
$$
             \|T_J\|_{L^p(\mu_{WW})}\le (Cp)^C l^3 B(l).             \tag{9}
$$
可取边长为二次幂，含边界时用半开胞并取交。下文 $B(l)$ 因轴向单调而随 $l$ 不增，且 $B(d)\le(l/d)^2 B(l)$ 对 $d\le l$ 成立。

先对 $p$ 个互距至少 $d\le r$ 的点 $x_1,\ldots,x_p$ 用[真实时间的标记](../arrival/distant.md#一访与固定高矩)，得
$$
         \int T_{x_1}\cdots T_{x_p}\,d\mu_{WW}
                         \le (Cp)^{Cp} B(d)^p .
$$
具体用两根第一实色 $\sqrt2 s^1$ 作外腿，在各点插 $(s^1)^2-(s^2)^2$。指标在开路上的项给时间乘积，其余项的圈迹均为非负数。展开复标签用 (3)，外端 $u,v$ 的距离可截到 $1\vee|u-v|_\infty$，按两窗求和只付 $O(X_s/(s^3g_s))$。这里 $W$ 的直径小于它到 $Q_r$ 的距离。端点重合也允许。

用[分格递推](../arrival/apart.md#从外窗出发后在内盒的访问矩)，明确次数常数如下。取二进 $H\asymp C_2 p^4$。若 $l\ge H$，将格胞分为边长 $d=l/H$ 的子胞。独立按胞内时间抽 $p$ 个点，若互距至少 $d$ 的概率不到一半，则有某个子胞至少占 $c/p^2$ 的时间。因为每个点的 $d$ 邻域只遇至多 $27$ 枚子胞，逐对取并即可。否则全部时间的 $p$ 次方由分离点的权和乘二控制。故
$$
 \int T_J^p\,d\mu_{WW}
   \le 2(Cp)^{Cp} l^{3p} H^{2p} B(l)^p+
                    (C p^2)^p \sum_{J'}\int T_{J'}^p\,d\mu_{WW}.
$$
除以 $(l^3 B(l))^p$ 后，第二项递推系数之和至多 $(C p^2)^p H^{3-p}\le1/2$。$l<H$ 时用 $T_J\le l^3$、$B(l)\ge b_1/l^2$ 及桥的总质量有界。得到 (9)，对边长可比 $l$ 的胞只需固定多个覆盖。

### 距离求和

记 $\mathcal S_l$ 是 $l\le 1\vee|x-y|_\infty<2l$ 上按 $\lambda_x\lambda_y$ 的和，$l$ 跑二进至 $2r$。写 $t=l/r$。有
$$
 \begin{aligned}
     \mathcal S_l B_{xy}&\lesssim t^3 B(l)^2,\\
     \mathcal S_l D_{xy}&\le (Cp)^C t^{3-3/p}B(l)
                                  b_s^\theta B(r)^{1-\theta}.
 \end{aligned}
$$
第一行由轴向上界，第二行如[近对合计 (6)](../arrival/apart.md#按距离合计)。把 $T(\lambda)$ 的一次范数 (8) 与 (9) 插值到 $p/(p-1)$，再乘 $O(t^{-3})$ 个边长 $l$ 的胞中最大时间除以 $r^3$ 的 $p$ 次范数，以 (9) 上控。$l=2r$ 时可直接用 $B(r)\le 4B(2r)$。

由 $E_i$ 的定义、窄纪录 $a$ 和轴向单调，
$$
 B(l)\lesssim b_r\,2^{E_i} t^{-2}
                   \min\{1,(l/R_a)^{2-\rho_0}\}.
$$
故每一档的根号项由 Cauchy 上控为
$$
  (Cp)^C b_r^2 (b_s/b_r)^{\theta/2}
        2^{(4-\theta)E_i/2}\,t^{-3/(2p)}
                 \min\{1,(l/R_a)^{3(2-\rho_0)/2}\}.
$$
在 $l\ge R_a$ 有 $O(1+i-a)$ 档，$t^{-3/(2p)}$ 有界。在更小的 $l$ 用几何求和，故只多付 $O(p)$。不带根号的整项直接用 $\int T(\lambda)^2\lesssim (Cp)^C b_s^\theta B(r)^{2-\theta}$，亦在上述总界内。代回 (8) 得 (6)。

## 两种纪录之间的计数

令 $\lambda_i=\log_2(M_i/M_{i+1})$，它非负且有界。写
$$
       F_i=\rho_0 i+\log_2 b_{R_i},\qquad
       H_i=\rho_1 i+\log_2 b_{R_i} .
$$
称 $i$ 平缓，若 $i\ge i_0$ 且 $\lambda_i<\delta$，其中 $\delta$ 充分小，$i_0$ 充分大。存在固定整数 $k\ge1$、$c>0$ 使每个平缓点满足
$$
    R_i g_{R_i}\asymp M_i,\qquad X_{R_i}\lesssim R_i^3g_{R_i},
    \qquad
    F_{i+k}\ge F_i+ck\quad\text{若 }i\text{ 为宽纪录}.               \tag{10}
$$
这一步与[三、四分量论证中的第三点](../summable/strict.md#下降小的一步)相同，所用部分适用于所有 $N\ge3$。前两项由递减磁振幅的轴值比较。若在宽纪录上 $\lambda_i\to0$，同一列的普通核趋于牛顿核，所有固定磁窗有 Wick 四点；由[分离张量链 (3)](../tensor/apply.md#结论)有 $\liminf b_{R_{i+k}}/b_{R_i}\ge 2^{-k}/\sqrt2$。这里仅对这一次取极限用 Wick，所需范围见[小下降段的说明](../summable/tower.md#所用-wick-条件的范围)。先固定 $k$ 使 $(\rho_0-1)k>2$，再用反证固定 $\delta,i_0$ 即得。没有使用快纪录上的常数亏损。

考虑一对相继窄纪录 $a<b$，或 $a$ 为截至 $J$ 的最后一个窄纪录，$b=J>a$。置
$$
       T=b-a,\qquad L=1+\log_2(M_a/M_b).
$$
区间 $[a,b)$ 内非平缓点数是 $O(L)$，包括最初 $i_0$ 个下标。取 $p=\max(16,T)$。对区间内任一宽纪录 $i$ 和其后满足外端条件的 $j\le b$，若 $R_j g_{R_j}\asymp M_j$，则
$$
   \log_2(g_{R_i}/g_{R_j})\le j-i+L+C.
$$
若 $j$ 仅为宽纪录，未必有 $R_j g_{R_j}\asymp M_j$。下面特意只把平缓点用作这一不等式的右端。从 (6) 和 $1/\theta=1+1/(p-2)$ 得
$$
    U_j\ge U_i-C(E_i+L+\log(2+T))\quad
                    (i\text{ 宽纪录},\ j\ge i\text{ 平缓}).          \tag{11}
$$

### 对宽纪录本身的估计

对 $i\in[a,b]$ 为宽纪录，若其本身平缓，取 $h\le i$ 最大化 $U_h$，并取最后一个最大点。因为 $a$ 是窄纪录，可取 $h\ge a$；它也是宽纪录且 $E_h=0$。由 (11) 得 $E_i\lesssim L+\log(2+T)$。

对不平缓的宽纪录 $i$ 也有同一界。若 $[h,i]$ 有平缓点，取最后一个为 $l$，由 (11) 式 $U_h-U_l\lesssim L+\log(2+T)$，又 $i-l\lesssim L$。由于 $i$ 为宽纪录，
$$
                   U_l-U_i\le (\rho_1-2)(i-l).
$$
若没有平缓点则 $i-h\lesssim L$，直接用同一式。故对全部宽纪录有
$$
                E_i\lesssim L+\log(2+T).                            \tag{12}
$$

### 宽纪录之间

若 $i$ 为宽纪录，$i<j\le b$ 且 $(i,j)$ 内无宽纪录，则
$$
                    j-i\lesssim L+\log(2+T).                        \tag{13}
$$
事实上对任一平缓内点 $l$ 有 $H_l<H_i$，所以
$$
    (\rho_1-2)(l-i)<U_i-U_l\lesssim E_i+L+\log(2+T)
$$
由 (11)、(12) 即得。取最后一个平缓内点，其余非平缓点至多 $O(L)$ 个。若没有平缓内点也成立。

### 回到窄纪录

从 $a$ 开始，保持当前 $i$ 为宽纪录。若 $b-i<k$ 则停止。若 $i$ 平缓，取 $[i,i+k]$ 上 $H$ 最大的一处 $j$。由 (10) 有 $H_{i+k}>H_i$，所以 $j>i$ 且为宽纪录。又 $F_j\ge F_{i+k}$，于是
$$
                   F_j-F_i\ge c(j-i).
$$
若 $i$ 不平缓，取下一宽纪录 $j\le b$，则 $F_j-F_i\ge-(\rho_1-\rho_0)(j-i)$。若无下一宽纪录，则不再计 $F$ 增量，直接由 (13) 限制剩余长度并停止。这些不平缓步骤总长度由 (13) 上控为 $C L(L+\log(2+T))$。

最后一处读到的宽纪录之 $F$ 至多 $F_a+\rho_0$，因为 $[a,b)$ 无更晚窄纪录，且 $F$ 单步增加至多 $\rho_0$。比较总增量得
$$
        T\lesssim 1+L(L+\log(2+T)),\qquad
                   \boxed{\quad T\lesssim L^2 .\quad}               \tag{14}
$$
最后一步用 $\log(2+T)\lesssim\sqrt T$，再解二次不等式。

若 $a$ 平缓，(10) 直接使 $T\le k$。因此凡 $T>k$ 的区间，起点都不平缓，其 $L$ 之和至多 $C(1+\log(M_0/M_J))$。对这些区间将 (14) 求和即得 (1) 所需的平方界。对于长度不超过 $k$ 的完整区间，取右端窄纪录 $b$，任一中间下标 $i$ 满足 $F_i\ge F_b-\rho_0 k\ge F_a-\rho_0 k$。由轴向单调将二进历史放至全部整数，取 $C_0=2^{\rho_0(k+1)}$ 即全都合格。最后若有不完整短段，只多计至多 $k$ 个下标。下标零本身是窄纪录，故计数覆盖全部历史。

## 与非高斯性的距离

(1) 控制了缺少可积二荷纪录的次数，(2) 加强了[迭代对数速度](../summable/tower.md)。它们不排除磁振幅在所有固定倍率上慢变。例如只从式 (2) 看，$Rg_R$ 为负对数幂仍然允许。方差定标后四点亏损能否趋零仍未解决。若能将 (1) 中的平方换成一次，由同一[缺纪录下界](../reconnect/gap.md#按缺少二荷纪录的次数计费)即可无条件得到双对数的负幂。目前 (12) 对每个不平缓步骤重复使用整段损失，这是平方的来源。
