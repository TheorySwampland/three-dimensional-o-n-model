# 用磁化与零场线性响应的差控制小窗

**研究推导，待复核。** 任意有限各向同性铁磁球面，$N\ge2$。非负场表 $h$ 沿 $X$，$Y$ 为空轴。记
$$
 \begin{gathered}
   K_{ij}=\langle Y_iY_j\rangle_0,\qquad
      T_{ij}=\langle Y_iY_j\rangle_h,\qquad
      C_{ij}=\operatorname{Cov}_h(X_i,X_j),\\
   B=T+C,\qquad D=T-C,\qquad
          m_i=\langle X_i\rangle_h,\qquad
          \Delta_i=(Kh)_i-m_i .
 \end{gathered}
$$
$B,D$ 都逐项非负且半正定，$0\preceq D\preceq B$，由[实场比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及[标记路的平方比较](virtual.md#实场比较及标签)得到。$D$ 的矩阵符号亦可直接用[同号齐次化](harmonic.md#改变场强的两个界)，因为同号源上的对数 Hessian 半负定。$B$ 的矩阵符号只需两个协方差阵。以下给任意非负实表 $f,g$ 三个界，写 $K(f,g)=f^\mathsf T K g$ 等。
$$
 \boxed{\begin{aligned}
  0\le (D h)_i&\le 2\Delta_i,\\
       B(f,g)&\le \left(\sqrt{2K(f,g)}
                 +\sqrt{(f\cdot\Delta)\sqrt{D(g,g)}}\right)^2,\\
       T(f,f)&\le B(f,f)\le C_0(K(f,f)+(f\cdot\Delta)^2).
 \end{aligned}}                                                       \tag{1}
$$
特别是取一个小窗求和时，最后的误差只需该窗上的磁化差的平方。这里没有点态假设 $T_{ij}\le K_{ij}$。

## 非负方向上的分式

令 $z=X+\mathrm i Y$。取配分 $\mathcal Z(p,q)$ 对应源 $p\cdot z+q\cdot\bar z$，下文使用[两独立荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。在 $p=q=h/2$ 处有
$$
 \partial_{p_i}\log\mathcal Z=m_i,\qquad
   -\partial_{p_i}\partial_{p_j}\log\mathcal Z
         =-\partial_{q_i}\partial_{q_j}\log\mathcal Z=D_{ij},\qquad
  \partial_{p_i}\partial_{q_j}\log\mathcal Z=B_{ij}.
$$
$D h\ge0$ 由逐项非负。总荷平衡给
$$
    \frac{\langle X_i\rangle_{t h}}{t}
           =\partial_{p_i}\log\mathcal Z(t^2 h/2,h/2).
$$
右侧作为 $u=t^2$ 的函数，是非负递减凸函数。确实固定第二组源，它是非负实稳定多项式在非负射线上的对数方向导数的极限。逼近中的各极点简单、留数非负、位置严格为负，另有非负常数项。也可先沿 $(h+\eta\mathbf1)/2$ 取射线，最后送 $\eta\downarrow0$。这些性质由[同号源的分式证明](../../../ising-to-o-n/work/longitudinal-zero/reciprocal.md#单点响应)中相同的半平面论证得到。故在 $u=1$ 处的负导数，即 $(D h)_i/2$，不超过从零到一的下降量 $\Delta_i$。这给 (1) 首行。

保持 $p=q=h/2$，令 $s\ge0$，考察
$$
       R(s)=\partial_{p_f}\log\mathcal Z(p,q+s g).
$$
下标 $p_f$ 表示方向 $f$。同第一组源的不增性及总荷平衡给
$$
                 R(s)\le \partial_{p_f}\log\mathcal Z(0,q+s g)
                           = f\cdot(Kh)+2sK(f,g).
$$
另一方面，按[二元实对称行列式](../center/product.md#二元行列式)在 $q_g,p_f$ 两个方向计算。每份逼近上有
$$
    R(s)-R(0)=\sum_j \frac{s a_j}{1+s\lambda_j},
       \qquad a_j,\lambda_j\ge0 .
$$
事实上主块本征值为 $\lambda_j$，两块之间矩阵在相应基下的行模平方为 $a_j$，符号为异号荷的加号。$\sum_j a_j$ 和 $\sum_j\lambda_j^2$ 分别收敛至 $B(f,g)$ 和 $D(g,g)$。于是
$$
         \frac{s B(f,g)}{1+s\sqrt{D(g,g)}}\le R(s)-R(0)
                        \le f\cdot\Delta+2s K(f,g).
$$
对 $s>0$ 优化便得 (1) 第二行，零值按极限处理。令 $f=g$，以 $\sqrt{D(f,f)}\le\sqrt{B(f,f)}$ 和 Young 不等式吸收，证明末行。

## 同一位置集内的平方误差

设 $I$ 是任意有限位置集，$h_i\ge t>0$、$m_i\le M$ 对 $i\in I$ 成立。设 $E$ 是 $I\times I$ 的任意子集，$E^c$ 只在该方阵内取补集。则
$$
   \boxed{\quad
     \sum_{(i,j)\in E}T_{ij}^2
       \le C\left[
          \sum_{(i,j)\in E}K_{ij}^2
           +M^2\!\!\sum_{(i,j)\in E^c}K_{ij}
               +\frac{M}{t}\sum_{i\in I}\Delta_i^2\right].
      \quad}                                                       \tag{2}
$$
若 $E$ 只含远点对，第二项就是近处的一次和。与[按行开方差的第三个估计](../disorder/probe.md#结论)相比，这里在末项保留了 $\Delta_i$ 的平方。

证明先用 $D_{ij}\le m_i m_j$，这是两枚同号源的读数非负。由 (1) 有 $B_{ij}\le4 K_{ij}+2M\Delta_i$，并有 $\sum_{j\in I} D_{ij}\le 2\Delta_i/t$。另一方面[两背景半圆比较](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)给
$$
           \sum_{j\in I}(\sqrt{T_{ij}}-\sqrt{K_{ij}})^2
                          \le \Delta_i/t ,
$$
确实对全行用 $h_j$ 加权即可。两分量时用[平面证明](../../../ising-to-o-n/work/ising-ii/semicircle.md#圆周和三分量的另一种微分证明)。因 $B_{ij}\le2T_{ij}$，在 $B_{ij}>8K_{ij}$ 时有 $T_{ij}>4K_{ij}$，相应的 $B_{ij}$ 行和至多 $8\Delta_i/t$。在此部分还满足 $B_{ij}\le4M\Delta_i$，故
$$
        \sum_E B_{ij}^2
                     \le C\sum_E K_{ij}^2+C(M/t)\sum_{i\in I}\Delta_i^2 .
$$
最后在 $I$ 上取主子阵，由 $D\preceq B$ 和 $D\succeq0$，
$$
    \sum_{I\times I}D_{ij}^2\le \sum_{I\times I}D_{ij} B_{ij}
        \le4\sum_E D_{ij}K_{ij}
          +4 M^2\sum_{E^c}K_{ij}+4(M/t)\sum_{i\in I}\Delta_i^2 .
$$
用 Young 不等式将首项的一部分吸收到左边，代入 $2T=B+D$，即得 (2)。本项不需要平移不变、反射正性或 $E$ 的特定形状。
