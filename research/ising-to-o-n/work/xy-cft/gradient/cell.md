# 两枚磁窗的平均条件协方差控制逐根得分

**研究推导，待复核。** 采用真实加性高斯报告。这里每道条件协方差都在报告值给出后取模，再对产生该报告的**同一模型**取平均。为比较两种已读范围，只需一端的基础磁窗和另一端若干固定磁窗。不需要比较两个端盒的全部角型，不在错配数据上求导，也不改变精度。下文给定量估计；将要用的远距小量仍未证明。

## 一格的两个估计

任意有限表 $D$ 上，给定真场后读
$$
           Y_i=X_i+N_i,
$$
其中 $X_i$ 是固定有界维数的实信号，各 $N_i$ 为相互独立的标准高斯且独立于真场。设每个固定 $b>0$ 下 $\sup_i E\exp(b|X_i|^2)\le C_b$。$E_J$ 表给定 $Y_J$ 后的条件均值，$C_J(U,V)$ 为相应的条件协方差。所有 $L^p$ 范数取实际报告律，可含真场。$\nabla_j$ 只微分 $j$ 的报告值。

一格 $j\in J$，$1<p<p'<\infty$ 时
$$
  \|B-E_{J\setminus j}B\|_p\le C_{p,p'}\|\nabla_j B\|_{p'}          \tag{1}
$$
对光滑的 $Y_J$ 函数 $B$ 成立，常数不随表长变化。事实上，给定 $Y_{J\setminus j}$，本格相对标准高斯 $\gamma$ 的密度为
$$
      r(y)=E_{J\setminus j}\exp(y\cdot X_j-|X_j|^2/2).
$$
按 Jensen，$E\int (r^b+r^{-b})d\gamma$ 在每个固定 $b\ge1$ 一致有界。先从 $B$ 减去该格在 $\gamma$ 下的均值，以此代替真实条件均值只需常数二。取 $p<p_1<p'$，用 Hölder 把真实 $p$ 阶换为其余报告真实、本格纯噪声的 $p_1$ 阶。逐个其余报告应用高斯 $L^{p_1}$ Poincaré，再按逆密度换回真实 $p'$ 阶。中间一步也可直接沿两份独立高斯的四分之一圆积分梯度。

设 $U,V$ 为真场读数，各固定阶矩有统一界。对 $B=C_J(U,V)$ 及 $j\in J$，
$$
  \|B\|_p+\|\nabla_j B\|_p
       \le C_{p,\alpha}(E|B|)^\alpha,\qquad 0<\alpha<1/p.            \tag{2}
$$
范数也可以是任一固定大小向量的欧氏范数。由高斯似然，
$$
     \partial_{j,a} E_J Z=C_J(Z,X_j^a)
$$
对不读噪声的 $Z$ 成立。对乘积反复用此式及条件 Jensen，本格任意固定阶数据导数的各固定阶矩一致有界。将本格在任一单位方向平移至多一，在真实报告律下只改变这些界的常数，因为固定真场后是高斯平移，密度比有一致固定阶矩。对任意 $p_1>p$，$B$ 的平移值在 $p$ 阶范数中至多为 $C\|B\|_{p_1}$。用 $0,h,\ldots,k h$ 求一阶差商，真导数的 $p$ 阶范数至多
$$
              C_{k,p,p_1}(h^{-1}\|B\|_{p_1}+h^k),
                     \qquad 0<h\le1/k .
$$
取大 $k$，令 $p_1$ 足够接近 $p$，再用任意较高矩插值到一次矩即得 (2)。

## 一批不碰根的速度

设 $V_k$ 为与 $X_k$ 同维的真场读数，各固定阶矩有统一界。写
$$
      W_k=N_k\cdot V_k,\qquad
      \epsilon_J(j,k)=E|C_J(X_j,X_k)|+E|C_J(X_j,V_k)|.
$$
对 $j\ne k$ 且 $j,k\in J$，有
$$
    \boxed{\quad
       \|E_J W_k-E_{J\setminus j}W_k\|_p
                  \le C_{p,\alpha}\epsilon_J(j,k)^\alpha,
                    \qquad 0<\alpha<1/p .
    \quad}                                                         \tag{3}
$$
这里 $V_k$ 不另给报告。确实，对任一根分量 $X_j^a$，
$$
 \begin{aligned}
   \partial_{j,a}E_J W_k
     =\sum_b\big[&
       (Y_k^b-E_J X_k^b) C_J(X_j^a,V_k^b)
       -(E_J V_k^b) C_J(X_j^a,X_k^b)\\
       &-\partial_{k,b} C_J(X_j^a,V_k^b)\big].
 \end{aligned}
$$
最后一项恰是三个量的条件三阶累积量。此处必须保留同一张表中的条件中心化。用 (1)、(2) 和 Hölder，各次指数可任取足够接近 $p$ 即得。$j=k$ 时导数另有直接项，不用 (3)。

对 $U\subset J\setminus j$，独立噪声也给出
$$
 \Big\|(E_J-E_{J\setminus j})\sum_{k\in U}W_k\Big\|_p
      \le C_{p,\alpha}\min\left\{\sqrt{|U|},\
                             \sum_{k\in U}\epsilon_J(j,k)^\alpha\right\},
                              \qquad p\ge2.                         \tag{4}
$$
第一项只须给定真场后用条件高斯的矩，再按 Jensen。第二项用 (3) 直接相加。

## 用相同强度增大已读区域

在单位格中心的有限表中固定一根 $i$，取任意不含 $i$ 的先前集合 $P$。$A_l=P\cap Q_l(i)$，其中 $Q_l$ 按最大范数，$J_l=A_l\cup\{i\}$。令
$$
 \begin{aligned}
    H_k&=c_k N_k\cdot V_k,\qquad |c_k|\le(1+|k-i|_\infty)^2,\\
    B_l&=E_{J_l}\sum_{k\in J_l}H_k-E_{A_l}\sum_{k\in A_l}H_k.
 \end{aligned}
$$
这正是报告的速度取 $c_k V_k$ 时的增根得分。由于 $H_i$ 在只给其它数据时条件均值为零，第二个和也可把根放进去。所有范数仍对一份真场及其配套噪声计算。

对二幂 $M\ge2$，令 $L=M^{4/5}$。固定 $A_M\setminus A_{M/2}$ 的任一枚举。下面只问两类表上的 $\epsilon_J(j,k)$。

* 在 $J=J_{M/2},J_M$ 上，$j=i$，$|k-i|_\infty>L$。
* 在 $A_{M/2}$ 上按枚举逐点增加，$j$ 为刚增入的点，$J$ 为增加后的集合或再加根 $i$，$|k-i|_\infty\le L$ 且 $k\in J$。只用 $M$ 足够大从而 $L\le M/4$ 的情形。

假设这些值分别至多为 $C |k-i|_\infty^{-\rho}$、$C M^{-\rho}$，其中 $\rho>15$。则有某个 $p>2$、$\eta>0$，
$$
       \boxed{\qquad
                \|B_M-B_{M/2}\|_p\le C M^{-2-\eta}.
       \qquad}                                                     \tag{5}
$$
也可只在两类表各自的下面求和中验证平均版本。

先对两张 $J_l$ 表分别丢掉 $|k-i|_\infty>L$ 的速度，**仍保留其报告**。按 (3)，相应代价的和至多
$$
       C_{p,\alpha}\sum_{l=1}^\infty
               {\bf1}_{l>L}\, l^{4-\rho\alpha}
                    \le C_{p,\alpha} L^{5-\rho\alpha},              \tag{6}
$$
这里 $l$ 取整数，$\alpha<1/p$ 且 $\rho\alpha>15/2$。在近端保留同一个
$$
            H=\sum_{k\in J_M\cap Q_L(i)} H_k.
$$
沿第二类枚举，对含根和不含根的表各自计算 $E_J H$ 的变化。每项都是同一变量在扩充资料时的预测鞅差，即使不含根也如此。由 (3)，每项 $p$ 阶范数至多 $C L^5 M^{-\rho\alpha}$。由于只有 $O(M^3)$ 步，鞅平方函数界和 Minkowski 给总费用
$$
                      C_p M^{3/2} L^5 M^{-\rho\alpha}.              \tag{7}
$$
也可直接用 $L^p$ 鞅差平方和不等式。两项在 $\rho\alpha=15/2$ 时都为 $O(M^{-2})$，取 $p>2$ 足够接近二、$\alpha<1/p$ 足够接近 $1/p$ 就有严格余量。小的 $M$ 只用 (4) 的第一项和本格高矩即可。

更精确地，(6) 可用
$$
     C\sum_{J=J_{M/2},J_M}
            \sum_{k\in J\setminus Q_L(i)}
                          |c_k|\epsilon_J(i,k)^\alpha
$$
代替，(7) 可用
$$
     C\left[
       \sum_{(J,j)}
          \left(\sum_{k\in J\cap Q_L(i)}
                        |c_k|\epsilon_J(j,k)^\alpha\right)^2
       \right]^{1/2}
$$
代替。第二个和包含两串历史。只需上述两项合计为 $O(M^{-2-\eta})$。此处只涉及有限个真实报告表和单份模型上的线性条件协方差，至今没有取得它们在临界 XY 的所需远距估计。
