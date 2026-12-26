# 固定平均到访数后的角增压倍乘

**研究推导，待复核。** 在[共同无向图](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)上保留两份总到访数的相对熵，可以将一次化学势倍乘的代价写成两个端点的普通相对熵与实际低偏移处的斜率。连续倍乘时，目前这种代价前面仍有一次放大倍数。

## 一次倍乘及其熵余项

在有限连通无环边图上取圆周角，键强为 $J_{ij}e^{(z_i+z_j)/2}$，其中 $J_{ij}>0$。记在实边表 $tA$ 所给纯虚角偏移下的对数配分为 $P_t(z)$，增量为 $a_t(z)=P_t(z)-P_0(z)$。这里 $z$ 是对数半径平方。以 $\mu_{t,z}$ 表示守恒箭头律，$N_i$ 为点 $i$ 的入箭头数，$\nabla P_t(z)=\mu_{t,z} N$。任意 $z,w$ 有
$$
 \boxed{\quad
   a_{2t}(w)\ge 4a_t(z)
       -2\big[P_0(w)-P_0(z)-(w-z)\cdot\nabla P_t(z)\big]
          +D(\nu_{t,z}\Vert\nu_{0,z}).
   \quad}                                                          \tag{1}
$$
其中 $\nu_{t,z}$ 是两份独立 $\mu_{t,z}$ 合并成的无向图律，保留编号无向边副本，不用其定向。

确实，在 $\nu_{0,z}$ 下令 $M$ 为无向图，$N(M)$ 为其逐点半度数。令 $U_t(M)$ 表示给定 $M$ 后，一份均匀合格定向在 $tA$ 上的条件矩母函数。同一套合并规则给
$$
     \frac{d\nu_{t,z}}{d\nu_{0,z}}=e^{-2a_t(z)}U_t(M),\qquad
     \mathbb E_{\nu_{0,z}} e^{(w-z)\cdot N(M)}U_t(M)^2
              =e^{P_{2t}(w)+P_0(w)-2P_0(z)} .
$$
只用第一套定向是两物理流同时偏移 $tA$，用两套相同偏移即两物理流分别偏移 $2tA$ 和零。以 $\nu_{t,z}$ 测试第二个对数矩母函数的熵变分，使用 $\nu_{t,z} N(M)=2\nabla P_t(z)$ 及第一式，即得 (1)。

## 连续倍乘

给定可实现的平均到访表 $n=\nabla P_t(z)$，置
$$
     D_n(w)=P_0(w)-w\cdot n+\sup_b(b\cdot n-P_0(b)),\qquad
     G_{k,t}(n)=\inf_b [a_t(b)+kD_n(b)]\qquad(k\ge1).
$$
则对任意实 $k\ge1$，
$$
             G_{2k,2t}(n)\ge4 G_{k,t}(n).                            \tag{2}
$$
取下确界点 $b$，记 $n_0=\nabla P_0(b)$、$n_t=\nabla P_t(b)$。有 $k n=n_t+(k-1)n_0$。说明下确界能达到：把所有变量限于到访表支撑的线性张成，零表也在支撑中。$n$ 在凸包的相对内部，因为给出了对全部支撑点均赋正概率的表的均值，任一非零支撑方向不可能在均值上达到上支撑值。故存在有限多个支撑点的凸包含 $n$ 的相对邻域。它们在所有固定偏移下有正权，直接取这些项可见 $P_t(b)-b\cdot n$ 与 $P_0(b)-b\cdot n$ 在所用子空间上一致随 $|b|\to\infty$ 趋于正无穷。这也给出了共轭项的有限性。

把 (1) 的 $z$ 改成 $b$。以 $N(M)$ 的线性试验作熵变分，得
$$
            D(\nu_{t,b}\Vert\nu_{0,b})
                       \ge 2D_{n_t}(b)\ge 2kD_n(b).
$$
第二步是 $n\mapsto D_n(b)$ 的凸性和 $D_{n_0}(b)=0$。从而
$$
        a_{2t}(w)+2kD_n(w)
                   \ge4a_t(b)+2kD_n(b)+2D_{n_t}(b)
                   \ge4G_{k,t}(n).
$$
对 $w$ 取下确界即得 (2)。

当 $K=2^j$ 且 $n=\nabla P_t(z)$ 时，$G_{1,t}(n)=a_t(z)+D_n(z)$。因此
$$
 \boxed{\begin{aligned}
 a_{Kt}(w)
   &\ge K^2 a_t(z)+K(K-1)D_n(z)\\
   &\qquad -K\left[
         D(\mu_{0,z}\Vert\mu_{0,w})
                        +(z-w)\cdot\nabla a_t(z)\right].
 \end{aligned}}                                                     \tag{3}
$$
这里 $D_n(w)-D_n(z)$ 恰为方括号。因而劣向增压的代价只在偏移放大前测量。若只用对数配分在 $w$ 处的凸性切平面，则需要测量放大后的 $\nabla a_{Kt}$。

## 有序偏移表

取[有序斜率估计](slope.md#结论)中的 $x\ge y$。用上两节的对数变量，置 $z=\log x$、$w=\log[(x+y)/2]$，逐点操作。则 (3) 给
$$
        \limsup_V V^{-1}\mathbb E\big[
              K^2 a_t(z)-a_{Kt}(w)\big]
                            \le C_\epsilon K t^{b_*-\epsilon} .
$$
事实上 $\partial_i a_t(z)$ 等于该文的 $x_i\partial_i a_t(x)$，而 $0\le z_i-w_i\le(x_i-y_i)/x_i$。普通箭头的相对熵用该文的双向界即可，因为普通到访期望逐点随半径不减。最后一个单调性直接对普通边强写作 $J_e\langle\cos(\theta_i-\theta_j)\rangle$，用 Ginibre 后按入射边相加再除以二。

这一界也可用于任意逐点介于 $(x+y)/2$ 与 $x$ 的表。若目标表更靠近 $y$，只要仍逐点不小于 $c x$，同一证明只改变常数。该式在有界放大率下给严格大于 $2/5$ 的误差幂次，但在 $K\asymp t^{-4/5}$ 处尚无所需的结论。要让它直接替换[角配分的交换](../center/exchange.md#角配分的交换)，须去掉 $K$ 的大部分损失。
