# 双组端口的切向四阶检验

采用[角刚度](stiffness.md)的有限图，$N\ge2$，$n=N-1$。每条非负场腿 $\ell$ 的强度记为 $h_\ell$，所在点为 $i(\ell)$，总场为 $h_i=\sum_{i(\ell)=i}h_\ell$。所有场对齐于 $X$ 轴，写 $\sigma_i=(X_i,\mathbf Y_i)$，$\mathbf Y_i$ 有 $n$ 个坐标。取场腿上的两个实列 $u,v$，支撑不交，允许不同腿落在同一点。约定
$$
 a_i(u)=\sum_{i(\ell)=i}h_\ell u_\ell^2,\qquad
 b_i(u)=\sum_{i(\ell)=i}h_\ell u_\ell,\qquad
 D_u=X_{a(u)}-\frac1n|\mathbf Y_{b(u)}|^2 ,
$$
其中变量的下标若为列，表示按该列作线性组合。记 $G_{ij}=\langle Y_i^1Y_j^1\rangle$，
$G_{uv}=b(u)^{\mathsf T}G b(v)$。

**必要条件。** 若该 $N$ 上所有有限图有两键正关联，则
$$
 \boxed{\quad Q(u,v)=\operatorname{Cov}(D_u,D_v)
                         -\frac2n G_{uv}^2\ge0 .\quad}                \tag{1}
$$
两组速度都可以有正负号。下文也给出一个无须假设两键正关联的结论。若 $2\le N\le4$，至少一组速度同号，那么 (1) 成立。

## 混合导数

在第一组沿单位切向 $Y^1$ 转角 $t u_\ell$，在第二组沿 $Y^\alpha$ 转角 $s v_\ell$，记对数配分为 $F_\alpha(t,s)$。由于两组支撑不交，
$$
 \partial_t^2\partial_s^2 F_\alpha(0,0)
  =\operatorname{Cov}(D_u^1,D_v^\alpha)
                              -2\delta_{1\alpha}G_{uv}^2 ,
 \qquad D_u^\alpha=X_{a(u)}-(Y^\alpha_{b(u)})^2.                   \tag{2}
$$
这是对配分求导后扣掉二阶项的乘积，奇阶项在对齐处消失。由共同的切向旋转不变性，(2) 在 $\alpha$ 上的平均就是 (1) 左端。

## 以真键取切向迹

设两键正关联成立。先把 $v$ 归一为 $|v_\ell|\le1$。考虑两个额外自旋 $p,q$，分别以强场 $K$ 对齐于同一方向 $g=X$。给定 $p,q$ 时，第二组每条场腿的方向通过一颗新自旋 $S_\ell$ 实现，作用为
$$
     L S_\ell\cdot[(1-|v_\ell|)g+v_\ell^+p+v_\ell^-q]
                         +h_\ell S_\ell\cdot\sigma_{i(\ell)} ,
         \qquad v_\ell^\pm=\max(\pm v_\ell,0).
$$
其它场腿照常，第一组的角速度为 $u$。再给 $p$ 一条强度为 $J>0$、角速度为 $w$ 的额外场腿，其转动沿 $Y^1$。此时 $g$ 仍是外场方向，无须另行积分。由[角刚度的多端口结论](stiffness.md#三种检验)应用于内测键 $p\cdot q$，
$$
                       \partial_t^2\langle p\cdot q\rangle_t
                                      \big|_{t=0}\le0 .               \tag{3}
$$

在 $g$ 处的球面正规坐标中写 $p=\exp_g x,q=\exp_g y$。除去两条 $K$ 场腿，给定 $p,q$ 的对数配分记作 $H(t,x,y)$，包括额外的 $J$ 场腿。令 $\nabla_-=\nabla_x-\nabla_y$，$\Delta_-=\nabla_-\cdot\nabla_-$。固定 $L,J,w$，有
$$
 \lim_{K\to\infty}K^2\partial_t^2\langle p\cdot q\rangle_t\big|_{t=0}
 =-\frac12\partial_t^2[\Delta_-H+|\nabla_-H|^2]_{t=x=y=0}.          \tag{4}
$$
确实，先以独立强场作参考，$\sqrt K x,\sqrt K y$ 各阶矩收敛至独立标准高斯的相应矩。对小定半径外的积分有指数控制，内区由 $1-\cos r\ge c r^2$ 支配。读数去掉常数后为 $-|x-y|^2/2+O((|x|+|y|)^4)$，且同时变号时不变。用
$\exp(H(t,x,y)-H(t,0,0))$ 作密度，取期望之比，扣掉读数在参考律下的均值。奇次密度项消失，乘 $K^2$ 后只剩读数二次项与密度二次项的协方差，由高斯收缩得到 (4)。有界光滑性允许连同两阶 $t$ 导数作此展开。

现在送 $L\to\infty$。给定 $p,q$ 时每条新腿除去单点球面积分 $A_N(Lr)$，$r$ 为方括号长度。除去的因子不含 $t$，故不影响混合导数，且在 $x=y=0$ 的一阶方向导数为零。[归一化辅助自旋的导数极限](stiffness.md#从两个端角实现任意实位移)表明，沿 $x=sY^\alpha,\ y=-sY^\alpha$ 的前两阶导数可用单位化方括号作场方向直接计算。它的转角为 $s v_\ell+O(s^3)$，故混合项正是 (2) 中的导数。这里同时求第一组角的两阶导数只插入一致有界的因子。

第一组与第二组在直接极限下的一次混合导数为 $\delta_{1\alpha}G_{uv}$，额外 $J$ 腿给出 $\delta_{1\alpha}Jw$。又 $\nabla_-H(0,0,0)=0$。故 (3)–(4) 给出
$$
             n Q(u,v)+nJw^2+2(G_{uv}+Jw)^2\ge0 .
$$
取 $w=-G_{uv}/J$ 再令 $J\to\infty$，即得 (1)。若不加调节腿，末项会恰好抵消 (1) 中需要扣掉的平方。

## 一组速度同号

设 $2\le N\le4$。由[同平面四阶式 (2)](angle-four.md#同一平面的四阶端角响应)，(2) 的 $\alpha=1$ 项对任何 $u,v$ 都非负。若 $N\ge3$，置 $Z=Y^2$，定义
$$
 H_i=\operatorname{Cov}(D_u^1,X_i),\qquad
 T_{ij}=-\operatorname{Cov}(D_u^1,Z_i Z_j).
$$
则
$$
 H_i\ge0,\qquad T_{ij}\ge0,\qquad
 H_i+\sum_jh_jT_{ij}=(G a(u))_i .                                 \tag{5}
$$
第一项是[增场腿不等式](amplitude-turn.md#独立增场腿)取新腿速度为零。对第二项，给定各点在平面 $(X,Y^1)$ 中的半径 $r_i$，两块条件独立。$D_u^1$ 的条件均值为平面角刚度，因圆周扭转单调而在每个 $r_i$ 上不减。$Z_i Z_j$ 的条件均值为另一块的两点函数乘以两点在该块的半径再除以该块维数，因 Ising 或圆周正关联而对每个 $r_i$ 不增。由[半径格条件](angle-four.md#球面图的正混合)立得所述符号。最后一式由同时旋转 $X,Z$ 两轴，对 $Z_iD_u^1$ 分部积分即得。

因此 (2) 在每个 $\alpha\ne1$ 上都等于
$$
                  \sum_i a_i(v) H_i+b(v)^{\mathsf T} T b(v).      \tag{6}
$$
当 $b(v)$ 同号时非负，交换两组也可。这还稍强于要求场腿上的 $v$ 同号。一般异号列下，(5) 没有给出 (6) 的符号。

## 两端支撑的检验

对任意 $N$，若两组各仅有一条场腿，且没有其它非零场腿，则 (1) 不需要两键正关联假设。设速度均为一，积分后的对数配分为 $g(c)$，$c$ 是两场方向的点积。平行与垂直切向的导数 (2) 分别为 $g'(1)+3g''(1)$ 与 $g'(1)+g''(1)$，由[单方向四阶估计](angle-four.md#同一平面的四阶端角响应)及 $g'(1)\ge0$ 都非负。后一符号来自点积展开的正系数。

这里给出的 (1) 是全图猜想的必要条件。尚未证明它在两组速度都变号时总成立，也未给出由此条件反推全图两键正关联的论证。
