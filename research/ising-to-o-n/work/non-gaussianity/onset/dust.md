# 任意磁谱下小符号簇的磁平方和有幂次上界

**研究推导，待复核。** 三维最近邻零场单位球面模型，固定有限 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。在 W 和可积二荷纪录的[磁场与余张量](../frequency/residual.md#等式)共同子列上工作，$G(x)\lesssim |x|^{-\rho}$ 于 $0<|x|\le1$，$1<\rho<3/2$。这里把[没有平方和尘部](../reconnect/sign.md#任意小团簇的总贡献)推广到任意正 Yukawa 磁谱，允许余张量 $E$ 不为零。

## 先在实际符号簇上表述

用第一轴的符号作 [FK 分解](../reconnect/sign.md#两轴的独立符号)，即给定各色绝对值后，第一色是零场铁磁 Ising。可在充分大偶周期图上先抽簇，保留其在任一局部盒内的分割，再取热力学极限。给定簇表、第一轴绝对值及其余轴的真实自旋，各簇符号仍独立等概。对非负光滑紧支窗 $f$，定义
$$
 X_R(f)=\frac1{R^3\sqrt{g_R}}\sum_i f(i/R)\sqrt2\, s_i^1
          =\sum_C \sigma_C u_C(f),\qquad
 u_C(f)=\frac1{R^3\sqrt{g_R}}\sum_{i\in C}f(i/R)\sqrt2\,|s_i^1|.
$$

对任意固定实数 $1\le p<\infty$，$0<\delta\le1$ 和
$$
                0<\gamma<\frac{2(3-2\rho)}{6-\rho}
$$
有
$$
  \boxed{\quad
    \limsup_R\left\|\sum_{u_C(f)\le\delta}u_C(f)^2\right\|_p
                         \le C_{f,p,\gamma}\,\delta^\gamma .
         \quad}                                                      \tag{1}
$$
这里 $R$ 上极限包含先取的热力学上极限。小簇也可按更大的包络窗筛选。若已知 $E=0$，则 $\gamma$ 可取到 $2(3-\rho)/(6-\rho)$。后一句包括[有限谱总质量](../blocktilt/finite.md)，此时以下对 $G$ 的局部界还可直接取 $\rho=1$。

## 高斯平方的单侧尾

写 $X,Y$ 为第一及第二轴的极限磁场。取非负光滑紧支 $v$，在 $f$ 支撑上等于一。置
$$
             Q_X=\tfrac\alpha2{:X^2:}(v),\qquad
             Q_Y=\tfrac\alpha2{:Y^2:}(v).
$$
有 $c>0$ 使
$$
         \big\|(c X(f)^2-Q_X)_+\big\|_p
                            \lesssim 1+p^{\rho/3}.                   \tag{2}
$$
设 $K$ 是包含两窗的紧盒，在 $L^2(K)$ 上用同一字母 $G$ 表磁核的积分算子。相对于标准等距高斯，$Q_X-c{:X(f)^2:}$ 是算子
$$
         H=G^{1/2}\big(\tfrac\alpha2 M_v-c f\otimes f\big)G^{1/2}
$$
对应的中心二次型，其中 $M_v$ 为乘法。取 $c$ 充分小即有 $0\preceq H\preceq C G$，因 $v=1$ 于所需支撑。这是[磁平方的算子表示](../blocktilt/zero.md#行列式外的因子)的单轴形式。

令 $\lambda_j$ 为 $H$ 按降序的特征值。磁 Fourier 密度在单位球可积，在外部至多为 $C|\xi|^{\rho-3}$。确实写 $G(r)=r^{-1}\int e^{-mr}d\nu(m)$，则 $\nu[0,L]\lesssim L^{\rho-1}$ 对 $L\ge1$ 成立，分档求和 $4\pi/(|\xi|^2+m^2)$ 即可。对任意 $k$ 个正交单位函数，在 $K$ 外补零，其 Fourier 变换模方之和逐点由 Bessel 不等式上控为常数，积分为 $Ck$。以 $k^{1/3}$ 切分频率，得
$$
             \sum_{j\le k}\lambda_j\lesssim k^{\rho/3},
             \qquad
             \sum_{j>k}\lambda_j^2\lesssim k^{2\rho/3-1}.
$$
第二式用递减性和 $2\rho<3$。

取 $k=\lceil p\rceil$，前 $k$ 项 $\lambda_j(1-\xi_j^2)$ 的和至多为 $C k^{\rho/3}$，$\xi_j$ 为独立标准正态。余下各项有
$$
    \log\mathbb E \exp\{t\sum_{j>k}\lambda_j(1-\xi_j^2)\}
                  \le t^2\sum_{j>k}\lambda_j^2\qquad(t\ge0).
$$
故余项正部的 $p$ 阶范数至多为 $C\sqrt p\,k^{\rho/3-1/2}$。补回固定中心常数即得 (2)。

## 给定符号以外资料的实场

对 $T=e_1 e_1^\top-e_2 e_2^\top$ 置
$$
               B=D_T(v)+Q_Y=Q_X+E_T(v).
$$
这是给定资料可读的极限变量，因 $D_T$ 只读绝对值，$Y$ 的场也在资料中。由[球冠估计 (1)](../blocktilt/cap.md#结论)与 (2)，对任一
$$
        3\rho/(3+\rho)<a<1
$$
有
$$
      \mathbb E\exp\big(c_1[(c X(f)^2-B)_+]^{1/a}\big)<\infty          \tag{3}
$$
于某个 $c_1>0$。若 $E=0$，可直接用 $a=\rho/3$。此外 $B$ 有全部固定阶矩。

用 $\mathcal A_R$ 表有限图上的所给资料。固定 $t\ge1$，取含随机量
$$
          Z_R(t)=\mathbb E[e^{t X_R(f)}\mid\mathcal A_R]
                    =\prod_C\cosh(t u_C(f))
$$
的共同弱极限 $Z(t)$，还保留 $D_T(v)$ 的格点版本和第二色各个固定磁窗。这里 $Z_R\ge1$，所有固定阶矩一致有界，由条件 Jensen 及[单窗实根乘积](../continuation/response/ising.md#固定空间分块的双层窗口)。因此
$$
         Z(t)=\mathbb E[e^{t X(f)}\mid\mathcal A],\quad
       \mathcal A=\sigma(Z(t),D_T(v),Y).
$$
确实对有限套资料的连续有界函数乘上两项分别取期望，格点处相等，一致可积性允许传递。再用可数套测试生成第二色磁场即可。这一步只把 (3) 用在极限内，不声称格点上的余张量有所有固定指数矩。

令 $J=(c X(f)^2-B)_+$。逐样本
$$
         t X(f)\le C t\sqrt{B_+}
                       + C_a t^{2/(2-a)}+c_1 J^{1/a}.
$$
于是
$$
          \|\log Z(t)\|_p\le C_{a,p,f} t^{2/(2-a)}.                 \tag{4}
$$
事实上 $\log\mathbb E[\exp(c_1 J^{1/a})\mid\mathcal A]$ 非负，按 (3) 有指数尾。常数不依赖所选的联合极限。故 (4) 对固定 $t$ 的格点上极限也成立。

在有限图取 $t=1/\delta$，用 $\log\cosh y\ge c_2 y^2$ 于 $0\le y\le1$，得到
$$
       \sum_{u_C(f)\le\delta}u_C(f)^2
                       \le c_2^{-1}\delta^2\log Z_R(1/\delta).
$$
结合 (4)，所获指数为 $2-2/(2-a)$，即得 (1)。同样，$\log\cosh y\ge c_2 y$ 于 $y\ge1$ 给出
$$
   \limsup_R\left\|\sum_{u_C(f)>\delta} u_C(f)\right\|_p
                       \lesssim_{f,p,\gamma} \delta^{\gamma-1}.
$$
两式只涉及零场下的真实簇。极限次序为先固定 $\delta$，再取热力学和格距极限，最后让 $\delta$ 下降。
