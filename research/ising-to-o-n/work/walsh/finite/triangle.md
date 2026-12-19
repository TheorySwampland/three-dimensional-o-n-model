# 正场横向核的三点不等式

任意有限铁磁 XY 图、任意纵场 $h\ge0$，记 $K(i,j)=\langle Y_iY_j\rangle_h$。对任意三点有
$$
 \boxed{\qquad K(i,j)K(x,x)\ge K(i,x)K(x,j).\qquad}             \tag{1}
$$
结合[单点回归](site.md)，若删去 $x$ 后 $i,j$ 位于不同连通分量，则左侧还至多为右侧的 $5/4$ 倍。零场下 (1) 对应点积核的一般三点不等式；下文处理非零场下横向方差的精确归一化。

## 给定一个横向自旋值

记 $R_i=|Y_i|$。对 $0<r<1$ 写
$$
 b_i(r)=r^{-1}\mathbb E[Y_i\mid Y_x=r].
$$
这一定义用条件角积分给出的连续版本。由 $Y$ 的整体反射，给定 $R_x=r$，
$$
 \mathbb E[Y_i Y_x\mid R_x=r]=r^2 b_i(r).
$$
下面证明 $b_i$ 非负且随 $r$ 不减。$i=x$ 时恒为一。对其它 $i$ 令 $t=\sqrt{1-r^2}$，使用[正分式](site.md#单点条件角的正分式)的 $F,g_i$。给定 $Y_x=r$ 时 $X_x=\pm t$ 两个角的 Jacobian 相同，故
$$
 b_i(r)=\frac{F(t)g_i(t)+F(-t)g_i(-t)}{F(t)+F(-t)} .
$$
在有限逼近中，考虑 $g_i$ 的一项 $1/(a+t)$，略去非负系数。写 $F(t)=(a+t)U(t)$，该项在右侧贡献
$$
 \frac{1}{a+t\,\dfrac{U(t)-U(-t)}{U(t)+U(-t)}} .
$$
因为 $U$ 是其余正因子之积，$U(t)/U(-t)$ 在 $0\le t<1$ 上不小于一且不减。此式随 $t$ 不增，故随 $r$ 不减。求和再取极限得到所述性质。

## 幅度和横向符号

给定全部幅度 $R$，横向符号是零场 Ising，耦合 $J_{ij}R_i R_j$，记其关联为 $\Gamma_{ij}$。纵向符号是独立的另一 Ising，耦合 $J_{ij}\sqrt{1-R_i^2}\sqrt{1-R_j^2}$，场 $h_i\sqrt{1-R_i^2}$。固定 $R_x=r$ 后，其余幅度正关联。确实，两个符号配分函数的乘积相对独立幅度先验给出幅度密度。每个对数配分函数对不同幅度的混合二阶导数都非负，链式法则中 Ising 对边和场的一、二阶响应都非负，纵向的两个负导数相乘为正。这正是[幅度的格条件](../../lee/response.md#正场与分离源)，固定一个幅度后依然适用。

由 Ising 的 Griffiths 不等式，$\Gamma_{ij}\ge\Gamma_{ix}\Gamma_{xj}$，且 $R_i\Gamma_{ix}$ 随其余幅度递增。因而
$$
 \begin{aligned}
 \mathbb E[Y_iY_j\mid R_x=r]
 &\ge \mathbb E[R_i\Gamma_{ix} R_j\Gamma_{jx}\mid R_x=r]\\
 &\ge\mathbb E[R_i\Gamma_{ix}\mid R_x=r]\,
       \mathbb E[R_j\Gamma_{jx}\mid R_x=r]
 = r^2 b_i(r)b_j(r).
 \end{aligned}
$$
最后一步也可用 $Y_iY_x$ 的条件均值核对。以 $R_x^2$ 乘原幅度边缘并归一化，$b_i,b_j$ 是同一个实变量的两个不减函数，故正关联。积分即给出 (1)。

## 用法及限制

归一化相关 $\rho(i,j)=K(i,j)/\sqrt{K(i,i)K(j,j)}$ 在每个连通分量上满足 $-\log\rho$ 的三角不等式。也可将 (1) 的 $i,j$ 分别乘非负涂抹再求和。特别地，在 $h=u+v$ 的镜像图上，若 $x$ 位于反射面且两源互为镜像，则
$$
 T(u,v)\ge\frac{m_x(h)^2}{4K(x,x)}.
$$
主张只涉及消去单个点的 Schur 补逐项非负。没有由此断言任意多点的 Schur 补保留该性质。

## 与实际删点比较

对 $i,j\ne x$，写 $K^{\setminus x}$ 为删除 $x$ 及其所有邻边后、保持其它纵场的横向核。令
$$
 P_{ij}=\frac{K(i,x)K(x,j)}{K(x,x)},\qquad
 d=\sum_yJ_{xy},\qquad m=m_x(h),\qquad s=\frac{2m}{1-m^2}.
$$
有以下双侧比较，
$$
 \boxed{\quad
 P_{ij}+e^{-3d}K^{\setminus x}(i,j)
 \le K(i,j)
 \le c(s)P_{ij}+e^{\pi^2 s}K^{\setminus x}(i,j),
 \quad}                                                         \tag{2}
$$
其中 $c(s)=2$ 在 $s\ge1/2$ 时成立，在 $0\le s<1/2$ 时可取
$$
 c(s)=\min\left\{2,\ 1+\frac{s^2}{(1-2s)^2}\right\}.
$$
所以 $m\downarrow0$ 时，单点投影项的上界系数为 $1+O(m^2)$，删点项的上界系数为 $1+O(m)$。若 $m=0$，得到逐项的无损上界。这里仍不主张对实向量的半正定序。

**下界。** 在 (1) 的证明中保留第一步丢掉的余项，即
$$
 K(i,j)-P_{ij}\ge
 \mathbb E[R_iR_j(\Gamma_{ij}-\Gamma_{ix}\Gamma_{xj})].
$$
给定全部幅度，在横向 Ising 中钉住 $\sigma_x=1$，括号正是其余点的协方差。它等于删点 Ising 再加纵场 $g_y=J_{xy}R_xR_y$ 的协方差。

对任意零场铁磁 Ising 系统，加实场 $g$ 后有
$$
 \operatorname{Cov}_{g}(\sigma_i,\sigma_j)
 \ge e^{-2\|g\|_1}\langle\sigma_i\sigma_j\rangle_0 .
$$
取两独立副本，二倍协方差是 $(\sigma_i-\sigma_i')(\sigma_j-\sigma_j')$ 的期望。按两副本的异号集 $D$ 分组。只有 $i,j\in D$ 才有贡献，边指数在 $D$ 和补集内各为原来两倍，跨边项为零。场只在补集内，$D$ 内读数是非负零场关联，补集配分函数加场后由整体反射和 Jensen 不减。分母至多增加 $e^{2\|g\|_1}$，得到所需下界。

最后，带场 XY 的幅度律相对于删掉所有触及 $x$ 的边、保留孤立 $x$ 与原场的幅度律，密度至少 $e^{-d}$。确实给定幅度，增边使两个同向场 Ising 的符号配分函数均不减，整体归一化至多增加 $e^d$。结合 $\|g\|_1\le d$ 即得 (2) 左侧。

**上界。** 沿用[单点回归](site.md)的 $F(t),g_i(t)$ 和半圆倾斜 $\nu$，令 $S=F'(1)/F(1)$。$F$ 的对数导数不增，圆周分部积分给
$$
 m=\langle Y_x^2 F'(X_x)/F(X_x)\rangle_h\ge K(x,x) S.
$$
因 $K(x,x)\ge (1-m^2)/2$，得 $S\le s$。有限逼近每个分母 $a+t$ 都满足 $1/(a+1)\le S_n$，其中 $S_n\to S$ 为逼近的对数导数。若 $s<1/2$，逐项比较再取极限给
$$
 0\le g_i(t)-g_i(1)\le \frac{2s}{1-2s}g_i(1).
$$
一维有界变量的方差至多为振幅平方的四分之一。因此
$$
 \mathbb E_\nu[g_i g_j]\le
 \left(1+\frac{s^2}{(1-2s)^2}\right)
 \mathbb E_\nu[g_i]\,\mathbb E_\nu[g_j].
$$
用单点回归的一般上界二取小，即得条件均值乘积的贡献至多为 $c(s)P_{ij}$。

对余下的条件协方差，把 $x$ 视为固定角标签。设 $\theta\in[-\pi,\pi]$，角代价
$\log[F(1)/F(\cos\theta)]\le S\theta^2/2$，由[全相位二次上界](opposite.md)。[非共线场比较](offset.md#非共线场的协方差)给
$$
 |\operatorname{Cov}(Y_i,Y_j\mid\theta_x=\theta)|
 \le e^{S\theta^2} K^{x,+}(i,j)
 \le e^{\pi^2 s} K^{\setminus x}(i,j).
$$
末步因钉住 $x$ 在零角等价于在删点图各加非负纵场。积分并加回条件均值乘积得 (2) 右侧。

## 多个串联分隔点

若 $i=x_0,x_1,\dots,x_k,x_{k+1}=j$ 互异，且每个中间点 $x_r$ 都将 $x_{r-1}$ 和 $j$ 分开，记 $m_r=m_{x_r}(h)$。若全部 $m_r\le1/8$，由 (2) 在删点读数为零时迭代，得到
$$
 \prod_{r=0}^{k}\rho(x_r,x_{r+1})
 \le \rho(i,j)
 \le \exp\!\left(C\sum_{r=1}^k m_r^2\right)
       \prod_{r=0}^{k}\rho(x_r,x_{r+1})
$$
其中 $C$ 为绝对常数，所有读数均在同一个原图及同一个背景场上。一般立方体的切面不能用一串单点分隔替换。
