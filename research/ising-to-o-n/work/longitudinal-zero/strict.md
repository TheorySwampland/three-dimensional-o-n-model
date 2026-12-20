# 四点图树上所有共同圈的下界

取[沿两点粘合的四点图树](tree.md)中的两条不同底边 $e,f$，每条底边上允许任意两端铁磁图。先取整数 $N\ge3$。记 $C_g$ 为底边 $g$ 的内积，积分掉替换图内部后的权记为 $K_g(C_g)$，取变量为内积本身。常数权可代表缺边。定义单边量
$$
 \begin{aligned}
   Z_g&=\int K_g\,d\omega_N,&
   \rho_g&=Z_g^{-1}\int tK_g(t)\,d\omega_N(t),\\
   V_g&=Z_g^{-1}\int (t-\rho_g)^2 K_g(t)\,d\omega_N(t),&
   b_g&=K_g(-1)/K_g(1),\qquad a_g=Z_g/K_g(1).
 \end{aligned}
$$
$\omega_N$ 是均匀球面首坐标的概率律。令 $\gamma$ 遍历包含 $e,f$ 的简单圈，不区分起点和方向。$B_\gamma$ 为不在 $\gamma$ 中但至少有一端在圈上的所有底边。则
$$
 \boxed{\quad
 \operatorname{Cov}(C_e,C_f)
       \ge N V_e V_f\, a_e^2 a_f^2
          \sum_{\gamma}
                \left(\prod_{g\in\gamma\setminus\{e,f\}}\rho_g\right)
                \left(\prod_{g\in B_\gamma} b_g\right).
 \quad}                                                              \tag{1}
$$
特别，若在测量边之外存在一个使用非恒定角权的共同圈，则严格为正。反之若删去恒定权的非测量边后无共同圈，两个读数独立。确实沿割点分块时，给定公共点的自旋，两侧的内积读数条件独立，且条件律都与该点方向无关。两条不同边位于同一个双连通块等价于它们位于同一简单圈，亦见[共同圈展开](../dimer-hit/warm.md)。

对普通边 $K_g(t)=e^{J_g t}$，有 $\rho_g=\mathfrak m_N(J_g)$、$V_g=\mathfrak m_N'(J_g)$、$b_g=e^{-2J_g}$。在长路径上，(1) 只为圈外入射边支付逐边的指数因子。两条测量键没有耦合时，前因子为 $1/N$。

## 将不同圈分开

写 $X_g=(1+C_g)/2$，按[两端图非负展开](terminal.md)将每个 $K_g$ 看作 $X_g$ 的非负整数次幂混合。按各边的幂系数之积乘相应整图配分抽取次数向量 $m$。给定 $m$ 后两键协方差非负，且两个条件均值均随任意一条边的次数不减。这来自[次数格条件](tree.md#插入及次数格条件)，因为各增加一条幂只需在相应纯幂图上取协方差。次数向量自身也正关联。于是
$$
             \operatorname{Cov}(C_e,C_f)\ge
             \mathbb E\big[\operatorname{Cov}(C_e,C_f\mid m)\big].   \tag{2}
$$

为保留测量边自己的物理权，**改为只抽取 $e,f$ 以外的次数**。对于固定的两测量权，这个版本的 (2) 仍然成立。固定其余次数后，带两份原测量权的图满足同一两键不等式，故其配分对所抽次数满足格条件，各测量均值也随这些次数不减。以下均使用这个版本。

对每个 $\gamma$ 只保留如下次数事件。圈上的非测量边次数大于零，$B_\gamma$ 上次数全为零。不同圈给出不交事件，因从一条共同的测量边出发，在第一次离开另一圈处，同一条非测量边会被一边要求次数正、另一边要求次数零。

## 取出圈上的两个谐波

固定一个事件及圈上各个非测量幂 $m_g>0$。圈上与圈外分离，圈上权为 $K_e,K_f$ 和 $X_g^{m_g}$。记相应圈配分为 $Z_\gamma(m)$。给每条边权 $F$ 定义
$$
                   F_l=\int P_l^{(N)} F\,d\omega_N.
$$
对测量边的权 $F$ 记 $\dot F_l=\int P_l^{(N)}(t)t F(t)d\omega_N(t)$。由[标记键的球谐传递](jacobi.md#沿两端图传递一个标记)，从一条零强度标记键出发与实际两端图并联，有
$$
                 F_k\dot F_l-\dot F_k F_l\ge0\quad(k<l).
$$
这也包括常数权。沿圈求积只保留同一次数，故[两侧相接公式](jacobi.md#两侧相接)的每一项均非负。仅取 $k=0,l=1$，因 $d_0=1,d_1=N$，在测量边上的二阶子式为 $Z_e^2 V_e$ 和 $Z_f^2 V_f$，得到
$$
 Z_\gamma(m)^2\operatorname{Cov}_{\gamma,m}(C_e,C_f)
  \ge N Z_e^2 V_e Z_f^2 V_f
                \prod_{g\in\gamma\setminus\{e,f\}} z_g(m_g) h_g(m_g),
$$
其中 $z_g(k)=\int ((1+t)/2)^k d\omega_N(t)$，
$h_g(k)=\int t((1+t)/2)^k d\omega_N(t)$。两条测量权用各自最大值控制后，剩下是森林，逐叶积分给
$$
         Z_\gamma(m)\le K_e(1)K_f(1)
                        \prod_{g\in\gamma\setminus\{e,f\}} z_g(m_g).
$$

将这后一估计只用一次，便得到
$$
 Z_\gamma(m)\operatorname{Cov}_{\gamma,m}(C_e,C_f)
   \ge \frac{N Z_e^2 V_e Z_f^2 V_f}{K_e(1)K_f(1)}
                    \prod_{g\in\gamma\setminus\{e,f\}}h_g(m_g).
$$
按各个正幂的原系数求和，因 $h_g(0)=0$，每因子正好成为 $Z_g\rho_g$。要求次数为零的边各给 $K_g(-1)$。圈外完整配分记为 $Z_{\rm out}$，也同时乘回。另一方面原图总配分至多为
$$
      Z_{\rm out}\, K_e(1)K_f(1)
        \prod_{g\in\gamma\setminus\{e,f\}} Z_g
        \prod_{g\in B_\gamma} K_g(1),
$$
同样因为去掉两条测量边和圈外入射边后，圈的剩余部分是森林。相除并对不交事件求和，得 (1)。

该下界只依赖实际两端核的一次谐波、方差及端点比。证明用到每个条件幂图的符号和次数正关联，尚不能直接移至任意支撑的图。
