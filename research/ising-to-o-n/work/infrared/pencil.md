# 梯度方向的实零点与中段容量

取[单个条件圆周](deficit.md)的有限图、记录 $\mathcal R$ 和两端同向场。将 $c_i$ 放宽为任意固定反对称边数组 $w_{ij}=-w_{ji}$ 给出的
$$
     c_i=\sum_j J_{ij} w_{ij} Y_j,\qquad
     {\cal E}(w)=\sum_{i<j} J_{ij} w_{ij}^2 .
$$
下面把条件协方差差写成一族实零点的平方倒数和。远离原点的部分由中段到端面的容量给出一致上界。因此在显著传输样本上，必须有大量二次权留在至多略大于 $\sqrt{\log n}$ 的零点距离内。此处的零点对应给定记录后的单侧荷源。

## 实零点

记 $\zeta_i=T_i+\mathrm i Z_i$，并令
$$
    P_{\mathcal R}(z)=
           \mathbb E[\exp(z\sum_i c_i\zeta_i)\mid\mathcal R].
$$
几乎每份记录上这是实整函数，$P_{\mathcal R}(0)=1$，零点都在实轴。将非零零点的倒数列为 $\lambda_j$，计重数。则
$$
 \boxed{\quad
   c^{\mathsf T} A c=\sum_j\lambda_j^2,\qquad
   2\log |P_{\mathcal R}(\mathrm i t)|
                   =\sum_j\log(1+t^2\lambda_j^2).
 \quad}                                                              \tag{1}
$$

确实，条件圆周的长度 $\rho_i$ 可以并入边强和源强。先使所有 $h_i>0$，去掉 $\rho_i=0$ 的点。记 $q_i=\rho_i h_i/2$，$v_i=\rho_i c_i$。在[单侧源的确定行列式表示](../embedding/pencil.md#有限匹配与一条有符号方向)中，对固定第一侧的 $q$ 使用第二侧的 $q+zv$，并取共轭角变量以交换两个方向。有限逼近在 $z$ 上是实对称矩阵束的行列式，且在零处正定，故只有实零点。局部一致收敛和 Hurwitz 定理给出所需结论，继而允许部分 $h_i=0$。有界自旋给出指数型增长。由一阶整函数的 Hadamard 乘积，
$$
       P_{\mathcal R}(z)=e^{\alpha z}
                \prod_j(1-z\lambda_j)e^{z\lambda_j},
              \qquad \alpha\in\mathbb R,\quad \sum_j\lambda_j^2<\infty .
$$
取负对数二阶导数和纯虚轴的模即得 (1)。这里 $A$ 正是[协方差差](deficit.md#一条带上的精确公式)。没有二次指数因子。对零点作计数时可用任意不经零点的有理矩形上的辐角原理，故非负的零点和可测。

## 内外两次变换

给定 $s\ge0$，令实函数 $\psi_i$ 在所有外场 $h_i>0$ 处为零，在 $w$ 的支撑边两端都为 $s$。则对实数 $t$ 有
$$
 \boxed{\quad
 \log\mathbb E |P_{\mathcal R}(\mathrm i t)|
       \le \sum_{i<j} J_{ij}\big(\cosh(\psi_i-\psi_j)-1\big)
                     +\tfrac12 t^2 e^{-2s}{\cal E}(w) .
 \quad}                                                              \tag{2}
$$
先在给定记录的圆周积分中把 $T_i+\mathrm iZ_i=\rho_i e^{\mathrm i\theta_i}$ 的角变量改为 $\theta_i+\mathrm i\psi_i$。被积函数整且周期，逐点平移积分线合法。原有 $T$ 场不变，每条边权的模除以原边权至多给出 (2) 第一项的相应指数。新增线性项取模后只剩
$$
       \exp\left(-t e^{-s}\sum_{i<j}J_{ij} w_{ij}
                                      (Z_iY_j-Y_iZ_j)\right).
$$
对记录平均便回到真实原图。再给定 $Y,Z$ 平面外的坐标，这一平面无场，每边耦合被换成一个带相位、模长乘
$\sqrt{1+t^2 e^{-2s}w_{ij}^2}$
的耦合。展开非负 Fourier 系数，去掉所有相位只会增大配分函数。将模长降回原值，使用 $\sqrt{1+x^2}-1\le x^2/2$ 即得 (2)。第二次给条件换了平面，故没有固定 $Y$ 的符号。

## 零点远端的代价

在柱上让 $w$ 的支撑包含于中段，且离两端场支撑都至少 $c n$，取 $\psi$ 沿层线性升降。若 $0\le s\le n$，则 (2) 的第一项至多 $C D s^2$，其中 $D$ 是横截面积除以 $n$。由 (1)、(2) 和 Jensen，
$$
 \mathbb E\sum_j\log(1+t^2\lambda_j^2)
                 \le C D s^2+t^2 e^{-2s}{\cal E}(w).
$$
例如当 $s=\log(1+|t|\sqrt{{\cal E}(w)/D})\le n$ 时，右侧至多 $C' D s^2$。在 $t>0$ 时有
$$
 \begin{aligned}
 \mathbb E\sum_{|\lambda_j|\le 1/t}\lambda_j^2
     &\le C D t^{-2}s^2,\\
 \mathbb E\#\{j:|\lambda_j|\ge 1/t\}
     &\le C D s^2 .
 \end{aligned}                                                       \tag{3}
$$
第一式用 $\log(1+x)\ge x/2$ 于 $[0,1]$，第二式每项至少给 $\log 2$。同一估计还有指数尾，因为 (2) 直接界住相应对数和的一半的指数矩。

专取[显著样本](deficit.md#中段的输入)，$w_{ij}=f_i-f_j$，过渡带宽度与 $n$ 同阶，斜率至多 $C/n$。这时 $\mathcal E(w)\le C D$。令
$$
     t_n=\sqrt{\log(2n)}\,\log\log(10n)\,l_n,\qquad
              l_n\to\infty,\qquad l_n\le\log(2n).
$$
由 (3) 小倒数部分的二次和是 $o(\gamma)$。所以
$$
 \boxed{\quad
 \mathbb E\sum_{|\lambda_j|>1/t_n}\lambda_j^2
                       \ge(b^2-o(1))\gamma,\qquad
 \mathbb E\#\{j:|\lambda_j|>1/t_n\}\le C D(\log\log(10n))^2 .
 \quad}                                                              \tag{4}
$$
还可把 $\mathcal E(w)$ 换成与体积同阶的任意边权能量使用 (3)，此时 $s$ 多一个对数。以上容量估计没有给出 (4) 中较近零点的二次总量上界。
