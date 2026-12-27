# 一条直达路与两条通场路在同一点的重接

研究推导，待复核。固定 $N\ge3$，三维最近邻单位球面，有序紧区间 $J$。先在正齐次纵场 $hT$ 的偶环面上作[实配对](../rigidity/visit.md#用整函数提取一个次数)，先送体积无穷，再撤场。$T,Y,Z$ 是内部正交单位轴，$\nu$ 是沿 $T$ 的零场纯态。下文关于配对的概率和期望都指上述极限。$x,y,0$ 的三段距离在 $[cR,CR]$，记 $A=|x-y|$。直接用未标记图上的 $V_0,L_0$，前者为原点的普通边副本半度，后者为经过原点的不同通场路数。一次通场路指场腿到场腿的一条完整路。

## 两份带标签的概率

各在 $x,y$ 放一枚有编号的外腿，其它普通边和场腿仍用真实指数展开。按原配分归一，闭圈权 $N$，每条不带外腿的通场路权一。对外腿只分两种拓扑。

* $K$ 是两外腿互接的质量，路径记为 $\gamma$。其余通场路里经过原点的数目为 $L$。置 $I=\mathbf 1_{0\in\gamma}$。
* $B$ 是两外腿各自终止于一枚场腿的质量，路径记为 $\gamma_x,\gamma_y$。其余通场路里经过原点的数目仍记为 $L$，不含这两条。置 $I_i=\mathbf1_{0\in\gamma_i}$，$i=x,y$。

分别归一得到 $\mathbb P_K,\mathbb P_B$。实配对或放置两种颜色直接给
$$
           K=\nu(Y_xY_y),\qquad B=\nu(T_xT_y-Y_xY_y).
$$
写 $q(x)=x/|x|^3$。由[单星双腿](../rigidity/dipole.md#结论)、[纵向单腿](../thresholdshell/cusp.md#结论)及[无一次项的两个远窗](../rigidity/lens.md#结论)，
$$
 \boxed{\begin{aligned}
       K/B &= \frac{1}{4\pi\rho A}+O(R^{-1-\sigma}),\\
       \mathbb E_K V_0-\mathbb E_B V_0
               &=-\frac{\beta\rho'}{4\pi\rho}\,A q(x)\cdot q(y)
                                           +O(R^{-3-\sigma}).
 \end{aligned}}                                                       \tag{1}
$$
确实以 $U=\frac12\sum_{j\sim0}s_0\cdot s_j$ 记半颗星，两份 $V_0$ 的差与原图均值之差分别是 $\beta\operatorname{Cov}(U,F)/\nu F$，读数 $F$ 对应上面的 $K,B$。$K=m^2/(4\pi\rho A)+O(R^{-1-\sigma})$，$B=m^2+O(R^{-1})$，$B$ 的带号分子为 $O(R^{-4})$。这与[同圈对共用场路](../rigidity/joint.md#真正的同圈事件)有相同的条件占用差首项。这一次只留两枚外腿。

## 每一个重接点的精确关系

在有限图就有
$$
 \boxed{\qquad
       B\,\mathbb E_B[I_x I_y f(V_0,L+1)]
          =2K\,\mathbb E_K[I L f(V_0,L)]
       \qquad}                                                      \tag{2}
$$
对任意有界 $f$ 成立，$V_0$ 还可换成任意普通边重数表，或同一张表上的读数。

先不在原点配对。左、右两种情形都要求两外腿分别到达原点。其余到达原点的场腿段数记为 $2j$。以原点为两端的返回段先缩掉。每个返回段只连接其所在点的两个端口，不改变外部连接。缩约后各配对的权相同，按单球矩或[返回段缩约](../rigidity/joint.md#恢复两处的配对)得到。余下 $2j+2$ 条半边中，两枚指定腿彼此相配时属于第一种拓扑 $K$，比例为 $1/(2j+1)$，且 $L=j$。否则属于 $B$，比例为 $2j/(2j+1)$，$L=j-1$。这即是 (2)。也可对右边每一条经过原点的其它通场路，把它的两端按两个顺序接到两枚外腿，返回段已在两侧按同一方式求和。这没有额外指定星上通过的实际次数。

尤其当条件概率为正时，$\mathbb P_B$ 条件于 $I_xI_y=1$ 后的普通重数表，与 $\mathbb P_K$ 按 $I L$ 加权后的普通重数表完全同律。另一方面，无须两份都接触原点，可将
$$
      \mathbb E_K V_0-\mathbb E_B V_0
       =\frac{\operatorname{Cov}_B(V_0,I_xI_y)}{\mathbb E_B I_xI_y}
         -\frac{\operatorname{Cov}_K(V_0,I L)}{\mathbb E_K I L}.
                                                                    \tag{3}
$$
下面给出两次接触在三维有序相中的实际量级和局部分布。

## 经过一点的三份首项

记 $\eta_j=\mathbb E[(L_0)_{\underline j}]$，下降阶乘按未标记图计算，$\eta_1,\eta_2>0$ 见[每个次数的下界](../rigidity/visit.md#每个次数的下界与相对误差)。有某个 $\sigma>0$，对任意固定 $c_0$ 及 $|f(n,l)|\le e^{c_0(n+l)}$ 一致有
$$
 \boxed{\begin{aligned}
 \mathbb E_K[I f(V_0,L)]
    &=\frac{A}{2\pi\rho |x||y|}\,
                    \mathbb E[L_0 f(V_0,L_0-1)]+O(R^{-1-\sigma}),\\
 \mathbb E_B[I_x I_y f(V_0,L)]
    &=\frac{1}{4\pi^2\rho^2 |x||y|}\,
                \mathbb E[L_0(L_0-1) f(V_0,L_0-2)]+O(R^{-2-\sigma}),\\
 \mathbb E_B[I_x f(V_0,L)]
    &=\frac{1}{2\pi\rho |x|}\,
                  \mathbb E[L_0 f(V_0,L_0-1)]+O(R^{-1-\sigma}).
 \end{aligned}}                                                       \tag{4}
$$
没有足够路数的项取零。对 $I_y$ 交换两端。因而在 $x=-r\mathbf e_1,y=s\mathbf e_1$、$r,s\asymp R$ 时，
$$
        \mathbb E_K[I f(V_0,L)]-
        \mathbb E_B[(I_x+I_y) f(V_0,L)]=O(R^{-1-\sigma}).
                                                                    \tag{5}
$$
在非共线时，直达路访问原点的概率除以两条通场路访问原点的概率之和，趋近于 $A/(|x|+|y|)$。式 (5) 显示共线反向时，不能只凭直达路或通场路的一次访问断定 (1) 的方向。两种概率在 $R^{-1}$ 的首项上连同原点的全部普通半度分布都相同。

## 一个局部窗与两个横向远点

证明 (4) 所需的局部式如下。记 $u_F(n)$ 为沿 $n$ 的纯态对固定有限窗读数 $F$ 的均值。若 $\nu F=0,\ \nabla_S u_F(T)=0$，则
$$
    \nu(F Y_x Z_y)=
       \frac{m^2\,\nabla_{S,YZ}^2 u_F(T)}
                  {16\pi^2\rho^2 |x||y|}+O(R^{-2-\sigma}).
                                                                    \tag{6}
$$
误差按固定阶光滑范数计，且 $Y\ne Z$。为证，将三处各作宽 $l=R^{1-\epsilon}$ 的高阶平均，沿用[三处撤平均](../rigidity/dipole.md#回到两个确定点)。用[局部二次式 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md#二单点平方换成块平方)，将 $F$ 的平均换成中心化二次块和，块宽是二次幂 $n\asymp R^{1-10\epsilon}$。二阶范数代价至多
$$
 C\left(l^{-3/2}\sqrt{\log(2l)}+l^{-1}\sqrt{n/l}+l^{-1/2}/n\right).
$$
再乘两份横窗的四阶范数 $O(l^{-1/2})$，得到严格低于 $R^{-2}$ 的误差。块和的系数绝对和有界，所用乘积是两份 $n$ 宽的横窗。四阶连通项由[严格零场余量](../rigidity/harmonic.md#零场四阶的幂余量)至多 $C R^{-2-1/4}(R/n)^{12}$。取 $0<\epsilon<1/1000$ 即够。跨窗配对给 $m^2/(4\pi\rho |x|)$ 和 $m^2/(4\pi\rho |y|)$，两种次序与 Hessian 前的 $1/(2m^2)$ 合并，产生 (6)。还用到对一般光滑 $F$，
$$
          \nu(F Y_x T_y)
                =\frac{m^2 \nabla_{S,Y}u_F(T)}{4\pi\rho |x|}
                                    +O(R^{-1-\sigma}).              \tag{7}
$$
这是把 $T_y$ 换成 $m$，余项按同一平均和第一、二阶窗矩直接上估。若 $F$ 有均值，常数乘 $\nu(Y_x T_y)$ 为零。一次项配对用[远窗的一次分解](../rigidity/probe.md#两窗只留各自的一次项)。

## 从原点整密度取系数

给普通副本半度乘 $w^{2V_0}$，即只把原点六条边的强度乘 $w$。用沿 $T$ 的单球密度记作 $P_w(t)$，归一用未改图的配分，$t=T\cdot s_0$。令 $c_j=(1/2)_j/(N/2)_j$，则
$$
    c_j[t^{2j}]P_w(t)=\mathbb E[w^{2V_0}\mathbf1_{L_0=j}].
$$
按[单点整密度](../rigidity/visit.md#用整函数提取一个次数)，它及下文的带号版本均可先在正场有限图取系数，随后送体积及撤场。具体地，固定根为单位向量 $u$ 时，单次更新的乘子为
$$
      f_u^w=
     \frac{\exp\{(w\beta\sum_{j\sim0}s_j+hT)\cdot u\}}
          {\int\exp\{(\beta\sum_{j\sim0}s_j+hT)\cdot v\}\,dv}.
$$
取 $u=tT+\sqrt{(1-t^2)/2}(Y+Z)$，允许复 $t,w$。在任给固定复紧集上，乘子的各固定阶光滑范数有界。在撤场后沿 $n$ 的纯态均值为 $P_w(n\cdot u)$，这是先对实 $w,u$ 的单球密度作更新，再作解析延拓。

在原点未配对时，分开两枚外腿的去向。记 $H_w(t)$ 为两腿分别到达原点的未归一密度因子，$J_w(t)$ 为 $x$ 腿到达原点而 $y$ 腿直接通向场的因子。返回段照旧贡献一，场到原点的每段给 $t$。于是
$$
     \nu(f_u^w Y_x Z_y)=u_Yu_Z H_w(t),\qquad
     \nu(f_u^w Y_x T_y)=u_Y [J_w(t)+t H_w(t)] .
$$
第一式可将 $f_u^w$ 取关于 $Y,Z$ 各自的奇部，故 (6) 适用。因两轴不同，Hessian 只留下 $u_Yu_Z P_w''(t)$。在任给半径大于一的复圆上，由 (6)、(7) 得
$$
 \begin{aligned}
         H_w(t)&=\frac{m^2}{16\pi^2\rho^2 |x||y|}P_w''(t)
                                                  +O(R^{-2-\sigma}),\\
         J_w(t)&=\frac{m^2}{4\pi\rho |x|}P_w'(t)
                                                  +O(R^{-1-\sigma}).
 \end{aligned}                                                       \tag{8}
$$
$H_w,J_w$ 为 $t,w$ 的整函数，可用有限图的非负系数展开及该更新表达在复圆上的一致界。取两个圆的半径充分大，误差系数可按所需指数权绝对求和。

在 $[t^{2j}]H_w$ 上，$K$ 中的 $I$ 事件权为 $c_{j+1}/(2j+1)$，且 $L=j$。$B$ 中的双接触权为 $2j c_{j+1}/(2j+1)$，且 $L=j-1$。在 $[t^{2j+1}]J_w$ 上，$B$ 中的单接触权为 $c_{j+1}$，$L=j$。这些权均来自 (2) 的配对。代入 (8)，使用
$$
  (2j+2)(2j+1)\frac{c_{j+1}}{2j+1}=2(j+1)
$$
及 $K,B$ 的首项，便得到 (4)。整份带号计数是在有限图上识别的，没有将“到达无穷远”替代有限图上的配对过程。
