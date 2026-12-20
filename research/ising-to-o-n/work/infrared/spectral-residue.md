# 共同径向变量与根处的余项

固定整数 $N=2\alpha\ge2$，$A$ 是正定对称逆 $M$ 矩阵，$A^{-1}\mathbf1\ge0$。用[根处公式](wave-root.md)，但把自变量改成正实平移的长度平方的一半。下文给出把任意协方差与[独立叶点的有符号估计](star-positive.md)相接的一条精确公式。所列谱余项的符号仍然开放。

## 一阶极点

令 $X$ 为 $N$ 列独立的中心实高斯，单列协方差 $A$，标记所有行。对 $y\in\mathbb R^N,\ z=|y|^2/2$ 写
$$
       F(z)=2^{-n}\mathbb E\prod_{i=1}^n |X_i+y|^2
            =\prod_{\nu=1}^n (z+r_\nu),\qquad
            0<r_1<\cdots<r_n.
$$
实根由[波算子](wave-root.md)得到，先在单根情形工作。取 $q_\nu$ 为该文 (1) 在根 $\sqrt{2r_\nu}$ 处给出的概率列。给 $A$ 沿 $V V^\top$ 求导，记根参数的导数为
$h_\nu(V)=\partial_{VV^\top} r_\nu$。若 $H_\nu$ 为该文波算子矩阵，则
$h_\nu(V)=r_\nu V^\top H_\nu V$。给任意实列 $V$ 写 $b_\nu=q_\nu^\top V$，便有
$$
   \partial_{VV^\top}\log F(z)=\sum_\nu \frac{h_\nu(V)}{z+r_\nu},
   \qquad
   \nabla_V\log F(z)= y\sum_\nu\frac{b_\nu}{z+r_\nu}.                  \tag{1}
$$

这里 $\nabla_V$ 是先把各个 $y$ 改成 $y+V_i v$，再对 $v$ 在零处求梯度。第一式直接微分，第二式沿 $v=y$ 核对即可。各行平移改成 $(1+s V_i)y$ 时第 $\nu$ 个根参数的导数为 $-2 r_\nu b_\nu$，最高系数的对数导数为 $2\sum_i V_i$。常数项不随 $s$ 变，故 $\sum b_\nu=\sum_i V_i$，由此得到 (1)。特别地，行向量为 $q_\nu^\top$ 的矩阵是双随机矩阵。

定义二次型
$$
 \mathcal E_\nu[V]
     =h_\nu(V)-\alpha b_\nu^2
                    -2 r_\nu\sum_{\eta\ne\nu}
                               \frac{b_\nu b_\eta}{r_\nu-r_\eta}.
$$
令 $D_0=\operatorname{diag}(r_\nu/\alpha)$。这正是与独立行协方差 $D_0$ 的比较，
$$
 \boxed{\quad \partial_{VV^\top}\log F(z)
   = \underbrace{\sum_\nu\frac{\alpha b_\nu^2}{z+r_\nu}
         + z\sum_{\nu\ne\eta}
                  \frac{b_\nu b_\eta}{(z+r_\nu)(z+r_\eta)}}_{
       \text{独立行 }D_0\text{ 沿 }bb^\top\text{ 的同一导数}}
      + \sum_\nu\frac{\mathcal E_\nu[V]}{z+r_\nu} .\quad}             \tag{2}
$$
下括号中的导数只须对两个平方因子高斯分部，等式为简单分式分解。

余项有两个约束，
$$
 \mathcal E_\nu \mathbf1=0,\qquad
  \sum_\nu \mathcal E_\nu[V]
     =(\alpha-1)\left(\|V\|^2-\|b\|^2\right)\ge0.                     \tag{3}
$$
第一式中二次型也指其对称矩阵。确实，与 $\mathbf1$ 极化后，(2) 左边是
$\operatorname{div}_y(\nabla_V F)/(2F)$，由 (1) 恰为独立行项与 $\mathbf1$ 的极化。用极点不同即得第一式。第二式看 $z$ 趋于无穷时的一阶项，最高两项为
$$
     F(z)=z^n+
        z^{n-1}\left(\alpha\sum_i A_{ii}+\sum_{i\ne j}A_{ij}\right)
            +\cdots.
$$
由双随机矩阵收缩欧氏范数可知符号。

## 加入一份公共高斯

记 $A_\lambda=A+\lambda\mathbf1\mathbf1^\top$，$D_\lambda=D_0+\lambda\mathbf1\mathbf1^\top$，$\lambda>0$。取径向律
$$
              d\mu_\lambda(z)\propto z^{\alpha-1}e^{-z/\lambda}F(z)\,dz,
$$
写 $M,Q$ 如[有符号判据](radial-sign.md#积和式的逆导数)。则
$$
 \boxed{\quad
  V^\top Q_{A_\lambda}(\mathbf1)V
    = b^\top Q_{D_\lambda}(\mathbf1)b
        +\sum_{\nu=1}^n c_\nu(\lambda)\mathcal E_\nu[V],\qquad
 c_\nu(\lambda)=-\lambda^{-2}
         \operatorname{Cov}_{\mu_\lambda}\left(z,\frac1{z+r_\nu}\right).
 \quad}                                                               \tag{4}
$$

**证明。** 对公共高斯变量 $y$ 积分，$z$ 未重权前为尺度 $\lambda$、形状 $\alpha$ 的 Gamma 变量。给 $A$ 沿 $V V^\top$ 求导，(2) 积分即
$$
   V^\top M(A_\lambda)V - b^\top M(D_\lambda)b
      =\sum_\nu \mu_\lambda\!\left(\frac1{z+r_\nu}\right)\mathcal E_\nu[V].
$$
此外沿 $(V\mathbf1^\top+\mathbf1 V^\top)/2$ 求导，可用 (3) 或高斯分部积分得到
$$
   V^\top M(A_\lambda)\mathbf1
     =b^\top M(D_\lambda)\mathbf1
     =\lambda^{-1}\mu_\lambda\left(z\sum_\nu\frac{b_\nu}{z+r_\nu}\right).
$$
第一式右侧关于 $\lambda$ 的导数可直接计算，$\mathcal E_\nu$ 及 $b$ 均取自未加公共高斯时的多项式，固定不变。由 $Q$ 的定义和第二式便得 (4)。

由两个独立的 $\mu_\lambda$ 变量 $z,z'$，有
$$
  c_\nu(\lambda)
    =\frac1{2\lambda^2}\mathbb E\frac{(z-z')^2}
                                  {(z+r_\nu)(z'+r_\nu)} .
$$
所以各项严格正，且随 $\nu$ 严格递减。在 $\lambda\downarrow0$ 时，$z/\lambda$ 的各阶矩趋于尺度一、形状 $\alpha$ 的 Gamma 矩，故 $c_\nu(0)=\alpha/r_\nu^2$。将 $D_0$ 的导数代入，得
$$
       V^\top Q_A(\mathbf1)V
           =\alpha(\alpha+1)\sum_\nu\frac{b_\nu^2}{r_\nu^2}
                       +\alpha\sum_\nu\frac{\mathcal E_\nu[V]}{r_\nu^2}.
                                                                         \tag{5}
$$

## 一个充分的谱条件

由 (3)、(4) 和[星形有符号上界](star-positive.md)，下列条件保证每个 $\lambda\ge0$ 有 $Q_{A_\lambda}(\mathbf1)\succeq0$，
$$
          \sum_{\nu=1}^k\mathcal E_\nu\succeq0
                        \qquad(1\le k<n).                             \tag{6}
$$
这里只用递减权下的分部求和。若只为得到 $\lambda=0$ 的比较，则只需 (5) 末项非负。特别地，(6) 若对所有阶数、逆 $M$ 及单根参数成立，即可通过稠密性、正对角合同和[最小值原理](radial-sign.md#只需两点的正交差)得到球面两键比较。本页未证明 (6)，也没有把原来[单根留数的负例](wave-root.md#单根留数确有负号)改为某种逐项正性断言。
