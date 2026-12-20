# 首项指数不超过五的共同低温区

采用[转角条件化](cold-depth.md)的有限图、读数、测边与记号。固定 $N\ge2$，固定两个非零的非负平面荷源，或固定点积读数。读数不随边强变化。忽略由图支撑使导数恒零的情形。

**结论。** 在各边相对强度可以全部独立变化的任意紧正参数集上，若每个参数点的[电势最短链长](cold-window.md#电势图与首项)都至多为五，则存在共同的 $\beta_0$ 使 $\beta\ge\beta_0$ 时读数对测边的导数严格正。常数可以依赖图、参数集与源。测边可以是虚边。仍未得到任意链长的共同阈值。

对 $\log W$ 只须证明 $W$ 的结论。写
$$
        \partial_e F_\beta\sim \epsilon\sum_{j\ge0}\epsilon^j C_j,
                       \qquad \epsilon=\beta^{-1}.
$$
用 $\mathcal E_j$ 表示[原图传播式](cold-source.md#测边和电势)，读 $W$ 时已含同向值 $A_N(\nu)$，并记 $E_j=\mathcal E_j(\psi^e)$。在[转角条件化](cold-depth.md#测边两端同向的图)的缩图上沿用 $h,\delta,D,G_*,u^s$。令
$$
 \begin{aligned}
 U_i^2&=\sum_s(u_i^s)^2,\qquad t_a=h_i-h_j\quad(a=ij),\\
 \psi_*^g&=G_* b_g,\qquad R_{ag}^*=b_a^{\mathsf T}G_* b_g,\\
 K_v(a)&=\tfrac n2(v_i^2+v_j^2)-v_i v_j,\qquad n=N-1 .
 \end{aligned}
$$
$\psi_*^g$ 永远接地于 $*$。在缩图的物理传播式中，将源根仍取作源集合内的 $o$，电势为 $\psi_*^g-(\psi_*^g)_o$。用 $E_j^*(g)$ 表示这个传播值。对一个原边 $a=ij$，置
$$
 \Lambda_a(f)=\tfrac1n f(ij)+\tfrac{n-1}{n}[f(*i)+f(*j)],
 \qquad D_2=\sum_a J_a t_a^2\Lambda_a(E_1^*) .
$$
同点对按零处理。平行边可不合并，缩成自环的原边在有关电势式中也只作零项。

将证明在链长至少四的基点附近，
$$
       C_2\ge cD_2-C(D+\delta^2)-o(\delta).                         \tag{1}
$$
这里和下文的 $o(z)$ 均表示某个趋于零的因子乘 $z$。在链长至少五的基点附近，另有
$$
       C_3\ge -C(\sqrt D+\delta)-o(\sqrt{D+D_2}).                    \tag{2}
$$
这些下界足以证明结论。事实上
$$
 C_0=E_0,\qquad C_1\ge c E_1-C E_0,\qquad
                  \delta^2\le C E_0,\quad D\le C(E_0+E_1)
$$
见[第二个系数](cold-bound.md)与[转角估计 (2)](cold-depth.md#测边两端同向的图)。在链长为五的基点 $C_4>0$，故在小邻域有正下界。对于 $\sum_{j=0}^4\epsilon^j C_j$，可用 $E_0,\epsilon E_1,\epsilon^2 D_2$ 三项的部分正下界依次吸收误差。特别地，$\epsilon^2 o(\delta)$ 与 $\epsilon^3 o(\sqrt{D_2})$ 分别用 $E_0$ 与 $\epsilon^2D_2$ 吸收后各付 $o(1)\epsilon^4$，而 $O(\epsilon^3\sqrt D)$ 只付 $O(\epsilon^5)$。其余由一致展开与紧性得到。较短链长已有[共同低温区](cold-depth.md)。

## 缩图的两个传播量

将源二次型分解成零和向量 $b$ 的平方和，记 $u^b=G_*b$。在有至少两个不同源点的缩图上，它的正定性给出
$$
           E_0^*(g)\asymp\sum_b (b_g^{\mathsf T}u^b)^2
                     \asymp\sum_s (b_g^{\mathsf T}u^s)^2 .
$$
若测边两端都为源点，则原图直接有 $E_0>0$，故本证明所需基点不会缩并两个源点。在以下论证中，对只有一个缩后源点的读数，缩图上所有响应量均取零。

定义
$$
 D'_2=\sum_{b,g}J_g K_{u^b}(g)
        \sum_{a=ij} J_a t_a^2
                       [(\psi_*^g)_i^2+(\psi_*^g)_j^2].
$$
有
$$
                       D'_2\le C(D+D_2).                            \tag{3}
$$
当 $n\ge2$ 时，固定 $a$ 的一个端点 $k$ 和一个 $u=u^b$。令 $v=G_*\mathbf e_k-(G_*\mathbf e_k)_o$，则 $(\psi_*^g)_k=\Delta v_g$。对 $g=xy$，写
$$
 A=\sum_g J_g(u_x^2+u_y^2)(\Delta v_g)^2,\qquad
 B=\sum_g J_g(v_x^2+v_y^2)(\Delta u_g)^2 .
$$
直接分部得
$$
 A=2\sum_x u_x^2 v_x(L_* v)_x-
                \sum_g J_g\Delta(u^2)_g\Delta(v^2)_g
       \le C u_k^2+2\sqrt{AB},
$$
因为 $L_*v=\mathbf e_k-\mathbf e_*$ 且 $u_*=0$。故 $A\le C(u_k^2+B)$。此处 $L_*$ 是缩图完整 Laplace 矩阵。$B$ 受 $C E_1^*(*k)$ 控制，因为 $n\ge2$ 时 $K_v(g)$ 控制两端电势平方和。乘 $J_a t_a^2$ 求和得到 (3)。

若 $n=1$，则 $K_{u^b}(g)=(\Delta u^b_g)^2/2$。把原图从 $d$ 到 $c$ 的 $h$ 电流作[有向路分解](cold-depth.md#测边两端同向的图)。当 $t_a\ne0$ 时，有一条经过 $a$ 的路，其每条边 $l$ 都有 $|t_l|\ge c|t_a|$。沿此路从 $k$ 到 $c$，用 $\psi_*^g$ 在 $c$ 为零，得
$$
          |t_a(\psi_*^g)_k|\le C\sum_l |t_l R_{lg}^*|.
$$
平方后先对 $g,b$ 再对 $a$ 求和，右端受 $C D_2$ 控制。这里 $E_1^*(l)$ 正是由 $(R_{lg}^*)^2/2$ 传播。两种情形的 (3) 均得证。

## 源自身转角的一阶系数

在条件转角 $\sqrt\epsilon\,r$ 下，写 $s_i=R(\sqrt\epsilon\,r h_i)\sigma_i$。用 $F(\sigma)$ 代替 $F(s)$ 时，对 $C_3$ 的误差为 $O(\delta)$。对 $C_2$，在链长至少四的基点附近可加强为
$$
                          O(\delta^2)+o(\delta).                     \tag{4}
$$
证明如下。去掉源点集共同转角，在 $h_s-h_o$ 上展开一次。线性项是在 $F(\sigma)$ 上施加该平面内的单点转动生成元，再乘 $\sqrt\epsilon\,r(h_s-h_o)$。所有固定阶条件展开系数随耦合连续，故只需说明线性系数在基点为零。基点在 $S$ 上有 $h_s=h_o$，因而所用生成元的平面分量在 $\sigma$ 与 $s$ 坐标中相同。此时只须按原球面律给定 $s_c,s_d$。

为此取单点转动生成元作用于 $F$ 所得的全部反对称分量，合为一个二形式值观测 $Y$。它对于整体正交变换协变，同向处为零。取[嵌套等势边界](cold-window.md#扰动条件投影) $B_0,B_1,B_2$，都含 $c,d$。在固定基点令 $Y_0=Y$，$Y_{j+1}=\mathbb E[Y_j\mid s_{B_j}]$。相应的支撑在第 $j$ 个源集 $S_j$。置 $\eta=\sqrt\epsilon$，则
$$
                          Y_j(s(X))=O(\eta^{2j+1})
$$
按球冠渐近系数成立。归纳时设最前两个可能系数为 $A(X),B(X)$，分别乘 $\eta^{2j+1},\eta^{2j+2}$。整体旋转 $\exp(\eta R_v)$ 把北极指向切向 $v$，在缩放图表中是 $X\mapsto X+v+O(\eta^2)$。故
$$
  A(X+v)=A(X),\qquad B(X+v)=B(X)+[R_v,A(X)] .
$$
给定 $B_j$ 后的首阶高斯均值在 $S_j$ 上相同。减去这个均值后，两个系数的期望全为零，因为切向正交群下没有不变的反对称二形式。这里用的是完整正交群，也包括反射。移回共同均值由上式仍为零。条件密度相对该高斯的修正从 $\eta^2$ 开始，归纳成立。

于是 $Y_3$ 从 $\eta^7$ 开始，再条件于 $s_c,s_d$ 仍如此。条件化中的逐项积分使用[等势边界的余项估计](../../dimer-hit/cubic/cold.md#迭代中的余项)。乘上生成元外的 $\eta$ 后，线性项从 $\epsilon^4$ 开始。与 $\cos(\sqrt\epsilon r)$ 的协方差再除以 $\epsilon$ 不会降低阶数，故该项在 $C_2$ 系数为零，证明 (4)。

## 展开的组织

沿用[转角展开](cold-depth.md#转角展开)，在缩图真实概率上附加倾斜
$$
        V=\epsilon V_1+\epsilon^2 V_2+\cdots,\qquad
                     V_1=P+Q .
$$
$P$ 是以 $t_a^2$ 加权的偶二次式，$Q$ 是以 $t_a$ 加权的奇三次与一次式，确切系数见[式 (3)](cold-depth.md#转角展开)。各 $V_j$ 均为按边相加的多项式，每条边至少带一个 $t_a$，偶部至少带两个。下文估计对 $r$ 的每个多项式系数分别成立。$r$ 的边缘律也采用同一展开，首阶 $r^2$ 方差有正下界。

在源转角已按 (4) 另计后，读数只用 $F(\sigma)$。记 $\widetilde V=V-\mathbb E_*V$，下标 $*$ 表示真实缩图。固定 $r$ 的期望变化至 $\epsilon^4$ 阶是
$$
 \operatorname{Cov}_*(F,V)
 +\tfrac12\operatorname{Cov}_*(F,\widetilde V^2)
 +\tfrac16\operatorname{Cov}_*(F,\widetilde V^3)
 -\tfrac12\mathbb E_*(\widetilde V^2)\operatorname{Cov}_*(F,V).
                                                                    \tag{5}
$$
每个协方差还含 $F-F_* = O(\epsilon)$，故无四次倾斜的贡献。为得到 $C_k$，把这个增量与 $\cos(\sqrt\epsilon\,r)$ 作 $r$ 律的协方差，除以 $\epsilon$，再取 $\epsilon^{k+1}$ 项。特别地，若最高所需项为 $-\epsilon^{k+1} r^2 A$，它给 $C_k$ 的贡献为 $\operatorname{Var}_0(r^2) A/2$。

## 第三个系数

看 (5) 的一次倾斜。按[物理点积平均](cold-depth.md#一次倾斜保留物理点积)，它在 $\epsilon^2$ 阶为 $O(D)$，在 $\epsilon^3$ 阶为
$$
          -\tfrac{r^2}2\sum_a J_a t_a^2
                        \Lambda_a(C_1^*)+O(D),
$$
其中 $C_j^*(g)$ 为缩图上对测对 $g$ 的导数系数。由[第二个系数界](cold-bound.md#余项)，该和介于 $cD_2-CD$ 与 $C(D_2+D)$ 之间。

二次倾斜在该阶只需
$$
       -\tfrac14\sum_b
          \mathcal H_{(P-\mathbb E_G P+Q)^2}(u^b),                 \tag{6}
$$
此处 $G=G_*$。对任意 $v_*=0$ 记
$$
                  d(v)=\sum_{a=ij} J_a t_a^2(v_i^2+v_j^2).
$$
$P,Q$ 的一次方向导数都为 $O(\sqrt{d(v)})$，$P$ 的二次方向导数为常数。由[奇部投影 (6)–(7)](cold-depth.md#两次倾斜的奇部)，有
$$
 \begin{aligned}
 |\mathcal H_{(P-\mathbb E_G P+Q)^2}(v)|
 &\le C d(v)+ C\sum_a J_a |t_a| K_v(a)|q_a|,\\
 q_a&=\mathbb E_G[Q(X_i^1-X_j^1)],\qquad
              |q_a|\le C\sum_l |t_l R_{al}^*| .
 \end{aligned}                                                       \tag{7}
$$
令 $v=u^b$ 并对 $b$ 求和，第二项由 Cauchy 不等式受
$$
          C\sqrt D
                \left(\sum_{b,a} J_a K_{u^b}(a) q_a^2\right)^{1/2}
                       \le C\sqrt{D D'_2}
$$
控制，因为 $R_{al}^*$ 是 $\psi_*^a$ 在 $l$ 上的差。由 (3)，可用一次倾斜中 $D_2$ 的一半下界吸收此量，只付 $O(D)$。加上 (4) 即得 (1)。同时，上述估计给出整个 $\epsilon^3$ 阶的条件变化为 $O(D+D_2+\delta)$。若不作 (4) 的加强，任何参数处都可用 $O(\delta)$，从而得到另一个通用结论
$$
            C_2\ge -C(E_0+E_1+\sqrt{E_0}).                         \tag{8}
$$
这里 (8) 未要求链长至少四，故也可用在缩图中。

## 第四个系数

以下在原链长至少五的基点附近。先看 (5) 在 $\epsilon^4$ 阶的一次倾斜。它的物理点积部分给
$$
              -\tfrac{r^2}2\sum_a J_a t_a^2
                              \Lambda_a(C_2^*)+O(D+D_2).
$$
由 (8) 应用于缩图，以及对边和作 Cauchy 不等式，主和的下界为 $-C(\sqrt D+D+D_2)$。其余的乘积测试 $(1-C_{*i})(1-C_{*j})$ 从 $\epsilon^2$ 开始。按[任意测试公式 (1)](cold-test.md)，其在本阶的协方差按 $J_a t_a^2$ 加总后为 $O(\sqrt D+D'_2)$。确实，该式误差只用 $U_i+U_j$，而其中的第二个主项用 $\mathcal H_T(\psi_*^g)$，受 $C[(\psi_*^g)_i^2+(\psi_*^g)_j^2]$ 控制。乘积测试自身更高一阶的部分只用高斯首项，代价 $O(D)$。

二次倾斜中 $V_1 V_2$、三次倾斜与末项只需首阶高斯协方差。对任一乘积，方向微分命中的边 $a$ 带一个 $t_a$，同时得到至少一个 $u_i^b$ 或 $u_j^b$，故全部为 $O(\sqrt D)$。将 $\mathbb E_* V_1$ 替换成 $\mathbb E_G V_1$ 的首个中心化修正同样如此。

只剩 $(P-\mathbb E_G P+Q)^2$ 取[任意测试公式 (1)](cold-test.md)的次阶协方差。对各边对分别使用该式，误差按 $|t_a t_l|$ 求和仍为 $O(\sqrt D)$。留下的量除固定倍数外为
$$
       \sum_{b,g} J_g K_{u^b}(g)
          \mathcal H_{(P-\mathbb E_G P+Q)^2}(\psi_*^g).
$$
由 (7)，其绝对值至多是 $C D'_2$ 加上
$$
            C\sum_{b,g,a} J_g J_a K_{u^b}(g)
                         |t_a| K_{\psi_*^g}(a)|q_a|.                \tag{9}
$$

在基点，从测边出发经至多 $k$ 次非零传递到达的原边连同测边的端点集记为 $T_k$。这些边连通。因原链长至少五，源电势在 $T_3$ 上恒定，故 $u^b$ 在 $T_3$ 上全为零，原图与缩图的源电势只差常数。若 $K_{u^b}(g)\ne0$，则 $g$ 不可能经至多三步到达，特别地，它与测边及所有至多两步到达的边均无原传递。由缩边的秩一修正，$\psi_*^g$ 在 $T_2$ 恒为零。若还满足 $K_{\psi_*^g}(a)\ne0$，则 $a$ 不可经至多两步到达。它与测边以及每个 $t_l\ne0$ 的 $l$ 均无原传递，故对这些 $l$ 也有 $R_{al}^*=0$，从而 $q_a=0$。

这说明在 (9) 中，每个
$\sqrt{K_{u^b}(g)K_{\psi_*^g}(a)}\,|q_a|$
都趋于零。对剩下的因子作 Cauchy 不等式，(9) 即为 $o(\sqrt{D'_2})$。同一电势论证给 $D=D_2=0$ 于基点。具体地，若 $t_a\ne0$，则从 $a$ 的任一端点到 $*$ 可沿 $T_1$ 行走。每条 $u^b$ 有非零电势差的边 $g$ 与这条路无传递，且 $\psi_*^g$ 在 $T_2$ 为零。对 $g$ 的源差传播，$\Lambda_a(E_1^*)$ 也为零，因为对 $ij,*i,*j$ 的电势均在 $g$ 的两端等于它们各自在源根的值。为看最后一点，可把 $g$ 放在一条由源到源根的非零电流路上；沿该路每条边都与 $T_1$ 无传递，故所测电势沿路为常数。

由 (3)，$D+D_2+D'_2=o(\sqrt{D+D_2})$。再计入源自身角度的 $O(\delta)$、之前低阶条件增量和 $r$ 律的有界修正，便得 (2)。这完成所称共同低温区的证明。
