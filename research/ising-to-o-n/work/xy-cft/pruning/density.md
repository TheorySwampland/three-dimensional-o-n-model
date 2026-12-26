# 平面正能量密度的零阶、一次与二次矩

**条件定理，研究推导待复核。** 取[局部正型](normal.md)的三维零场自由 XY，$\beta_\chi$，W、U、H、(P)。$\mathscr S$ 为该文有正时间余量、每个词内各高度区间互离的磁词域。$L_i$ 为欧氏速度 $(z e_i,-x_i)$ 的[旋转生成元](../membrane/boost.md#平移和旋转都可微的测试)，$H$ 为热半群的非负生成元。$Q$ 是[中面对称型](../membrane/reflection.md#对称型)。

## 三个矩

在实向量 $f,g\in\mathscr S$ 上有光滑实函数 $e_{f,g}(x)$，对每个 $x\in\mathbb R^2$ 为正半定对称双线性型，
$$
 \boxed{\qquad
  \begin{aligned}
        Q_h(f,g)&=\int h(x)e_{f,g}(x)\,d^2x,\\
         \int e_{f,g}(x)\,d^2x&=\langle Hf,g\rangle,\\
       \int x_i e_{f,g}(x)\,d^2x&=\langle L_i f,g\rangle,
                                                    \qquad i=1,2,\\
      \int |x|^2 e_{f,g}(x)\,d^2x&=Q(f,g).
  \end{aligned}
       \qquad}                                                      \tag{1}
$$
第一行先用光滑紧支 $h$，随后可扩展到绝对值至多为二次增长的 Borel 函数。所列表达式都绝对收敛。该密度扣去了[真空乘法项 (3)](normal.md#结论)，并非对应力单插入逐点断言正性。

由 (1) 有
$$
 \boxed{\qquad
       \sum_{i=1}^2\|H^{-1/2}L_i f\|^2\le Q(f,f).
       \qquad}                                                      \tag{2}
$$
这里逆幂只在真空的正交补上取。还可在一个 Hilbert 空间 $\mathcal K$ 中实现所有向量，
$$
       W H^{1/2}f(x)=j(\tau_{-x} f)\in\mathcal K ,
$$
其中 $W$ 从 $\overline{\operatorname{Ran}H}$ 等距映入 $L^2(\mathbb R^2,\mathcal K)$，$\tau_x$ 为切向平移。若 $\Pi$ 是其像的正交投影，则
$$
     Q(f,f)-\sum_i\|H^{-1/2}L_i f\|^2
                      =\sum_i\|(1-\Pi)x_i W H^{1/2}f\|^2 .         \tag{3}
$$
这说明 (2) 中余项为非负二次型，尚未得到对它与正时间传播的交换控制。

## 从紧支到二次速度

先由[任意非负紧支速度](normal.md#结论)给出的正性，将 $h\mapsto Q_h(f,f)$ 写成正局部有限测度。事实上固定紧集时，取一个光滑非负函数在其上等于一，即以上确界控制该泛函。极化给 $e_{f,g}$ 的测度版本。按平移协变，
$$
                   e_{\tau_u f,\tau_u g}(x)=e_{f,g}(x-u)
$$
先按分布理解。对 $\tau_u f$ 的任意阶导数，在测试磁窗上作切向导数即可。在[应力积分 (2)](normal.md#结论)中，所有这类导数仍有[近中面统一可积界](odd.md#靠近中面)，故可逐次移入。于是该测度的任意阶分布导数仍为局部有限测度。乘一光滑紧支截断后，各阶导数都是有限测度，Fourier 变换任意快降，故有光滑密度。极化及正性在每个点同时成立。

给定 $h=1,x_i,|x|^2$ 中的一项，分别选全局速度 $V$ 为
$$
                   -e_3,\qquad (z e_i,-x_i),\qquad
                             (2zx,z^2-|x|^2).
$$
这些速度的法向分量在中面都等于 $-h$，在中面的一阶微分反对称。取三维非负径向光滑截断 $\chi_R(y)=\chi(y/R)$，$\chi$ 在单位球内为一，二倍球外为零，径向不增。令
$$
        h_R(x)=h(x)\chi_R(x,0),\qquad
        v_R(x,z)=\chi_R(x,z)V(x,z)
                          +\big(z h(x)\nabla_x\chi_R(x,z),0\big).
$$
$v_R$ 在中面的值为 $(0,-h_R(x))$，一阶微分反对称。尤其
$$
            |\operatorname{sym}\nabla v_R(x,z)|\le C |z|,
                    \qquad R\ge1,                                 \tag{4}
$$
因为在过渡环上二阶空间导数一致有界，内球三种速度也有此界。第二项用于抵消截断在零面留下的切向与法向混合应变。

当 $R$ 大到所有正负测量都在内球时，有
$$
 \begin{aligned}
      Q_{h_R}(f,g)
       ={}& \langle \mathcal D_V F,g\rangle\\
           &-\int_{z>0}
               (\partial_j v_{R,i})\left(
                     \langle T_{ij} F\vartheta G\rangle^{\rm W}
                            - E[u_z^{ij}(x) f g]\right)\,d^2x\,dz .
 \end{aligned}                                                       \tag{5}
$$
$\mathcal D_V$ 包含 $\Delta\operatorname{div}V/3$ 的磁权，首项用正侧几何导数。证明时先在 $z>\epsilon$ 应用[单应力 Ward](../separated/sensor-ward.md#一般速度与接触)，在 $z=\epsilon$ 作一侧截断。对 $u_z^{ij}$ 只作守恒分部积分。由[边界公式 (3)](normal.md#边界极限与对称性)的同一计算，$v_R$ 在 $z=\epsilon$ 的两份切向一次项均无极限贡献。这里它们的首项仍为 $\epsilon\nabla h_R$。法向位置与 $-h_R$ 的差在固定 $R$ 时为 $O(\epsilon^2)$，乘 $T_{33}$ 的边界配对亦趋零。例如用[真空二点的空间双 Laplace 式](../pairsector/slice.md#固定时间窗的真空费用)，将四次微分移给光滑切向测试，平方范数至多 $C_R(1+|\log\epsilon|)$。其余用分离核光滑性。故 (5) 成立。

在半径 $R$ 的外部，(5) 的括号等于 $\langle T_{ij}(F-\vartheta F)g\rangle$，无接触。此处 (4) 及[整档远端估计 (3)](odd.md#绝对收敛的意义)可用于绝对积分。$R\to\infty$ 时，前两种 $V$ 在任一固定球中的积分项为零，极限分别是 $\langle Hf,g\rangle$ 和 $\langle L_i f,g\rangle$。第三种 $V$ 在内球的对称梯度为 $2z I$。由[正侧的迹公式 (1)](half.md#结论)，积分项趋于 $R(F;g)$，首项是 $\langle JF,g\rangle$，相减恰为 $Q(f,g)$。这一步只在磁腿附近保留原接触，在无磁腿的外环应用 (4)。

取 $f=g$，第一种与第三种用单调收敛得到零阶和二次矩。于是一阶绝对可积。一般 $f,g$ 用逐点矩阵正性及 Cauchy 积分即得 (1)。

## 一份共同的等距表示

以 $e_{f,g}(0)$ 为内积作商和完备化，记作 $\mathcal K$，自然映射为 $j$。平移的连续性及上面的微分论证给 $x\mapsto j(\tau_{-x} f)$ 连续。其平方范数积分按 (1) 为 $\|H^{1/2}f\|^2$，故给出所述等距表示。说明域的稠密性。先在 $L^2(X)$ 以有正余量的单侧磁词逼近。若起初同一高度有多枚磁腿，可沿高度作微小错开，用面磁差和高矩收敛。对任意 $s>0$，加上正时间 $P_s$ 后即在 $H^{1/2}$ 的图范数收敛，且仍属于 $\mathscr S$。再用 $P_s$ 在图范数下趋于恒等，得到 $H^{1/2}\mathscr S$ 在 $\overline{\operatorname{Ran} H}$ 稠密。真空为零能唯一向量，$L_i$ 在该域对称并消去真空。

由 (1)，$x_i W H^{1/2} f$ 均为二阶向量，且
$$
        \langle x_i W H^{1/2} f,\, W H^{1/2} g\rangle
                                        =\langle L_i f,g\rangle .
$$
故 $L_i f\in\operatorname{Dom}H^{-1/2}$，可先在 $H^{1/2}$ 图域用稠密性延拓，再取避开零点的谱带。上式给
$$
                    \Pi x_i W H^{1/2}f=W H^{-1/2}L_i f .
$$
对两方向相加即有 (2)、(3)。实线性结论均可复化。
