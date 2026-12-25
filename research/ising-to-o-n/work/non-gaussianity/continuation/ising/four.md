# 四流单泡的迁移、钉住一点的误差与固定总流反例

**研究推导，待复核。** 以下均为有限图，单点先验为单位球面均匀概率，零外场，边作用为 $J_e s_i\cdot s_j$，$0\le J_e<\infty$。除反例另作说明外取固定整数 $N\ge3$。取
$$
 X_i=\sqrt N\,s_i^1,\quad G_{ij}=\langle X_iX_j\rangle=\langle s_i\cdot s_j\rangle,\quad
 J(a,b,c,d)=-\tfrac12\kappa_4(X_a,X_b,X_c,X_d),\quad c_N=\frac3{N+2}.
$$
$J$ 的四个槽按多线性延拓，允许点重合。本文的 $J(f,f,f,f)$ 等于[树上单泡](../../../sector/tree.md)的 $c_N J_N(f)$。该文对树已有同窗带号权结论。本页给出任意图上的带误差四腿下界、不依赖耦合强度的三端口拼接定理，以及三种迁移障碍。

## 两条 Ising 证明在何处相遇

[Ising I 的有限图定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean#L201)和 Tzu Chen Huang 名下的 [Hexagon 2612.01421v1](https://hexagonmath.org/2612.01421v1) [原文 §§2–4](https://hexagonmath.org/pdf/2612.01421v1#page=4) 都给出以下估计。后者为预印本，本文只用其有限图部分。设 $f_i,w$ 均非负，
$$
 g_i(z)=(G f_i)_z,\qquad H_{ij}(z,t)=g_i(z)g_j(t)+g_i(t)g_j(z).
$$
则 Ising 有
$$
 \left(\sum_z w_z\prod_{i=1}^4g_i(z)\right)^2
 \le C J(f_1,f_2,f_3,f_4)
 \sum_{z,t}w_z w_tG_{zt}^2\sum_{ij|kl}H_{ij}(z,t)H_{kl}(z,t).
 \tag{1}
$$
和取三种配对。前者给 $C=3/2$，Huang (15) 给 $C=(1+1/\sqrt3)/3$。

* [Ising I 第三至五步](../../../ising-i/transfer.md#四点证明)由一侧单流对另一侧双流的命中付费，探索后在三个搭档中保护至少两个。两边的访问数仍读完整双流分量。
* Huang 在四个副本的边总重数固定时，令 $L$ 为四端全在第一色的分配数，$R_\pi$ 为配对 $\pi$ 的两对分放第一、二色的分配数。令 $T=(\sum R_\pi-L)/2$。Ising 切换使 $T$ 成为一、二色并图中四端同分量的质量。命题 3.1 另将两份这样的分配用带符号的 Walsh 变换相乘，给 $L^2\le\sum R_\pi^2$。于是对任意两种配对有 $R_i R_j\le T(R_i+R_j)$。引理 4.1 用三种配对同时作 Cauchy–Schwarz，借上述平方界控制 $\sum T/R_\pi$。求和后仍用完整双流分量的两访上界 (10)。其命题 3.2 则用两种配对传输两枚不必相同的观测点。

球面自旋可以在求和后恢复其中部分结论。固定总流的平方界、并图计费和条件符号的泡图则要分别处理。

## 任意有限图上的四腿估计

给定 $x$，记
$$
 p_i=G_{ix},\quad \rho_{ij}=G_{ij}-p_i p_j,\quad
 P_x=p_a p_b p_c p_d .
$$
[单点钉扎的式 (2)](../../../dimer-hit/pin.md#单点条件均值和剩余项)给 $\rho_{ij}\ge0$。有
$$
 \boxed{\quad
 J(a,b,c,d)\ \ge\ c_N P_x
    -\frac{N^2}{2(N-2)}\sum_{i\in\{a,b\},\ j\in\{c,d\}}\rho_{ij}.
 \quad} \tag{2}
$$
和按标签计，可任意指定分组。若给定 $s_x$ 后两组条件独立，记
$P=\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\}$，则
$$
       P=P_x,\qquad c_N P\le J(a,b,c,d)\le P .
 \tag{3}
$$
例如，删 $x$ 后没有分量同时包含两组中未被删除的标签即可。特别是任意图、任意三点
$$
           c_N G_{ax}G_{bx}\le J(a,b,x,x)\le G_{ax}G_{bx}.
 \tag{4}
$$
(4) 的输入也见[接点收缩](../../../large-charge/blockbubble.md#交叉亏损的一次计费)。这里的条件独立不要求各组内部为树。

### 分解

固定 $s_x=u$，取单位向量 $Z\perp u$，令
$K_{ij}=\mathbb E[(Z\cdot s_i)(Z\cdot s_j)\mid s_x=u]$。它与所取方向无关。由稳定子群对称性，
$$
 \mathbb E[s_i s_j^{\mathsf T}\mid s_x=u]=K_{ij}I+q_{ij}uu^{\mathsf T},
 \quad q_{ij}=G_{ij}-N K_{ij},\qquad
 \mathbb E[s_i\mid s_x=u]=p_i u .
$$
有 $0\le q_{ij}\le p_i p_j$ 及 $(N-2)K_{ij}\le\rho_{ij}\le N K_{ij}$。确实，
$q_{ij}=N(N+2)\langle s_i^1 s_j^2 s_x^1 s_x^2\rangle\ge0$，最后用实坐标展开中各非零矩是偶幂矩。另两界正是钉扎后的纵向协方差绝对值不超过 $K_{ij}$。含钉点的式子直接代入。于是
$$
 \mathbb E[X_iX_j\mid s_x]=G_{ij}+q_{ij}(X_x^2-1).
$$
用 $\operatorname{Var}X_x^2=2(N-1)/(N+2)$ 得精确等式
$$
 \begin{aligned}
 J(a,b,c,d)
 &=\tfrac12(G_{ac}G_{bd}+G_{ad}G_{bc})
       -\tfrac{N-1}{N+2} q_{ab}q_{cd}\\
 &\hspace{1em}-\tfrac12\mathbb E\operatorname{Cov}(X_aX_b,X_cX_d\mid s_x).
 \end{aligned}\tag{5}
$$
条件独立时末项为零，跨组二点都等于 $p_i p_j$，从而得 (3)。一般情形只需控制末项。

### 两枚仿射权的四种用法

给定 $u$，在条件律下写 $Y_i=n\cdot s_i$，$n$ 为任意固定单位向量。选 $Z$ 与 $n,u$ 同时垂直。下文 $E$ 只对此条件律取平均。关键估计为
$$
 \left|\operatorname{Cov}(Y_aY_b,Y_cY_d)\right|
 \ \le\ K_{ac}+K_{ad}+K_{bc}+K_{bd}.                     \tag{6}
$$
令 $i,j$ 是分属两组的各一枚标签，$k,l$ 是余下两枚。置
$$
 L=(1+rY_k)(1+tY_l),\qquad
 B_{ij}(r,t)=E[L]E[LY_iY_j]-E[LY_i]E[LY_j].
$$
当 $r,t\in[-1,1]$ 时，
$$
 |B_{ij}(r,t)|\le E[L]E[L(Z\cdot s_i)(Z\cdot s_j)].
$$
这里用到仿射权下的协方差支配。若 $N\ge4$，在包含 $u,n$ 的 $N-2$ 维空间内，各点附加因子是非负仿射函数的乘积，满足[余维二定理 (6)](../../../ising-ii/lorentz.md#任意分量数的协方差支配)。若 $N=3$，直接用[实平面场的单点权 (7)](../../../dimer-hit/cubic/planar-qubit.md#允许不同的平面耦合和单点权)。钉点本身的因子为常数，零常数时两侧均为零。$i,j$ 中有钉点时同样直接成立。最后一个期望非负，这也可条件于正交投影，用 $Z$ 方向的零场 Ising 符号证明。

$B_{ij}$ 对每个变量至多二次。用独立公平符号 $r,t$ 得
$$
 R_{ij}=[rt]B_{ij}=\mathbb E_{r,t}\,rt B_{ij}(r,t),\qquad
 |R_{ij}|\le4 K_{ij},
$$
因为 $E[L]\le4$，另一因子的符号平均为 $K_{ij}$。把 $E[Y_aY_b\cdots]$ 简记为 $m_{ab\cdots}$，则
$$
 R_{ij}=m_{ijkl}+m_k m_{ijl}+m_l m_{ijk}+m_{kl}m_{ij}
       -m_i m_{jkl}-m_j m_{ikl}-m_{ik}m_{jl}-m_{il}m_{jk}.
$$
四个跨组选择求和，三点项和交叉配对全部相消，余下
$4(m_{abcd}-m_{ab}m_{cd})$。这就证明了 (6)。在 (5) 中取 $n$ 为第一坐标方向，恢复 $N^2$ 并用 $K\le\rho/(N-2)$ 得 (2)。

## 每块至多三个端口的图

取任意有限个连通的铁磁球面图块。每块指定至多三个顶点作端口，只允许沿端口粘合。不同块的内部互不相交，端口与块的关联二部图为树。观测及测试支撑限于端口。特别允许整图由边和三角形沿单点逐次粘合，此时可观测全部顶点。没有关于内部图的大小、耦合、谱或端口相关上界的假设。

**结论。** (3) 对全部四端成立。(1) 取 $C=(1+1/\sqrt3)/(3c_N)$ 成立。Huang (13) 的两点观测估计也成立，右侧乘 $1/c_N$ 即可。若只引用已验收的 Ising I 有限图定理，(1) 取 $C=3/(2c_N)$ 即可。另有同窗带号权结论，对 $f\ge0$、任意实 $h$，
$$
  \left(\sum_z h_z (Gf)_z^2\right)^2
    \le \frac{9}{5c_N} J(f,f,f,f)\sum_{z,t}h_z h_t G_{zt}^2 .
 \tag{7}
$$
和[有限分量的单点拼接](../../../large-charge/blockbubble.md)比较，(7) 只许在少量端口读数，常数对端口间趋于锁定也一致。四个不同的非负窗由 (1) 处理。

**证明。** 先取正耦合连通情形。固定单点自旋，挂在该点的整块积分与其方向无关。故各块的边缘为本块的自由律，跨块二点沿途经过的端口处相乘。用一棵辅助 Ising 树实现全部端口的 $G$。两端口块用一条相关等于 $G_{12}$ 的边。三端口块以一个新点为星心，三条边的相关依次取
$$
       r_i=\sqrt{G_{ij}G_{ik}/G_{jk}},\quad \{i,j,k\}=\{1,2,3\}.
$$
由单点钉扎 $0<r_i\le1$，且 $r_i r_j=G_{ij}$。一端口的挂块可删。每条 Ising 边强取相关的反双曲正切，等于一的相关用极限。因二部图为树，辅助图仍为树。零场 Ising 树二点沿路相乘，与原图在所有端口严格相同。

在辅助树给四端分别添一条标号叶边，仅用来判断拓扑。四叶最小子树抑制度二顶点后，或有一个四价顶点，或有两个三价顶点。前者必是原端口，后者之间的闭路径也必有原端口，因为两个辅助星心不能直接相邻。选这个端口 $x$，删去它可以把四枚标签分为两侧各二枚，各分支不被拆开，在 $x$ 的原标签可任意分配。辅助树的分离也是原图的分离，故 (3) 成立。

Ising 树的 $J_{\rm I}=P$，因为给定 $x$ 两侧条件独立，成对自旋乘积的条件均值与 $\sigma_x$ 无关。因而对非负四窗
$$
        c_N J_{\rm I}\le J\le J_{\rm I}.
$$
立即得到 (1)。为写清另一项的传递，Huang (13) 在这里读作
$$
 \begin{aligned}
 &\left[\sum_{u,v} b_{uv}g_1(u)g_4(v)J(f_2,u,f_3,v)\right]^2\\
 &\qquad\le \frac{J(f_1,f_2,f_3,f_4)}{c_N}
 \sum_{\pi=12|34,13|24}\sum_{u,v,w,z} b_{uv}b_{wz}
 G_{uw}G_{vz} H_{ij}(u,w)H_{kl}(v,z),
 \end{aligned}
$$
其中 $\pi=ij|kl$ 的第一对含标签一，$b\ge0$。左侧括号逐项用 $J_{\rm I}$ 放大，右侧总亏损用 $J/c_N$ 放大。最后在辅助树上用[树上同窗式 (2)](../../../sector/tree.md#定理)的 $N=1$ 情形，隐藏点权取零，就得到 (7)。若有零耦合，用连续性取极限。证明完毕。

## 第一类障碍，固定总流的平方不等式

对带标号的边副本总图 $M$，取每个顶点四份独立球面先验 $s_{v,r}$。把 Ising 分配数直接换成下列 Taylor 系数
$$
 \int\prod_{uv\in M}
       \left(\sum_{r=1}^4s_{u,r}\cdot s_{v,r}\right)
       \prod_{i=1}^4 (\sqrt N\,s_{a_i,r_i}^1)\,d\mu .
$$
$L$ 对应全部 $r_i=1$，$R_{ij|kl}$ 对应前一对为一、后一对为二。展开后每个分配的权非负。按边重数乘通常的阶乘倒数和耦合幂求和、除以配分函数四次方，分别给四点矩和各配对积。因而 $T=(\sum R_\pi-L)/2$ 在求和后给 $J$，尚未把 $T$ 认作任何连接事件。

令 $v_0,\dots,v_m$ 为链，链的每条边有两个标号副本。给 $v_0$ 接两个单边叶 $a_1,a_2$，给 $v_m$ 接两个单边叶 $a_3,a_4$。置
$$
 \lambda_0=\frac4N,\qquad \lambda_2=\frac{2}{N(N+2)},\qquad
 \lambda_c=\frac2{N^2},\qquad d=\frac{N-1}{N+2}.
$$
直接算得
$$
 \boxed{\quad
 N^4 L=\lambda_0^m+2d\lambda_2^m,\quad
 N^4 R_{12|34}=\lambda_0^m,\quad
 N^4 R_{13|24}=N^4 R_{14|23}=\lambda_c^m .
 \quad} \tag{8}
$$
每个叶积分把标记传到邻点并乘 $1/N$。链传递算子的核为 $(\sum_r s_r\cdot t_r)^2$。写 $A=\sqrt N s_1^1,\ B=\sqrt N s_2^1$，函数 $1,A^2-1,AB$ 依次是本征函数，对应上述三个本征值。常数项来自四次独立的二阶矩。第二项只有第一份副本的平方存活，用
$\int (s\cdot t)^2 N(t^1)^2\,dt=(1+2(s^1)^2)/(N+2)$ 再减 $1/N$。第三项只剩两种交叉次序。三函数范数平方分别为 $1,2d,1$，端点插入 $A^2,A^2$ 或 $A^2,B^2$ 或 $AB,AB$，即得 (8)。

$m=0$ 时 $L/R_\pi=3N/(N+2)$，对 $N\ge3$ 已经大于 $\sqrt3$。任意固定 $N\ge2$ 还有
$$
 \frac{L^2-R_{12|34}^2}{R_{13|24}^2+R_{14|23}^2}
 \ge 2d\left(\frac{2N^2}{N+2}\right)^m\longrightarrow\infty .
$$
故即使只在两份小配对平方前放任意依赖 $N$ 的常数也不够。这没有排除对 $L^2$ 整体付常数，更没有否定用较弱的调和平均计费。实际上此例 $T/R_{13|24}=1-d(N/(N+2))^m\ge c_N$，上节已证明求和后的 (1) 在这些树上成立。

## 第二类障碍，求和后读全部占边分量

仍取上面的树，每条真实边都用同一耦合 $t>0$，这次求和全部边重数。对一份球面副本，Taylor 展开每条边，按积分非负权取重数，正重数视为占边。令
$$
 Z(t)=\int e^{t e_1\cdot s}\,ds,\quad g=Z'(t)/Z(t),\quad p=1-Z(t)^{-2}.
$$
真空树上边重数独立，各边空的概率为 $1/Z(t)$。逐叶积分即可证明，每条边的幂在给定父自旋后积分与其方向无关。只在左端叶放 $a_1,a_2$ 两枚同轴源时，整条中间链仍有这一真空重数律。右端情形同理。于是两独立副本并图中链全通的概率为 $p^m$。且
$$
 (Z^2-(Z')^2)'=2 Z'(Z-Z'')>0
 \quad\Longrightarrow\quad p>g^2\qquad(N\ge2),
$$
因为均匀球面第一坐标的模几乎必然小于一，零点处 $Z^2-(Z')^2=1$。

* 有源 $a_1a_2$ 加真空时，左端两叶边都占用。源分量访问 $v_m$ 的未归一质量为 $g^2p^m$，Ising 单访式所需的是 $G_{a_1v_m}G_{a_2v_m}=g^2 g^{2m}$。取双访位置 $v_0,v_m$，Huang (10) 舍去负项后的右侧也只有 $2g^2 g^{2m}$。
* 两份各带一对源时，四端同分量的质量为 $g^4p^m$，而 (3) 给 $J\le g^4 g^{2m}$。并图连接不能作为代价，即使容许任意固定倍数。

这些都是有界度、统一耦合的最近邻立方格子图。这里的失败与[单配对完整相交](../../../loop/obstruction.md)不同。后者假设单访正确，这里的并图连单访也算得过大。

## 第三类障碍，条件符号的泡图

给定 $r_i=|X_i|$，第一轴符号是耦合 $J_{ij}r_i r_j/N$ 的零场 Ising，因余轴的积分不读符号。记
$$
 K^{r}_{ij}=E[X_iX_j\mid r],\quad m^r=K^r f,\quad V^r=f^{\mathsf T}K^r f,
 \quad J^r=-\tfrac12\kappa_4(X_f\mid r).
$$
这里 $K^r$ 与上文钉住一点后的 $K$ 不同。取 $f,h\ge0$，条件 Ising 的 (1) 令四窗都为 $r f$，权为 $h_z r_z^4/(m^r_z)^2$，零分母取零。由于符号二点为 $K^r_{zt}/(r_z r_t)$，代入可得
$$
    \left(\sum_z h_z(m^r_z)^2\right)^2
      \le 12 C J^r\sum_{z,t} h_z h_t (K^r_{zt})^2 .
$$
先开方再对 $r$ 作 Cauchy–Schwarz。利用[条件方差校正](../../zeroedge/color.md)同样的恒等式，得到任意图的估计
$$
 \boxed{\quad
 \left(\sum_z h_z\,\mathbb E[(m^r_z)^2]\right)^2
 \le 12 C \left[J(f,f,f,f)+\tfrac32\operatorname{Var}V^r\right]
            \sum_{z,t}h_z h_t\,\mathbb E[(K^r_{zt})^2].
 \quad}\tag{9}
$$
左侧下界为 $(\sum h_z (Gf)_z^2)^2$。此处自适应取权先消去了右侧的随机外腿。这里 $C$ 可直接使用 Ising I 的 $3/2$。

**泡图不能一致换成普通平方。** 任意固定 $N\ge2$，存在统一耦合的有限二叉树序列及叶指标权 $h$，使
$$
     \frac{\sum h_i h_j\,\mathbb E[(K^r_{ij})^2]}
          {\sum h_i h_j G_{ij}^2}
$$
至少指数增长于树高。证明如下。先固定任意 $t>0$ 作统一边强，令长为 $\ell$ 的唯一路为 $0,\ldots,\ell$。自由树上该路边缘是自由链，而且
$$
 K^r_{0\ell}=r_0 r_\ell
       \prod_{j=1}^{\ell}\tanh(t r_{j-1} r_j/N),\qquad
 G_{0\ell}=g^\ell.
$$
第一式由条件 Ising 树直接得到，只读路上幅度。在链的边缘律中，给定两端和除奇数内点外的全部自旋。各奇数内点独立，邻居为 $s,s'$ 时其自旋 $\sigma$ 的律正比于 $e^{t(s+s')\cdot\sigma}d\sigma$。涉及这一点的两因子乘积除以两邻居幅度 $a b$ 后为
$$
 U=\frac{\tanh(t a R/N)}a\,\frac{\tanh(t b R/N)}b,\qquad
 R=\sqrt N\,|\sigma^1|.
$$
当 $a$ 或 $b$ 为零取连续延拓。$U$ 是 $R$ 的严格递增函数。因此在所有邻居选择下均有 $E U^2>(E U)^2>0$。两邻居的方向在紧空间内变化，两个矩连续，故比值至少为 $1+\epsilon(N,t)>1$。独立相乘并用 Jensen 得
$$
        \mathbb E[(K^r_{0\ell})^2]
        \ \ge\ (1+\epsilon)^{\lfloor\ell/2\rfloor}g^{2\ell}.
$$
零邻居幅度的原乘积为零，不影响不等式。

选 $t$ 使 $2g^4=1$，因为 $g$ 从零连续严格增至一。高 $m$ 的满二叉树上，每个叶到距离 $2k$ 的其它叶有 $2^{k-1}$ 个。分母除以叶数恰为 $1+m/2$。分子除以叶数，只读 $k=m$ 就至少为 $(1+\epsilon)^m/2$。这也说明单独放大泡图的证明方式会在 (7) 本身成立的图上失败。反例不排除把 (9) 左侧的同步放大也利用起来。

## 余下的准确问题

对同一非负 $f$，令 $J_f=J(f,f,f,f)$。一般图的同窗 (1) 与下面的受限二次不等式等价，常数允许依赖 $N$，
$$
 \boxed{\quad
 \left(\sum_x h_x J(f,f,x,x)\right)^2
 \ \lesssim_N\ J_f\sum_{x,y}h_x h_y J(x,x,y,y),
     \qquad f,h\ge0 .
 \quad} \tag{10}
$$
由 (4)，左侧各读数在 $c_N(Gf)_x^2$ 与 $(Gf)_x^2$ 之间，右侧核在 $c_N G_{xy}^2$ 与 $G_{xy}^2$ 之间。由[四点刚性](../../../dimer-hit/rigidity.md#有限图上的双重支配)有 $J_f\ge0$。在 (1) 取 $w_x=h_x/(Gf)_x^2$ 或反向代换，零分母行可删，便得等价性。只涉及非负对角探针，无须所有二次型上的半正定性。

常数一的判别式已经不成立。两点单边用 $f=h=(1,1)$，记 $g=G_{12}$、$q=J(1,1,2,2)$。直接用 $J(1,1,1,2)=c_N g$，则 (10) 右侧取常数一减左侧为
$$
          4\,[2q(c_N+q)-4c_N^2 g^2].
$$
单边强度 $t\downarrow0$ 时 $g=t/N+O(t^3)$，钉住一端后另一端二次无迹系数为 $t^2/[N(N+2)]+O(t^4)$，将 $e^{t s^1}$ 展到二次并用均匀球面二、四阶矩即得。由 (5)，
$q/g^2\to(5N+4)/(N+2)^2<2c_N$，因此上述差严格负。允许固定常数时此例不构成反例。

在[偶周期磁化率端点与场的单位](../README.md#阈值态与单位)下，若某列 $R$ 上有 (10) 及 $\sum_{Q_{2R}}G^2\lesssim(\sum_{Q_R}G)^2/R^3$，则取 $h$ 为 $Q_R$ 的指标，取一枚光滑非负体窗 $f_R$ 在 $Q_{2R}$ 上为一、支撑于 $Q_{3R}$、至多为一。此处 $G$ 仍用点积归一。左侧至少为 $c_N^2 |Q_R|^2(\sum_{Q_R}G)^4$，右侧的双和至多为 $|Q_R|\sum_{Q_{2R}}G^2$，故 $J_{f_R}\gtrsim(R^3\sum_{Q_R}G)^2$。这就给出所需量级的同窗亏损。没有用到自发磁化起点与该端点相同。

三维整格缺少上述割点。远隔四腿的 $\rho_{ij}$ 在 (2) 中只出现一次，不能靠普通二点衰减把它压到四腿乘积量级。(9) 还含条件方差与另一张泡图。尚未证明整格上 (10) 与平方泡图可在同一列使用，或不经过这两项直接得到正亏损。
