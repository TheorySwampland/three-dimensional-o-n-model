# 条件角增压对半径的导数和稀疏系数

**研究推导，待复核。** 用[两平面交换](exchange.md)的 $\mu,\lambda_k,D_t,P(t)$。本页量化其中一份真实倾斜下，条件角对数增压对各点半径的导数。这里不要求 $m_*=0$。普通键强、给定点的度数都有固定上界，更一般的固定时间偏移表也可用前半部分。

## 可预测系数

固定平面 $k$，写 $x_i=x_{ik}$，$a=a(x,t)$。把 $\lambda_k$ 用原条件核补全为自旋律，仍记 $\lambda_k$，零偏移原自旋律记为 $\mu$。全自旋密度比恰为 $e^{a-VP(t)}$。将点分成固定 $c$ 个独立集，每组内取任意次序。允许非负有界系数 $d_i$ 读取所在组以外全部自旋和本组中排在 $i$ 之前的自旋。则
$$
  \boxed{\quad
    0\le \lambda_k\sum_i d_i\, x_i(1-x_i)\partial_{x_i}a
      \le C\sqrt{D_t\,\lambda_k\sum_i d_i^2}
      \le C\sqrt{V [P(2t)-4P(t)]\,\lambda_k\sum_i d_i^2}.
     \quad}                                                        \tag{1}
$$
常数可依赖 $c$。第一项非负由[条件角的增边导数](exchange.md#半径平方的单纯形)。最后一步用 $a(x,2t)\ge4a(x,t)$，在 $P(2t)$ 上取 $\lambda_k$ 作熵变分，得 $V[P(2t)-4P(t)]\ge3D_t$。

令 $P_k$ 为对应二维平面投影，$v_i=(P_k s_i-x_i s_i)/2$ 为切向量场。于是 $v_i(x_i)=x_i(1-x_i)$。记 $H$ 为原图指数，置
$$
           U_i=-\operatorname{div}_{S^{N-1}}v_i-v_i(H).
$$
它只读 $i$ 和邻点，一致有界，在原图给定其余点后均值为零。在 $\lambda_k$ 中对 $i$ 积分分部得
$$
          \lambda_k[d_i U_i]
             =\lambda_k[d_i x_i(1-x_i)\partial_{x_i}a].
$$
$\partial_{x_i}$ 在内点使用，给定图的条件角配分是每个 $x_i$ 的整函数，因为只有守恒箭头项，非负实轴上没有零点。

固定一组 $I$，在原图给定组外后，$(d_i U_i)_{i\in I}$ 为鞅差。给定此前的读数，$d_i$ 已知，可用有界量的指数矩，故任意 $b>0$ 有
$$
       \mu\exp\left(b\sum_{i\in I}d_iU_i
                          -C b^2\sum_{i\in I}d_i^2\right)\le1 .
$$
熵变分后对 $b$ 优化，并对组用 Cauchy 即得 (1)。

## 不带小半径权的访问数差

还有不带 $1-x_i$ 的版本。对 $0<t\le 1/2$ 的恒定偏移，写
$$
            L_i=x_i\partial_{x_i}a,\qquad
            \delta=D_t/V .
$$
$L_i$ 是固定半径时，该平面圆周箭头在 $i$ 的入箭头数均值从零偏移到 $t$ 的增量。对每个固定的 $0<\gamma<1/2$，当 $N\ge7$ 时有
$$
       \boxed{\qquad
             V^{-1}\lambda_k\sum_i L_i
                          \le C_\gamma\sqrt\delta+C_\gamma t^{2-2\gamma}.
        \qquad}                                                      \tag{2}
$$
