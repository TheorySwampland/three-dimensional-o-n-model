# 总精度增大时的共同半径

**研究推导，待复核。** [全阶条件矩列](weighted.md)的半径可以在总精度增加时保持不动，条件是每个方向都至少读到同阶精度。给出包括[两层后验](coupled.md)的统一上界。这里不用 W，也没有把固定精度时的收敛推广到任意增长速度。

## 结论

沿用[匹配报告的精度依赖](intensity.md)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点的指定热力学极限及 $3/2<\rho<2$ 宽二荷纪录。不预给真面。给定 $0<\kappa\le1$，考虑有限步自适应报告 $\mathcal F$，其实际总精度为
$$
                  \kappa T I\preceq\Theta\preceq TI,\qquad T\ge1 .
$$
$T$ 可随格距增大。$U$ 是原始磁信号，$A$ 是它的无条件协方差。$m,H$ 为按同一历史用先验 $\mathcal N(0,A)$ 计算的后验均值及协方差，$X=U-m$。置
$$
        V_D(X)=X^{\mathsf T}D X-\operatorname{tr}(DH).
$$
对任意固定 $1\le p<\infty$，存在独立于 $T$ 的 $d,r>0$，使
$$
 \begin{gathered}
      \Psi(X)=v^{\mathsf T}X+a V_A(X)+a' V_H(X)+V_D(X),\qquad
            \|v\|+|a|+|a'|+\|D\|_{\rm HS}\le d ,\\
      C_k=\mathbb E_P[e^{\Psi(X)}{:}X^{\otimes k}{:}_H\mid\mathcal F],
      \qquad
      \boxed{\quad
            \mathbb E_P\left(\sum_{k\ge0}\frac{r^k}{k!}
                         \|C_k\|_{\rm HS}^2\right)^{p/2}
                                \le e^{C_p T^\rho}.
          \quad}                                                    \tag{1}
 \end{gathered}
$$
$P$ 是真实律，参数可由记录选择，允许复数。给定历史取两份真实后验，$X_1,X_2$ 都减去 $m$。对 $Q=tI+L$，有独立于 $T$ 的 $\delta>0$ 使
$$
   \boxed{\quad
     \mathbb E_P\sup_{|t|+\|L\|_{S_3}\le\delta}
         \left|\det(I-HQH Q^{\mathsf T})^{1/2}
                    \mathbb E_P[e^{X_1^{\mathsf T}Q X_2}\mid\mathcal F]
         \right|^p\le e^{C_p T^\rho}.
     \quad}                                                         \tag{2}
$$
常数允许依赖 $\kappa$ 和原来的固定参数。

## 再读同阶精度

记匹配高斯律为 $Q_0$。在原试验后读出 $Y=U+Z/\sqrt T$，噪声独立。在 $Q_0$ 下
$$
      Y-m\mid\mathcal F\ \sim\ \mathcal N(0,H+I/T),
                    \qquad H\preceq I/(\kappa T).
$$
由[匹配正矩 (1)](intensity.md#结论)，原试验和含新读数的试验均有如下换律界。对任一记录函数 $J$，
$$
              \mathbb E_P |J|\le e^{C T^\rho}
                       \|J\|_{L^{q}(Q_0)},\qquad q=1+C_1 T,        \tag{3}
$$
取充分大的固定 $C_1$。给定记录的单位向量 $w$ 和二范数至多一的矩阵 $D$，用 $Y-m$ 的线性式及按 $H+I/T$ 扣均值的二次式估计 $w^{\mathsf T}X,V_D(X)$。在高斯下的协方差算子范数至多 $C_\kappa/T$，故取足够小的固定 $c>0$，用 (3) 和对新噪声的 Jensen 得
$$
      \mathbb E_P\big(e^{c|w^{\mathsf T}X|^2}
                   +e^{c|V_D(X)|}\big)\le e^{C T^\rho}.           \tag{4}
$$

## 两个可能有大二范数的核

写 $H_T=A(I+TA)^{-1}$，$F=A-H_T$。有
$$
       0\preceq A-H\preceq F\preceq A,\qquad
                \operatorname{tr}F^2\le\operatorname{tr}(F A)
                                 \le T\operatorname{tr} A^3\le C T .
$$
把 $D$ 换成 $F$ 或记录可测的 $A-H$，(4) 的二次式上界仍成立。事实上算子范数有界使指数系数仍可固定，(3) 右边的对数除原有费用外至多再付 $C q \|D\|_{\rm HS}^2/T^2\lesssim1$。故也有
$$
               \mathbb E_P e^{c X^{\mathsf T}F X}\le e^{C T^\rho}.
$$
原始信号有 $\mathbb E_P e^{c U^{\mathsf T}F U}\le e^{C T}$。用一份精度一的报告按[有界算子范数的二次式](envelope.md#从小核到固定秩)中的 (6) 比较。高斯积分的对数在固定小系数下只付 $C\|F\|_{\rm HS}^2$，再补回 $\operatorname{tr}(FA)$ 即可。由 $m=U-X$ 也就控制了 $m^{\mathsf T}F m$。

对 $m^{\mathsf T}H_T m$，先在参考律下补足总精度至 $TI$。其最终均值 $m_T$ 在参考下为协方差 $F$ 的中心高斯，给定原记录的条件均值是 $m$。由 Jensen 可用 $m_T$ 上界 $\mathbb E_{Q_0}\exp(c q m^{\mathsf T} H_T m)$。因 $H_T\preceq I/T$，固定小 $c$ 即可用高斯积分，取 $1/q$ 次幂后只付 $\exp(C\operatorname{tr}(H_T F))\le e^{C T}$。用 (3) 并合并上段得
$$
                    \mathbb E_P e^{c m^{\mathsf T} A m}
                                           \le e^{C T^\rho}.
$$
又 $\|A m\|^2\le C m^{\mathsf T}A m$，故取 (4) 中的单位方向为 $A m$ 的方向，得到 $m^{\mathsf T} A X$ 的同一小指数矩上界。

现在代入
$$
          V_A(X)=U^{\mathsf T}A U-\operatorname{tr}A^2
                -2m^{\mathsf T}A X-m^{\mathsf T}A m
                                +\operatorname{tr}(A(A-H)).
$$
右侧首两项合用[原图磁二次权 (4)](weighted.md#初图磁核的短距部分)，最后一项至多 $CT$。再用 $V_H=V_A-V_{A-H}$，所以对足够小且独立于 $T$ 的 $d$，全部允许的附加权都有 $\mathbb E_P e^{2p|\Psi|}\le e^{C_p T^\rho}$。需要更高固定阶时再将 $d$ 缩小即可。

## 读数阶数的费用

对任一记录可测的单位 $k$ 阶张量 $W$，令
$$
            J_k=\left\langle W,{:}(Y-m)^{\otimes k}{:}_{H+I/T}
                                                  \right\rangle .
$$
由条件高斯超收缩，参考律下的 $L^{2pq}$ 范数至多
$$
                    \left(\frac{C_\kappa p q}T\right)^{k/2}
                                                  \sqrt{k!}.
$$
此处 $q/T$ 一致有界。用 (3) 于 $|J_k|^{2p}$，按[全阶尾](weighted.md#全阶尾)取 $C_k$ 自身的共轭方向，将新噪声积去，得
$$
             \left\|\,\|C_k\|_{\rm HS}\,\right\|_{L^p(P)}
                                \le e^{C_p T^\rho} C_p^k\sqrt{k!}.
$$
先将 $p$ 提至至少二再求和即得 (1)。

最后在[纯跨层收缩 (3)](coupled.md#改成纯跨层的-wick-收缩)中取 $Q=tI+L$，按该文记要恢复的两个同层矩阵为 $F_i$。这次保留 $t^2 H$ 作为附加二次权，直接有
$$
                  \|F_i-t^2 H\|_{\rm HS}\le C\delta^2 .
$$
因为每个余项都至少含一份 $H$ 和一份三范数扰动，或至少含两份 $H$，而 $\|H\|_{S_3}\le\|A\|_{S_3}$。因此该文的分母离零和纯跨层合成均可按固定半径使用，(1) 取 $2p$ 阶即得 (2)。
