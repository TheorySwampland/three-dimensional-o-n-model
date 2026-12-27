# 在短的对数段内把一份原势差传成小的一阶

**研究推导，待复核。** 使用[原势差及窗口](subthree.md)、[完整三次投影](dilate.md)与[共同通道](../analytic/carrier.md)。只需真格有访问余量，且同一规则的真实报告有共同正底、平均指数分隔及所引真壁零和收缩。允许任意非磁荷。置 $k=\lfloor x L\rfloor$，$x>0$ 固定充分小，$Z=T-q_0(T)$，$\mathcal P_{k:0}=\mathcal P_{k-1}\cdots\mathcal P_0$。则有
$$
 \boxed{\qquad
           \|\mathcal P_{k:0} Z\|_{1,q_k}\le d^{c(x)} ,
                                    \qquad c(x)>0.
         \qquad}                                                    \tag{1}
$$
可先统一选 $\kappa>0$，再取 $3x\log b<\kappa/4$ 并限制在既定窗口。起始 $Z$ 的模仅需 $d^{-o(1)}$。

## 真角传递

令 $S_j=sb^j$，$r_j=\epsilon S_j$，取[真实壁](../analytic/mobile.md#场模板及移动投影)的固定 $\epsilon>0$。$A$ 是 $Z$ 给真角后的平均。置
$$
      X_j=b^{3j}E_\mu[A\mid \partial Q_{r_j}] .
$$
这里 $Q$ 改用原格。对任意 $h=\lfloor yL\rfloor$ 且 $0<y<x$，当 $h\le j\le k$，
$$
         m_{r_j}(X_j)\le C b^{-\zeta j}d^{-o(1)}
                                      +C b^{3j}d^{\kappa-o(1)}.     \tag{2}
$$
确实起始 $32ns$ 壁的至三系数由[全带投影 (1)](dilate.md)控制，正向传递最多只损失 $d^{-o(1)}$。高于三的余项由[高带衰减 (3)](terminal.md#扣尽全带后的衰减)及支撑内含，费用
$$
            C b^{3j}(n/b^j)^{3+2\zeta} d^{-o(1)} .
$$
这给 (2)。没有从真格上去掉任何磁层，也没有把至三层和整份磁空间混同。

## 报告与私人部分

这里只传一次初始差，不需不同起点的低层系数用同一组位移。取[位移集合](../analytic/carrier.md#两种位移集合)中的 $D_{j,0}$ 一种。在 $h$ 层有
$$
        \mathcal P_{h:0}Z=\mathfrak A_h^0 X_h+\mathfrak I_h V_h,
        \qquad \|V_h\|_h\le C b^{3h}d^{-o(1)} .                    \tag{3}
$$
确实按[第一份分解 (2)](../analytic/phase.md#第一份分解)直接在 $D_{h,0}$ 平均 $A$，不拆为微观格位平均与差。根私有数交叠时加零和核，壁预测改动时再加零和核；其余报告不改。起始支撑半宽 $O(ns)$，与 $r_h$ 比值趋零，满足该分解的余量。估计只用原模及 $b^{3h}$ 份平移，即使不用一阶起步亦可。

精确延续 (3) 至第 $k$ 步，按[真实整步 (1)](../analytic/carrier.md#两种位移集合)，物理部分恰为 $X_j$，另有
$$
            \|V_{j+1}\|_{j+1}\le
                   \tfrac12\|V_j\|_j+C m_{r_j}(X_j).
$$
取 $y>0$ 小到 $3 y\log b<(x-y)\log 2/2$，(2) 与 (3) 遂给 $\|V_k\|_k+m_{r_k}(X_k)\le d^{c(x)}$，允许减小指数。实际一阶由这两份自由一阶上盖及[末层读数 (2)](../analytic/carrier.md#两种位移集合)给出。程序本身的模至多 $b^{3k}d^{-o(1)}$，终端空间尾在任一固定矩有 $d^{-C} e^{-c m}$ 的第 $m$ 层上盖，由[终端环](../relative/reverse.md#固定输入的空间层尾)或该页 (2) 及插值。这就得到 (1)。
