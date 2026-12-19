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
