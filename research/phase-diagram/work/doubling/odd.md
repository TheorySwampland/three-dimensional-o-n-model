# 远点对相邻两端的反对称响应

研究推导，待复核。三维最近邻球面铁磁，固定有限 $N\ge2$，$\beta\in\mathcal D_N$，取零场偶周期立方盒极限 $\pi$。以下常数可统一于给定正紧逆温区间内的这些点。写 $G_{iu}=\pi(s_i\cdot s_u)$。固定有向边 $ij$，令 $x=s_i\cdot s_j$ 和 $V=(s_i-s_j)/\sqrt{2-2x}$。$\omega_N$ 为两个独立均匀球面点积的律。

## 结论

取 $R=|u-i|_2\ge2$。有
$$
 \boxed{\qquad
   \left\|\pi(s_u\cdot V\mid x)\right\|_{L^2(\omega_N)}
       \le C R^{-3/2} \sqrt{G_{iu}}
       \le C R^{-1/2} G_{iu} .
       \qquad}                                                       \tag{1}
$$
两端交换后的差可以逐角控制。对每个固定 $k\ge0$，
$$
  \left\|\frac{\pi((s_i-s_j)\cdot s_u\mid x)}{1-x}
                                  \right\|_{C^k[-1,1]}
       \le C_k R^{-1/2}\log^{C_k}(2R)\, G_{iu}.                     \tag{2}
$$
特别，对充分大的 $R$，取 $v=i$ 或 $j$ 分别有
$$
 \boxed{\qquad
     c G_{iu}\le \frac{d}{dx}\pi(s_v\cdot s_u\mid x)\le C G_{iu}.
      \qquad}                                                       \tag{3}
$$
于是在仅改动这一条边的图上，每个端点至 $u$ 的点积二点都随边强严格增加。原处单边导数至少为 $c'G_{iu}$。对称和的正性见[对称共端点](../inequality/triangle.md)，这里允许两个共端点分别使用。结论只给一条真键的变化。

## 反对称读数有三次幂衰减

先取任一平移遍历 Gibbs 态 $\nu$。用[平移遍历态的空间反射](../../../ising-to-o-n/work/continuity/glue.md)，该态平移混合且对坐标与面对角反射正。令 $F(s_i,s_j)$ 是交换两端变号的任意实平方可积函数，归一到 $\nu(F^2)=1$。有 $\nu F=0$。两个这样的读数，所在边相距至少 $d$，满足
$$
                       |\nu(FH)|\le C(1+d)^{-3}.                   \tag{4}
$$
给出由[块最大相关证明](../../../ising-to-o-n/work/continuity/maximal.md#正负反射分量)得到的细节。

先取 $i=0,j=e_1$，$F_y$ 表示平移。$P=F_0+F_{-e_1}$ 关于通过零点的第一坐标反射为奇。对该文取的固定间距子格，$P$ 的平移谱密度一致有界。事实上，沿 $e_1$ 的条件密度 $h_-$ 至多为三，所以在该文式 (5) 第一次积分中无需左侧的 $|1-e^{\mathrm i p_1}|^2$，用 $h_-\ge1$ 在 $\cos t\le0$ 即可。其余两次积分分别沿 $e_1+e_2,e_1+e_3$，照原文分别排除小分母，均只付固定常数。这里第一次积分始终选 $e_1$，不要求 $p_1$ 是最大坐标。由此
$\nu[(\sum t_y P_y)^2]\le C\sum_y t_y^2$
在该子格上成立，对其有限个平移类用 Cauchy 后也就在整格成立。

在边长 $l$ 的立方体上求和，$2F-P$ 的平移和只剩两张面。每张面用[通常块相关界 (1)](../../../ising-to-o-n/work/continuity/maximal.md)按距离求和，方差至多 $C l^3$。结合 $P$ 的估计得
$$
                  \nu\left[\left(\sum_{y\in Q_l}F_y\right)^2\right]
                                   \le C l^3.
$$
其它方向同理。令 $S(d)$ 为 (4) 左侧的上确界，允许所有边方向。用[平移一步的估计 (7)](../../../ising-to-o-n/work/continuity/maximal.md#从大盒方差到两块)，因镜像仍是反对称键读数，距离充分大且在该文三种允许基方向中各平移一步，相关改变量至多为 $C S(c_0d)/d$。两端各在半径 $\delta d$ 的盒内平移平均，得
$$
                   S(d)\le C(\delta d)^{-3}+C\delta S(c_0d).
$$
取 $C\delta<c_0^3/2$ 即得 (4)。初始的有界性只需 Cauchy。

## 调整反射面的位置

用 [Barez 定理 1](https://hexagonmath.org/pdf/2612.07648v1#page=1) 在平移不变的 $\pi$ 上分解为平移遍历态。各分量的磁化长度为同一个 $m_*$，二点 $G$ 相同。只对周期极限使用该分类。记 $g(r)$ 为轴向点积的谱插值，含常数 $m_*^2$。由[定量空间旋转 (2)](../neutrality/rotation.md#结论)和[不可和处的切面下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，
$$
               G_{iu}=g(R)+O(R^{-5/2}\log^7(2R)),\qquad
                         g(R)\ge c R^{-2}.                         \tag{5}
$$
这里在每个遍历分量取中心化的自旋，各个轴的自相关求和，按通常块最大相关有 $q=1$，适用所引旋转式。最后加回相同的常数。二点不可和由[周期切面判据](../../../ising-to-o-n/work/continuity/cut.md#切面)与 $\beta\in\mathcal D_N$ 得到。未假定 $\mathcal D_N$ 连通。

选使 $|u_k-i_k|$ 最大的坐标。在 $i$ 到 $u$ 之间放一张法向为 $e_k$ 的坐标反射面，距 $i$ 约 $R/30$。因为 $2/\sqrt3-2/30>1$，在 $R$ 充分大时 $s_u$ 与自身镜像的距离至少 $R$，而 $ij$ 和自身镜像的距离至少 $cR$。令 $D$ 为任一内部单位向量。反射 Cauchy 及 (4)、(5) 给
$$
   |\nu(F(s_u\cdot D))|
       \le C R^{-3/2}\sqrt{g(R)}\,\|F\|_{L^2(\nu)} .
$$
第二个反射平方范数用各轴反射平方和，轴向读数不增。积分遍历分量得到 $\pi$ 下的同式。取 $F=f(x)(V\cdot D)$，在一组正交轴上求和。$x$ 的密度相对于 $\omega_N$ 有一致正上下界，故对 $f$ 用对偶性得 (1)。

## 从平均到逐角

用[固定两点的展开 (4)–(5)](return.md#固定两点的展开)，取 $K_1=b(x)+w c(x)$，得到
$$
       \frac{\pi((s_i-s_j)\cdot s_u\mid x)}{1-x}
                        =\frac{b(x)-c(x)}{K_0(x)} .
$$
该展开可由有限周期取极限，各系数的指数尾界一致，$K_0\asymp1$，其各阶导数有界。对 $b-c$ 截到 $l=\lceil C_0\log(2R)\rceil$ 次，余项的 $C^k$ 范数至多为 $C_k R^{-1}G_{iu}$，这里固定 $C_0$ 充分大。由 (1)，截断多项式在权 $(1-x)d\omega_N$ 下二范数至多 $C R^{-1/2}G_{iu}$。转到 $C^k$ 范数仅付 $l$ 的固定次幂。确实 Markov 不等式使最大模的一半在长 $c l^{-2}$ 的区间内保留，该区间的权至少为 $c_N l^{-C_N}$。再对各次导数用 Markov 即可。这证明 (2)。

最后由[两端和的正极点展开](../inequality/triangle.md#角核的证明)，和项 $\pi((s_i+s_j)\cdot s_u\mid x)$ 为若干
$$
              a\frac{1+x}{1+t^2+2tx},
            \qquad a\ge0,\quad t\ge0,\quad
                          \frac{2t}{(1-t)^2}\le C
$$
之和的极限。原边两端的入射度有界，故这里有一致的极点界。每一项的导数在全部 $x\in[-1,1]$ 都与该项在一处的值可比。对原角边缘平均后，和项是 $G_{iu}+G_{ju}\asymp G_{iu}$，从而它的导数与 $G_{iu}$ 可比。结合 (2) 得 (3)。只改 $ij$ 的边强在 $\pi$ 上用有界重权即可，故微分就是和 $x$ 的协方差。
