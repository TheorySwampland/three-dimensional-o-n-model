# 用生成树求和一枚圈的全部次序

**研究推导，待复核。** 采用[行缩放](scale.md)的 W、宽二荷纪录及一般正 Yukawa 混合 $G$，固定有限 $N\ge3$。本页先处理互异位置，不要求短距幂上界。随后在可积二荷纪录上积分，得到一枚圈的局部时间和细柱时间的**指数矩**，把[原来的两个阶乘](weight.md#单圈的柱矩)降为一个。下文给出相应的初等倒数逼近。

## 逐表的树和

在 $m\ge2$ 个位置上设 $G_{ij}=G(x_i-x_j)$，$i\ne j$。用 $G_{ij}$ 作完全图的电导，记有效电阻为 $r_{ij}$。设
$$
       \tau=\sum_{\mathcal T}\prod_{ij\in\mathcal T}G_{ij}
$$
为所有无向标号生成树的权重之和。沿用[指定配对](diagram.md#指定配对)的 $\rho_{R,\pi}$。有
$$
   \boxed{\qquad
       \limsup_R\sum_\pi\rho_{R,\pi}\prod_{ij\in\pi}r_{ij}
                             \le C^m .
           \qquad}                                                  \tag{1}
$$
每点有一根或两根腿，边按重数相乘。只在左边取一条遍历全表的开链，或一枚经过全部位置的圈，分别得到
$$
  \begin{aligned}
      \limsup_R\sum_{\pi\ \text{单链}}\rho_{R,\pi}
                        &\le C^m\tau ,\\
      \limsup_R\sum_{\pi\ \text{单圈}}\rho_{R,\pi}
                        &\le C^m\tau\sum_{j\ne y}G_{yj}
                              \qquad(\text{任一指定编号 }y).
  \end{aligned}                                                     \tag{2}
$$
第一行两磁端，其余点都为标记。第二行全部都是标记。每个循环次序指定各点第一腿入、第二腿出即可，固定起点 $y$ 后各有向次序得到不同的编号配对。由[指定一枚圈](../insert/sample.md#真空圈的大小)读同圈时间时另乘 $N/2$，可收到常数中。两点圈的双边也适用。

## 用零向量实现电阻

将 $y$ 处电势固定为零。取高斯向量 $Z$，其余 $m-1$ 个坐标协方差为删去 $y$ 行列的 Laplace 矩阵 $D$ 的逆。于是
$$
    \mathbb E(Z_i-Z_j)^2=r_{ij},\qquad
    \sum_{i<j}G_{ij}r_{ij}=m-1,\qquad
    \det D=\tau .
$$
后二式分别由取二次型的均值和[关联矩阵的子式展开](forest.md#对位置表求和)得到。令
$$
 \begin{aligned}
    u_i&=\left(\frac{1-Z_i^2}{1+Z_i^2},\frac{2Z_i}{1+Z_i^2}\right)
                \quad\text{取于 }e^\perp\text{ 内固定实二维平面},\\
    h_i&=\sum_{j\ne i}G_{ij}(Z_i-Z_j)^2,\qquad
    a_i=\frac{1+Z_i^2}{1+h_i}.
 \end{aligned}
$$
则
$$
           a_i a_j p_{ij}=\frac{(Z_i-Z_j)^2}{(1+h_i)(1+h_j)},
        \qquad \sum_{j\ne i}G_{ij}a_i a_j p_{ij}\le1 .
$$
用[行和界 (1)](scale.md#行和不超过一)。按该文末段，先在固定位置把各条配对系数取到共同极限，所选子列实现 (1) 左侧上极限。对固定配对 $\pi$，其随机乘子满足
$$
 \begin{aligned}
    \mathbb E\log\prod_{ij\in\pi}a_i a_j p_{ij}
     &=\sum_{ij\in\pi}\log r_{ij}
        +|\pi|\,\mathbb E\log Z_*^2
                  -\sum_i d_i\,\mathbb E\log(1+h_i)\\
     &\ge \sum_{ij\in\pi}\log r_{ij}-C m .
 \end{aligned}
$$
这里 $d_i\le2$ 是腿数，$Z_*$ 为标准正态，$\sum_i\mathbb E h_i=2(m-1)$。由 Jensen 即得 (1)。每次只在给定的有限点集上选方向，不需连续的随机角度函数。

沿任一生成树取父子电势差，变量变换行列式的绝对值为一。由 Hadamard 不等式，树上电阻之积至少为协方差行列式 $1/\tau$。这给 (2) 第一行。单圈删去一条接 $y$ 的边 $yj$，余下也是树，而 $r_{yj}=(D^{-1})_{jj}\ge1/(\mathbf1^{\mathsf T}D\mathbf1)=1/\sum_{i\ne y}G_{yi}$，用 Cauchy 即可。这给第二行。

## 一份自由窗和一个重复窗

以下取[可积纪录](../polar/moment.md#极限的乘积)及相应的[连续真空圈表](../coloring/limit.md)。令 $f,w$ 为非负有界紧支 Borel 函数。记
$$
       A_f=\sup_x\int G(x-u)f(u)\,du,\qquad
       B_w=\sup_x\int G(x-u)^2w(u)\,du .
$$
两者有限，后者用 $G^2$ 的局部可积性。则对所有 $p\ge0$，
$$
   \boxed{\qquad
       \mathbb E\sum_\gamma L_\gamma(w)L_\gamma(f)^{p+1}
                    \le C^{p+1}p!\, B_w\|f\|_1 A_f^p .
          \qquad}                                                   \tag{3}
$$
先给各标记互离的限制，按[逐表上界传给密度](diagram.md#高次项)的方法应用 (2)，再由固定阶去对角解除限制。$w$ 标在 $y$，其余 $p+1$ 枚用 $f$。右边每项是生成树加一条 $yj$，故恰有一圈，且 $y$ 在圈上。两点双边可作长度二的圈。先从外到内积去不在圈上的叶子，每步至多付 $A_f$。再按 $w$ 积去 $y$，它的两条边用 Cauchy 合付 $B_w$。剩下一条链或一个点，沿链积到最后一个点，末点付 $\|f\|_1$。这些步骤总计使用 $p$ 个 $A_f$ 因子。表有 $m=p+2$ 个点，以 $y$ 为根指定父点，树数至多 $m^{m-1}$。乘 $m-1$ 种添边选择仍至多 $C^{p+1}p!$。这里没有再付循环次序的阶乘。

## 局部时间与柱内时间

对固定紧盒 $K$，记 $\lambda_K$ 为[同圈取两点](weight.md#单圈和异圈)的测度，即在 $(L,x)$ 上按 $\mathbb E\sum_\gamma L_\gamma(K)\mathbf1_K(x)L_\gamma(dx)$ 取样。用[参考过程的时间尺度](../replica/hazardwall.md) $\Phi(r)=\alpha\widehat G(r^{-1}e_1)$。则
$$
      \sup_{0<r\le1}\int
                  \exp\left(c_K\frac{L(B(x,r))}{\Phi(r)}\right)
                                  d\lambda_K <\infty .               \tag{4}
$$
事实上 $\int_{|u|\le r}G(u)\,du\asymp\Phi(r)$。按正 Yukawa 混合逐质量 $s\ge0$ 积分即可，$\int_0^r t e^{-st}dt\asymp(r^{-2}+s^2)^{-1}$。用边长 $r$ 的半开方盒分割 $K$ 的邻域。若 $x$ 在一盒内，则 $B(x,r)$ 在其同心四倍盒内。取 $w=\mathbf1_K$，$f$ 为四倍盒指标，按径向单调性 $A_f\le C\Phi(r)$，而各盒 $\|f\|_1$ 总和有界。在 (3) 后按阶求和即证。这个尺度允许混合谱总质量无穷。

取[细柱](weight.md#单圈的柱矩)的 $b_z^i,\ell_i,\delta_i,v,w,\Lambda_R$。记
$$
     A_i^*=\delta_i^{-2}\Phi(\delta_i)
                             +\int_{\delta_i}^{\ell_i}G(t e_1)\,dt .
$$
此时 $A_{b_z^i}\le C A_i^*$。确实矩形与径向递减核的卷积逐坐标在中心取最大值，纵距小于 $\delta_i$ 的部分按球积分，其余按纵距的核积分。由 (3)，
$$
    \limsup_R\int\frac1{\ell_i}\int b_z^i(x)
                \left(\frac{L(b_z^i)}{A_i^*}\right)^p dz\,d\Lambda_R
                             \le C_{v,w}^{p+1}p! .                   \tag{5}
$$
先固定 $i,p$ 取格距极限，按该页说明，积分掉 $z$ 后测试有界连续，可用同圈矩收敛。用 $v$ 的上界控制 $x$ 的额外权，$z$ 在固定紧区，且 $\|b_z^i\|_1=\ell_i$。这给出 (5)。若 $G(x)=1/|x|$，则 $A_i^*\asymp a_i=\log(\ell_i/\delta_i)$，所以 (5) 左边改用原来的 $T_i[t^p]$ 仍成立。可在极限圈表上得小正指数矩。这里未把格点指数与格距极限交换。

## 倒数的有限阶逼近

设正测度 $\sigma$ 在 $0\le j\le nr$ 满足 $\int t^j d\sigma\le B^{j+1}j!$，支在 $[0,\infty)$。给定 $\kappa>0$ 及整数 $n,r\ge1$，取 $M>0$ 且 $M\ge8Br$。以 $\mathcal T_n$ 记第一类 Chebyshev 多项式，置
$$
      q_n(t)=\mathcal T_n\left(1-\frac{2t}{Mn}\right),\qquad
      P_n(t)=\frac{1-q_n(t)/q_n(-\kappa)}{t+\kappa}.
$$
则 $P_n$ 次数至多 $n-1$，并对所有整数 $1\le s\le r$ 同时有
$$
     \int\left|P_n(t)-\frac1{t+\kappa}\right|^s d\sigma
                \le\frac{2B}{[\kappa(1+2\kappa n/M)]^s}.             \tag{6}
$$
确实在 $0\le t\le Mn$ 上 $|q_n|\le1$，其外 $|q_n|\le(4t/(Mn))^n$，由 $\mathcal T_n(\cosh u)=\cosh(nu)$ 和奇偶性即可。尾部的 $s$ 次方积分至多 $B(4Bs/M)^{ns}\le B$，用 $(ns)!\le(ns)^{ns}$。同一双曲余弦公式和级数逐项比较得 $\mathcal T_n(1+x)\ge1+n^2 x$ 对 $x\ge0$ 成立，故 $q_n(-\kappa)\ge1+2\kappa n/M$。这证明 (6)。取 $n$ 充分大即可在 (5) 的应用中固定同一个多项式，所需矩阶也预先固定。
