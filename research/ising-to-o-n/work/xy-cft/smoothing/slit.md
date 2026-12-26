# 真分隔面上一条狭缝的预测梯度

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。记 $X_j$ 为 $x=j$ 的整层，$\pi$ 为其平稳律。对 $x\ge R$ 的任意实读数 $|F|\le1$，记 $g(X_0)=E[F\mid X_0]$。令 $B$ 为零层中长不超过 $C_0R$、宽不超过 $w$ 的坐标矩形的任意子集，$1\le w\le R$。以 $\epsilon>0$ 表示[普通二点严格幂界 (1)](../../large-charge/magneticpower.md)中的增益，置 $\alpha=\epsilon/(2+\epsilon)$。则有无条件估计
$$
      \boxed{\quad \sum_{i\in B} E|\partial_{\theta_i}g|^2
                       \le C w R^{-\alpha}.\quad}                     \tag{1}
$$
这里 $F$ 允许读整个远半空间，常数只依赖 $C_0$ 和模型。

## 一步条件波动

由[整层 Markov 性](../../ising-ii/plane.md)，一步转移 $P$ 是 $L^2(\pi)$ 的自伴收缩。将 $E[F\mid X_R]$ 移回原点记为 $h$，令 $u=P^{R-1}h$。有 $g=Pu$，且
$$
       D(X_0)=\operatorname{Var}(u(X_1)\mid X_0)\le1,\qquad
       E D=\langle h,P^{2R-2}(1-P^2)h\rangle\le C/R .              \tag{2}
$$
用最后一式时只需在 $[-1,1]$ 上逐点估计谱乘子。

给定 $X_0$，记 $C_B$ 为 $X_1$ 上对应于 $B$ 的 $2|B|$ 个实自旋坐标的条件协方差矩阵。由局部 Gibbs 密度及整层分隔，
$$
       \partial_{\theta_i}g=\beta s'_{0,i}\cdot
              \operatorname{Cov}(s_{1,i},u(X_1)\mid X_0),\qquad
       \sum_{i\in B}|\partial_{\theta_i}g|^2
                         \le \beta^2\|C_B\|_{\rm op}D .            \tag{3}
$$
确实把有限集 $B$ 的角度从 $s$ 改成 $t$，相对于原来的外部条件律，未归一密度乘上全部触及 $B$ 的指数权比。上半空间只保留 $\exp(\beta\sum_{i\in B}(t_i-s_i)\cdot s_{1,i})$，同层项和下半空间的积分只给一个共同因子。故对几乎所有余层角，$g$ 对这组角可取光滑版本。第二式对协方差向量的任意单位方向用条件 Cauchy。

## 无需条件场的逐样本强混合

由[实场协方差和给定真角的平均式 (1)、(2)](../../continuity/noisy-path.md)，对 $C_B$ 的每个二阶块有
$$
       E\|(C_B)_{ij}\|_{\rm op}^2
         \le E\|(C_B)_{ij}\|_{\rm op}
         \le C(1+|i-j|)^{-1-\epsilon}.
$$
先在有限自由盒给定有限组零层角，利用 Ginibre 及全格二点界。固定有限观测的条件密度随自由穷竭收敛，因有限改动权比给出一致有界、等度连续且有正下界的有限维密度。再扩大观测至整层用鞅收敛。对角块直接用一。

把矩阵拆成距对角至多 $m$ 和大于 $m$ 的两部分。近部算子范数至多 $Cwm$，因每行至多有这么多项。远部 $L$ 满足
$$
     E\|L\|_{\rm HS}^2\le C |B|w m^{-\epsilon}
                             \le C R w^2m^{-\epsilon}
$$
（按二进壳求和）。代入 (3)，近部用 $ED$，远部用 Cauchy 及 $ED^2\le ED$，得
$$
       \sum_{i\in B}E|\partial_{\theta_i}g|^2
               \le Cw(m/R+m^{-\epsilon/2}).
$$
取 $m=\lceil R^{2/(2+\epsilon)}\rceil$ 即为 (1)。

## 遮去狭缝

记 $Y=X_0|_{B^c}$。令 $\mathcal P(Y)$ 为 $X_0|_B$ 给定 $Y$ 时相对角梯度的 Poincaré 常数。对任意 $M>0$，
$$
     E\operatorname{Var}(g\mid Y)
         \le C M w R^{-\alpha}+\Pr\{\mathcal P(Y)>M\}.             \tag{4}
$$
若额外假设标准柱曲率有界，且 $A$ 是 $x\ge R$ 中直径 $O(R)$ 的任意原格记录，只要 (4) 右边趋于零，就有
$$
         E\|p(A\in\cdot\mid X_0)-p(A\in\cdot\mid Y)\|_{\rm TV}
                                  \longrightarrow0 .
$$
事实上在 $A$ 与 $X_0$ 间另取整层，用[两端有限划分 (3)](../../ising-ii/compact.md)取值数一致有界的 $A$ 端划分，使给定 $X_0$ 后预测 $A$ 在平均总变差内可任意逼近为预测该划分再按自身边缘重抽。换成 $Y$ 后同一误差不增，再对有限个原子用 (4)。同样，$Y$ 给定后，$A$ 与 $x\le0$ 的全部原格记录在平均总变差中渐近独立。

(1) 直接控制零层在 $B$ 各点依次作单点条件重抽的平稳可逆连续时间动力学，每点速率一，历时 $t$ 的预测均方改变量至多 $CtwR^{-\alpha}$。这是因为每一点的条件密度相对 Haar 有一致上下界，故其方差至多为常数倍的角导数能量，而 $1-e^{-t\lambda}\le t\lambda$。**整条狭缝完全重抽**还须控制 (4) 的尾或找到其它比较。给定 $Y$ 后两半空间仍被积分掉，即使宽度一也不能直接将 $B$ 当作一维有限程 Gibbs 链。
