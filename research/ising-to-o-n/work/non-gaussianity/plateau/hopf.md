# 对平方振幅直接用复转角的 Poisson 方程

**研究推导，待复核。** 任意固定整数 $N\ge3$。用单点二次场代替[投影方差界](../../center-kernel/projection.md#一模型和结论)中的实磁场，直接在两块平方振幅上作分部。这里的非负梯度权是两块各一根磁腿的同点插入，故[磁极点的梯度分开](../arrival/gradient.md#结论)给出方差不趋零、代价趋零的测试。障碍变成一项给定振幅后的复二阶矩。三分量有额外一份非负的邻边能量，四分量可只看两张独立圆周图。

## 两个几何选择

任意有限零场铁磁单位球面图，$J_{ij}=J_{ji}\ge0$，$J_{ii}=0$，坐标不带 $\sqrt2$。分成 $A,B$ 两块，记实高度
$$
      r_i=|A_i|^2,\qquad q_i=|A_i|^2-|B_i|^2=2r_i-1 .
$$
$B$ 至少二维，选其中两根实轴，组成复坐标 $b_i$。全篇可任选以下一项。

* 第一种，$A$ 一维，$a_i$ 为该实坐标，记 $\kappa=3/4,\ e=1$。取复线性延拓的实旋转组合 $V_i$，在本点作用为
$$
        V_i a_i=b_i/2,\qquad V_i\bar b_i=-a_i,\qquad V_i b_i=0 .
$$

* 第二种，$A$ 至少二维，选其中两根实轴组成复坐标 $a_i$，记 $\kappa=1,\ e=0$。同样取
$$
      V_i a_i=b_i,\qquad V_i\bar b_i=-\bar a_i,\qquad
      V_i\bar a_i=V_i b_i=0 .
$$

没有列出的坐标都不动。两种线性场都保持各点长度平方，即其矩阵对实坐标的复双线性内积反对称。故相对均匀球面先验散度为零，且各点的 $V_i$ 两两交换。写
$$
      z_i=2b_i\bar a_i,\qquad
      d_i=\begin{cases}
           a_i^2-|b_i|^2/2,&e=1,\\
           |a_i|^2-|b_i|^2,&e=0 .
          \end{cases}
$$
第一种用 $\bar a_i=a_i$。有
$$
   V_i q_i=z_i,\qquad V_i\Re z_i=-d_i+e b_i^2/2,
               \qquad V_i^2\Re z_i=-\kappa z_i .                    \tag{1}
$$
特别 $N=4$ 两块都是二维时，$(q_i,\Re z_i,\Im z_i)$ 正是 Hopf 映射的三维单位向量，且 $d_i=q_i$。$N=3$ 时 $d_i=(1+3q_i)/4$，也是给定 $q$ 后的常数。

## 有限图的平方恒等式

固定实权 $h_i>0$，写 $Z=\sum h_i z_i$。帽号表示零场下给定整张 $q$ 的条件均值，故是两张独立的有半径铁磁图。定义实数
$$
    m_i=\tfrac12\widehat{z_i\bar Z},\qquad
    M_{ij}=\tfrac18\widehat{z_i z_j\bar Z^2},\qquad
    B_{ij}=\tfrac18\widehat{b_i b_j\bar Z^2}.
$$
三项均非负，因两块内各选的平面可按非负的圆周 Fourier 展开，只有一根实轴时按符号 Ising 展开。$m_i>0$ 在开立方体成立，取 $Z$ 的本点项即有 $m_i\ge c_N h_i(1-q_i^2)$。

对闭立方体上的光滑实函数 $\psi$，导数均对 $q$，记 $w_i=\partial_i\psi$，$\psi_{ij}=\partial_i\partial_j\psi$。设 $p$ 是 $q$ 在开立方体的概率密度，定义
$$
 \begin{aligned}
      L\psi&=-p^{-1}\sum_i\partial_i(p m_i w_i),\\
      P&=\sum_i z_i\psi_{ii}
              +\tfrac12\sum_{i<j}J_{ij}(w_i-w_j)
                         (b_i\bar a_j-\bar a_i b_j),\\
      D&=\sum_i h_i w_i d_i .
 \end{aligned}
$$
按复双线性、不加共轭记条件协方差。下式各项仍是实数。

$$
 \begin{aligned}
  \mathcal J_q(\psi)
      &=\tfrac18\widehat{P^2\bar Z^2}
                   -\tfrac14(\widehat{P\bar Z})^2
                   -\widehat{\operatorname{Cov}}(P\bar Z,D)
                   +\widehat{\operatorname{Var}}D ,\\
  \mathcal B_q(\psi)
      &=\sum_{ij} M_{ij}\psi_{ij}^2
        +\tfrac e4\sum_{i<j}J_{ij} B_{ij}(w_i-w_j)^2 .
 \end{aligned}
$$
则有
$$
 \boxed{\begin{aligned}
          L\psi&=\widehat D-\tfrac12\widehat{P\bar Z},\\
   \mathbb E(L\psi)^2
     &=\kappa\,\mathbb E\sum_i h_i m_i w_i^2+
                         \mathbb E\mathcal B_q(\psi)
                         -\mathbb E\mathcal J_q(\psi).
 \end{aligned}}                                                     \tag{2}
$$

特别在上述三分量或四分量的最小分块中，$D$ 在给定 $q$ 后是常数。若对每份 $q$ 有
$$
      \widehat{P^2\bar Z^2}\le
                 2(\widehat{P\bar Z})^2+8\mathcal B_q(\psi),         \tag{3}
$$
就得到 $\mathbb E(L\psi)^2\ge\kappa\mathbb E\sum_i h_i m_i w_i^2$。这里只需
$$
          P=b^{\mathsf T}\left(2\operatorname{diag}(\psi_{ii})
                     +\tfrac12[\operatorname{diag}(w),J]\right)\bar a ,
$$
即一份对角加边上梯度给出的反对称部。

## 两次复转角分部

在原图加 $t\Re Z$，写全部 Gibbs 指数为 $U_t$，均值为 $\mathbb E_t$，条件均值加下标 $t$。$\delta_i u=V_i u+(V_iU_t)u$ 在双线性积分下的伴随为 $-V_i$。于是
$$
         P_t=\sum_i \delta_i w_i
                   =P-tD+\tfrac{et}2\sum_i h_i w_i b_i^2,
       \qquad
         \mathbb E_t[P_t F(q)]
                   =-\mathbb E_t\sum_i z_i w_i\partial_i F .
$$
在 $B$ 块所选平面上同时转角，$P,z_i$ 的荷为一，$b_i^2$ 为二，$D$ 为零。因此
$$
     \widehat{P_t}_{\,t}=t(\widehat{P\bar Z}/2-\widehat D)+O(t^2),
                     \qquad \widehat{z_i}_{\,t}=t m_i+O(t^2).
$$
将上面的分部除以 $t$ 再送 $t\to0$，就是 (2) 第一式。

又有
$$
 \begin{aligned}
    \mathbb E_t P_t^2
       &=-\mathbb E_t\sum_{i,j}w_i V_i\delta_j w_j\\
       &=\mathbb E_t\left[
          \sum_{i,j}(V_j w_i)(V_i w_j)
                     -\sum_{i,j}w_i w_j V_i V_j U_t\right].
 \end{aligned}
$$
只用了 $[V_i,\delta_j]u=(V_iV_jU_t)u$。两次微分作用于边 $ij$ 时，第一次为
$J_{ij}(b_i\bar a_j-\bar a_i b_j)/2$ 或其相反数。
第二次在同点为 $-e J_{ij} b_i b_j/4$，在另一点为其相反数。故右端是
$$
        \mathbb E_t\left[\sum_{ij}z_i z_j\psi_{ij}^2
          +\tfrac e4 \sum_{i<j}J_{ij} b_i b_j(w_i-w_j)^2
          +\kappa t\sum_i h_i z_i w_i^2\right].
$$
按转角荷数取 $t^2$ 项，正是 (2) 的两个非负量。

左端先给定 $q$。$\widehat{P_t^2}_{\,t}$ 的零阶及一阶均消失，二阶系数为
$$
          \tfrac18\widehat{P^2\bar Z^2}
                            -\widehat{P\bar Z D}+\widehat{D^2} .
$$
显式的 $b_i^2$ 项在这一步没有贡献，其荷为二且已带一个 $t$。减去条件均值平方的二阶系数 $(L\psi)^2$ 后正好剩 $\mathcal J_q(\psi)$。这就证明了 (2)。取系数全在固定的有限图上操作。

## 方差与反向见证

对任意光滑实函数 $F(q)$，$L\psi=F-\mathbb EF$ 有光滑解。确实把 $\psi$ 抬到原球面的乘积。相对逐点独立均匀球面的先验，给定 $q$ 后再平均原图的 Gibbs 权，得到光滑正密度 $p_0(q)$。半径光滑性可按各边幂展开，每点每块的总度都为偶数。$m_i$ 的分子在第 $i$ 点两块里各有一枚指定标签，故 $m_i/(1-q_i^2)$ 也在闭立方体光滑，且有严格正下界。

取相对 $p_0$ 的负散度算子，第 $i$ 点的梯度系数为 $m_i/[4(1-q_i^2)]$。这是紧连通乘积球面上的光滑一致椭圆方程，值域包含光滑中心化函数，见[单轴的同一构造](../replica/hessian.md#两次共同旋转)。再对每点两块内的独立旋转反射取平均，解只依赖 $q$，在两块任一半径为零处由径向偶光滑性仍是 $q$ 的光滑函数。因球面上 $|\nabla_i q_i|^2=4(1-q_i^2)$，限制到这类函数的算子正是 $L$。

记
$$
         \mathcal I(F)=\mathbb E\sum_i\frac{m_i}{h_i}
                                                    (\partial_iF)^2,
             \qquad \mathcal G(\psi)=\mathbb E\sum_i h_i m_i w_i^2 .
$$
对上述解，分部及 Cauchy 给
$$
   \boxed{\quad
      (\operatorname{Var}F)^2\le\mathcal I(F)\mathcal G(\psi),\qquad
      \mathbb E(\mathcal J_q-\mathcal B_q)(\psi)
                  =\kappa\mathcal G(\psi)-\operatorname{Var}F.
          \quad}                                                     \tag{4}
$$
因此只要 $\mathbb E(\mathcal J_q-\mathcal B_q)(\psi)
\le(\kappa-c_0)\mathcal G(\psi)$，$c_0>0$，即有 $\operatorname{Var}F\le\mathcal I(F)/c_0$。允许只对将要使用的解作此估计。

## 三维磁极点

取三维最近邻、偶周期磁化率端点 $\beta_*$、W 和[纯牛顿平台](selector.md)的可积二荷纪录，采用[磁极点有限图列](../arrival/polemode.md#正秩一增边后一个高斯向量的二次型)及[梯度分离](../arrival/gradient.md#结论)。写 $M$ 为该列的真实磁向量，$H_i$ 为张量位置权。设 $\lambda=\dim A/N,\ c=1-\lambda$，有光滑 $\mathcal F(r)$，令
$$
     F(q)=\mathcal F(r)-c\sum_i H_i(r_i-\lambda).
$$
则对任意一种可用的几何选择，
$$
     \boxed{\qquad
        \operatorname{Var}F\to 2N c^2\lambda^2,\qquad
        \mathcal I(F)\to0 .
              \qquad}                                                \tag{5}
$$
这里 $h_i=H_i$，零权点可加任意充分小的正数，在每张固定图上将误差取得任意小。

事实上 $\mathcal F(r)-c|M_A|^2\to0$ 于各固定次平均范数，而
$\sum H_i(r_i-\lambda)=|M_A|^2-\lambda|M|^2+o(1)$。故 $F=c\lambda|M|^2+o(1)$ 给出第一式。对 $H_i>0$ 有 $\partial_iF=H_i(S_i-c)/2$，$S_i$ 为引文中 $\partial_{r_i}\mathcal F/H_i$，其它点的导数为零。只须证明
$$
                 \mathbb E\sum_i H_i m_i(S_i-c)^2\to0 .             \tag{6}
$$

在 $m_i$ 的定义中展成选定两块内各一根轴 $p,q'$ 的交叉项。因 $S_i$ 只用 $r$，每根实轴可独立整体反号，故 (6) 左边是下列量的有限和乘固定常数
$$
      \mathbb E\left[
             \sum_i H_i(S_i-c)^2 s_i^p s_i^{q'}
                      \sum_j H_j s_j^p s_j^{q'}\right].
$$
首份和有一致二阶矩。给定绝对值后，按两根实色的铁磁符号图展开平方，逐项非负，故以去掉 $(S_i-c)^2$ 为上界。于是第二份和可换成 $M_p M_{q'}$，误差 $o(1)$。换后正是引文中两轴分居两块的梯度误差，因此得到 (6)。

由 (4)–(5)，若 W 成立，则在相应图列和光滑解上必有
$$
     \mathcal G(\psi)\to\infty,\qquad
       \mathbb E(\mathcal J_q-\mathcal B_q)(\psi)
                     =(\kappa-o(1))\mathcal G(\psi).
$$
这里的充分条件在三、四分量的最小分块已化成两张独立角图的 (3)。并未证明这个条件。类似[轴向 Hessian 的例子](../replica/cycle.md#单圈已足以反转)，检验时仍须区分任意边强图、实际条件图和 Poisson 解产生的测试。
