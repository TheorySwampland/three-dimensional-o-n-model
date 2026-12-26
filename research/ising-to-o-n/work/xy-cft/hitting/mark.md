# 从真实终点附近的一枚时间标记传到远场

**原格推导，待复核。** 沿用[按距离选管](ray.md)的 W、H、图、$U,D,u=h+v$ 和 $V$，其中 $U$ 是支在 $Q_{6s}\setminus Q_{3s}$ 的任意概率。这里把[保留同号配偶的一访](../aperture/visit.md)推进到该项的总质量，得到固定阶下小于一次的幂。该幂与阶数可能有关。没有给出随阶数一致的增益。

## 结论

写 $F$ 为 $Q_{10s}$ 的均匀概率，$x\notin Q_{12s}$，$X=G(x,F)>0$。$G$ 是本图撤场后的零场点积核。$x$ 亦可按非负端权求和。$M=\max_{1\le t\le s}M_1(t)$ 取[一荷根比较](../pruning/field.md#一荷硬端的费用)的上包络。$g_s=a_s^2$ 为轴值，$b_s$ 为真二荷二点平方根，$\Gamma_s=s^3 b_s$。实际横向路采用[单分量单位](../wire/field.md)，余图 $p$ 表示平方振幅。设
$$
        F_j=C_u(jU),\qquad F_0=1,\qquad
        d\mathcal B_k(\pi)=C_u^{p(\pi)}((k-1)U)\,d\mu_{xU,u}(\pi).
$$
这里 $U$ 各标签独立求和，$C_u$ 为加场后的复磁矩。固定 $k\ge1$。令 $Y\ge 2$，取任一数 $P>0$ 满足
$$
 F_k\le P,\qquad F_{k-j}\le(Y/a_s)^j P
                     \quad(1\le j\le\min(k,2)).
                                                                    \tag{1}
$$
存在 $c=c(k)>0$ 使对任意 $\epsilon>0$，当 $s\ge C Y$ 时
$$
     \boxed{\qquad
          \mathcal B_k(1)\le C_{k,\epsilon}
                       M^\epsilon Y^{1-c}\frac{X}{a_s} P .
           \qquad}                                                 \tag{2}
$$
特别地，可在 (1) 允许时取 $P=F_k$。若 $F_k>0$、$a_s F_{k-1}\le Y F_k$ 且 $Y F_{k+1}\le a_s F_k$，以 $P=a_s F_k/Y$ 用于 $k+1$ 得
$$
                \mathcal B_{k+1}(1)\le C_{k,\epsilon}
                                M^\epsilon Y^{-c(k+1)} X F_k .
$$
这里 $v=\mathbf1_V/(s^3 a_s)$ 在所有选择中不变。证明里按本条路的真实终点 $y$ 选择中间档 $s/n$ 的方向，$n\asymp Y^\delta$，$\delta$ 可在 $k$ 之后取小。无须以小窗覆盖全部终点后取并。

## 在初图取一枚时间标记

$Y$ 有界时直接用 $\mathcal B_k(1)\le G(x,U)F_{k-1}/2$ 和下文 (3) 即可。以下 $Y$ 充分大，取 $n=2^{\lfloor\delta\log_2 Y\rfloor}$，$0<\delta<1/(D+4)$ 将再缩小。先给本条路的末端 $y\in\operatorname{supp} U$，取[直管](ray.md#图和目标)中的 $o=y$、$U_0=\delta_y$，其余 $k-1$ 枚标签仍用原来的 $U$。转轴令 $o_1=|o|_\infty$。置
$$
              A_n(y)=\{i:|i-o|_\infty\le s/10,\,
                                      i_1-o_1\ge s/(3n)\}.
$$
用步长 $l=\lfloor s/n^D\rfloor$ 的半径 $l$ 小盒 $B$ 覆盖 $A_n(y)$，只取碰到此区的盒。中心 $i_B$ 满足该文的要求。对 $i\in\bigcup_B10B$，
$$
        G(x,y)+G(x,i)\lesssim_\epsilon M^\epsilon X,\qquad
        C(2i-x-y)\lesssim_\epsilon n^2 M^\epsilon b_s X .
                                                                    \tag{3}
$$
第一式用[任意弱外根的内点上界 (1)](../interior/regular.md#单点和差分)，在所用区域由固定多座边长为 $s$ 的小固定倍的完整格块覆盖，体均值由密度受 $C X$ 控制。第二式当两点落在同一大邻域合格的小格块时，用[短距离 (3)](../interior/visit.md#保留到短距离)，因 $|i-y|_\infty\gtrsim s/n$，故 $b_{1\vee|i-y|}\lesssim n^2 b_s$。若二者相距大于该固定比例，在 $i$ 附近取距 $i$ 为小固定倍 $s$ 的 $y'$，使 $i,y'$ 同在合格的小格块中。用
$$
      C(2i-x-y)G(i,y')\le C(2i-x-y')G(i,y)
                                      +C(2i-y-y')G(i,x),
$$
$G(i,y')\gtrsim g_s$、$G(i,y)\lesssim g_s$ 及全格分离三点上界即可。

由[指定完整点的全程下尾 (1)](../interior/cone.md#全程和首达前)，存在与 $k,\delta,\epsilon$ 无关的 $c_0>0$，使
$$
       \mu_{xy,0}\{T_{A_n(y)}\le \Gamma_s/n\}
                         \lesssim_\epsilon M^\epsilon n^{-c_0} X .
                                                                    \tag{4}
$$
具体地，以 $y$ 为原点，起始半径取 $s$ 的小固定倍，选正第一轴方向、中心为第 $j$ 档半径 $3/4$ 处且半径为该档 $1/16$ 的小盒，保留半径至少 $2s/n$ 的档，全部位于 $A_n(y)$。起始半径和 $s$ 固定倍可比，故两个下尾参数都至多 $C/n$。所引文及 (3) 各取 $\epsilon/2$。这里没有使用首达前的估计。

设 $Z=T_{A_n(y)}/\Gamma_s$，把 $y$ 作为 $\mathcal B_k$ 的一枚显式标签。逐路撤场，对 (4) 中的路把其余 $k-1$ 枚同号配偶按 Ginibre 放大至初图。其余路用 $1\le n Z$，得
$$
       \mathcal B_k(1)\le C_\epsilon M^\epsilon n^{-c_0} X F_{k-1}
                                     + n\int Z\,d\mathcal B_k .    \tag{5}
$$

## 先给额外的实际配偶

按[同向真实配偶的换序](../aperture/visit.md#先读其余路)，取 $\nu$ 为 $k-1$ 条 $U\to u$ 路的实际测度，$\nu(1)=F_{k-1}$，$S$ 为其支撑并集，$p$ 为余表。于是
$$
               \int Z\,d\mathcal B_k
                      =\sum_y U_y\int d\nu\int Z\,d\mu^p_{xy,u}.
$$
固定 $L_0$ 充分大，保证中心的 $Q_{L_0 l}(i_B)$ 未碰 $S$ 时可在 $10B$ 用[横向一访与双窗 (5)](../wire/field.md#直接读正场中的一访)及[沿管传递 (2)](ray.md#图和目标)。所用场的保护下界固定，因为 $h$ 在远处且 $v$ 的密度为 $1/(s^3a_s)$，见[场路保护的适用范围](../wire/field.md#曲率假设的范围)。

以下先固定 $y$。令 $N(S)$ 为 $Q_{L_0 l}(i_B)$ 已碰到 $S$ 的中心数。任给 $b>0$，可在 $k$ 及 $b$ 之后取 $\delta>0$ 足够小，使除去 $\nu$ 质量至多 $C_{k,b}Y^{-2}P/a_s$ 之外，同时成立
$$
             N(S)\le n^{2D},\qquad
             L_{i_B}(S)\le b\log Y\quad(\text{所有 }B).           \tag{6}
$$
$k=1$ 时取空表即可。$k\ge2$ 时，若任一界失败，则有一条路的计数超过相应门槛除以 $k-1$。指定这条先读，其余路至多付 $F_{k-2}$。因此一条路的例外测度只需至多 $C Y^{-4} a_s$，用 (1) 即可。

* 对单路的 $N$，同[距离档的计数 (5)](ray.md#同一相对宽度的全部距离档)，这里仅用一座尺度 $s$ 的区域、统一宽度 $l$。目标到 $h$ 有宏观距离。以 $n^D$ 代 $K$，给定此额外路的起点 $y'$ 后略去距 $y'$ 至多 $2L_0l$ 的 $O(1)$ 座，保留第一端的一荷 $C_D n^{C_D} a_s$。末端接 $v$ 时先给定位置 $z$，略去距 $z$ 至多 $2L_0l$ 的 $O(1)$ 座，另端有 $C n^{C_D}a_s$，再按 $v$ 求和。故对任意整数 $p'\ge1$，计数第 $p'$ 次矩至多
    $$
             C_{p',D} a_s n^{C_D} n^{D(3-2\gamma)p'}.
    $$
    因 $2\gamma>1$，在 $\delta$ 固定后取 $p'$ 充分大即够。
* 对单路的各 $L_{i_B}$，用[任意指数 (1)](ray.md#图和目标)，先选 $a$ 使 $ab/(k-1)>6$，再选 $\delta$ 足够小，使 $n^{C_{a,D}+3D}\le C Y$。中心数至多 $C n^{3D}$，故取并仍满足所需上界。这一步不要求不同中心共用一条可用的管。

## 保留横向核直到求和以后

在 (6) 的例外上，逐路撤场，一访恒等式及 Ginibre 恢复初图，按[双弱端的一访上界](../wire/pair.md#结论)在固定多座小固定比例格块上求和，得
$$
              \int Z\,d\mu^p_{xy,u}\lesssim G(x,y)
                                      \lesssim_\epsilon M^\epsilon X .
$$
这里一访恢复只恢复撤场后的同号三点，不放大任一已指定路径的有孔图权重。对 (6) 内碰 $S$ 的中心同样撤场并恢复三点，逐点用 (3)，这部分归一一访至多
$$
                  C_\epsilon n^{2D}(l/s)^3 n^2 M^\epsilon X
                         \le C_\epsilon n^{2-D}M^\epsilon X .
$$

对 (6) 内未碰 $S$ 的中心，由[一访保留一枚实际横核](../aperture/visit.md#先读其余路)及[沿管传递](ray.md#图和目标)，
$$
 \begin{aligned}
        \Gamma_l^{-1}\int T_{10B}\,d\mu^p_{xy,u}
          &\lesssim g_l^{-1}G(x,f_{i_B}) K_{p,u}(y,f_{i_B})\\
          &\lesssim_\epsilon g_l^{-1}M^\epsilon X
                                    n^{C_D}Y^{C b} K_{p,u}(y,f_{W(y)}).
 \end{aligned}
$$
$Y$ 足够大即有 $b\log Y\le n^{\zeta/2}$。对 $\nu$ 积分时放开全部筛选，由每个 $y$ 的 $f_{W(y)}\le C a_s v\le C a_s u$ 得
$$
        \sum_y U_y\int K_{p,u}(y,f_{W(y)})\,d\nu
                            \le C a_s\int K_{p,u}(U,u)\,d\nu
                            = C a_s F_k \le C a_s P .
$$
等号是同一场中 $k$ 条实际配偶的总质量。这一步需要保留 $u$ 及全部此前的实际时间，不可先把 $K_{p,u}$ 换成撤场值。每枚 $y$ 可各有不同的例外集，(6) 的费用按 $U_y$ 平均。

合计并乘 $n$，用 $g_l\ge g_s$、$\Gamma_l/\Gamma_s\lesssim1$，将中心数计入 $n$ 的幂，
$$
      n\int Z\,d\mathcal B_k
        \lesssim_{k,b,\epsilon}
          M^\epsilon X
             \left[n^{3-D} F_{k-1}+
                    (n Y^{-2}+ n^{C'_D}Y^{C b})P/a_s\right].
$$
常数 $C'_D,C$ 只依模型及固定几何。在 (6) 以前固定 $b$ 使 $Cb<1/4$，再取 $\delta$ 充分小满足 (6)、$C'_D\delta<1/4$ 及原有尺度限制。代入 (5)、(1)，可取 $c=\min\{1/2,c_0\delta,(D-3)\delta\}>0$，即得 (2)。

若 $k$ 只在一个已给定的有限集合中选择，可共用一个正幂。还未把这个幂选得与该集合大小无关，也未用它消去[同场选阶](../marked/layers.md)中的全部几何费用。
