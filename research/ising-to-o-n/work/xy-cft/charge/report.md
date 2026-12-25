# 大曲率下的两枚端点角和真实高斯观测

取[双柱](difference.md)的假设、记号和单份图，限制 $\Delta<3/4$。仍取自由侧壁，$u,v$ 是两端的非负纵场表。设有纪录 $R\to\infty$ 使 $T=T_R\to\infty$。令 $0<\rho<\delta/2$，$\delta$ 见[一臂增益](soft.md)。设

$$
                 \alpha=T^{-1/2+\rho}.
$$

在两端各引入一个符号 $A,B\in\{+1,-1\}$，先验独立等概，分别把两端的固定角取作 $A\alpha,B\alpha$，**符号和柱内部自旋用共同配分函数归一**。在距两端至少 $c_0R$ 的任意中段 $D$ 观测两个实分量，

$$
                  Y=\sqrt{t/X_R}\,s_D+Z ,
$$

其中 $Z$ 为独立标准高斯，$0\le t\le t_0<\infty$。记 $\pi_*=\frac12(\delta_{++}+\delta_{--})$。

## 定理

对 $c_0,t_0$ 固定，有

$$
 \boxed{\quad
 \mathbb E\|\mathcal L(A,B\mid Y)-\pi_*\|_{\rm TV}
       \le C_{t_0,c_0} T^{\rho-\delta/2}
                      +C\exp(-cT^{2\rho}) .\quad}                    \tag{1}
$$

因此 $\mathbb E\operatorname{Cov}(A,B\mid Y)\to1$。平均按**真实报告律**计算。若 $D$ 是分隔两端的整张中段，给出精确自旋后的条件协方差为零。故在全格距极限前提下，若对这些二值试验能在某个固定精度使平均条件协方差一致低于一，就可排除无界曲率纪录，得到[全部形状热迹](../../embedding/cover.md)。

## 任意高斯报告的旋转 Fisher 信息

设 $S$ 为任意有限维有界随机向量，$Y_\lambda=\sqrt\lambda S+Z$，记其律相对标准高斯 $\gamma$ 的密度为 $f$，令 $g=\nabla\log f$，$H=\nabla^2\log f$。令 $J$ 为任意实反对称矩阵，$\|J\|\le1$，以 $I_J$ 表 $e^{uJ}Y_\lambda$ 在 $u=0$ 处的 Fisher 信息。写 $\mathcal D(\lambda)=D(\mathcal L(Y_\lambda)\Vert\gamma)$。则

$$
 \begin{aligned}
 I_J
  &=\mathbb E|Jg|^2-\mathbb E\|H^{1/2}JH^{1/2}\|_{\rm HS}^2
                -\mathbb E[(Jg)^{\mathsf T}H(Jg)]\\
  &\le\mathbb E|g|^2\le 2\mathcal D(2\lambda)
  \le 2\log\mathbb E\exp(2\lambda S\cdot S'),
                                                                    \tag{2}
 \end{aligned}
$$

其中 $S'$ 是独立同律副本。令 $U=Jg$，$F(y)=y\cdot U(y)$。旋转得分为 $F$，而 $g(y)=\sqrt\lambda\,\mathbb E[S\mid y]$，$H(y)=\lambda\operatorname{Cov}(S\mid y)\succeq0$。由 $\operatorname{div}U=0$、$U\cdot g=0$，对 $f\gamma$ 分部积分得

$$
 \mathbb E F^2=\mathbb E[U\cdot\nabla F]
     =\mathbb E|U|^2+\mathbb E[y\cdot (DU)U] .
$$

第二次分部积分中，$\operatorname{div}((DU)U)=\operatorname{Tr}((JH)^2)$，$g\cdot(DU)U=-U^{\mathsf T}HU$，故有恒等式。所有计算只在固定有限维，因 $S$ 有界可先截断再放开。另由高斯核微分 $\partial_\lambda(f\gamma)=-(2\lambda)^{-1}\operatorname{div}(g f\gamma)$，得 $2\mathcal D'(\lambda)=\mathbb E|\mathbb E[S\mid Y_\lambda]|^2$。降低精度可由高精度报告加独立噪声实现，故右端不减。积分 $[\lambda,2\lambda]$ 给倒数第二个不等式。最后用 Jensen 及 $f$ 的二次积分。$\lambda=0$ 直接成立。

## 固定端下的重叠

以 $S=s_D$ 表示两端同为零角时的单份自旋表。令 $\mathcal B_h(b)=\log\mathbb E e^{b S\cdot S'}$，$h=u+v$。把两端场都撤掉时记为 $\mathcal B_0$。对任意 $0\le b\le2t_0/X_R$ 有

$$
             \mathcal B_h(b)\le \mathcal B_0(b)
                               +C_{t_0,c_0}T^{2\theta}.             \tag{3}
$$

在层间强度为 $x$ 时，对应点的点积期望是两均值的乘积加纵向及横向连通二点之和。由[纵向不超过横向](../arm/vacuum.md#记号与抽路)及横向核对非负场逐项下降，后两项至多为撤场后的两分量点积。故

$$
                \mathcal B_h'(x)\le \mathcal B_0'(x)
                                      +\sum_{i\in D}m_i(x)^2 .
$$

取 $r=\lfloor c(t_0,c_0)R\rfloor$，使 $2t_0 X_r\le c_2 X_R$，由[双层小盒磁化 (3)](difference.md#小盒内真实的双层磁化)有 $m_i(x)\le C_{t_0,c_0} a_R T^\theta$。积分即得 (3)。

在 $\Delta<3/4$ 时，$\mathcal B_0(b)\le C_{t_0}$。确实，零场单份图上任意自旋单项式期望逐项非负，且可放大到全格同色矩，先将多色配对看作同色配对的一部分，再用 Ginibre。由[全格磁张量的阶乘增益 (1)](../arm/moment.md)，$\|\mathbb E (S/\sqrt{X_R})^{\otimes j}\|_{\rm HS}\le C^j(j!)^{1/2-\epsilon}$，颜色合并至多多付 $2^{j/2}$。对独立两份相乘后按 $b$ 展开，整列由 $\sum_j(C t_0)^j/(j!)^{2\epsilon}$ 控制。

## 两个端标

由[相对角代价](../../walsh/finite/opposite.md#两端全角范围)，异号情形相对于同号情形的配分比至多为 $\exp[-(1-\cos(2\alpha))T]\le e^{-c T^{2\rho}}$。两个同号标记的先验配分权相等。相应报告律 $P_{++}$ 和 $P_{--}$ 都是两端零角报告律的整体旋转，转角分别为 $\alpha,-\alpha$。以 $J$ 为在每个格点同时取直角旋转的生成元。沿旋转轨道 $I_J$ 不变，故由 (2)、(3)，

$$
       \|P_{++}-P_{--}\|_{\rm TV}
                \le \alpha\sqrt{I_J}\le C_{t_0,c_0} \alpha T^\theta.
$$

将联合律与 $\pi_*\otimes\mathcal L(Y)$ 比较，先舍去异号事件再用两同号律的平均作参考，三角不等式给出 (1)。也允许对整个观测作任意相同的随机后处理。$\Delta=3/4$ 时 (2)、(3) 仍成立，单独估计 $\mathcal B_0$ 会留下可能发散的二点平方和。
