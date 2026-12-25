# XY 薄层上任意 Hölder 角表的幂次代价

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。取[正场折叠的式 (2)](stiffness.md#结论)中无条件的 $\sigma=3\delta^2/(4-\delta)>0$，故自由侧壁双硬端曲率 $\mathcal T_r\le C r^{1-\sigma}$。本页直接在端点上分距离计数，得到[缓变角表](surface-gauge.md)的幂次版本。只要求所读点之间的角差，不需要在三维内给定延拓。

## 测试

令 $A$ 是 $n$ 点最近邻连通集，$1\ll R\le n/8$，$A_l$ 是最大范数的 $l$ 邻域。取距离 $j\in[R,2R]$ 的截层 $S=A_j\setminus A_{j-1}$，允许任选子集。保留 $S$ 周围宽 $w$ 的原格带，$8\le w\le R$。读该层自旋的密度 $p$。外侧可以删边成自由图，也可固定任意外角，或按任意权重混合。还可以把未删区域中部分或全部距离 $S$ 至少 $w$ 的点一起固定。只要没有绕过保留带的额外作用即可。对角表 $f:S\to\mathbb R$，记
$$
   \omega_f(l)=\sup\{|f_x-f_y|:x,y\in S,\ |x-y|_\infty\le l\},
                      \qquad a_f=\sup_{x\in S}|f_x|.
$$
则有
$$
  \boxed{\quad
    -\frac{d^2}{dt^2}\log p(s+t f)
      \le C nR\left[
         w^{-1-\sigma}a_f^2+
         \sum_{1\le l\le w,\ l\text{ 二进}}
                      l^{-1-\sigma}\omega_f(2l)^2\right].
    \quad}                                                          \tag{1}
$$
终端密度只用相对于角 Haar 概率的自然连续版本。若 $\omega_f(l)\le a(l/w)^\gamma$，$a_f\le a$，$\gamma>(1+\sigma)/2$，则右边至多
$$
                             C_\gamma a^2 nR w^{-1-\sigma}.          \tag{2}
$$
因此 $w\asymp R$ 时容许表值和相应 Hölder 常数同为 $o(R^{\sigma/2})$。照[各阶对数矩 (2)](surface-gauge.md#由下曲率到所有阶数)，对 $\log|\mathcal F|=o(n)$ 的任意有限族，可在看过样本后选择角表。这里仍须为实表的差值，不能将模 $2\pi$ 的距离直接代替。

## 曲率写成端点图

可先截在 $S$ 的 $w-1$ 邻域外，固定最外一层，保留原先的自由删边情形。内外区域无须连通。以 $T$ 表示全部已固定点，包含 $S$，$T\setminus S$ 上速度取零。由[任意角的 Hessian 比较](../../../ising-to-o-n/work/ising-ii/chirality.md#边相位的导数)，(1) 的左边至多为 $T$ 上自旋全钉到零角时的负二阶导。若不同外部条件混合，用对数密度二阶导保留额外的非负方差即可。

在全钉到零的图上，这个二次型恰为
$$
                        \sum_{\{i,j\}\subset T} c_{ij}(f_i-f_j)^2,
                          \qquad c_{ij}\ge0.                        \tag{3}
$$
直接边给出自身的边强，其余部分是两组外接场腿强度乘内部横向核再求和，见[标签公式 (3)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)。特别对 $B,D\subseteq T$ 不交，$\sum_{i\in B,j\in D}c_{ij}$ 不超过只保留这两组钉点、去掉其它端点作用后的总曲率。这里可先把钉点视为已移除的顶点，删掉相应外场，横向核不减，再补上其它顶点及其铁磁键，用两端比较。实际两端之间的直接边始终按自身强度单计。

若 $B$ 在边长 $l/32$ 的小方块中，$D$ 的每个点距 $B$ 至少 $l$，$l\le w$，则
$$
                       \sum_{i\in B,j\in D}c_{ij}\le C l^{1-\sigma}.
                                                                    \tag{4}
$$
小的 $l$ 用有界点数与度数。大的 $l$ 取小块中一点为中心，先把半径 $r=\lfloor l/8\rfloor$ 的满盒与半径 $4r$ 的盒外分别并为两端。中间的原格边可在原自由图上补齐。由[两端环带 (3)](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)上界为 $6\mathcal T_r$。其它端点的位置若在中间已由上一段移除其作用，允许补成普通格点。

## 按距离数块

任意 $l\le R$ 时，$S$ 可用至多 $C nR/l^2$ 个边长 $l/32$ 的小块覆盖。确实 $|A_{3R}|\le C nR^2$，且 $|A_{j+l}\setminus A_{j-l-1}|\le C nRl$。后一式对 $l\le R/4$ 用[沿坐标逐次扩大](surface-gauge.md#曲率估计)的 $|A_{t+m}|\le(1+2m/(2t+1))^3 |A_t|$，其它 $l$ 直接用体积界。取格网上碰到 $S$ 的小块即可。

现在用 $l=w$ 处理 (3) 中距离至少 $w$ 的配对。其总权至多 $C nR w^{-1-\sigma}$。对较近的配对用二进 $l$ 分入距离在 $[l,2l)$ 的组。两端此时都在 $S$，每组总权至多 $C nR l^{-1-\sigma}$。代入 (3) 就是 (1)，几何求和得 (2)。同一证明允许多张截层，只需将右端乘上层数。

## 可以同时使用幂次多个环带

令
$$
      \kappa=\frac{\sigma}{2+\sigma},\qquad
        m=\lfloor R^\kappa\rfloor,\qquad w\asymp R/m .
$$
用[任意边界异常的环带](layer.md#寻找壳层)，设 $d=d(R)\ge a n$ 且 $d(2R)\le4d$。现在将分带数取成 $m$。每个环带中的缓冲厚度可取为固定小正数乘 $w$。其任一端到另一端的齐向角曲率满足
$$
                    K\le C nR w^{-1-\sigma}\le C n/m.               \tag{5}
$$
只需选一张完整端截层接场腿。如果一端是整带，则可将其钉成同一角，只保留两张外露截层的外向作用，内部其它点不再影响相对角。对 (3) 中全部穿通两端的配对按 $l\asymp w$ 用 (4) 和覆盖数即可。

因此[各自由环带的联合上界 (2)](layer.md#两个参考律)中的对数误差至多 $C n$，单条带的投影上界 (3) 中的对数误差至多 $C n/m$。把联合上界用于 $\eta$ 的相对熵链式，得至少半数分带的核心 $U$ 满足
$$
        D(\eta_U\Vert\rho_U)+\sup_Y D(\eta_{Y_U}\Vert\pi_{Y_U})
                          \le C_a d/m.                              \tag{6}
$$
如需同时控制 $d$ 在该带的增量，可增大常数后保留至少一半。此处 $\rho$ 是该带的自由图，$Y$ 为任一单位轴。对这批带，沿用[只记贯穿簇](inside.md#取带和标号)中的 $T=(W,z)$ 及其符号数 $k$，由[穿通计数 (1)](crossing.md#在选中环带上的数目)和 (5) 有
$$
      \mathbb E_\eta k\le C_a d R^{-\kappa},\qquad
      \mathbb E_\eta \ell_F=d_-+O_a(d R^{-\kappa}).                 \tag{7}
$$
其中 $d_-$ 读所取带的内层半径，未将它换成 $d$。第二式用[内侧损失 (4)](inside.md#两侧配分)的证明，每个原对数误差都由固定张数的 (5) 控制。特别是任何形如 $C k\log^b R$ 的附加误差在平均后均为 $o(d)$，允许固定 $b$ 任意大。若要用[反向矩判据](layer.md#反向矩的充分判据)，只需取某列 $q_R\gg R^{-\kappa}$ 并有 $\log\int(d\rho_U/d\pi_U)^{q_R}d\rho_U=o(n q_R)$。
