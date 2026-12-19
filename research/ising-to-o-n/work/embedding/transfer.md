# 三张分隔面与投影符号的二点比值

考虑有限连通图上的铁磁 XY，所有在图中保留的边有严格正有限耦合。取不交支撑上的两个非零场 $u,v\ge0$，令 $h=u+v$。纵向场 $h$ 全沿第一轴时，记

$$
 m_i=\langle\cos\theta_i\rangle_h,\qquad
 T=u^{\mathsf T}K_h v,\qquad
 K_h(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_h .
$$

这也是[两端角的曲率](../lee/phase/angle.md)。本页将 $T$ 的上界归结为**某些幅度样本**上相距较远的两个分隔面之间的二点比值。未证明临界三维上的比值控制。

## 旋转一端

取 $0<t\le1$，令 $c=\sqrt{1-t^2}$。把总场 $h$ 转到方向 $(c,t)$，令 $r_i=|\sin\theta_i|$，所得幅度边缘记为 $\nu_t$。给定 $r$，第二轴符号 $\sigma_i$ 是耦合 $J_{ij}r_i r_j$、场 $t r_i h_i$ 的 Ising。用 $Z_I(w)$ 表示这个耦合、场为 $w$ 的 Ising 配分函数，$r h$ 一类积均为逐点积。写

$$
 d=\frac{Z_I(t r(u-v))}{Z_I(t r(u+v))},\qquad
 M_i=\langle\sigma_i\rangle_{t r h}.
$$

$0<d\le1$ 由 Ising 的正系数展开给出。只反射第二端的第二轴场，不改第一轴的方向和强度。给定幅度，两轴符号独立，所以配分函数的比值恰是 $\mathbb E_{\nu_t}d$。两端方向的内积为 $1-2t^2$。由[两端角实根乘积](../lee/phase/angle.md#相对转角的零点)，有

$$
 \boxed{\quad
 \mathbb E_{\nu_t}d=\frac{F(1-2t^2)}{F(1)}\le e^{-2t^2 T},
 \qquad
 \mathbb E_{\nu_t}(r_i M_i)=t m_i .
 \quad}                                                        \tag{1}
$$

第一式用 $1-2p t^2\le e^{-2pt^2}$ 及有限逼近的 $\sum p\to T$；第二式只用整体旋转。因此在 $T$ 很大、$t$ 很小而 $t^2 T$ 仍很大时，典型条件符号能准确分辨两端是否同号，但每个内点的平均第二轴投影很小。

条件 Ising 的非线性压强交互也有直接下界。写 $a=t r u,b=t r v$，则

$$
 \log\frac{Z_I(a+b)Z_I(0)}{Z_I(a)Z_I(b)}
 \ge \log\frac{2}{1+d}.
$$

这是因为 $\cosh(a\cdot\sigma)$ 和 $\cosh(b\cdot\sigma)$ 的自旋单项式展开系数非负，故可用 Griffiths 第二不等式。由此可对每个幅度应用 [Li、Mei、Xia 的分隔面补偿引理 3.3](https://arxiv.org/abs/2612.27027)。下面采用其线性版本并加入两个可动端点，以保留精确常数。

## 二点势的极大值估计

本节允许 $G$ 是以下两种任一有限连通铁磁图的零场二点核。

* Ising 的 $G_{ij}=\langle\sigma_i\sigma_j\rangle$，下式取 $C_0=1$。
* XY 的 $G_{ij}=\langle\cos(\theta_i-\theta_j)\rangle$，下式取 $C_0=2$。

令 $s,a\ge0$，$P=Gs$。若在 $a$ 的支撑上 $Ga\le P$，则有全图逐点不等式

$$
 \boxed{\quad Ga\le 2C_0 P .\quad}                              \tag{2}
$$

证明只需[单访与双访](../ising-i/trace.md#结论)。具体地，对每对 $j,b$ 有质量 $G_{jb}$ 的随机访问集合，单访 $i$ 的质量 $G_{ji}G_{ib}$，双访 $i,k$ 的质量至多 $C_0 G_{ik}(G_{ji}G_{kb}+G_{jk}G_{ib})$。XY 用该页的开迹。Ising 用两源流加真空流的总图分量，见[访问切换与删簇](../ising-i/transfer.md#双向检验)。后者的常数一也可如下核实。对 $i\ne k$，在 $i$ 做单访切换，再披露双真空中 $k$ 的分量，记 $G'$ 为删去该分量后的二点核，碰到已删顶点时记零。单访 $i$ 但避开 $k$ 的质量为 $\mathbb E[G'_{ji}G'_{ib}]$。由单调性 $0\le G'\le G$；且 $G_{ji}-\mathbb E G'_{ji}=G_{jk}G_{ki}$ 是 $j,i$ 两源的单访 $k$ 质量。因此从 $G_{ji}G_{ib}$ 减去上述期望、分别放宽两个差项即得常数一。$i=k$ 时直接用单访。

若 $s=0$ 则结论显然。否则固定任意 $j$，按 $s_b$ 混合这些访问测度，再除以 $P_j$。对随机访问集合 $A$ 取

$$
 X=\sum_i\frac{a_i}{P_i}\mathbf1_{\{i\in A\}}.
$$

单访与双访依次给出

$$
 \mathbb E X=\frac{(Ga)_j}{P_j},
 \qquad
 \mathbb E X^2
 \le\frac{2C_0}{P_j}\sum_i\frac{a_i}{P_i}G_{ji}(Ga)_i
 \le 2C_0\mathbb E X .
$$

由 $\mathbb E X^2\ge(\mathbb E X)^2$ 得 (2)。尤其若 $a$ 在某一分隔面上最大化 $2a^{\mathsf T}P-a^{\mathsf T}Ga$，限制 $a\ge0$，则最优条件在其支撑上给出等号，可直接使用 (2)。此处无需逆二点矩阵的非对角符号。

## 三张分隔面的交叉项

回到固定 $r$ 的符号模型。在该 Ising 图上加两个可动符号 $\sigma_g,\sigma_k$，以耦合 $t r_i u_i,t r_i v_i$ 分别连到 $i$。记这个增广零场图的二点矩阵为 $\Gamma$。几乎处处所有 $r_i>0$。令

$$
 G_* = \Gamma_{gk}=\frac{1-d}{1+d},\qquad
 Y=\frac{\sigma_g+\sigma_k}{1+G_*},\qquad
 s=\frac{e_g+e_k}{1+G_*}.
$$

在零场的实 $L^2$ 内积下，$\|Y\|^2=1+d$。按两个端点是否同号分类，可得对原图点 $i$ 有 $\langle\sigma_i,Y\rangle=(\Gamma s)_i=M_i$。

设 $S_1,S_2,S_3$ 是三张互不相交的分隔面，每一张都与 $u,v$ 的支撑不交并各自分隔这两个支撑。对每张面 $S_l$ 取非负、支撑在该面上的最优系数 $a^l$，最大化 $2a^{\mathsf T}\Gamma s-a^{\mathsf T}\Gamma a$。由于二点矩阵严格正定，最优解存在且唯一。写 $B_l=\sum_i a^l_i\sigma_i$。由最优条件及[Ising 分隔面二次不等式](../walsh/finite/separator.md#ising-的二次型)，

$$
 \langle Y,B_l\rangle=\|B_l\|^2
 \ge\frac{2G_*}{(1+G_*)^2}=\frac{1-d^2}2 .
$$

设 $H=\sum_l\|B_l\|^2$。Cauchy–Schwarz 给

$$
 \sum_{l\ne j}(a^l)^{\mathsf T}\Gamma a^j
 =\Big\|\sum_l B_l\Big\|^2-H
 \ge \frac{H^2}{1+d}-H\ge\frac{1-3d}{2}H .
$$

当 $d\le1/6$ 时，$H\ge35/24$，六个有序交叉项中至少有一个不小于 $1/24$。此外，由 (2) 对每张面、每个原图点同时有

$$
 (\Gamma a^l)_i\le2 M_i .                                      \tag{3}
$$

## 不含最优系数的判据

固定原图上的非零权 $b\ge0$，令 $f_i=b_i r_i$，两端点权取零。定义

$$
 Q(r,t)=\max_{l\ne j}\max_{x\in S_l,\ y\in S_j}
 \frac{\Gamma_{xy}}{(\Gamma f)_x(\Gamma f)_y} .
$$

此处 $\Gamma$ 始终包含两个可动端点。由分隔面交叉项及 (3)，$d\le1/6$ 时

$$
 \frac1{24}\le \max_{l\ne j}(a^l)^{\mathsf T}\Gamma a^j
 \le Q\max_{l\ne j}\bigl((a^l)^{\mathsf T}\Gamma f\bigr)
                     \bigl((a^j)^{\mathsf T}\Gamma f\bigr)
 \le 4 Q (f^{\mathsf T}M)^2 .
$$

因此由 (1)，任意 $q>0$ 均有

$$
 \boxed{\quad
 \nu_t(Q\le q)\le 6e^{-2t^2 T}+\sqrt{96q}\,t\,b^{\mathsf T}m .
 \quad}                                                        \tag{4}
$$

这是对幅度平均的估计。它仅使用正场的**一阶**响应和一个正概率事件，不需把期望与随机最优补偿交换。尤其，若对某个 $q$ 及 $p\in(0,1]$ 在 $0<t\le1$ 上都有 $\nu_t(Q\le q)\ge p$，则

$$
 T\le \frac{\log(12/p)}2
      \max\left(1,\frac{384 q(b^{\mathsf T}m)^2}{p^2}\right).
$$

事实上只需在 $t=\min\{1,p/(2\sqrt{96q}\,b^{\mathsf T}m)\}$ 上的概率下界。三维柱体可取三张间距各为柱长固定比例的横截面，$b$ 为中部块的概率权。若二点函数的宏观量级是 $g_R$，所需比值量级为 $q\asymp 1/g_R$；再有 $b^{\mathsf T}m\lesssim\sqrt{g_R}$ 即可闭合。这两项临界估计均未在此证明。一般非均匀图可能有稀疏的高传输路径，所以把随机比值中的每个二点函数替换为各自均值没有依据。

上述 $T$ 一致界与[立方绕数的零原子](../ising-ii/winding.md)、[同号双盖的指数矩判据](cover.md)相联。式 (2) 对 XY 也成立；三张分隔面的下界则仍在条件 Ising 上使用二次分离。

## 正场下延拓比较

这里补充 (2) 的一个确定性用途。仍取有限 XY 图，零场点积核记为 $G$，非负平行场 $w$ 的纵向均值写作 $m(w)$，横向核为 $K_w$。令 $m=m(w)$。把场连到一个自由角顶点 $o$，在扩图上记点积二点为 $G^w$。原图点满足 $G^w_{io}=m_i$，且逐项有

$$
 G\le G^w\le G+mm^{\mathsf T},\qquad
 2K_w\le G^w\le 2K_w+mm^{\mathsf T}.
$$

第一项下界来自 Ginibre。由[荷二与横向核](../lee/phase/flow.md#单边上界)，$G^w-2K_w$ 等于两点和角余弦的均值，逐项位于零和 $mm^{\mathsf T}$ 之间。再用[横向核逐项随场下降](../lee/response.md)，$2K_w\le G$，即得第一项上界。

对非负 $a$ 写 $B=a^{\mathsf T}m$，取 $c\ge0$。应用 (2) 时把 $a$ 在 $o$ 处补零，右侧势取为 $G^w e_o$ 的倍数，得到两个延拓式。

$$
 \begin{array}{ll}
 Ga\le c m\text{ 在 }\operatorname{supp}a
 &\Longrightarrow\quad G^w a\le4(c+B)m\text{ 在全原图},\\[2mm]
 K_w a\le c m\text{ 在 }\operatorname{supp}a
 &\Longrightarrow\quad K_w a\le2(2c+B)m\text{ 在全原图}.
 \end{array}                                                     \tag{5}
$$

例如正源 $a$ 在自身支撑上满足 $m(a)\le m(w)$ 时，即使两组场不可逐点排序，仍有

$$
 m(a)\le 4(1+B)m(w)\quad\text{在全图}.                         \tag{6}
$$

事实上共同转角恒等式 $K_a a=m(a)$ 和上面的核比较给
$Ga\le G^a a\le(2+a^{\mathsf T}m(a))m(a)$。在 $a$ 的支撑上这至多是 $(2+B)m(w)$，再用 (5) 第一行及 $m(a)\le Ga/2$。这里 (6) 尤其适用于以 $B\le1$ 归一化的试探源。

最后，在任意集合 $S$ 上用 $C_H$ 表示
$\sup (a^{\mathsf T}m)^2/(a^{\mathsf T}Ha)$，上确界限于 $S$ 上非负非零 $a$。逐项核比较给出

$$
 C_G\le C_{2K_w}\le\frac{C_G}{1-C_G}\quad (C_G<1).
$$

设 $a$ 最大化 $2a^{\mathsf T}m-a^{\mathsf T}Ga$，仍限制在该正锥上。则 $B=C_G$，在 $S$ 上 $Ga\ge m$，在全图 $Ga\le4(1+C_G)m$。因而小容量时可用一组确定的正源从 $S$ 上方逼近纵向响应，并在全图保留常数倍上界。这里没有从 $S$ 上的下界推出 $S$ 外的下界。

对分隔带中少数异常点的处理，可改用[带内流量](association/corridor.md)的逐样本割条件，从而放宽 (4) 中的最大值要求。

## 在一条真实双流上读出异常点

在[带内流量](association/corridor.md)的记号下，$D_1,\ldots,D_L$ 是互不相交的分隔带，$L\ge3$。记 $A=f^{\mathsf T}M$，$E$ 为所有有跨带配对 $\Gamma_{xy}>q(\Gamma f)_x(\Gamma f)_y$ 的异常端点，$\delta=1/384$。固定每带中的一张分隔面 $S_l$，允许这些面依赖于全部幅度。先抽 $r\sim\nu_t$，再在增广 Ising 图抽一份 $g,k$ 两源流和一份独立真空流，记两者合图中 $g$ 的分量为 $\mathscr A$。有

$$
 \boxed{\quad
 \mathbb E\#\{l:\mathscr A\cap E\cap S_l\ne\varnothing\}
 \ge \frac{(5/7)^3\delta}{2}(L-2)
 \left(1-6e^{-2t^2T}-\sqrt{384q}\,t\,b^{\mathsf T}m\right).
 \quad}                                                       \tag{7}
$$

特别地，每带可以选择使条件击中概率最小的分隔面。这里在同一份双流上读取各次命中，不要求其相互独立。

证明先固定 $r$。由于 Griffiths 不等式 $\Gamma_{ig}\ge G_*\Gamma_{ik}$ 及反向式，两点 $z=g,k$ 都有

$$
 G_*M_i\le\Gamma_{iz}\le M_i .
$$

取某个面的最优 $a=a^l$，及该面的任意集合 $B$。令 $D_B=\sum_{i\in B}a_iM_i$，定义

$$
 X_B=\sum_{i\in B}\frac{a_i}{M_i}\mathbf1_{\{i\in\mathscr A\}} .
$$

由单访和双访，

$$
 \mathbb E_r X_B\ge G_* D_B,\qquad
 \mathbb E_r X_B^2
 \le\frac2{G_*}\sum_{i,j\in B} a_i \Gamma_{ij}a_j
 \le\frac2{G_*}D_B .
$$

最后一步用最优系数正支撑上的等式。由 Cauchy–Schwarz，$\Pr_r(\mathscr A\cap B\ne\varnothing)\ge G_*^3 D_B/2$，也包括 $D_B=0$。

在 $d\le1/6$、$qA^2\le\delta$ 时，$G_*\ge5/7$，且除至多两张面外都有 $D_{E\cap S_l}>\delta$。否则可取三张不满足者，在其任意两个面的交叉项中先求和异常端点。由 (3)，这部分至多 $4\delta$，其余部分至多 $4qA^2$，总和小于 $1/24$，矛盾。将每个面的条件概率相加，再由 (1) 和 Markov 不等式估计上述幅度事件的概率，得 (7)。这一结论把异常集合的几何要求补成一个概率要求，未把条件 Ising 双流等同于 XY 的两套角流。
