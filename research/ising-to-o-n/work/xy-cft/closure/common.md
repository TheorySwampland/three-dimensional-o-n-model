# 先固定一枚磁方向，再选择不同的活动高点

**原格推导，待复核。** C156 取 [C155](regular.md#附近聚点有两阶的零值) 的同一基点 $Q$。写 $B=4\pi\mathcal C$，令 $B_{\rm m}$ 为三槽同限磁空间的张量。$e_O$ 为每条三次非磁正底轨道的正单位和，记
$$
               \beta_O(u)=B(u,e_O,e_O)
                                  \qquad(u\in S_{\rm m}).
$$
用 [C147](curve.md#有界谱和读数) 的 $A(z),y(z)$ 和 [C154](spectrum.md#结论) 的 $M,K$。本页 $z$ 是放大弧长。

## 结论

若 W 失败，存在一枚固定单位磁向量 $u$，对**每个** [C149](crest.md#结论) 允许的预定权 $\Phi$，能选择该页的整条弧，同时有
$$
 \boxed{\begin{gathered}
          B_{\rm m}(u)=0,\qquad M u=u,\qquad K u=0,\\
          \langle u,B(y(z))y(z)\rangle
              =\sum_O\beta_O(u)y_O(z)^2=0
                                    \qquad(z\in I),\\
          A(z)u=-P_0\sum_O\beta_O(u)y_O(z)e_O ,
                \qquad y_O(z)=\langle y(z),e_O\rangle .
 \end{gathered}}                                                     \tag{1}
$$
$M,K,P_0,y$ 可依赖所选弧。$B_{\rm m}(u)=0$ 是整张磁三点矩阵为零。在该弧上 $P_{\rm m} A(z) u=0$，但不先断言 $A(z)u=0$。若所有出现的 $\beta_O(u)$ 同为非负或同为非正，则每个非零 $y_O(z)$ 必满足 $\beta_O(u)=0$，故此时 $A(z)u=0$。特别，只有一条三次非磁正底轨道时，$u$ 在整个有界谱部分的核内。

每个固定 $\epsilon>0$ 下，在所取列的任一紧内段的每个时刻 $t_j$，另存在纯磁向量 $u_j\to u$，使
$$
             |P_{\rm m}D_*(t_j)u_j|
                            \le C_\epsilon d_j^{\rho-\epsilon},
                    \qquad d_j=r_j .                               \tag{2}
$$
这里 $u_j$ 可以逐点选择。此式仍只涉及输出的磁分量。

## 在固定小开片中取中心

先按 C155 (5) 选 $P_n\to Q$，每个 $P_n$ 的公共切向空间中取一单位方向 $u_n^*$，取子列使 $u_n^*\to u$。在 C155 以 $1/n$ 为误差，得到 $\xi(P_n)$ 的邻域 $V_n$ 和常数 $C_n\ge1$。用足够高次的 Whitney 延拓以同时取得该页 (6)。由 $Dg(\xi(P_n))=0$，可缩小 $V_n$ 使
$$
               \sup_{\xi\in V_n} C_n\|Dg(\xi)\|\le1/n.
                                                                    \tag{3}
$$
这一步及 $u$ 的选择均在 $\Phi$ 以前完成。

对固定的 $\Phi$，说明能在 C149 (2) 中加入
$$
        \xi_j=\mathcal J^{-1} x_j^\sharp\in V_n,\qquad
                     C_n\le a^{-1/n}                               \tag{4}
$$
于最终弧的任意固定紧内段，$a=|e_i|$。此处及以下可沿 $n$ 的子列。

具体地，固定本轮所需的有限门槛 $B,\epsilon',\delta,c_1$，分别取 $B$ 大、其余小，目标是
$$
      \max_{\mathcal R_i} b_j<c_1 H_i^2,\qquad
               \max_{\mathcal R_i}H_j\le(1+\delta)H_i
                                                                    \tag{5}
$$
且 $H_i>0$，符号同 C149，$H_j=\Phi(h_j)$。先定足够小的 $Q$ 邻域，使 [C149 分配](crest.md#收取仍在原位置)在未出现 (5) 时的所有统一估计成立。它们只涉及上述四个固定门槛，若要再缩小该邻域，统一估计不受影响。取足够晚的一项 $P_n$ 在其中，并在 $P_n$ 附近选一小球，闭包仍留在该邻域。球可使所有聚点的 $\xi(P)$ 落在 $V_n$ 的一个相对紧子集内。由 C155 单射和聚点集连通，球可取到还有聚点在外。

在这只球内取从趋于 $P_n$ 的时刻开始的任意晚期首出段。若全部足够晚的段都没有 (5)，则在这批段上从每个第二种内点做 C149 的向上选择，再分配和取根。按 [C144 的固定邻域首出](kernel.md#在固定邻域排除首出)，全部 $r_j$ 一致趋零，所得绝对长度趋零。此处首出中心是 $P_n$，原函数和坐标仍用 $Q$，两端都已由 [C142 (4)](endpoint.md#附近聚点都在同一磁零层图上) 放在这一份零层上。故同样矛盾。

在这些有 (5) 的首出段上，$H_i$ 可取得任意小。确实由 [C139 (3)](epoch.md#正向行给沿途的共同标尺) 和 $m_i\gtrsim s_i^\xi$，
$$
          H_i\le C(r_i^{\gamma-\epsilon_1}+s_i^{-p}),
                       \qquad p>2 .
$$
这里 $\epsilon_1$ 为 C139 所用的固定小损失。$\mathcal R_i$ 含 $i$，故 $s_i^{-1}\le \sqrt{c_1}H_i$。将 $c_1$ 预取小，因 $H_i$ 共同有界，第二项被 $H_i/2$ 吸收，且 $i$ 的深度超过所需门槛。$r_i$ 在固定首出段中趋零，得所言。

让各轮门槛按 C149 趋于所需极限。在每一轮中先将实际时刻取得充分晚，使 $\sup r_j$ 足够小。整个首出段的实际柱位置 $\mathcal J^{-1}(q_j-p_0)\mathbf F$ 均在 $V_n$ 内且有余量，由该段内所有可能聚点和固定通道的连续性。还可使 $C_n\le (C_\Phi H_i)^{-1/n}$，$C_\Phi$ 预留 $a/H_i$ 的共同上盖。最终列沿用 C149 末节，弧上各紧内段的 $a_j\asymp a$，$d_j=d_i^{1+o(1)}$，$H_i\asymp a$。此处取 $\sup r_j$ 时还可按本轮固定的 $V_n$ 余量预留 [Ca7 (1)](../calibration/common.md#固定坐标) 的位置误差。确实在每个最终内点只需 $|x_j^\sharp-(q_j-p_0)\mathbf F|\le C d_j^{\rho-\epsilon_1}$，其共同常数按 C137 的最坏列使用，故可令 $(\sup r_j)^{\rho-2\epsilon_1}$ 小于该余量。于是 (4) 成立。若本轮所用 $P_n$ 跳过若干项，误差 $1/n$ 仍用该项的编号。

## 同一方向约束整条弧

在每个紧内段用 (4) 选 [C155 (2)、(6)](regular.md#同一纤维上的公共方向) 的 $u_{\xi_j}$，则它们一致趋向 $u$。由 [C154 (1)](spectrum.md#结论)，$g(\xi_j)=O(a^2)$，并有
$$
 \begin{aligned}
     |Dg(\xi_j)u_{\xi_j}|+
         |D\widetilde F(x_j^\sharp)\mathcal J u_{\xi_j}|
                                      &\le C a^{2-1/n},\\
       |D^2g(\xi_j)[u_{\xi_j},\cdot]|&\le 1/n,\\
       |\langle u_{\xi_j},G_1(\xi_j)g(\xi_j)\rangle|
                                      &\le C a^{2+2\delta_0-1/n}
 \end{aligned}
$$
其中 $\delta_0>0$ 为 C155 的固定指数。第二行给 $B_{\rm m}(u)=0$。由 [C153 (1)](jacobian.md#两种导数精度)，取 $u_j=L_{t_j}\mathcal J u_{\xi_j}\to u$，即得 (2)。特别在中心按 [C154 的磁压缩](spectrum.md#先分开两种谱压缩) 得 $M u=u,\ K u=0$。第三行除以 $a^2$，$G_1\to1$，各端的实际首项仍为 $-P_{\rm m}B(y(z))y(z)/2$，得到 (1) 第二行。

由[正底轨道与对称性](../extended/alphabet.md#真格与球图)，磁输入保持荷。正底能量三的各荷在该能量只有一条底线，低底荷的三次激发不在同一荷。因此 $B(u)e_O=\beta_O(u)e_O$，按荷正交得到平方和式。再用 [C147 (1)–(2)](curve.md#有界谱和读数) 的交叉块、$B_{\rm m}(u)=0$ 及 $y(z)=y_0+P_{\rm x}X(z)$ 得末行。
