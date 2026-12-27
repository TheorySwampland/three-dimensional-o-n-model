# 任意固定多处钉向后的角积分和空轴观测

**研究推导，待复核。** 任取 $m$ 枚不同的锚点，原图有限、零场、球面 $d\ge2$ 维铁磁。主要用[相对角根](../contraction/pencil.md#结论)沿不同割的特化，及[两处负系数](twonegative.md#条件于两根方向)的空轴读数。不要求锚点在图上相近。先有任意 $m$ 的配分比较，再在 $m<d$ 时读一根空轴。

## 配分量只需一棵树

记 $F(C)$ 为给定全部锚点方向 $e_i$ 后，积分其余点所得的未归一配分，$C_{ij}=e_i\cdot e_j$。包含锚点之间的直接边。$F(\mathbf1)$ 表全部锚点同向。按边与外腿展开，再在其余点球面配对，
$$
          F(C)/F(\mathbf1)=E_k\prod_{i<j} C_{ij}^{k_{ij}},
          \qquad K_{ij}=E_k k_{ij}.                                  \tag{1}
$$
每条两端分别为 $i,j$ 的配对开路计一次，含直接边副本。各 $k$ 的权非负，回到同一锚点的配对路不计。$K$ 的对角置零。取 $K$ 的任一最大权生成树 $\mathcal T$，允许以零权补边。记 $\alpha=(d-1)/2$，$L_K$ 为权 $K$ 的图 Laplace 阵，$\nu$ 是锚点独立球面方向。则
$$
       \boxed{\qquad
        \int\frac{F(C)}{F(\mathbf1)}\,d\nu
              \asymp_{d,m}\prod_{ij\in\mathcal T}(1+K_{ij})^{-\alpha}
              \asymp_{d,m}\det(I+L_K)^{-\alpha}.
              \qquad}                                              \tag{2}
$$

还允许保留一根实轴上的任意有号背景场，此时 $m<d$，每个 $C$ 仍照原来的 $d$ 维角律抽取，但实际计算 $F$ 时把锚点放进背景场的正交补。因只有 $m$ 根方向，这对全部 $C$ 可行。这个实场只加在锚点以外。$K$ 用有此实场时的平均次数。为看 (1) 仍成立，先固定每个内点在场轴上的实坐标，其余方向构成 $d-1$ 维变半径铁磁模型。锚点在这 $d-1$ 维内，故配对系数仍非负。场轴坐标只通过其绝对值影响这些系数。再给定这些绝对值，场轴符号在未加场时共同反号对称。因此加实场使每个**未归一化**系数不减，包括场表有不同符号的情形。

## 各割同时控制一次数表

对任意非平凡割 $S$，记 $k_S=\sum_{i\in S,j\notin S}k_{ij}$，$K_S=E_k k_S$。令 $S$ 内和补集内分别同向，两个方向内积取 $c$，则由[相对角根](../contraction/pencil.md#结论)
$$
            E_k c^{k_S}= e^{J_S(c-1)}
                         \prod_j (1+(c-1)\lambda_{Sj}),\qquad
              0<\lambda_{Sj}<1/2,\quad J_S+\sum_j\lambda_{Sj}=K_S .
                                                                    \tag{3}
$$
$J_S$ 是直接边过割强度。保留实背景时若 $m\ge2$ 则仍有两根与背景正交的轴，(3) 适用。故 $k_S$ 是独立 Bernoulli 及 Poisson 的和，虽各割并不独立。用 $c=e^{-1}$ 得
$$
     R=\max_S (K_S/2-k_S)_+,\qquad
                      \Pr(R>u)\le 2^m e^{-u}.
$$
对任意实列 $x$，按 $x$ 递增排序，$S_l$ 为前 $l$ 项，$\Delta_l=x_{l+1}-x_l$。逐边沿排序用 Cauchy 得
$$
 x^{\mathsf T}L_K x\le m\sum_l K_{S_l}\Delta_l^2
              \le2m\left(x^{\mathsf T} L_k x+R(\max x-\min x)^2\right).
                                                                    \tag{4}
$$
最后一步用各 $\Delta_l$ 非负。这同时适用于任意确定的 $x$，允许随次数表改变。

在 (4) 代入 $e_i e_i^{\mathsf T}$ 的每个矩阵元后求和。用
$1-C_{ij}^2=\|e_i e_i^{\mathsf T}-e_j e_j^{\mathsf T}\|_{\rm HS}^2/2$，
以及 $|c|^k\le \exp[-k(1-c^2)/2]$。调小指数系数使 $R$ 只读 $E e^{R/2}$，得
$$
               0\le F(C)/F(\mathbf1)
                \le C_{m,d}\exp\left[-c_{m,d}
                            \sum_{i<j}K_{ij}(1-C_{ij}^2)\right].       \tag{5}
$$
左端仅用于可实现的角度。上界只保留树边，逐叶积分，单边积分与 $(1+K_{ij})^{-\alpha}$ 可比。这里允许方向相反时指数也为零。

下界只在每条树边夹角至多 $\epsilon_m/\sqrt{1+K_{ij}}$ 上积分。任一非树边 $ij$ 在树路径上的每条边强度均至少是 $K_{ij}$，否则可以换边。因此取 $\epsilon_m$ 足够小，所有 $C_{ij}\ge1/2$ 且 $\sum K_{ij}(1-C_{ij})\le C_m$。在 (1) 用 Jensen 得配分比有正下界。所取各树边球冠的体积乘积正好给 (2) 的第一个比较。第二个比较因 $L_{\mathcal T}\preceq L_K\preceq C_m L_{\mathcal T}$，上界沿树路作差即可。在 $\det(I+L_{\mathcal T})$ 中按树的关联阵作 Cauchy–Binet，每个边子集对应的系数都是该子集的关联列 Gram 行列式，为只依赖 $m$ 的正整数，因树的任意边子集线性无关。故它与 $\prod_{\mathcal T}(1+K_{ij})$ 可比。$m=1$ 时按空积直接成立。

## 同向钉住和只读一根空轴

以下 $1\le m<d$。回到原零场，$e_i$ 取真实锚点方向，条件于这些方向在其正交补内任选一根单位轴 $Z$，取实表 $v$ 支在锚点以外。令 $A=\sum_i v_i s_i$，$Y=Z\cdot A$。同向钉住且在同一空轴上读数时，以 $E_*$ 记期望，$M(u)=E_* e^{uY}$。则
$$
      \boxed{\qquad
             C_{d,m}^{-1}\frac{M(u)}{(1+\log M(u))^{m\alpha}}
              \ \le\ E e^{uY}\ \le\
                   C_{d,m} M(u)(1+\log M(u))^{m\alpha}.
               \qquad}                                             \tag{6}
$$
该式允许 $v$ 有任意符号。记附加场 $uY$ 前后的次数期望为 $K,K'$。在 (3) 取 $c=2,0$，利用本页开头的未归一系数增大，正如[两点式 (4)](twonegative.md#平均角度后横向方差仍与同向点可比)，有
$$
         2K_S/3-\log M(u)\le K'_S\le 2K_S+\log M(u).
$$
代入 (4) 的排序证明，得 $I+L_K$ 相对于 $I+L_{K'}$ 及反向的二次型比均至多为 $C_m(1+\log M(u))$。两次使用 (2)，取行列式比，便得到 (6)。这里角积分仍是原锚点的 $d$ 维球面积分，空轴随锚点选择，因而无需固定空轴后重新定义真实锚点的律。

若 $v\ge0$，令 $B=E_*Y^2$，则
$$
  \begin{aligned}
          E Y^2&\asymp_{m,d}B,\qquad
               E\exp(uY)\le \exp(C_{d,m}u^2 B),\\
         \|\,|A-E[A\mid(e_i)]|\,\|_{L^p}
                  &\le C_{d,m} p\sqrt B\qquad(p\ge2).              \tag{7}
  \end{aligned}
$$
确实 $M(u)$ 介于 $\cosh(u\sqrt B)$ 和 $e^{u^2B/2}$ 之间，由[空轴中心化 (2)](twonegative.md#条件于两根方向)。将 (6) 先用于 $|u|\sqrt B\ge1$ 得上界，更小时用反号对称及在 $|u|\sqrt B=1$ 处的上界作幂展开。取 $u=C'_{m,d}/\sqrt B$ 使下界大于二，再在 $2u$ 用上界得 $EY^2\ge c_{m,d} B$，同[两点式 (5)](twonegative.md#平均角度后横向方差仍与同向点可比)。$B=0$ 时直接成立。给定锚点后对每个平行于锚点张成空间的单位方向用同一空轴中心化 (2)，条件 $L^p$ 范数至多 $C\sqrt p (E[Y^2\mid(e_i)])^{1/2}$。其余正交方向与 $Y$ 同律。按条件 Jensen 和第一行的高斯矩上界合并，得到第二行。

特别地，对任意实数 $r_i$，$D=A-\sum_i r_i e_i$ 总有 $E|D|^2\ge EY^2$。因此 $v\ge0$、$m<d$ 时，欲证 $E|D|^4\le C_{d,m}(E|D|^2)^2$，只剩 $E[D\mid(e_i)]$ 的四阶矩。$m=2,d\ge4$ 时[两根方向的留数](twonegative.md#余下的条件均值)已处理这一项。
