# 对数访问中的极小参照事件

**研究推导，待复核。** 沿[整盒加权比较](../trial/weight.md)所用的实际字母轴。记 $p_j$ 为第 $j$ 层的实际字母律，$j$ 增大表示变粗。$q$ 是同一个不动磁参照。实际格胞由全格真角和各自私有数得到，同一规则下相邻两表可联合读取，整份私有通道从细向粗生成。$p$ 表这种实际联合律，也表真角律。$\mu$ 只在两律等权混合时使用。$d\downarrow0$，$\mathscr L=\log(e/d)$，$1<\rho<2$。

## 输入及参数

* 基点 $P$ 无非磁三次正底。故有
  $$
         3<\alpha<D(P)=\inf\{d_\chi(P):\chi\ne1,\ d_\chi(P)\ge3\},
  $$
  见[完整热迹](../copy/purity.md)及[传递的幂](../trial/rate.md)。访问在选定的小邻域内，需用的每个固定倍 $\mathscr L$ 时间窗到两侧余量仍是 $\omega(\mathscr L)$。所用不动参照可以来自这邻域内另一磁场。所有原格半宽均须乘上相应层的原格格胞宽度。给出半宽为非整数时可在各处取整，以下各尺度留有幂次余量。
* 在上述任一固定倍的窗口中 $d_j\le C d$，且有[实际势分解 (1)](../trial/flux.md#势的分解)，可取 $\gamma_0$ 预先充分接近 $\rho$。只需在有限多个事先选好的 $O(\mathscr L)$ 时刻用分解，上盖对这些时刻共同。$q$ 在固定柱上有[磁球面低带高阶矩](../multiplication/weak.md#固定带以上的预测)和完整磁球面预测。
* 取 $\rho/\alpha<y<\rho/3$，再取 $\max(3y,3\rho/4)<a_*<\rho$。选 $0<\delta<1/100$ 充分小使
  $$
          \alpha-3-(4\alpha+12)\delta>0.
  $$
  随后定 $\varepsilon>0$ 充分小并置
  $$
   k=\lceil\varepsilon\log_b(1/d)\rceil,\qquad
       h=b^k\asymp d^{-\varepsilon},\qquad
       \kappa=8\varepsilon\delta,\qquad R=\lfloor d^{-y}\rfloor .
  $$
  要求
  $$
   \alpha(y-(1+3\delta)\varepsilon)>\rho,\quad
    a_*+3\kappa<\rho,\quad 3y+3\kappa<\rho,\qquad
            \varepsilon<1/(10000(1+a)).
  $$
  $a$ 是对数访问的距离权。后文的 $d$ 幂误差可预定为 $d^{100}$，需要时先以更大固定幂估计再对位置求和。
* 使用[局部截幅 (1)](../trial/weight.md)时用此 $R,\kappa$。要求 $\gamma_0>\rho-\kappa/2$，在这一步和 $d_j$ 上盖以前固定上述指数。$V_i$ 的支撑只有 $\mathscr L$ 的固定次幂，$p(V_i)+q(V_i)\le d^{\rho-\kappa}$。

## 只对一种事件取上确界

定义 $\mathcal A_j$ 为所有只读第 $j$ 层 $B_{h^\delta}$ 的字母事件 $E$，满足
$$
                    q(E)\le d^{40}.
$$
允许任意平移，同时平移下面的壁。由[覆盖数 (2)](../equator/sparse.md#结论)，
$$
       p_j(E)\le2q(E)+C h^{3\delta}d^{\rho-o(1)}
                      \le d^{\rho-\kappa}.                          \tag{1}
$$
在 $p>2q$ 部分用 $|g|>1/3$，故只付混合距离的 $\rho$ 次幂。

记
$$
    M_j=\sup_{E\in\mathcal A_j}m_{h^{4\delta}}(\mathbf1_E).
                                                                    \tag{2}
$$
即以一格 $j$ 层格胞为单位，在[四倍自由盒](../equator/remainder.md)中读同一事件。私有实验只取自身条件平均。初步有 $M_j\le1$。我们要得到
$$
             M_j\le d^{\rho+c}+d^c M_{j-k}                           \tag{3}
$$
其中 $c>0$ 可很小，但只依赖已选定的指数和一次真实传递。需要时缩小 $c$ 吸收固定系数。这样迭代固定多步即可，不需要令 $j$ 穿过整个真实历史。若 (3) 成立，结论包括这些事件本身在真实律上亦有 $p_j(E)=O(d^{\rho+c'})$，由[单向删边](../smoothing/box.md#定理)。

## 壁范数的两个读法

以下均以 $j-k$ 层为单位，所以 (2) 左边用半宽 $h^{1+4\delta}$，右边用 $h^{4\delta}$。用
$$
     \mathbb P_*=\text{中心相同、半宽 }4h^{1+4\delta}
                          \text{ 的自由盒概率}
$$
并保留内部完整的私有通道。对 $E\in\mathcal A_j$，有 $m_{h^{1+4\delta}}(\mathbf1_E)=\mathbb P_*(E)$。确实给定中壁后，两个图的内核相同。各尺度以实际原格取整，特别同一张壁从两端计数时始终用同一原格半宽。

设 $X$ 只读半宽 $r$ 内部，$0\le X\le1$，$\widetilde r/r$ 至少为 $d$ 的一个固定负幂。由[真实二阶起步](../analytic/remote.md#任意三以下幂)中先取任意高幂的[单镜到整壁估计 (11)](../screen/crossbox.md#任意幂的传递)，有
$$
              m_{\widetilde r}(X)\le C\sqrt{p(X)}+d^{100}.
                                                                    \tag{4}
$$
只须 $m_r(X)\le1$，每张远镜上用真实二阶即可。以下 $\widetilde r/r$ 的这个幂可以很小，但所需的各种选择一共只有固定多种。
