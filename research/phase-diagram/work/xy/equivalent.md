# 普通单源的整张角时间表与真空等价

研究推导，待复核。假设三维最近邻零场铁磁 XY 有 $\beta_\chi<\beta_c$。取开温带中几乎每个 $\beta$。把每条边换为[平面电缆](cable.md)，记真空的时间表律为 $P$，在 $x$ 插普通单源所得的时间表律为 $Q_x$。后者也可以先抽取[普通单臂的完整净流](../../../ising-to-o-n/work/xy-threshold/arm.md#物理流的两端)，给定后按每条边净数 $n_e$ 将先验乘以 $u_e^{n_e^2}$，各边独立归一。其中 $u_e=e^{-\tau_e/2}$。

## 结论

存在平移协变的正随机场 $L_x$，满足
$$
       \boxed{\qquad
             Q_x=L_x P,\qquad P\{0<L_x<\infty\}=1,\qquad
             \mathbb E_P L_x^q<\infty\quad(1\le q<\infty).
                  \qquad}                                         \tag{1}
$$
对两律给定时间后再补齐所有边的完整半径路径，结论相同。由[一荷在单轴振幅上的互奇性](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md)，若改读顶点自旋在一个固定轴上的绝对投影，结论就不同。

令 $D_R(x)$ 为 $x+Q_R$ 内的所有边，$\lambda_x^D=\mathbb E_P[L_x\mid u_D]$。写 $p>1$ 为[严格幂次 (1)](endpoint.md#结论)的同一个 $p$。对每个固定 $\epsilon>0$，
$$
       \boxed{\qquad
          \mathbb E_P|L_x-\lambda_x^{D_R(x)}|^2
                                      \le C_{\beta,\epsilon} R^{-p+\epsilon}.
                 \qquad}                                          \tag{2}
$$
特别地，观测半径以外的时间表所多出的均方误差可在全部整数半径上求和。还有几乎必然同时对全部点对成立的
$$
                      G_u(x,y)L_y\le L_x .                          \tag{3}
$$
这里取给定完整时间后的自由点积。没有证明密度倒数具有同样的正阶矩。

证明分三段。先在小正场和减半正场之间，用邻点行列式把有穷窗的磁化比传到离窗很远的普通背景中。这样只需一个多项式小的场，就能将[正场任意高矩](fieldclock.md)传给单源的有穷窗密度。最后在两个嵌套窗上只耦合外圈时间，给出 (2)。

## 有穷窗密度

对固定有限边集 $D$，将 $D$ 内用指定时间的热核，其余仍为强度 $\beta$ 的普通边，混合图读数用上标 $D$。任意给定 $u_D\in(0,1)^D$，有
$$
 \begin{aligned}
         \lambda_x^D(u)
           &=\lim_{|y|\to\infty}\frac{G_u^D(x,y)}{G_\beta(x-y)}
             =\lim_{h\downarrow0}\frac{m_x^D(u,h)}{M(h)},\\
             (Q_x)_D&=\lambda_x^D P_D .
 \end{aligned}                                                       \tag{4}
$$
第一行只须在普通图上乘一个固定有限组的密度比，即各热核除以原边权的乘积。它光滑，Fourier 系数乘任意固定次腿数幂仍绝对可和，分母严格为正。因此[指定温度的一荷秩一 (1)](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)适用。交换极限和求和用该文的跨团腿上界 (5)，正场时将场点单列一团，除以 $M(h)$ 后只付腿数。第二行由[部分时间的密度比](cable.md#任意未读部分与正向相对熵)先对两端 $x,y$ 使用，再送 $y$ 远去。为核对有界性，取 $D\subset D_R(x)$，$R\ge1$。从 $y$ 对 $x+Q_R$ 的补集用[割边式 (5)](envelope.md#热核的单边和割边)的普通割边版本，外侧自由核由全格普通核控制。因割边均未被更改，除以 $G_\beta(x-y)$ 后由[固定平移比](../../../ising-to-o-n/work/xy-threshold/separation.md#二点的固定平移和好壳)最终至多为 $C R^2$。可用支配收敛。特别地，(4) 的各窗密度已有鞅相容性，不须预设整表绝对连续性。

记小场时的时间律为 $P_h$，$P_0=P$，写 $l_i(h)=m_i^D(u,h)/M(h)$，混合图的正场空间点积记作 $F^D_{ij}(h)$。由[正场混合图](fieldclock.md#有限图与混合图)，各未归一的磁化及点积都关于 $u,h$ 不减，$P_h$ 也随 $h$ 随机增大。上面割边的证明直接从场点出发，加上内盒的直接场边，得到
$$
                 \max_{i\in x+Q_R} l_i(h)
                     \le C(R^2+h R^3/M(h))\le C' R^3 .              \tag{5}
$$

## 从一个多项式小的场到单源

以下取 $h=2^{-n}$，$k=h/2$，在本节固定
$$
           a=1/100000,\qquad b=1/200,\qquad d=1/25,\qquad
            R\le h^{-a},\qquad T=\lceil h^{-b}\rceil .
$$
对 $D\subset D_R(x)$ 有一致的
$$
              \boxed{\qquad
                \mathbb E_P|l_x(h)-\lambda_x^D|\le C_\beta h^{1/400}.
                      \qquad}                                      \tag{6}
$$

先记普通正场最近邻点积相对零场的增量为 $\Delta(h)$。在同一个温度满测集上，
$$
       \Delta(h)\le C_\beta n^3 h M(h),\quad
         c_\beta h^{1/3}\le M(h)\le C_\beta h^{1/5},\quad
                       M(k)\ge M(h)/2 .
                                                                    \tag{7}
$$
依次用[近邻增量的温度积分](../../../ising-to-o-n/work/xy-threshold/support.md#假设温带内的距离)、[磁化的三次方下界](../../../ising-to-o-n/work/xy-threshold/donor.md#倒数和转为场强可和性)、[场上界](endpoint.md#结论)及 Lee–Yang。

对任一空间邻点 $i,j$，在相同混合图上比较 $h,k$。由[两组供体的 Gram 矩阵 (5)](../../../ising-to-o-n/work/xy-threshold/donor.md#保留供体差的-gram-矩阵)，
$$
        |m_i^D(h)m_j^D(k)-m_i^D(k)m_j^D(h)|^2
             \le [F^D_{ij}(h)-F^D_{ij}(k)]\, c_h^D(i+j) .
$$
$c_h^D(i+j)$ 是同号两荷的正场矩。可先将 $D$ 上的热核边细分成长路，场只放在原顶点，再取极限。第一因子在 $P$ 下的平均至多 $\Delta(h)$，因为 $h$ 项可改为在 $P_h$ 下平均，$k$ 项可在原图降至零场。同号两荷关于时间的 $u$ 也递增，故 $P$ 平均至多是普通正场的同号矩，不超过 $M(h)^2$，见[同号配对](../../../ising-to-o-n/work/switch/identity.md)。所以
$$
         \mathbb E_P |l_i(h)l_j(k)-l_i(k)l_j(h)|
             \le C_\beta n^2\sqrt{h/M(h)}
             \le C'_\beta n^2 h^{1/3}.                             \tag{8}
$$

令好事件为 $D$ 内每条边均有 $1+\tau_e^{-3/2}\le n^3$，补集概率比 $h$ 的任意幂都小，由[条件尾界](quenched.md#先验条件尾与增大图)。在好事件上，若 $|y-x|=T$，则
$$
                    |l_y(h)-1|+|l_y(k)-1|
                           \le C_\beta n^3 R^9/T .                  \tag{9}
$$
为证，将 $D$ 涉及的所有边先全删，再逐边添加原普通边和额外的热核边，两类并行。每个中间状态记上标 $*$，取 $t=h,k$。对 $i\in x+Q_R$，(5) 同样给 $m_i^*(t)\le C R^3 M(t)$。并且从 $y$ 一侧用同一割，保留场点在外侧，得到
$$
                 F_{yi}^*(t)\le C R^2[G_\beta((T-R-1)e_1)+M(t)^2]
                                  +C R^3 t M(t)
                              \le C_\beta R^3/T .
$$
这里外图只有普通边，强度不超过原图。配对估计[单边式 (4)](envelope.md#热核的单边和割边)说明每次增加一条热核边时 $m_y^*(t)/M(t)$ 的增量至多 $C n^3R^6/T$。加普通边时同样成立，只须将热核的 Fourier 系数换成 $I_n(\beta)/I_0(\beta)$，其二阶和有界。两种待比较的图均夹在全删和全部并行之间，故为得到 (9) 只需把至多 $C R^3$ 次代价相加。

在好事件上，若 $l_x(h)>h^{d/2}$，则存在从 $x$ 到 $x+\partial Q_T$ 的格路，其上每点均有 $l_i(h)\ge h^d$。否则取 $x$ 所在的合格连通分量 $S$，它包含在 $x+Q_{T-1}$。将场点放在外侧，从 $x$ 使用 (5) 所引的割边不等式。每个空间割边外点 $j$ 都有 $m_j^D(h)< h^d M(h)$。由好事件及直接场边的总量，便有
$$
              l_x(h)\le C T^3(h/M(h)+n^3 h^d)=o(h^{d/2}),
$$
矛盾。这个取路步骤避免了要求所有点的磁化比都有下界，个别点可以与外图几乎隔绝。

沿任一这样的简单路比较 $l_i(k)/l_i(h)$，每步代价至多为 (8) 左边绝对值内的量乘 $h^{-2d}$。在终点用 (9)，回到根时用 (5)。若 $l_x(h)\le h^{d/2}$，用 $l_x(k)\le2l_x(h)$ 即可。把代价放大至 $x+Q_T$ 的全部邻边，按 $P$ 取平均后得
$$
 \mathbb E_P|l_x(h)-l_x(k)|
     \le C_\beta\big[h^{d/2}+n^3 R^{12}/T
               + n^2 R^3 T^3 h^{1/3-2d}\big]+O(h)
     \le C'_\beta h^{1/400}.
$$
补事件仍用 (5)。固定 $D$ 继续将场减半，对每一段仍满足 $R\le h^{-a}$。由 (4) 可送至零场，所得即为 (6)。

## 单源密度的全部正阶矩至多有任意小幂增长

对于每个固定 $1\le q<\infty$，有
$$
              \sup_{D\subset D_R(x)}\|\lambda_x^D\|_{L^q(P)}
                                    \le R^{o(1)} .                  \tag{10}
$$
取 $h$ 为与 $R^{-A}$ 同阶的二进数，固定 $A$ 充分大，要求 $aA>1$ 及 $A/400>3q$。由 (5)–(6) 得 $\|l_x(h)-\lambda_x^D\|_q=o(1)$。由[正场高矩 (1)](fieldclock.md#结论)，$\|l_x(h)\|_{L^q(P)}\le h^{-o(1)}=R^{o(1)}$，这就得到 (10)。左端若改成任意 $i\in x+Q_R$ 作根，可把 $R$ 换成 $2R$ 同样成立。

## 外圈的均方代价

取 $r\le R\le r^2$，$D=D_R(x)$，$D'=D_r(x)$。令 $v$ 服从 $\lambda_x^D P_D$，$u$ 服从 $\lambda_x^{D'}P_D$。两者可取成 $u\le v$，$u_{D'}=v_{D'}$，且
$$
            \sum_{e\in D}\Pr\{u_e\ne v_e\}
                                      \le C_\beta\log^2(2R).
                                                                    \tag{11}
$$
事实上先按共同边缘抽 $D'$。给定后，在余下边上用[有序耦合](cable.md#整张表的耦合)，密度比关于 $v$ 递增，参考律格条件及单边双侧质量在固定 $D'$ 后均保留。这些条件也可先在包含 $D$ 的有限大盒说明，再在 $D$ 上取极限，因混合图有限边缘相对于先验的密度逐点收敛。故每条边不等概率至多为 $C(\mathbb E v_e-\mathbb E u_e)$。又 $\lambda_x^{D'}$ 递增，故 $\mathbb E u_e\ge \mathbb E_P u_e$，后者表示真空均值。对 $v$ 用[单源逐边均值 (7)](cable.md#逐边均值的费用)及[温度预算 (3)](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)，即得 (11)。

均方增量有精确表达
$$
        \|\lambda_x^D-\lambda_x^{D'}\|_{L^2(P)}^2
                         =\mathbb E[\lambda_x^D(v)-\lambda_x^D(u)] .
                                                                    \tag{12}
$$
这就是两种密度及鞅性质。将 $v$ 逐边改回 $u$，若改动 $e=ij$，由[单边式 (4)](envelope.md#热核的单边和割边)除以远端普通点积再取极限，代价至多
$$
            K_e(v)=C(1+\tau_e(v)^{-3/2})
                   \big[G_v^D(x,i)\lambda_j^D(v)
                           +G_v^D(x,j)\lambda_i^D(v)\big].
$$
这里每个因子都取在最大表 $v$。因 $|x-i|,|x-j|\ge r$，对任意固定 $1\le q<\infty$，
$$
               \|K_e(v)\|_q\le r^{-p+o(1)} .                        \tag{13}
$$
确实用 Hölder，密度 $\lambda_x^D$ 和各邻点 $\lambda_i^D$ 的任意固定高矩用 (10)，$\tau_e^{-1}$ 有一致指数尾。混合图点积为完整时间表下点积的条件平均，故用 Jensen、[任意高阶矩包络 (1)](envelope.md#结论)及[普通严格幂](endpoint.md#结论)即可，$R\le r^2$ 使全部小幂损失仍为 $r^{o(1)}$。

把 (13) 用于每条边的改动事件，再对边求和，用 (11) 得
$$
 \begin{aligned}
   \|\lambda_x^D-\lambda_x^{D'}\|_2^2
       &\le r^{-p+o(1)}
                  \sum_{e\in D}\Pr(u_e\ne v_e)^{1-1/q}\\
       &\le r^{-p+6/q+o(1)} .
 \end{aligned}
$$
$q$ 可以任意大，所以右边为 $O_{\beta,\epsilon}(r^{-p+\epsilon})$。在二进半径上对鞅增量的平方和求和，得到一个均值一的极限 $L_x$ 和 (2)。一般整数半径用条件期望投影的单调性即可。任意 $2<k<\infty$ 时，对二进增量用 (10) 的 $2k$ 阶和刚得的二阶作插值，每步的 $k$ 阶范数仍按严格负幂衰减。因此按三角不等式在 $L^k$ 也收敛，给出 (1) 的全部正矩及密度等式。

最后，混合核上的三角乘积给 $\lambda_x^D\ge G_u^D(x,y)\lambda_y^D$。沿共同穷竭，混合点积按[全格辨认](logline.md#全格上的条件角律)趋于完整自由核，两份单源密度则取各自条件鞅极限。这证明 (3)。完整核在任意有限距离严格正，故 $L_x>0$ 的事件不依赖 $x$。由时间律的[平移遍历性](logline.md#固定根的磁化率)及均值一，事件概率等于一，完成 (1)。
