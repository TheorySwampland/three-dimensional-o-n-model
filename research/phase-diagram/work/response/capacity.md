# 后验均值的一阶变化和真实远协方差的容量

研究推导，待复核。取[同步报告](../centerstep/fourth.md#终点条件分布的变分)的共同布朗运动，改用**同一张真实图**上一个参数的线性响应。下式保留每个空间切口的有符号系数。各切口系数可先求倒数再合并，报告顺序允许随图及所测参数另选。

## 有限图

有限零场或有实场的单位球面图，$N\ge2$。任意划分顶点为块，只把跨块边列入 $E$。块内任意严格正连续权归入乘积先验 $\rho$，各块间的最近邻作用为 $J_e X_i\cdot X_j$，$J_e>0$，$X_i\in S^{N-1}$。公式也适用于一般正耦合图。令 $F,G$ 为两个有界实测试，各在一块上，两块不同。加参数 $\lambda(F+G)$，沿下述同一份布朗运动取终点后验均值，记为 $m_i^\lambda$。置
$$
    d_i=\left.\partial_\lambda m_i^\lambda\right|_0,\qquad
    d_i(s)=\mathbb E[d_i\mid\mathcal F_s] .
$$
条件期望在布朗创新上取，后验均值已包括全部观测随 $\lambda$ 的变化。特别是 $\mathbb E d_i=\operatorname{Cov}(X_i,F+G)$。各边可取不同确定性时序 $b_e(s)$，只需有界可测、$\int_0^1 b_e(s)^2 ds=1$。

任取块内常数 $\varphi_i$，在 $F$ 所在块为一、$G$ 所在块为零。则
$$
 \boxed{\quad
       \operatorname{Cov}(F,G)
          \le \sum_{e=ij\in E} a_e(\varphi_i-\varphi_j)^2,\qquad
        a_e=J_e\int_0^1 b_e(s)^2\,
                        \mathbb E[d_i(s)\cdot d_j(s)]\,ds .
       \quad}                                                       \tag{1}
$$
以下给出余项为非负二次型的恒等式。尤其不必先将 $a_e$ 改成绝对值。

## 终点的线性方程

以 $\mathcal B_s X$ 表示边列 $(b_e(s)\sqrt{J_e}(X_i+X_j))_e$，$W$ 是每边一份独立的标准 $N$ 维布朗运动，$\mathcal F_s$ 为其滤过。以下先以 $\lambda F$ 为参数。置
$$
   R_\lambda(s,z)=\log\int
      \exp\left\{\lambda F+z\cdot X+
          \tfrac12\int_s^1|\mathcal B_r X|^2 dr\right\}d\rho(X),
 \qquad
 \begin{aligned}
    dZ_s&=\mathcal B_s^{\mathsf T}(dW_s+u_s\,ds),\quad Z_0=0,\\
    u_s&=\mathcal B_s\nabla R_\lambda(s,Z_s).
 \end{aligned}
$$
终点的后验是 $R_\lambda(1,Z_1)$ 中的概率，$m^\lambda=\nabla R_\lambda(1,Z_1)$。在固定图上，梯度及其各阶导数一致有界，反馈方程有唯一解且可沿同一 $W$ 对参数求导。由热方程或[终点变分 (2)](../centerstep/fourth.md#终点条件分布的变分)，最优值为实际对数配分加 $\sum_e J_e$，最优漂移恰为 $u_s$。$\nabla R_\lambda(s,Z_s)$ 是终点均值的条件期望。因而 $u_s=\mathcal B_s\mathbb E[m^\lambda\mid\mathcal F_s]$。

令 $\mathcal A v=\int_0^1\mathcal B_s^{\mathsf T}v_s ds$，定义域为平方可积适应过程，值域为终点随机向量，内积都包含期望。因此
$$
    (\mathcal A^*d)_s=\mathcal B_s\mathbb E[d\mid\mathcal F_s],
    \qquad \mathcal K=\mathcal A\mathcal A^*.
$$
以 $H$ 记 $\lambda=0$ 时终点后验下 $X$ 的协方差阵。它逐块对角且正定。记 $l_F=H^{-1}\operatorname{Cov}_{\rm post}(X,F)$，只在 $F$ 块上非零。令 $d_F$ 为此单独扰动的终点均值导数。对终点求导，输入 $Z_1$ 的导数是 $\mathcal K d_F$，故
$$
       \mathcal M d_F=l_F,\qquad
                     \mathcal M=H^{-1}-\mathcal K.                    \tag{2}
$$
沿该试验对 $\mathbb E\langle G\rangle_{\rm post}$ 微分，因两块条件独立，得
$$
       \operatorname{Cov}(F,G)=\langle H l_G,\mathcal K d_F\rangle
                       =\langle d_G,\mathcal M d_F\rangle .
$$
第二步用了 $l_F,l_G$ 支撑不同及 (2)。试验中所需的 $H^{-1}$ 可作二次型使用。由线性投影，
$\operatorname{Cov}_{\rm post}(F,X) H^{-1}\operatorname{Cov}_{\rm post}(X,F)\le\operatorname{Var}_{\rm post}F$；另一方面 $d_F=H(l_F+\mathcal K d_F)$，故所有配对可积。

## 二次型的余量

$\mathcal M\succeq0$。事实上在最优漂移上任取有界适应变分 $v$，由终点变分二阶导数非正，
$$
              \mathbb E(\mathcal A v)^{\mathsf T} H\mathcal A v
                       \le \mathbb E\int_0^1 |v_s|^2 ds .
$$
故 $\mathcal A^* H^{1/2}$ 为收缩。更精确地令 $H_s=\nabla^2 R_0(s,Z_s)$，$\mathcal A_s v$ 为截止在 $s$ 的同一积分，则
$$
  \langle r,\mathcal M r\rangle=
      \mathbb E\big|H^{-1/2}(r-H\mathcal K r)\big|^2+
      \mathbb E\int_0^1
        \big|(\mathcal A^*r)_s-\mathcal B_s H_s
                              \mathcal A_s\mathcal A^*r\big|^2 ds .    \tag{3}
$$
确实，任意漂移与最优值的差恰是该漂移偏离沿自身过程计算的反馈的平方积分的一半。沿 $v$ 在最优处取二次项就把
$\|v\|^2-\langle\mathcal A v,H\mathcal A v\rangle$
写成相应的平方积分。取 $v=\mathcal A^*r$ 再配方得 (3)。有界变分取极限即可。

用 $d=d_F+d_G$，置 $r=\varphi d-d_F$。因 $\varphi$ 块内不动且 $\mathcal M d=l_F+l_G$，直接展开有
$$
 \begin{aligned}
  \langle r,\mathcal M r\rangle+\operatorname{Cov}(F,G)
       &=\langle\varphi d,\mathcal M\varphi d\rangle
                     -\langle\varphi^2 d,\mathcal M d\rangle \\
       &=\sum_{e=ij}a_e(\varphi_i-\varphi_j)^2 .
 \end{aligned}                                                       \tag{4}
$$
$H^{-1}$ 的两项相消，$\mathcal K$ 的交叉项给最后一式。由此证明 (1)。

## 两端同强实场

取[对称柱](../../../ising-to-o-n/work/longitudinal-zero/symmetric.md#两个判据)，柱长 $j$、横截面积 $S$。两端用相同实场 $t>0$ 和相同自由延伸，各取一块，内部可分为单点。固定截面时也可用正首向量作延伸权。令 $F=t X_L,G=t X_R$，$X_L,X_R$ 为端面指定坐标的和。此时 $d_i$ 就是两端同时改变 $\log t$ 时的**全部坐标**响应，$H_a(j,t)=\operatorname{Cov}(F,G)\ge0$。

将 $a_e$ 对第 $k$ 个横切口上全部竖边相加为 $A_k$，从 $k=1$ 到 $j$。在 (1) 只用该切口的阶跃得 $A_k\ge H_a(j,t)$，在全部切口取最佳斜率得
$$
   H_a(j,t)\le
       \left(\sum_{k=1}^j A_k^{-1}\right)^{-1}
       \le \frac{\beta}{2j^2}
          \sum_{\text{竖边 }e=il}\int_0^1 b_e(s)^2\,
                        \mathbb E(|d_i(s)|^2+|d_l(s)|^2)\,ds.          \tag{5}
$$
若某 $A_k=0$，中间式取零。于是对 $n\asymp\sqrt S$，若在两种端权各能选取时序，使 (5) 最右求和除以 $jS$ 后，按 $dt/t$ 积分于 $[1/n,1]$，再在 $n/2\le j\le n$ 上取算术平均得到 $o(1)$，则普通自由盒定心成立。这里用的是[同强处判据 (2)](../../../ising-to-o-n/work/longitudinal-zero/symmetric.md#两个判据)，判据只要求有限 $N\ge4$。可取时序为常数一，此时只需终点 $d_i$ 的平方估计。也可只在一部分切口上用调和平均。

(5) 控制的是对固定创新的后验均值导数。仅用实际无观测图上的条件均值 $\mathbb E d_i$ 做估计，尚不足以控制平方。
