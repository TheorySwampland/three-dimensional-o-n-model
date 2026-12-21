# 所有普通上纪录都自动二荷合格

**研究稿，待复核。** 三维最近邻临界自由 XY，假设磁窗 Wick 条件 W。采用[普通单臂的相对损失](arm.md)的 $a_r,g_r,b_r,q_r,t_r,\tau_r$。固定 $2/3<\delta\le2$ 和常数 $C_0$，只在给定二进半径 $R$ 要求
$$
       \frac{X_r}{X_R}\le C_0(r/R)^\delta
                               \qquad(1\le r\le R).                 \tag{1}
$$
允许有纯接触协方差的其它子列。没有预先要求在任意两个内半径间比较。

## 结论

对每个固定 $4-3\delta/2<\rho<3$ 且 $\rho>3/2$，有
$$
 \boxed{\quad
         t_R\asymp q_R,\qquad
         b_r\lesssim_\rho (R/r)^\rho b_R\qquad(1\le r\le R).
 \quad}                                                             \tag{2}
$$
常数与 $R$ 无关。特别对通常的上纪录 $\delta=3/2$ 可取任意 $\rho>7/4$ 小于二。于这些半径可同时使用[完整磁链](../branch/identity.md)、[有序时钟](../branch/palm.md)、[任意停止的稀疏集估计](volume.md)及[无起点快离](../clock/start.md)。既有[全尺度传递](../spectrum/transfer.md#普通二点与荷二的区间比较)的无纯接触前提在这一应用中可去掉。

### 先用普通臂归一

由 (1) 先舍掉一个充分小固定倍数的内盒，可得 $g_{cR}\gtrsim a_R$，用 $g_{cR/2}\lesssim a_R$ 和轴向对数凸性向外推得 $g_R\asymp a_R$。取
$$
             4-3\delta/2<\nu<\rho,\qquad \nu>3/2 .
$$
用[单臂区间估计 (1)](arm.md#按磁化率付费)，取 $\epsilon<\nu-(4-3\delta/2)$，对每个二进 $u\le R$ 有
$$
 \begin{aligned}
  P(ue_1)=a_u\tau_u
       &\lesssim a_R t_R (R/u)^\epsilon
                              (a_u/a_R)^{3/2}(u/R)^{1/2}\\
       &\lesssim g_R t_R (R/u)^\nu .
 \end{aligned}                                                       \tag{3}
$$
这里 $P$ 是普通无限单臂的一访概率。对任一二进 $r\le R$，在 $u\le r$ 二进数上最大化 $u^\rho b_u$。该 $u$ 二荷合格于 $\rho$，由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)有 $b_u\lesssim P(ue_1)$。故
$$
          b_r\le (u/r)^\rho b_u
              \lesssim g_R t_R (R/r)^\nu (u/r)^{\rho-\nu}
              \le C g_R t_R (R/r)^\nu .                             \tag{4}
$$
这一步只在**内侧实际达到二荷纪录**处调用合格性。一般整数半径以轴向单调性填入。(4) 包含 $b_R\lesssim g_R t_R$。

### 再恢复大端的二荷

[普通臂的一访上界 (1)](../../embedding/association/residence-power.md#结论)用于 $R$，其平滑指数取 $\rho-3/2$，给出
$$
       g_R t_R=P(Re_1)
          \lesssim \max_{r\le R,\ r\text{ 二进}}(r/R)^\rho b_r .
$$
由 (4)，右侧各项至多 $C g_R t_R (r/R)^{\rho-\nu}$。因此最大化的 $v$ 必满足 $v\ge cR$、$b_v\gtrsim g_R t_R$。在 $v/2$ 再用 (4) 有 $b_{v/2}\lesssim g_R t_R$。若 $v$ 充分大，$b$ 轴向对数凸，外推至 $R$ 即得 $b_R\gtrsim g_R t_R$。有界例外改变常数即可。由 (4) 得 (2)。

## 同时取向内与向外比较

即使允许纯接触列，[宽横窗的选列 (3)](../spectrum/slab.md#选原始半径)也给出了 $\delta=3/2$ 的上纪录，并在同一列有 $X_s/X_R\lesssim(s/R)^\lambda$ 对 $s\ge R$，某个 $\lambda<2$。因此可在满足 (2) 的列上同时要求磁极限没有接触项、没有无质量原子。若某列在这些条件下的极限不是单一质量，则[分隔带零时间判据](../clock/screen.md)适用。只有单一正质量时，局域逆核没有给出这一零时间事件。

还可以在 $p_+=\limsup\log X_R/\log R>3/2$ 时把 $\delta$ 取成 $(3/2,p_+)$ 中任意固定值，向外取 $p_+<\lambda<2$。先在 $X_R/R^\delta$ 向上破纪录，再从该处起最大化 $X_s/s^\lambda$，仍是向内纪录。这给出所有固定倍率的完整处方，但并未排除单一正质量，亦未推得原格点上每个足够大的半径都满足 (1)。
