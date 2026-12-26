# 任意固定个角度线性读数的平移，容许保留有限个真角

**原格引理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的全格态。本页只用有限相互作用和有限度数，不要求 W 或 H。给定任意有限表 $E$ 及确定的实矩阵 $B_x:\mathbb R^2\to\mathbb R^m$，读数
$$
                    U=\sum_{x\in E}B_x S_x,\qquad S_x=\sqrt2\,s_x .
$$
不对矩阵定秩、定方差或定符号。为处理同一点两个坐标只能在一条圆上移动的退化，以下只在略去有限个位置后得到的方向上平移，但仍在**原读数**中作平移。

## 结论

存在确定的 $F\subset E$，$|F|\le C_m$，置
$$
                     G=\sum_{x\in E\setminus F}B_x B_x^\top .
$$
给定任意 $|V|\le1$ 只读表外的自旋，及任意 $g$ 满足 $\|g\|_{\ell^2}\le B$，有
$$
      \boxed{\quad
       \sup_{0\le H\le1}
       \left|E\big[V e^{\mathrm iY(g)}
          (H(U+G^{1/2}z)-H(U))\big]\right|
                        \le C_{m,B}|z|^\delta ,\qquad \delta>0 .
              \quad}                                               \tag{1}
$$
这里 $Y(g)=\sum_x g(x)\cdot S_x$，可先取有限支撑。$H$ 为任意可测函数。上界对所有表大小和矩阵一致。**这里没有把 $F$ 的自旋加入 $V$**，其中部分真角将在证明 (1) 时用于平移。引入 $F$ 的好处在于随后可在给出它们的条件下，对 $U$ 剩下的部分使用[小簇估计](grain.md)。

## 选取权重

取 $0<c<1/(4m)$。先从现有表 $T=E$ 出发，设 $r$ 是 $B_x$、$x\in T$ 的列张成空间维数。若存在非空 $J\subset T$，使移走这些位置以后秩的损失至少为 $c|J|$，则移去它们，继续。总共移走至多 $m/c$ 个位置。若最后 $r=0$，取这些被移走的位置为 $F$ 即可。以下在剩余 $r$ 维列空间中计算。

可以选择 $0<\omega_x\le1$ 使
$$
       P=\sum_{x\in T}\omega_x B_x B_x^\top,\qquad
       b_x=\sqrt{\omega_x}P^{-1/2}B_x,\qquad
       \operatorname{Tr} b_x b_x^\top\le c ,
$$
且 $\omega_x<1$ 的位置至多 $r/c$ 个。确实在 $s_x\ge0$ 上极小化
$$
        \log\det\!\left(\sum_{x\in T}e^{-s_x}B_xB_x^\top\right)
                      +c\sum_{x\in T}s_x .
$$
对第一项作 Cauchy–Binet 展开，按 $s_x$ 从小到大贪心选一组列基。对几乎所有 $t\ge0$，基中来自 $J_t=\{x:s_x>t\}$ 的列数恰是移走 $J_t$ 后的秩损。故所取一项给整个函数下界为常数加
$\int_0^\infty(c|J_t|-\text{移走 }J_t\text{ 的秩损})\,dt$。常数可依赖这张有限表，因为只有有限组非退化基。由选择 $T$，当 $\max s_x\to\infty$ 此下界趋无穷，故取到极小。单坐标导数给所需结论，$\omega_x=e^{-s_x}$，小于一时对应迹等于 $c$，且全部迹之和为 $r$。

令 $F$ 为第一步移去的位置及第二步 $\omega_x<1$ 的位置。则 $G\preceq P$，作用域都在剩余列空间内。只须证明对 $P^{1/2}w$ 的平移有 (1)，因为取 $w=P^{-1/2}G^{1/2}z$ 时 $|w|\le|z|$。

## 角度导数的行列式

给定 $T$ 外的全部原角，用真实条件密度 $p$ 积分。在 $T$ 上记 $D_x=\sqrt{\omega_x}\partial_{\theta_x}$，点处角导数记为 $\dot S_x$。置
$$
           Z=P^{-1/2}\sum_{x\in T} B_xS_x,\quad
           u_x=D_x Z=b_x\dot S_x,\quad
           M=\sum_{x\in T} u_x u_x^\top .
$$
由 $\sum b_x b_x^\top=I_r$，有 $0\preceq M\preceq 2I_r$。对任意 $0<\eta<1/2$，
$$
                       E_p(\det M)^{-\eta}\le C_{m,\eta}.           \tag{2}
$$

先在独立 Haar 角下看 $\det M$ 的平均。按 Cauchy–Binet，它是各组 $r$ 个不同位置的角导数行列式平方之和。由于 $E_{\rm Haar}\dot S_x\dot S_x^\top=I_2$，平均后正是所有从不同位置各选一列 $b_x$ 的列基行列式平方之和。如果也允许一个位置选两列，则总和为一。含给定位置两列的项之和为 $\det(b_x^\top b_x)$，可把该位置的两列的平方权同时改为 $1+t$，在 $\det(I+t b_x b_x^\top)$ 中取二次项。故不合条件的项之和至多 $\sum_x(\operatorname{Tr} b_x b_x^\top)^2/4\le c r/4$。

对一组不同位置的角导数行列式 $Q$，写 $a=E_{\rm Haar}Q^2$。$a>0$ 时，有 $E_{\rm Haar}|Q|^{-2\eta}\le C_{m,\eta}a^{-\eta}$。确实逐角积分，每角均为 $A\cos\theta+B\sin\theta$，负次矩给 $C_\eta(A^2+B^2)^{-\eta}$。其中选取余下角度二阶矩较大的一项，迭代至常数。每次选中的平方均值至少为该步原均值，故所列上界成立。只涉及至多 $m$ 个角，真实条件密度相对 Haar 有固定上界，条件于其余角也一样。于是按各 $a$ 为权对 $\det M$ 的和作负次幂 Jensen，并用 $\sum a\ge1-c r/4$，得到 (2)。

## 平移的积分分部

记 $L=\sum_x(D_x^2+(D_x\log p)D_x)$。有
$$
          E_p|LZ|^2\le C_m,\qquad
          \sum_x |u_x|^2+\sum_x\|D_x M\|_{\rm HS}^2\le C_m .         \tag{3}
$$
后者由 $D_xu_y=0$ 对 $x\ne y$ 及 $|D_xu_x|\le\sqrt2\|b_x\|_{\rm HS}$ 直接得到。前者对 $Z$ 每个分量用两次分部积分，得到
$$
     E_p|L Z_j|^2
        =E_p\sum_{x,y}|D_xD_y Z_j|^2
          -E_p\sum_{x,y}(D_xD_y\log p)(D_x Z_j)(D_y Z_j).
$$
因邻接度有界及 $\omega_x\le1$，第二项中的 Hessian 算子范数有固定上界，故得 (3)。

取 $0<\epsilon<1$，$\chi$ 为行列式的光滑截断，在 $\det M\le\epsilon$ 时为零，$\det M\ge2\epsilon$ 时为一，一阶导数至多 $C/\epsilon$。先取光滑 $0\le H\le1$，把表外固定贡献及 $P^{1/2}$ 矩阵合入 $H$ 得到 $Z$ 上的有界函数 $h$。沿任意单位向量 $v$，
$$
     \chi\,\partial_v h(Z+w)
               =\sum_x (u_x^\top\chi M^{-1}v)\,D_x h(Z+w).
$$
右侧在截断为零处约定系数为零。乘上 $e^{\mathrm iY(g)}$ 按 $p$ 积分，把导数移到系数和指数上。由 (3)，$\|\chi M^{-1}\|\le C_m/\epsilon$ 及 $\sum_x\|D_x(\chi M^{-1})\|^2\le C_m\epsilon^{-4}$，所得绝对值至多 $C_{m,B}\epsilon^{-2}$。确实移到 $u_x$ 和密度的合项正是 $LZ$，移到指数只需 $\sum|D_xY(g)|^2\le2B^2$。对 $w$ 沿线段积分，用 (2) 加回截断舍弃的两端，费用至多
$C_{m,B,\eta}(|w|\epsilon^{-2}+\epsilon^\eta)$。取 $\epsilon=|w|^{1/3}$ 处理小位移即证 (1)。一般可测 $H$ 可同时按位移前后两份有限测度作一阶光滑逼近。给定角外的常数均一致，故乘回 $V$ 并积分仍成立。
