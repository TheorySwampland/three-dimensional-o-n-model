# 低秩共同报告的非共线场

**研究推导，待复核。** 这里把[整份秩一增边](affine.md)的仿射参数放进[多个共同方向](../onset/mode.md#有限图)的矩阵加权方差式。用一部分实轴容纳已有的场，其余轴的实 Gram 阵负责报告。已有的场无需与各块加边的空间窗成比例。

## 结论

取 $N\ge3$ 及实子空间 $E\subset\mathbb R^N$，$d=\dim E$。取若干互不连边的有限单位球面铁磁块，在各点保留场 $\sqrt2\,h_i\cdot s_i$，$h_i\in E$。在第 $j$ 块取非负窗 $u_j$，以零延拓。令 $v_j\in\mathbb R^k$ 两两内积非负，置
$$
                  U=\sum_j u_j v_j^\top,\qquad A=UU^\top.
$$
在原作用上按有序对增加 $\sum_{il}A_{il}s_i\cdot s_l$，包括自步。用 $E^\perp$ 中一根固定实轴，写 $X_i$ 为相应坐标的 $\sqrt2$ 倍，$V=\mathbb E XX^\top$ 用完整的新图。$K$ 是只删去开路上全部新步的单桥核，真空和实场照常保留，时间权如[一根方向的约定](affine.md#图和结论)。有
$$
 \boxed{\quad
       K\succeq(V^{-1}+A)^{-1}
             \qquad\text{若}\quad
       \begin{cases}
          k\le N-d-2,\quad\text{或}\\
          k\le N-d-1\ \text{且}\ (d=0\ \text{或}\ k=1).
       \end{cases}
             \quad}                                                \tag{1}
$$
这里 $k\ge1$，故总有两根轴垂直于 $E$。$d=0$ 是所引原结论。该比较对有号测试成立。

## 加权方差式

以 $k$ 阶实对称矩阵 $T$ 及 $k\times d$ 的实矩阵 $Y$ 为变量，记
$$
        Q=T-YY^\top/2,\qquad Q\succ0,\qquad
        e^{-W}=\mathrm{const}\, e^{-L}\det(Q)^\nu ,
$$
其中 $L$ 光滑凸。若 $\nu\ge1/2$，或 $\nu\ge0$ 且 $d=0$ 或 $k=1$，则对光滑向量函数 $m$，
$$
    \boxed{\quad
       \inf_b \int |m-b|_Q^2 e^{-W}\le
              \int\operatorname{tr}(Q m' (L'')^{-1}(m')^\top)e^{-W}.
        \quad}                                                      \tag{2}
$$
$b$ 取常列。在光滑凸紧子域先取 $L''\succ0$，半正定时按增加小正二次项的极限理解。只对积分有意义时使用。

确实，用 $(T,Y)$ 的正交坐标，照[矩阵加权方差](../continuation/ising/gram.md#一个矩阵加权的方差界)解
$\sum_i\partial_i^*\partial_i g=m-b$，取最优 $b$ 和零法向导数，向量函数内积用 $Qe^{-W}$。这时
$$
 [\partial_l,\partial_i^*]
       = W_{il}+Q^{-1}Q_lQ^{-1}Q_i-Q^{-1}Q_{il}.
$$
因此 $\int|m-b|_Q^2e^{-W}$ 至少为
$$
    \int\left\{\sum_{i,l}W_{il}(\partial_l g)^\top Q(\partial_i g)
                    -\sum_{i,l}(\partial_l g)^\top Q_{il}(\partial_i g)
                \right\} e^{-W}.
$$
省去的项仍是二阶导数的平方、$\sum_i Q_i\partial_i g$ 按 $Q^{-1}$ 的平方以及非负的边界项。

对 $Y$ 的第 $a$ 列取矩阵 $G_a=(\partial_{Y_{ja}}g_i)_{ij}$。由 $Q$ 的二阶导数，上式中带负号的一项是
$$
      \frac12\sum_{a=1}^d
             \big[(\operatorname{tr}G_a)^2+\operatorname{tr}(G_a^2)\big].
$$
它一般没有固定符号。另一方面，
$$
   (-\log\det Q)''[l,l]=
        \|Q^{-1/2}Q'[l]Q^{-1/2}\|_{\rm HS}^2+
        \sum_a |l_{Y^a}|^2_{Q^{-1}} .
$$
第二项给上述积分中的曲率另加
$\nu\sum_a\|Q^{1/2}G_a Q^{-1/2}\|_{\rm HS}^2$，
足以在 $\nu\ge1/2$ 时支付 $\operatorname{tr}(G_a^2)/2$ 的负部。$k=1$ 时没有负部。故上述积分仍至少为只留 $L''$ 的项，再用一次分部和 Cauchy 正是 (2)。当 $k\ge2,d\ge1$，刚好 $\nu=0$ 时，尚不能以此法略掉二阶导数的交叉项。

## 条件回归

添加 $k\times N$ 的实报告矩阵 $\mathcal Y$。原本各元独立标准正态，与旧自旋一起按
$$
          \exp\left(\sqrt2\sum_j(v_j^\top\mathcal Y)\cdot s_{u_j}\right)
$$
倾斜。其自旋边缘正是新图。分解 $\mathcal Y=(Y,Z)$，前 $d$ 列对应 $E$，令
$$
             T=\mathcal Y\mathcal Y^\top/2,\qquad
                    Q=Z Z^\top/2,\quad \nu=(N-d-k-1)/2 .
$$
因 $Z$ 的 Gram 密度，$(T,Y)$ 的权为
$$
              e^{-\operatorname{tr} T}\det(Q)^\nu
                                       \prod_j F_j(p_j).
$$
此处 $F_j$ 是[仿射参数的配分](affine.md#使实场的位移成为仿射变量)在第 $j$ 块的 $F$，该文的 $v$ 换为 $u_j$，并置
$$
          p_{j,i}=(v_j^\top T v_j)u_{j,i}
                              +h_i\cdot(Y^\top v_j).
$$
这是因为 $v_j^\top T v_j-|Y^\top v_j|^2/2=v_j^\top Qv_j$ 正是报告中垂直于 $E$ 的平方长度一半。这些参数对 $(T,Y)$ 仿射。无加边的块可以先拿掉。

按块分解实测试 $f=\sum_j f_j$，置
$$
      r_j=\partial_{f_j}\log F_j,\qquad
      D_j=-\partial_{f_j}^2\log F_j,\qquad
      H_j=-\nabla_{T,Y}^2\log F_j(p_j),\qquad m=\sum_j r_j v_j .
$$
前两处导数在 $p_j$ 空间。由所引稿的 (5)，$D_j\ge0$，$H_j\succeq0$，且
$(r_j'[l])^2\le D_j H_j[l,l]$。这给出 (2) 所需的凸性，$L=\operatorname{tr}T-\sum_j\log F_j$。并有
$$
    \operatorname{tr}(Q m'(L''+\epsilon I)^{-1}(m')^\top)
                            \le\sum_j D_j v_j^\top Qv_j .             \tag{3}
$$
确实将 $Q^{1/2}m'$ 写成两个矩阵的乘积，第一阵各列为
$\sqrt{D_j}Q^{1/2}v_j$，第二阵各行为 $r_j'/\sqrt{D_j}$，零分母作零行。第二阵的 Gram 阵至多 $L''$，给出 (3)。

在 (1) 的秩条件下，合用 (2)–(3)，得到
$$
         \min_b\mathbb E |m-b|_Q^2
                    \le\mathbb E\sum_j D_j v_j^\top Qv_j .
$$
可先在 $\operatorname{tr} T+\operatorname{tr}Q^{-1}$ 的大子水平集令 $\epsilon$ 降至零，再穷竭。此函数凸，因 $Q$ 矩阵凹、逆阵的迹凸且关于矩阵序递减。各个配分有正下界，所用微分按真实场的直接接合公式至多是 $C e^{C\|\mathcal Y\|}$，由普通路径时间单纯形及场的有界自旋给出，故积分收敛。

最后，用 $z$ 表 $Z$ 中与 $X_i$ 同色的报告列。有
$\mathbb E[zz^\top\mid T,Y]=2Q/(N-d)$。给定报告后各块独立，由真实场的直接桥和接到新场腿的项分开读出
$$
 \mathbb E[X_f\mid\mathcal Y]=m^\top z,\qquad
 \mathbb E\operatorname{Var}(X_f\mid\mathcal Y)
        =K(f,f)-\mathbb E\sum_j D_j(v_j^\top z)^2 .
$$
如[共同报告 (3)](../onset/mode.md#共同报告)，接到新增场的每根 $X$ 腿在第 $j$ 块给 $v_j^\top z$，原有 $h_i$ 无此颜色。直接接合项在报告下平均，恢复完整真空。又给出自旋后 $z=U^\top X$ 加独立标准噪声。将上式和方差界代入
$$
             f^\top(V^{-1}+A)^{-1}f
                      =\min_b\mathbb E(X_f-b^\top z)^2
$$
得到 (1)。最后让各 $u_j$ 正则化的小正值降至零，配分与单桥在固定有限图上连续。
