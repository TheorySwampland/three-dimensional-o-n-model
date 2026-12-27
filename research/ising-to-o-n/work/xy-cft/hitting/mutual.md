# 三球面强场态在互离磁帽上的量子互信息

**伸缩不动磁聚点上的推导，待复核。** 取[三球面源态](hemisphere.md) $\xi_T$，$T\ge1$，$\nu=1/(3-h)$。在原赤道 $S^2$ 取两只闭包有正距离的开球帽 $C_1,C_2$，读各自因果发展的磁代数 $M_1,M_2$。先要求两帽中心对跖且半径严格小于 $\pi/2$，也可取其中任意子片。则
$$
      \boxed{\quad I_{\xi_T}(M_1:M_2)\le
                                    C e^{-c T^\nu} .\quad}         \tag{1}
$$
这里 $I$ 可取任意有限维量子输出上的上确界，常数与输出大小及不动场无关，允许依赖两帽余量。未给一般有条件的互信息，也没有将额外物理荷放回两只帽。下文不使用当前态在任一侧有绝对熵。

## 一枚近似秩一的矩阵

对两槽任意有限矩阵输出，记 $\rho$ 为联合态，$Q=a_1\otimes a_2$ 为[两份外段参考](transfer.md#端部参考与结论)。在两边支撑上记
$$
               P=Q^{-1/4}\rho Q^{-1/4}.
$$
把 $P$ 作为 Hilbert–Schmidt 张量，记展开矩阵的奇异值为 $\sigma_i$。有
$$
          \|\rho\|_{2,Q}=\|P\|_2,\qquad
          \|W\|_{2,Q}:=\|Q^{-1/4}WQ^{-1/4}\|_2.
$$
$P$ 与两个单位向量 $a_i^{1/2}$ 缩并为一。将其中一槽缩并后得到另一边缘的加权版本。因此
$$
     \|\rho-\rho_1\otimes\rho_2\|_{2,Q}
             \le C \|P\|_2
                      \left(\sum_{i\ge2}\sigma_i^2\right)^{1/2}.   \tag{2}
$$
确实，在两边分别以 $a_i^{1/2}$ 为第一个基向量，$P$ 的首元为一。相减后的各矩阵元就是包含首行首列的二阶子式。其平方和至多是二次外幂的 Hilbert–Schmidt 范数平方 $\sum_{i<j}\sigma_i^2\sigma_j^2$。

将两帽放在 $v<-\delta$ 和 $v>\delta$，$v=-\operatorname{arctanh}x_1$。由[两帽间的端部传递 (1)](transfer.md#端部参考与结论)及[球柱时间依赖的迹界 (6)–(7)](heat.md#时间依赖的强度)，对 $T$ 充分大，
$$
  \begin{aligned}
       \|P\|_2
              &\le N_\delta^{-1} e^{C\delta^{-2}},\\
       \left(\sum_{i\ge2}\sigma_i^2\right)^{1/2}
              &\le N_\delta^{-1}
                          e^{C\delta^{-2}-c_1\delta T^\nu}.
  \end{aligned}
$$
此处 $c_1>0$ 对 $0<\delta<1/4$ 一致，因为整个中段的场强都在 $T$ 的固定正倍数内。由[两端精确代价 (1)](cost.md#结论)，
$$
                \log N_\delta^{-1}\le C\delta^3 T^\nu+o(T^\nu).
$$
先取固定 $\delta$ 足够小，再送 $T$ 变大，(2) 左边即至多 $C e^{-cT^\nu}$，记这个上盖为 $\epsilon$。在固定的有界 $T$ 区间只需第一条 Hilbert–Schmidt 界，$N_\delta$ 由[压强差 (5)](cost.md#两端费用的精确相消)及体压强有共同正下界。热迹上界在场强低于一的部分直接按[齐次迹界 (1)](heat.md#结论)逐段作 Schatten 插值即可。

## 不用真实边缘的逆

写 $b_i=(1-u)\rho_i+u a_i$，$0<u\le1/2$，$Q_u=b_1\otimes b_2$。由 $Q_u\ge u^2 Q$ 及逆平方根单调，
$$
     \|\rho-\rho_1\otimes\rho_2\|_{2,Q_u}\le\epsilon/u .
$$
又 $b_i\ge u a_i$ 且 $b_i\ge(1-u)\rho_i$，所以
$$
     \|\rho_i\|_{2,b_i}\le(1-u)^{-1/2},\qquad
     \|a_i\|_{2,b_i}\le u^{-1/2},\qquad
     \|b_i-\rho_i\|_{2,b_i}\le C\sqrt u .
$$
前一项直接用 $b_i^{-1/2}\rho_i b_i^{-1/2}\le 1/(1-u)$ 即可。由张量差展开得到
$$
                 \|\rho-Q_u\|_{2,Q_u}
                           \le \epsilon/u+C\sqrt u .
$$
用[二次相对熵上界](../membrane/quarter.md#两盘的带权矩阵估计)，
$$
                 I_\rho(1:2)\le D(\rho\Vert Q_u)
                             \le \|\rho-Q_u\|_{2,Q_u}^2 .
$$
取 $u=\min(1/2,\epsilon^{2/3})$，即得 (1)。证明没有按输出维数计量共同参考的误差。

这里使用的分离是由一张大圆给出，且两端离大圆有固定正距。因而对两只不必对跖的小帽，只要满足此分离同样成立。对任意半径的同心内外盘或一般相交分区，不能直接把三球面常数源的此态当作共形真空换图。
