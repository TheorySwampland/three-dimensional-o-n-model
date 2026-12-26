# 两个互补输运的逐边转动与 Jacobian 增量

**研究推导，待复核。** [共同高斯场](../centerstep/fourth.md#终点条件分布的变分)的两份端点输出律可以用最优二次输运配对。以下处理两份样本在中点处所取的任意固定正交变换，特别允许每条边有不同转角。给出中点坐标中的定量增量以及保留原输运大、小特征值的精确式。

## 中点坐标

设原配对为 $z,T(z)$，$T$ 是凸势的梯度。在可逆微分点记 $U=DT\succ0$，取
$$
         y=\tfrac12(z+T(z)),\qquad d(y)=\tfrac12(T(z)-z),
        \qquad C=D_y d=(U-I)(U+I)^{-1}.
$$
$C$ 实对称且 $\|C\|_{\rm op}<1$。对任意实正交矩阵 $R$，令
$$
            F(z)=y-Rd(y),\qquad G(z)=y+Rd(y).
$$
两映射的 Jacobian 乘积相对于原配对的对数增量为
$$
      \mathcal J(C,R)
           =\log\frac{\det DF\det DG}{\det U}
           =\log\frac{\det(I-(RC)^2)}{\det(I-C^2)} .                 \tag{1}
$$
该式直接用 $D_y F=I-RC,D_y G=I+RC$，并对 $R=I$ 取比值得到。各行列式为正，因为 $I\pm tRC$ 在 $0\le t\le1$ 可逆。

对[长短柱的实际输运](../centerstep/complex.md#变量替换的正则性)，也可直接以中点 $y$ 为变量。该处的两个 Lipschitz 逆坐标在中点律下几乎处处有正定对称导数，和为 $2I$。它们之差的一半给出 $C$，商给出 $U$。因此 (1) 仍成立，无须先假定输运映射全局光滑。

## 不同转角

任意这样的 $C,R$ 均有
$$
 \boxed{\quad
   \mathcal J(C,R)\ge
       \frac12\sum_{k\ge1}\frac{
             \|(RC)^k-((RC)^k)^{\mathsf T}\|_{\rm HS}^2}k
         \ge \tfrac12\|RC-C R^{\mathsf T}\|_{\rm HS}^2 .
       \quad}                                                       \tag{2}
$$
确实令 $A=RC$。在 (1) 中展开对数，每个 $k$ 项的分子为
$\operatorname{Tr} C^{2k}-\operatorname{Tr} A^{2k}$。由 Schatten Hölder，
$\|A^k\|_{\rm HS}^2\le\operatorname{Tr}(A^{\mathsf T}A)^k=\operatorname{Tr} C^{2k}$。而
$\|A^k\|_{\rm HS}^2-\operatorname{Tr} A^{2k}$ 正是对应反对称差的平方范数的一半。

现在按边分成 $N$ 维块，$N\ge4$ 为偶数。取同一个反对称正交 $J$，用 Haar 正交阵共轭一个固定的这种矩阵取得。令
$$
       R=\bigoplus_e(c_e I+s_e J),
                  \qquad c_e=\cos\tau_e,\quad s_e=\sin\tau_e,
                         \qquad 0\le\tau_e\le\pi .
$$
则
$$
 \boxed{\quad
    \mathbb E_J\mathcal J(C,R)\ge
     \sum_{e,f}\left[
        \tfrac12(c_e-c_f)^2+\frac{N-2}{N-1}s_e^2
                         \right]\|C_{ef}\|_{\rm HS}^2 .
        \quad}                                                      \tag{3}
$$
事实上，$\mathbb E J=0$ 且对任何 $N$ 阶实矩阵 $M$，
$$
          \mathbb E[J M J]
                 =\frac{M^{\mathsf T}-(\operatorname{Tr}M)I}{N-1}.
$$
这是对坐标反射及置换取不变性，再用 $\sum_j J_{ij}^2=1$ 得到的二阶矩。若 $s_e,s_f\ge0$，取 $M=C_{ef}$，则
$$
 \begin{aligned}
     \mathbb E\|s_e JM+s_f MJ\|_{\rm HS}^2
      &=(s_e^2+s_f^2)\|M\|_{\rm HS}^2
       -\frac{2s_es_f}{N-1}
             [\operatorname{Tr}(M^2)-(\operatorname{Tr}M)^2]\\
      &\ge\frac{N-2}{N-1}(s_e^2+s_f^2)\|M\|_{\rm HS}^2 .
 \end{aligned}
$$
故 (3) 用于全部转角在 $[0,\pi]$ 的情形，或所有正弦同号。若允许正弦异号，保留第一行的精确式，不能再用第二行的下界。最后在 (2) 中按 $e,f$ 求和并用 $C_{fe}=C_{ef}^{\mathsf T}$ 即得。这里没有将不同边上的 $J$ 独立化。

## 保留极端特征值

令 $B=RC-C R^{\mathsf T}$，$D=I-C^2$，$L=D^{-1/2}BD^{-1/2}$。还有
$$
           \boxed{\qquad
                 \mathcal J(C,R)=\tfrac12\log\det(I+L^{\mathsf T}L).
                   \qquad}                                        \tag{4}
$$
对任意 $A=RC$，直接乘开得
$$
 (I-(A^{\mathsf T})^2)(I-AA^{\mathsf T})^{-1}(I-A^2)
      = I-A^{\mathsf T}A+
        (A-A^{\mathsf T})^{\mathsf T}(I-A^{\mathsf T}A)^{-1}
                                         (A-A^{\mathsf T}).
$$
用 $(I-AA^{\mathsf T})^{-1}=I+A(I-A^{\mathsf T}A)^{-1}A^{\mathsf T}$ 即可核对。取行列式后得到 (4)。

在 $U$ 的正交特征基中写特征值 $e^{\lambda_i}$，将 $R=H+K$ 分为对称和反对称两部分。则
$$
       L_{ij}=H_{ij}\sinh((\lambda_j-\lambda_i)/2)
                    +K_{ij}\sinh((\lambda_i+\lambda_j)/2).
$$
这里用 $C_{ii}=\tanh(\lambda_i/2)$。所以 (4) 还能记录 (2) 的首项在 $C$ 接近正负一时忽略的增量。以上内容没有控制两端单点球面配分在转动中的变化。

## 对数特征值的逐行估计

还可让不同转角的代价保留到 $U$ 的对数特征值。置
$$
     H_0=\log U,\quad
     P=(R+R^{\mathsf T})/2,\quad K=(R-R^{\mathsf T})/2,\quad
     g(t)=t-1+e^{-t}\quad(t\ge0).
$$
在 $H_0$ 的正交特征基上，特征值仍记为 $\lambda_i$。若 $R$ 是特殊正交阵，则
$$
 \boxed{\quad
    \mathcal J(C,R)\ \ge\
       \tfrac14\sum_{ij}\left[
          P_{ij}^2 g(|\lambda_i-\lambda_j|)
          +K_{ij}^2 g(|\lambda_i+\lambda_j|)\right].
          \quad}                                                    \tag{5}
$$
特别对 (3) 的共同 $J$ 和任意不同的 $\tau_e\in[0,\pi]$，令
$S=\bigoplus_e s_e I$，有
$$
 \boxed{\quad
     \mathbb E_J\mathcal J(C,R)
        \ \ge\ \frac{N-2}{4(N-1)}
                   \operatorname{Tr}\big[S^2 g(|H_0|)\big].
                    \quad}                                         \tag{6}
$$
$g(t)$ 与 $\min(t^2,t)$ 一致可比，故这里大对数特征值仍按一次计入。权按原来的边读，$S$ 不必和 $H_0$ 交换。

先假定 $-1$ 不在 $R$ 的谱中，写 $Q=(I-R)(I+R)^{-1}$，则 $Q^{\mathsf T}=-Q$。按[两张图的因式分解](../centerstep/complex.md#拆分读数)，
$$
  \mathcal J(C,R)=\log\det(e^{H_0}+Q)
                      +\log\det(e^{-H_0}+Q)-2\log\det(I+Q).
$$
令 $H_t$ 是将每个 $\lambda_i$ 截到 $[-t,t]$ 所得矩阵，记截后值为 $\lambda_i(t)$。沿 $H_t$ 从 $t=0$ 积分到 $\|H_0\|$，几乎处处只须看 $|\lambda_i|>t$ 的行。对其中一行记 $\sigma=\operatorname{sgn}\lambda_i$，$D=e^{\sigma H_t}$。该行对导数的贡献为
$$
     e^t[(D+Q)^{-1}]_{ii}-e^{-t}[(D^{-1}+Q)^{-1}]_{ii}.
$$
因 $(D+Q)^{-1}$ 的对称部分为 $(D+Q^{\mathsf T}D^{-1}Q)^{-1}$，令
$$
     Z=I+Q^{\mathsf T}Q,\qquad
     V=\binom I Q Z^{-1/2},\qquad
     B=\operatorname{diag}(e^{-t}D,e^{-t}D^{-1}).
$$
则 $V^{\mathsf T}V=I$，$0\prec B\preceq I$，所求贡献是
$$
       [Z^{-1/2}\{(V^{\mathsf T} B V)^{-1}
                      -(V^{\mathsf T} B^{-1} V)^{-1}\}Z^{-1/2}]_{ii}.
$$
括号内第一项至少为 $2I-V^{\mathsf T} B V$，由标量 $x^{-1}\ge2-x$。第二项至多为 $V^{\mathsf T} B V$，把 $V$ 扩成正交阵再用 Schur 补即可。又
$Z^{-1}=(I+P)/2$，$Q Z^{-1}=-K/2$，所以整行贡献至少为
$$
   \tfrac12\sum_j\left[
    P_{ji}^2(1-e^{-(t-\sigma\lambda_j(t))})
       +K_{ji}^2(1-e^{-(t+\sigma\lambda_j(t))})\right].
$$
从 $I+P$ 中删去 $I$ 无影响，因为对角位置第一括号为零。

最后交换 $i,j$ 取平均。对任一正负号，两行相应项之和恰为
$\partial_t g(|\lambda_i(t)\pm\lambda_j(t)|)$，这里各项先乘对应的 $\mathbf1_{|\lambda_i|>t}$ 或 $\mathbf1_{|\lambda_j|>t}$。只有一行活动时，其绝对值以速度一增加；两行都活动时，绝对值以速度二增加或恒为零，且 $g'(0)=0$。积分即得 (5)。特殊正交阵的负一特征空间为偶数维，可以成对转至极限，故去掉谱限制。

置 $f(x)=\operatorname{sgn}(x)\sqrt{g(|x|)}$。有
$$
       (f(a)\pm f(b))^2\le 2g(|a\pm b|).
$$
同向相加时用 $g(x)+g(y)\le g(x+y)$ 对非负数成立。相减时用 $\sqrt g$ 在非负轴上凹且零点取零，凹性由 $2gg''-(g')^2=2te^{-t}+e^{-2t}-1\le0$。所以 (5) 至少为
$$
   \tfrac18\left(
     \|P f(H_0)-f(H_0)P\|_{\rm HS}^2+
     \|K f(H_0)+f(H_0)K\|_{\rm HS}^2\right).
$$
保留第二项并逐块使用 (3) 中的反对称正交阵平均，即得 (6)。
