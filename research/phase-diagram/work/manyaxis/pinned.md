# 指定任意多处真实自旋后的单点预测总量

**研究推导，待复核。** 用[单位角二点的高斯矩](gaussianrow.md#条件后的矩)、原单元[全对齐角比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)、[接线谐波次乘](../../../ising-to-o-n/work/os/terminal.md#两个应用)和[横向 Ward 与逐路增场](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md)。沿用三维最近邻零磁化点，$N\ge2$。$\mu$ 为充分大偶周期或原无限体积态。

## 结论

取非负有限支撑 $u$，置
$$
                V=\sum_{ij} u_i u_j/(1+|i-j|_\infty).
$$
令 $D$ 为任意有限集，$k=|D|$，$\omega_D$ 的值任意固定，$\sigma$ 为单点球面均匀概率。则
$$
 \boxed{\qquad
    \sum_{i\notin D} u_i
      \left\|\mu(\omega_i\in\cdot\mid\omega_D)-\sigma\right\|_{\rm TV}
                           \le C\sqrt{k(k+1)V}.
     \qquad}                                                        \tag{1}
$$
条件密度取相对球面乘积的连续版本。周期充分大只需在 $u$ 支撑上有真实二点上界。对正当的固定有限集，本页可先在周期操作，最后传到全格的连续条件密度。

## 一个角方向

取任意坐标平面，指定全体点的其余投影 $z$ 后，未钉部分为自由圆周图加若干由 $D$ 上角度造成的场。记 $\rho_i$ 为 $i$ 的角边缘。若把所有钉角取零，场强列为
$$
                 h_j=\sum_{d\in D} J_{jd} r_j r_d \quad (j\notin D).
$$
$r_j$ 是该平面长度。齐向场下的单位余弦均值记 $m_i$。由[全对齐上界](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，$\rho_i$ 的每个正阶 Fourier 系数的模不超过齐向钉扎时的相应余弦均值。齐向时可把场接到一根公共自由角，按谐波次乘，第 $l$ 阶均值至多 $m_i^l$。又给定其余角后局部场模有固定上界，故 $m_i\le c_0<1$ 一致。求和得到
$$
                \|\rho_i-{\rm Haar}\|_{\rm TV}\le C m_i .
$$

令 $K_h$ 为齐向场下的正弦二点，$G$ 为本表上**未钉**的完整单位角二点。横向旋转分部给 $K_h h=m$。逐路撤去非负场只使 $K_h$ 增大，再补满原角图，故在未钉处 $0\le K_h(i,j)\le G_{ij}/2$。$K_h$ 同时半正定，于是
$$
   \left(\sum_{i\notin D}u_i m_i\right)^2
             \le (u^{\mathsf T}K_hu)(h^{\mathsf T}K_h h)
             \le C k\,u^{\mathsf T}G u .                            \tag{2}
$$
在 $K_h$ 中 $u$ 只取未钉部分。末步只用 $h^{\mathsf T}m\le\sum h_j\le C k$。按给出 $\omega_D$ 后的表平均，由[高斯行和 (1)](gaussianrow.md#条件后的矩)及其证明，
$E[u^{\mathsf T}G u\mid\omega_D]\le C(1+k)V$。

## 返回全部分量

写 $\lambda_i=\mu(\omega_i\in\cdot\mid\omega_D)$。将 $i$ 的自旋独自在所选平面转任意固定角度 $U$ 时，给出 $z$ 后只平移本点角分布。因此
$$
      \|\lambda_i-U_*\lambda_i\|_{\rm TV}
                  \le 2 C E[m_i\mid\omega_D].
$$
以上对每个坐标平面分别成立，且上界不读所转的角度。每个特殊正交阵都是至多 $C_N$ 次坐标平面旋转的乘积。用总变差的旋转不变性和三角式，再对特殊正交群平均，得 (1)。单点球面在 $N=2$ 时同样被此群传递。

在无限体积中，有限组自旋的密度可经给定其外邻得到连续严格正的版本。对固定组，一致有界及等度连续使周期弱收敛提升为这些密度的一致收敛，给出 (1) 的全部指定值。没有给指定值的概率下界，也没有要求指定自旋方向相同。
