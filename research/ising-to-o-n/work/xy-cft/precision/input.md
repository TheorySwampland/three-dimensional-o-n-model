# 不配准中心的整盒似然检验

**研究推导，待复核。** 取一个无非磁三次正底的磁聚点 $P$，$3<\alpha<D(P)$ 及[相应的真实访问邻域](../trial/rate.md)。令 $q$ 是这邻域中一份固定不动磁报告律。$p_j$ 是晚期同一规则的真实字母律，向粗为正。使用[平滑势](../analytic/commute.md)、[同一不动律的代表列](../trial/orbit.md)和[相对共同通道](../equator/overlap.md)。报告核保持空间立方对称。$r_P$ 和 $q$ 的磁三次秩均可任意。

## 共同上盖

固定 $1<\rho<2$ 和 $a\ge4$，令 $d\downarrow0$，$\mathscr L=\log(e/d)$。在需要的固定倍 $\mathscr L$ 步内假定
$$
    d_j=\sup_{n\ge1}(1+n)^{-a}
            d_{\rho,B_n}(p_j,q)\le C d .                            \tag{1}
$$
$d$ 不必等于当前层距离。所用最大、最小物理尺度只相差 $d$ 的固定负幂，到上述真实访问右侧的时间余量为 $\omega(\mathscr L)$。所有结论按先给定目标幂，再选择所需的窗口常数使用。

在任一留足窗口的层上，设 $p=p_j,\ \mu=(p+q)/2$，用[整盒比较](../trial/pair.md)的 $L$、$I$、$\Lambda=B_{8R}$，取
$$
                     R=\lfloor d^{-1/20}\rfloor .
$$
有 $V_i$ 只读 $i+B_{C L^4}$，$0\le V_i\le1$，$O$ 只读 $B_{2R}$ 外，$N$ 只读整表，满足
$$
 \boxed{\begin{aligned}
         p(V_i)+q(V_i)&\le d^{2/5},&
                \mu(O)&\le d^{1/5},& \mu(N)&\le d^A,\\
         |g_\Lambda|&\le C\left(d^{1/3}
                        +\mathbf1_O+\sum_{i\in I}V_i+\mathbf1_N\right).
 \end{aligned}}                                                       \tag{2}
$$
$A$ 可任意预定。

## 保留完整的三次项

在[势分解 (1)](../trial/flux.md#势的分解)中去掉 $J_3 V_0=O(d^\gamma)$ 的要求，改为
$$
 \begin{aligned}
        F_p^\sharp-F^*_j
           &=c_*+\sum_{\alpha'=1}^3
                              (\tau_{e_{\alpha'}}-1)Z_{\alpha'}+W,\\
        \|W\|_{s,q}&\le C d,\\
        \|W-U_3 J_3(F_p^\sharp-F^*_j)\|_{s,q}
                                             &\le C d^{\gamma_0},
                   \qquad 1<\gamma_0<\rho .
 \end{aligned}                                                       \tag{3}
$$
取 $s>1$ 充分靠近一，各层尾如原式。确实低带反推只对三以下使用，三次留在 $W$，高带照算。[整盒配对 (1)](../equator/reverse.md#结论)给该三次系数 $O(d)$，在 $q$ 的固定能带上 $U_3$ 的二阶上盖足够。若只需第二行也可用 $O(d\mathscr L^C)$，以下仍成立。$W$ 的指数尾用首行，未要求 $U_3$ 在各高阶有同样的尾。

用[局部检验 (1)–(2)](../trial/pair.md#三种检验)的证明，$t=d^{1/2}$，令 $V_i$ 为其 $B_i$ 的指标。只将小势概率费换为 $C d^{s/2}$。各局部概率因而至多 $d^{2/5}$。外圈付
$$
             C R^3 d^{2/5}
                  +C R^3(1+\mathscr L)^C d^{\rho/2}\le d^{1/5}
$$
由[体积界 (2)](../equator/sparse.md#结论)。其余之外 $|g_\Lambda|\le C R^3 d^{1/2}\le C d^{1/3}$，得 (2)。因此整表检验在任意秩已有正幂，不必除掉中心切向才能开始处理稀有项。

## 多壳处理的取值

固定 $0<x<1/(10000(1+a))$ 和充分小的 $\delta>0$，设
$$
  \delta<1/100,\qquad 20\alpha\delta<\alpha-3,\qquad
       k=\lceil x\log_b(1/d)\rceil,\qquad h=b^k .
$$
对 (2) 的 $V_i$，用[多道薄壳 (1)–(2)](../equator/detector.md#参数与结论)，该处取 $\varepsilon=x,\ \kappa=\rho-2/5,\ \eta=1/4$。给定任意充分大的固定 $B,A$，可取仅由同一细表 $i+B_{h^\delta}$ 确定的事件 $D_i$，满足
$$
 \boxed{\begin{aligned}
          q(D_i)&\le d^B,& p(D_i)&\le d^{2/5},\\
          p(V_i G)&\le p(\mathbf1_{D_i}G)+C d^{1/4}p(G)+d^A .
 \end{aligned}}                                                       \tag{4}
$$
$G$ 为任意 $[0,1]$ 值外部乘子，只读 $i+B_{2h^\delta}$ 外的真角和互不重叠的私有数。这里 $\eta>3/20$ 即足以处理 $\Lambda$ 的全部位置。后续只用 (4) 的真实全格式。
