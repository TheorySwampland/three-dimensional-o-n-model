# 先积分复标量后的角响应

**研究推导，待复核。** 这里给一条有限维引理，用于大正质量和弱格点电荷。要控制的是标量积分后对实角的 Hessian。它的二阶期望项和协方差项分别在常联络附近可以很大。我们保留它们对纯梯度的相消，在由标量质量给出的复参数盘上同时估计两项。没有使用磁通本身有隙。

## 作用和假设

立方环面用格步计数和距离 $d(x,y)$，所有键用起点编号。$\Omega$ 为一个盒及其固定倍扩大，$V$ 表扩大的站数，$\Lambda$ 为稍小的内盒。全环面读数在扩大盒外取零。令 $Z_x\in\mathbb C$，$A_b\in\mathbb R$ 是实际角。只积分 $\Lambda$ 内的 $Z$，外部值固定。每个内站积分窗是 $\{|Z_x|\le\ell^3\}$，$\ell=-\log g$，$0<g\ll1$。在全盒上 $|Z_x|\le\ell^3$，$|A_b|\le Cg\ell^3$。以 $D$ 表格外差分，$\partial$ 保留给场变量。二实分量都对 $\Lambda$ 外延零后计算
$$
                 \|v\|_\mu^2=\|Dv\|_2^2+\mu^2\|v\|_2^2,\qquad
                 \mu=\sqrt B\,g .
$$
先定任意充分大 $B$，再取 $g$ 充分小，允许小量门槛依赖 $B$。常数除标注 $B$ 外不依赖 $B$。有界数据窗口内的实作用为
$$
         S(Z,A)=\frac1{2g^2}(A,H A)+U(Z,A)+P(Z).
$$
$H$ 消梯度。$S$ 在内盒紧支规范变换 $A\mapsto A+D\lambda,\ Z\mapsto e^{-i\lambda}Z$ 下不变，$P$ 是只读模长的软惩罚。只需在零规范变化的某个邻域成立。给定 $A$ 与外部标量，取 $e^{-S}$ 在圆盘积上的归一律 $\pi$。以下是所需的局部估计。

1. 对所有内部 $Z$，内部实 Hessian $M=\partial_Z^2 S$ 满足
   $$
      (v,Mv)\ge c\|v\|_\mu^2,\qquad
      \sup_x\sum_{y\ne x}\|M_{xy}\|d(x,y)^2 e^{c\mu d(x,y)}\le C .    \tag{1}
   $$
   指标 $x,y$ 各含两分量。实势至少二次连续可微。
2. 令 $L_x$ 为起点 $x$ 的三条 $|A|/g$ 之和。对任意标量表 $v$，逐分量同用
   $$
         g^2\sum_x L_x^2 |v_x|^2\le C\|v\|_\mu^2 .                   \tag{2}
   $$
   这里容许将 $v$ 延零后平移任意格步再测量。比如每个边长至多 $\ell^b$ 的划分块上 $L_x^2$ 平均有统一上界且 $L_x\le C\ell^3$ 即够，减去块平均后用块 Poincaré，梯度项的代价为 $C g^2\ell^{6+2b}=o(1)$。
3. 令 $E=\partial_A^2 U$，$J(w)=\partial_A U[w]$。对固定角与标量，用 $b,b'$ 表键。有
   $$
      \sum_{b,b'}e^{c d(b,b')}|E_{b b'}|
                          \le C\big(V+\|Z\|_2^2\big) .              \tag{3}
   $$
   此式只需要求两键在待测盒内。$J(w)$ 的标量导数取以下形式，
   $$
     \partial_Z J(w)[v]
        =\sum_{b,x,y} w_b\,v_x^{\mathsf T} C_{bxy} Z_y
                    +\mathcal R(w,v) .                               \tag{4}
   $$
   按实分量写，$C_{bxy}$ 平移协变，$|C_{bxy}|\le C e^{-c(d(b,x)+d(b,y))}$，且
   $$
                \sum_x\sum_{b\parallel e_i} C_{bxy}=0
                       \qquad(i=0,1,2,\ y\text{ 任意}).             \tag{5}
   $$
   该和用全环面指标。余项中每个单项均由以下上界求和控制，
   $$
     C e^{-c(d(b,x)+d(b,y)+d(b,z))}
       |w_b|\,|v_x|\,|Z_y|
           \big(g L_z+C_B g^2 \ell^{C_0}\big).                      \tag{6}
   $$
   具体地，可以先把 $\partial_Z J$ 的各矩阵元除首项外逐个按 (6) 估计。$C_0$ 固定，$v$ 在外部为零。所有这些规则也用于复参数的多线性延拓，绝对值取复模。

下面以 $a$ 为测试的逆尺度。给实站表 $f$，$\|f\|_\infty\le C$，$\|Df\|_\infty\le Ca$。设 $\chi=D\lambda$，$\lambda$ 支在内盒，$\|\chi\|_\infty\le C$，同方向的键平移一步后 $\chi$ 的变化不超过 $Ca$。$f\chi$ 表在键起点乘 $f$。设 $0<a\le\mu$。记
$$
  \mathcal K(w,w')=\mathbb E_\pi E[w,w']
                        -\operatorname{Cov}_\pi(J(w),J(w')) .
$$
这是 $-\log\int e^{-S}dZ$ 的 Hessian 扣除 $g^{-2}H$。则
$$
   \boxed{\qquad
     |\mathcal K(f\chi,f\chi)|
               \le C(a/\mu)^2\big(V+\mathbb E_\pi\|Z\|_2^2\big) .
   \qquad}                                                        \tag{7}
$$
常数允许依赖所列的测试上界。这个引理不要求盒内平移不变，也不要求 $\pi$ 的均值为零。

## 带指数权的协方差

用 $\|\cdot\|_{\mu,*}$ 表格点范数 $\|\cdot\|_\mu$ 的对偶范数。取实站表 $\omega$，$\|D\omega\|_\infty\le c_0\mu$，$c_0$ 为充分小的固定数。记 $W$ 为按站乘 $e^\omega$，两实分量用相同权。则有
$$
    |\operatorname{Cov}_\pi(F,G)|
       \le C \left(\mathbb E_\pi\|W\partial_Z F\|_{\mu,*}^2\right)^{1/2}
             \left(\mathbb E_\pi\|W^{-1}\partial_Z G\|_{\mu,*}^2\right)^{1/2}.
                                                                    \tag{8}
$$
对复读数分实虚两部即可。按[带权二次分部积分](../diagonal/kernel.md#统一凸性与局部协方差)，在圆盘积取 Neumann 算子 $\mathcal L=-\Delta_Z+\nabla_Z S\cdot\nabla_Z$，解 $\mathcal L u=F-\mathbb E_\pi F$。用权 $W^2$ 对 $\partial_Z u,\partial_Z\mathcal L u$ 作二次分部积分，二阶平方项和凸边界项均非负，所得下界为
$$
      \mathbb E_\pi (W\partial_Z u,\ W M W^{-1} W\partial_Z u).
$$
对称部分中的误差块为
$(\cosh(\omega_x-\omega_y)-1)M_{xy}$。
由 (1) 其范数至多 $C c_0^2\mu^2$，故保留 $c\mathbb E_\pi\|W\partial_Z u\|_\mu^2/2$。这里只用对称部分，若取整个共轭矩阵之差会损失一阶。相应上界由 $\partial_Z F$ 配对给出。再用
$\operatorname{Cov}_\pi(F,G)=\mathbb E_\pi(\partial_Z u,\partial_Z G)$，得 (8)。图范数逼近与所引页相同，有限盒权的最大值虽可很大，不影响逼近。取 $W=I$ 和通常的一阶分部积分也给 Poincaré 常数至多 $C\mu^{-2}$。

## 变化缓慢的角槽

取 $w_\zeta(b)=\chi_b e^{\zeta f(b^-)}$，$|\zeta|\le c_1\mu/a$。在 (8) 中令
$\omega_x=-(\Re\zeta) f(x)$。则
$$
              \|W\partial_Z J(w_\zeta)\|_{\mu,*}
                             \le C\|Z\|_2 .                        \tag{9}
$$
为证此式，以外延零的 $v$ 配对。余项中 $|e^{\zeta f(b^-)+\omega_x}|\le e^{C c_1\mu d(b,x)}$，可用指数尾支付。对每组固定偏移求和后，
$$
      \sum_y |Z_y|\,|v_{y+r}|\,g L_{y+r'}
                  \le C\|Z\|_2\|v\|_\mu
$$
由 (2)。无 $L$ 的误差用 $C_B g^2\ell^{C_0}\le\mu$ 即可，所有偏移的指数权可和。

首项按 $y$ 和键方向 $i$ 分组，用 (5) 在每组内从 $v_x\chi_b e^{\zeta f(b^-)+\omega_x}$ 减去
$v_y\chi_{(y,i)}e^{i(\Im\zeta)f(y)}$。差至多
$$
 C e^{C c_1\mu d(b,x)}
       \left[ |v_x-v_y|+
             (1+d(b,x)+d(b,y))\mu |v_y|\right].
$$
对固定偏移用 $\|\tau_r v-v\|_2\le C |r|\|Dv\|_2$，再以指数权求和，证明 (9)。$-\zeta$ 与逆权同理。这一步在标量导数中使用了平坦背景的消去式，单纯用逐站导数的上界将多出 $\mu^{-1}$。

## 纯梯度的相消

由 (3)、(8)、(9)，有整个复盘上的界
$$
      |\mathcal K(w_\zeta,w_{-\zeta})|
              \le C\big(V+\mathbb E_\pi\|Z\|_2^2\big).
$$
这里 $\zeta$ 只进两个测试，并未把积分的背景角复化。用站点相位同时改变 $Z$，各圆盘、体积元与外部数据不变，故积分在角方向 $\chi$ 上局部恒定。对另一角再求导给
$\mathcal K(\chi,w)=0$。上式左边绝对值内函数的二次 Taylor 系数因而是
$$
        \mathcal K(\chi,f^2\chi)-\mathcal K(f\chi,f\chi)
                               =-\mathcal K(f\chi,f\chi) .
$$
用半径 $c_1\mu/a$ 的 Cauchy 不等式即得 (7)。
