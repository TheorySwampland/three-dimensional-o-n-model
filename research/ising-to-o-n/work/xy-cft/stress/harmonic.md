# 任意多角度组成的单个谐波

**条件定理，研究推导待复核。** 取[小接线的扭转界](hole.md)的前提。$B\subset Q_s$，$A=\partial Q_R$，$1\le s\le R/8$。可以在含这些点的有限自由子图中计算，或取全格自由态。令 $k=(k_x)_{x\in B}$ 为任意整数荷，
$$
           Z_k=\exp\left(i\sum_{x\in B} k_x\theta_x\right),
           \qquad m=\left|\sum_x k_x\right|,\qquad t=T(B,A).
$$
用 $E_a$ 表给定 $A$ 的自旋角为 $a$ 后的条件均值，$E_0$ 对应全部同向。以下常数与点数、各个荷及其位置无关。

* $m>0$ 时，对所有边界值有
  $$
       \boxed{\quad |E_a Z_k|\le e^{t^2}\frac{t^m}{m!}
                        \le C\frac{(C\sqrt{s/R})^m}{m!}.\quad}      \tag{1}
  $$
* $m=0$ 时，
  $$
      \boxed{\quad
       \|E[\operatorname{Re}Z_k\mid A]-E\operatorname{Re}Z_k\|_1
                    \le C t^2\le C' s/R .\quad}                     \tag{2}
  $$
  更具体地，逐边界有 $\operatorname{Re} E_a Z_k-E Z_k\le C t^2$。整个复谐波有 $\|E[Z_k\mid A]-E Z_k\|_2\le C t$。未对 (2) 的反方向给出逐边界的二次损失。

两式只用相对转角与增边比较。尤其，原始一圈 $J,F_{12}$ 的[自由壳预测](fixed.md#两个测试)由 (2) 先得 $O(R^{-1})$。目标 $O(R^{-3})$ 还需进一步利用空间符号。这里没有在 $\ell^1$ 系数不受控时将单谐波估计推广为任意有界函数估计。

## 非零总荷

由[有相位的余弦比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，$|E_a Z_k|\le E_0 \operatorname{Re} Z_k$。在已给定 $A$ 全同向的图中继续增加 $B$ 内的星形边，后一个期望只增不减。所用的 Ginibre 比较对任意整数向量的余弦成立。具体取两个副本，两个余弦之差的乘积给出协方差的两倍。对和差角展开共同的 Boltzmann 权，所有积分是同一实积分的平方乘非负系数；正外场也只是余弦项。因此可一直加到 $B$ 锁为一枚自由方向。此时 $Z_k$ 只读这个角的第 $\pm m$ 次谐波。

记两组端点的相对角配分为 $F(\cos\alpha)$。按[转角乘积](../../lee/phase/angle.md#相对转角的零点)，在有限逼近中将 $F(\cos\alpha)$ 除以 $F(0)$，令 $z=e^{i\alpha}$，得
$$
         \prod_l\left(1+\tfrac{q_l}2(z+z^{-1})\right),
        \qquad q_l=\frac{p_l}{1-p_l}\le2p_l,
        \qquad t_*=\sum_l p_l\longrightarrow t.
$$
零次系数至少为一，所有系数被 $\exp(t_*(z+z^{-1}))$ 对应系数逐项支配。故第 $m$ 次系数除以零次系数至多
$$
            \sum_{u\ge0}\frac{t_*^{m+2u}}{u!(m+u)!}
                   \le \frac{t_*^m}{m!}e^{t_*^2}.
$$
先对有限正场再送钉扎，角积分及曲率都收敛。这就证明 (1)。

## 零总荷

令 $W=\exp(\operatorname{Re}Z_k)$。给原图加一项 $\cos(\sum k_x\theta_x)$，这仍是具有非负耦合的整数向量余弦势。按增边比较，$A$ 全对齐处的密度只会上升。在加过这项的图中再将 $B$ 内全部角锁在一起，同一密度仍只上升。因总荷为零，锁定后新增相互作用成为常数。所以[自由角接线 (3)](hole.md#自由角的接线)给
$$
                         1\le E_0 W/E W\le e^{t^2} .
$$
另一方面，对每个 $l\ge1$，均有 $E_0\operatorname{Re}Z_k^l\ge E\operatorname{Re}Z_k^l$，直接对边界比较取平均即可。$W$ 的余弦级数系数非负，第一次系数为 $2 I_1(1)>0$。因此
$$
     0\le E_0 Z_k-E Z_k\le
              \frac{E_0W-EW}{2I_1(1)}
              \le\frac{e(e^{t^2}-1)}{2 I_1(1)} .
$$
其中 $E_0 Z_k,E Z_k$ 均为非负实数。给任意边界 $\operatorname{Re} E_a Z_k\le E_0 Z_k$，而中心化后的正负两部分有相同均值，得到 (2)。最后
$$
       E|E[Z_k\mid A]-E Z_k|^2
         \le (E_0 Z_k)^2-(E Z_k)^2
         \le 2(E_0 Z_k-E Z_k)
$$
给复读数的二阶结论。所有常数都用到 (1) 中 $t$ 的一致有界性。
