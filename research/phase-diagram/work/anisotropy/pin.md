# 固定一处单轴振幅后的纵向比较

**研究推导，待复核。** 取 [四分量的纵横响应](response.md) 的模型、参数和纵向单项式 $F$。结合 [横向旋转](transverse.md)，本页把 [二、三分量的逐键比较](../axis/comparison.md#结论) 完整推广至 $N=4$。对 $e=ij$，
$$
     \boxed{\qquad 0\le B_i\asymp B_j\asymp A_e\asymp T_e,\qquad
                         T_e\le3 A_e .\qquad}                         \tag{1}
$$
常数只依赖 $l,L,D$。也可对 $F$ 取任意非负系数的纵向多项式。不需要三分量背景的两键正关联。

## 一处振幅与两块方向

只固定 $z=|X_i|\in(0,1)$，写 $X_i=z\sigma_i$。求纵向读数时可令
$$
             (Y_i,Z_i,W_i)=(\sqrt{1-z^2},0,0).
$$
这是因为对所有其余自旋同时作横向旋转不改变积分。$\sigma_i$ 仍用公平先验。其余点拆成 $XZ$ 与 $YW$ 两块圆周，第一块另加符号 $\sigma_i$。触及 $i$ 的作用在条件图中变成
$$
 \sum_{k\sim i} J_{ik}z\,\sigma_i X_k+h_i z\,\sigma_i
                +\sum_{k\sim i} K_{ik}\sqrt{1-z^2}\,Y_k ,
$$
省去了常数 $u_i z^2$。第一块的符号可在 [双副本公式 (1)](replica.md#允许的读数) 中用半径固定为一的额外圆周表示，在其第一坐标加正的平方势并令系数趋于无穷。先归一化该处单点律，极限就是公平符号。触及它的作用只使用第一坐标。

因此给定 $z$ 后各纵向单项式非负均值，任意两者协方差非负，与第二块的 $Y_k$ 协方差非正。增大 $z$ 同时增加了第一块系数、降低了第二块系数，测试中显含的 $z$ 幂也增加。于是所有纵向单项式的条件均值都非降，尤其
$$
 G(z)=\mathbb E[F\mid z],\qquad H(z)=\mathbb E[X_i X_j\mid z],
                   \qquad Q(z)=\mathbb E[X_j^2\mid z] .
$$

## 对一个系数微分两次

仍固定 $z$，在上述条件图中记
$$
         T=\sigma_i X_j,\qquad w=J_{ij}z .
$$
把 $T$ 在指数中的系数单独改为 $s\in[w/2,w]$。以下条件图中的下标 $s$ 表示只改这一项。令
$$
         D(s)=\operatorname{Cov}_s(F,T),\qquad
         B(s)=\operatorname{Cov}_s(F,X_j^2).
$$
两者均非负，且
$$
          B(s)\le C B(w).
$$
确实，乘上对应配分的平方后，$B(s)$ 关于 $s$ 有非负 Taylor 系数。对 [双副本展开](replica.md#逐点展开) 使用两个第一类差 $F^-,(X_j^2)^-$，再把 $s(T+T')$ 作幂展开即可。额外圆周的单点归一化因子不随 $s$ 变。配分之比至多 $e^{w-s}$，故常数可与额外单点势无关地取到，继而送至符号极限。

第一次微分给 $\partial_s\langle F\rangle_s=D(s)$。第二次用 $T^2=X_j^2$ 得
$$
           D'(s)= B(s)-2\langle T\rangle_s D(s)
                         \le C B(w).
$$
故
$$
 \begin{aligned}
        z D(w)
            &\le \frac{2z}{w}\int_{w/2}^w D(s)\,ds+C zw B(w)\\
            &\le C'[G(z)-G(z/2)]+C' B(w).                            \tag{2}
 \end{aligned}
$$
末步从 $w/2$ 的条件图再把 $z$ 降到一半，保持这条边的系数已是 $w/2$。其余改变都使均值不增。这里用到 $J_{ij}\ge l$。只估 $D$ 在一点的导数，直接积分可能在 $z=1$ 处损失一个 $1-z$。第二次微分把这个损失换成另一端的平方响应。

## 去掉条件

$z$ 的边缘密度与 $\sqrt{1-z^2}$ 一致可比，因为给定其余所有自旋时该点仅有有界振荡的作用。因此
$$
      \mathbb E[G(z)-G(z/2)]\le C\operatorname{Cov}(G(z),z^2)=C B_i,
      \qquad
      \operatorname{Cov}(G(z),H(z))\le C B_i .
$$
对第一个不等式，按 $G$ 的增量积分，阈值 $s$ 只需
$\Pr(s<z\le2s)\le C\Pr(z\le s)\Pr(z>s)$ 和上下段平方条件均值差的一致正下界，见 [标量比较](../axis/comparison.md#标量比较)。第二个不等式同理，$H$ 有界即可。又由于 $G,Q$ 同增，
$$
                    \mathbb E B(w)=B_j-\operatorname{Cov}(G,Q)\le B_j.
$$
对 (2) 取平均得到
$$
         A_e=\mathbb E[z D(w)]+\operatorname{Cov}(G,H)
                      \le C(B_i+B_j).
$$
与 [横向响应 (1)](transverse.md) 合用即证 (1)。

## 三种扰动的传递

三维齐次模型中，$\beta$ 取任一正紧区间。存在 $t_0,c,C>0$，使 $0<t\le t_0$ 时，$m_X(\beta+t,\beta,0)$ 和 $m_X(\beta,\beta-t,0)$ 都夹在
$$
                m_X(\beta,\beta,c t)
         \quad\text{与}\quad
                m_X(\beta,\beta,C t)
$$
之间。证明与 [横向传递 (6)](transverse.md#两个扰动的等价) 相同。由单调性，三者出现任意弱有序等价，三者具有统一的线性下界也等价。此外，单点易轴的下界还可传到 [斜率小于 $1/3$ 的增键](response.md#传递单点易轴)。

上述推导只固定一处 $|X_i|$。若要在许多点依次固定振幅，通常不能把这些点的横向向量同时转到同一根正轴。因此尚不能由本页作出 [自适应揭示](../disorder/axis.md#有限图和揭示不等式) 所需的全部条件比较。
