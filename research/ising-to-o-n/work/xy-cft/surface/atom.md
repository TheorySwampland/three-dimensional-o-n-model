# 可见应力使每个整数荷谱底成为本征值

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的一条非高斯共形磁场子列，$1/2<h=\Delta<1$，要求[四磁腿自旋二读数](../stress/diagonal.md#模板和四磁腿量) $B>0$。在[磁词生成的径向 Hilbert 空间](../stress/fusion.md#只假定共形子列时)中，记 $D$ 为径向能量，$L_k$ 为荷 $k$ 的谱底。则
$$
         \boxed{\qquad E_D(\{L_k\})\mathcal H_k\ne0
                                     \quad(k\in\mathbb Z).\qquad}    \tag{1}
$$
不假设径向热迹、低能带紧性、全格距磁极限或任何真高荷格点的标度律。证明将[二、三荷的应力法](stress-gap.md)推到任意荷。此次以[全同四簇](congruent.md)代替原格中间二荷转移。

## 给定两侧的荷

只需考虑正荷，$L_1=h$ 已由磁腿实现。对 $k\ge2$，在 $1/4$ 球内选互异非零点表 $X_k=(x_1,\ldots,x_k)$，记 $X_j$ 为前 $j$ 枚。可对 $j=k-1,k$ 同时要求
$$
        \inf\operatorname{supp}\mu_{[Z(X_j)]}=L_j .
$$
这是[纯荷词和谱带解析性](../convex.md#反射折叠与能量差)对可数个正带宽取交。若已知 $L_{k-1}$ 为本征值，可同时令 $[Z(X_{k-1})]$ 在该本征带投影非零。写
$$
      \xi_{j,r}=[Z(rX_j)],\qquad N_{j,r}=\|\xi_{j,r}\|,\qquad
            \chi_{j,r}=\xi_{j,r}/N_{j,r},\qquad 0<r<1.
$$
于是 $\xi_{j,r}=r^{D-jh}[Z(X_j)]$。按[谱端集中 (4)](stress-gap.md#若没有原子)的同一证明，对任意固定 $c\ge0$ 有
$$
 \begin{gathered}
          \lim_{r\downarrow0}\langle\chi_{j,r},D\chi_{j,r}\rangle=L_j,\\
      e^{cD}\chi_{j,r} \longrightarrow
                   e^{cL_j}
     \frac{E_D(\{L_j\})[Z(X_j)]}{\|E_D(\{L_j\})[Z(X_j)]\|}
       \quad\text{若分母非零}.
 \end{gathered}                                                       \tag{2}
$$
分母为零时，第二行改成弱趋于零。指数权只在 $r$ 充分小时使用。

在下文配对中，内端放右槽磁词，外端放左槽词的单位球反演共轭。若 $[Z(X_k)]$ 在 $L_k$ 无投影，而 $[Z(X_{k-1})]$ 在 $L_{k-1}$ 投影非零，则对任意互异非零点 $z,w$，
$$
 \begin{aligned}
   &\big|\langle\chi_{k,r}, Z(z)\bar Z(w)\chi_{k,r}\rangle
       -\langle\chi_{k-1,r}, Z(z)\bar Z(w)\chi_{k-1,r}\rangle\big|\\
   &\quad\le
       |\langle\chi_{k,r}, Z(z)\chi_{k-1,r}\rangle|\,
       |\langle\chi_{k-1,r},\bar Z(w)\chi_{k,r}\rangle|
                         \longrightarrow 0.                         \tag{3}
 \end{aligned}
$$
这是[四差荷交换 (5)](stress-gap.md#若没有原子)，共同背景取前 $k-1$ 枚腿和它们的镜像，另加一对取第 $k$ 枚和它的镜像。一切点先固定 $r$ 足够小再过格距极限。右侧每项在两个端态的前后留出固定的径向缓冲后可用[有界的一枚柱磁插入](../stress/radial.md#带缓冲的磁点是有界算子)。移入或移出这段缓冲只需给两端乘各自的 $e^{cD}$，$c$ 可固定。由一边弱零和另一边强收敛得末式。

## 两个反演同时换成平面

固定一点 $z_*$ 在单位球面上，令 $U$ 为以 $z_*$ 为心、半径 $1/8$ 的开球。对 $j=k-1,k$ 将 $\chi_{j,r}$ 和它的反演共轭合成 $U$ 外的一份读数。以关于 $U$ 的反演作内积，所得向量记为 $V_{j,r,U}$。有
$$
                 \limsup_{r\downarrow0}\|V_{j,r,U}\|<\infty .       \tag{4}
$$
说明怎样使四个簇严格全同。记 $I,J$ 分别为关于单位球和 $U$ 的反演。两张球面相交，取交圈上一点为极点，作一次 Möbius 变换 $g$ 将它送到无穷远。于是 $g I g^{-1}, g J g^{-1}$ 都是欧氏平面反射。原来 $0,I0,J0,JI0$ 四中心互异，且均不等于该极点，所以在新图中为四个固定互异的有限点。每个中心恰有 $j$ 条同号腿，各簇通过平面反射或其复合从第一簇得到。

特别地，令 $\mathcal D_g$ 在磁词上包含各腿标量权。由
$\mathcal D_g\Theta_I=\Theta_{g I g^{-1}}\mathcal D_g$ 及 $J$ 的同式，四个簇的权系数全部等于第一簇的权系数，故均一致有界。把 $g$ 在零的正交线性部分及长度因子消去，新表等于 $X_j+O(r)$，宽度是 $c r$，$c>0$ 固定。按[全同四簇 (1)](congruent.md#归一化)，未除 $N_{j,r}^4$ 以前，这个反射平方至多是新表在固定半径小球内反射范数四次方乘常数。该范数至多 $C N_{j,r}$。一方面可以直接将切面换回去，得到原点附近一张固定小球上的范数，再用同心球包含及固定倍数比较。另一方面也可直接用该文[局部形状扰动](congruent.md#单簇的球与平面)的 $O(r^{L_j+1})$ 误差。故 (4) 成立。

## 伸缩通量的矛盾

取有限多个上述 $U$，以各自半径减半的小球覆盖单位球面，故能覆盖单位球面的某个固定薄环带。用 (3)、(4)，先取固定宽度的[六对磁点模板](../stress/diagonal.md#模板和四磁腿量)，再在各 $U$ 内用其强收敛，得
$$
           \langle\chi_{k,r}, T_{ab}(z)\chi_{k,r}\rangle
        -\langle\chi_{k-1,r}, T_{ab}(z)\chi_{k-1,r}\rangle
                         \longrightarrow0                           \tag{5}
$$
于薄环带上，且有一致有界上盖。这里 $T$ 是 $B>0$ 时经 Ward 归一的应力。模板的每对内积是两种荷号的 $Z(z')\bar Z(w')$ 的线性组合，故 (3) 适用。传递步骤同[伸缩通量 (8)–(9)](stress-gap.md#把伸缩通量传给两层状态)。

取径向截断 $\psi$，在薄环带内由一变到零，对速度 $\psi(|z|)z$ 使用[单应力 Ward (8)](../stress/diagonal.md#非零性与-ward)。对每个固定充分小的 $r$ 得
$$
       \int \frac{\psi'(|z|)}{|z|}\sum_{a,b} z_a z_b
                    \langle\chi_{j,r},T_{ab}(z)\chi_{j,r}\rangle\,dz
                          =\langle\chi_{j,r},D\chi_{j,r}\rangle .
$$
右端只微分内侧各磁点，归一常数不动。相减并送 $r$ 趋零，由 (2)、(5) 得 $L_k=L_{k-1}$。这与[荷凸性](../convex.md)所给 $L_k-L_{k-1}\ge h>0$ 矛盾。

从荷一开始逐个应用，得 (1)。还得到相邻底层的非零磁矩。对同一张所选表，令 $u_j$ 为 (2) 右端去掉 $e^{cL_j}$ 的归一投影。必存在 $z$ 使
$$
                     \langle u_k,Z(z)u_{k-1}\rangle\ne0 .
$$
否则 (3) 的消失仍由两端强收敛得到，后续矛盾相同。可令 $|z|=1$，因为伸缩在两端都是纯标量。上述论证不要求在简并底层中预选特定的一维表示。

本页只得到谱底有原子，未对一般 $k$ 排除同荷连续谱从上方累积到该原子。若另有严格凸性，则由[次低能量界 (3)](determinant.md#谱底与第二个能量)得到单重性和正谱隙。
