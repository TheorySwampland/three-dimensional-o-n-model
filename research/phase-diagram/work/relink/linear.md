# 余图时钟的一阶空间差给出非负贡献

研究推导，待复核。固定 $N\ge3$。采用[体积和角积分得分](balance.md)的三维零场单条路，$u_j$ 是这条路在 $j$ 的耗时比例，$q=\beta/2$。令 $x=-y=R\mathbf e_1$，在 $v=0$ 处读得分，给定 $E_t=\{u_y>t\}$，$0\le t<1$。记
$$
             \mathfrak d_t F=\mathbb E_x(F\mid E_t)-\mathbb E_x F.
$$
以下将得分随余图改变的一部分独立定号。这部分保留了所有距离上点预算之间的一阶相互作用，扣去均匀地减少同样预算的贡献。没有要求逐对的铁磁能量协方差非负。

## 真实的半径 Hessian

有限图上用半径 $\sqrt{2q_i}$ 的自旋，近邻 $J=1$，齐次的 $h_i=h/\sqrt\beta$ 在求半径偏导时固定。$Z_h(q)$ 为角积分，$H=Z_h\prod q_i^{N/2-1}$。在齐次表求偏导，先取偶周期体极限再撤场。对 $z\ne0$ 记
$$
    A(z)=\lim\partial_{q_0}\partial_{q_z}\log H
          =4\operatorname{Cov}_\nu(U_0,U_z)
                         +\frac{c_\beta}{\beta}\mathbf1_{\{|z|=1\}},
    \qquad c_\beta=\nu(s_0\cdot s_{\mathbf e_1}).
                                                                    \tag{1}
$$
右端为单位自旋，$U_i$ 是 $i$ 处的半颗星。直接求导即得，第二项不可漏。下文用的一切空间差都消去 $A(0)$，为作反射暂取 $A(0)=4\operatorname{Var}_\nu U_0+6/\beta$，与原 Hessian 对角元不同。由[能量六次幂 (1)](../thresholdshell/specific.md#结论)，在有序紧区间，$A(z)=O_\epsilon((1+|z|)^{-6+\epsilon})$，有绝对二阶空间矩。

有
$$
  \boxed{\begin{aligned}
   A_n(p)&=\sum_{w\in\mathbb Z^2}e^{\mathrm i p\cdot w} A(n,w)\ge0,
                                   &&n=1,2,\ldots,\\
    \widehat A(0)-\widehat A(k)&\ge0, &&k\in[-\pi,\pi]^3,\\
    \mathcal B_\beta&:=\tfrac12\sum_z z_1^2 A(z)\ge0 .
  \end{aligned}}                                                     \tag{2}
$$
首式对任一坐标轴成立。特别第一层也有这个符号。证明在每条无向格边 $e=ij$ 加独立的向量高斯变量，基准为 $Z_e\sim\mathcal N(0,I_N)$。把该边原权换为
$$
       \exp\{(\sqrt{2q_i}s_i+\sqrt{2q_j}s_j)\cdot Z_e-q_i-q_j\}.
$$
积分后等于原键权，自旋仍记单位坐标。在齐次表撤场极限写
$$
            L_i=\sum_{e\ni i}(s_i\cdot Z_e/\sqrt\beta-1).
$$
给定原自旋后各边高斯的均值为 $\sqrt\beta(s_i+s_j)$，条件协方差为单位阵，因而
$$
              \mathbb E(L_i\mid s)=2U_i,\qquad
                          \operatorname{Cov}(L_0,L_z)=A(z)
$$
包括以上自选对角元。过边中点的镜面固定对应的 $Z_e$，给定两张边界面后两半有相同的条件律且独立。过点面固定面上自旋和面内高斯也一样。可先用偶周期，在有限相同横截窗中求和，随后在全格令该窗增大。均匀高斯尾允许截断。因此即使 $n=1$，把第零层的 $L_i$ 按切向频率求和仍完全在闭半空间内，反射后就是第 $n$ 层。中心化、取反射内积并除横截面积给 $A_n(p)\ge0$。按坐标逐个把 $\widehat A(k)$ 的频率改成零，每次变化是
$$
             2\sum_{n\ge1}(1-\cos(n k_i))A_n(k_\perp)\ge0 .
$$
最后一式由第一式直接求和。这里的高斯与[两种镜面上的观测](../rigidity/mirror.md#点面及键面的精确式)相差固定长度因子，所用得分留在各自的半边，避免将两半共用的整键直接当作半空间观测。

## 只计算相对扣量的一阶项

对任意有界时间表 $u$ 定义
$$
      \mathcal A_v(u)=q\sum_{j\ne v} A(j-v)(u_v-u_j).
$$
在齐次表上把预算以速度 $q(u_v-u_j)$ 改动时，$v$ 的预算不变，角积分得分 $\partial_v\log Z_h$ 的一阶变化正是这份和。可先扰动确定的有限集，再按 (1) 取全格极限。等价地，从实际扣量速度 $-q u_j$ 的线性变化中，扣除全格速度都为 $-q u_v$ 的线性变化。没有在全格上直接对一张大面积改变后的非齐次态求导。

在任一有序紧区间上，固定 $0\le t<1$，有
$$
   \boxed{\qquad
    \lim_{R\to\infty}\pi\rho R^3\mathfrak d_t \mathcal A_0(u)
                       =2q a\,\mathcal B_\beta\ge0 .
          \qquad}                                                    \tag{3}
$$
这里 $a=\nu(T_0^2-Y_0^2)$。先取 $F(v)=\mathfrak d_t u_v$。由[访问差 (3)](curvature.md#只读实际时间)，在 $|v|\le R/2$，
$$
    F(v)=\frac a{2\pi\rho}
        \left(\frac{2R}{|x-v||y-v|}
                  +\frac1{|y-v|}-\frac1{|x-v|}\right)+O(R^{-1-\delta}).
$$
误差可取任意固定阶格差分，每阶多收一幂 $R^{-1}$，允许 $\delta$ 缩小，按[空间差分](curvature.md#任意门槛的空间差分)的同一证明即可。尤其中间二阶差分为 $O(R^{-3})$。按 $j\leftrightarrow-j$ 配对，$R^3|2F(0)-F(j)-F(-j)|\le C|j|^2$，可用 (1) 作支配。逐个固定 $j$ 的连续二阶式在求和后由立方对称给
$$
       q\sum_{|j|\le R/2}A(j)(F(0)-F(j))
       =-q\mathcal B_\beta\,\Delta F(0)+o(R^{-3}).
$$
配合[局部离散曲率 (1)](curvature.md#结论)即得 (3) 的主项。

说明不能只用 $\sum_{|j|>R/2}|A(j)|=O_\epsilon(R^{-3+\epsilon})$ 而丢掉外部。固定 $t$ 时由[首达门槛 (2)](stop.md#全部门槛的同一响应)知 $\Pr_x(E_t)\gtrsim R^{-1}$，故
$$
             |F(j)|\lesssim\big(R\,\mathbb E_x u_j^2\big)^{1/2}.
$$
为在 $|j|\asymp R$ 时也得到节省，改用 $E_t$ 与 $u_j$ 的双切口。无门槛时需要保住首达而不是单个时间矩，以下给出统一处理。对任意 $0<\lambda<1/2$，
$$
             \mathbb E_x[u_j\mathbf1_{E_t}]
                \le \lambda^{-1}\mathbb E_x[u_j u_y]
                                   +\Pr_x(0<u_y\le\lambda).
$$
末项至多 $C\lambda/R$，可直接由单点 Beta 密度或[单点切口与局部度数](sequence.md#从有序时刻回到全部访问)的同一证明得到。在 $|j-x|,|j-y|\ge R^{9/10}$ 时，两切口为
$$
        \mathbb E_x[u_j u_y]
           =\frac4m\nu\big(Y_xY_jZ_jZ_yT_y
                           +Y_xY_yZ_yZ_jT_j\big)
           =O(R^{-9/5+\epsilon}).
$$
最后只需按最小距离的 $1-\epsilon/3$ 次幂作高阶平均，中窗一次项为零，另两窗均值零，使用[三窗估计](sequence.md#三窗的系数)证明中的旋转矩和空带差分即可，无需三段距离上界可比。令 $\lambda=R^{-1/4}$ 得 $|F(j)|\lesssim R^{-1/4}$，未给定项用[一点首达](stop.md#全部门槛的同一响应)。靠近两端的两个小盒合计至多 $C R^{27/10}$ 个点，那里直接用 $|F|\le1$。取 $\epsilon<1/10$ 即知 (3) 所需的外部是 $o(R^{-3})$。估计对门槛的紧子集一致。

## 留下的量

定义
$$
      \mathcal R_0=P_0(Q)-P_0(q)-\mathcal A_0(u).
$$
第一项在有限图是[终时得分](balance.md)，相关的两份均值由该文定义。$\mathcal A_0$ 可用零场极限的时间表及确定核，或先在固定大盒取和，在有限图先作比较。于是
$$
  \boxed{\quad
       \lim_{R\to\infty}\pi \rho R^3\mathfrak d_t\mathcal R_0
               =\rho'-2q a\,\mathcal B_\beta .
          \quad}                                                     \tag{4}
$$
这份余项包含**均匀扣量的一阶响应**和非线性响应，不能把它当成只有高次项。任一 $\rho'<0$ 处均迫使它为负，且绝对值至少为 $|\rho'|+2qa\mathcal B_\beta$，这里说的是 (4) 左端的极限。若沿分支有有限退序右端，则即使先加回一阶正项的任意固定比例 $0\le c\le1$，剩余的负部除以 $\rho$ 后沿逆温积分仍发散。尚需证明非线性和均匀扣量不能一起造成如此大的负贡献。
