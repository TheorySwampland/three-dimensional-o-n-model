# 全纯探针的幂次、同号标签与路径相交

本页处理[探针散度式 (7)](../../longitudinal-zero/probe.md#两个端值)的 $t=0$ 端值，即未倾斜、未停止的速度。先在一般球面模型作计数，再接回四分量的次数律。以下为研究证明，待复核。

## 同号不相接，重复访问有额外因子

取任意有限铁磁图，$2\le N<\infty$。实场在各坐标非负，第一个坐标记为 $X$，留一个完全无场的坐标 $Y$。写 $z=X+\mathrm iY$，$P_H$ 为[场腿图](../ordering/probe.md)的律，$n_x$ 为图的配对数。用
$$
    \Phi_i(n)=\sum_{\gamma:i\to y}
       \frac{H_{y,1}\prod_{e\in\gamma} J_e}
            {\prod_x D_{N+2n_x}(v_x(\gamma))}
$$
作探针。乘积按经过次数计。取整数 $b\ge1$，在 $i$ 插入 $b$ 枚有编号的 $z$ 标签，按复双线性收缩。标签互接权为零，接场腿只留下第一轴。故有一份非负测度 $\mathcal A_b$，记录每条标签路 $\gamma_j$ 及删去所有这些路和相连场腿后的残图，质量为 $\langle z_i^b\rangle_H\in[0,1]$。记 $v_{jx}=v_x(\gamma_j)$，
$$
  \Lambda_b=\prod_x
     \frac{(N/2+n_x)_{\sum_j v_{jx}}}
          {\prod_{j=1}^b (N/2+n_x)_{v_{jx}}},\qquad
  (a)_l=a(a+1)\cdots(a+l-1).
$$
此处 $n$ 一律读残图。精确地，
$$
             \boxed{\qquad
                     \mathbb E_{P_H}\Phi_i^b
                             =\int\Lambda_b\,d\mathcal A_b .
                    \qquad}                                         \tag{1}
$$
而且等式作为图和 $b$ 条路的测度相等成立。左侧先取一张图，再对同一张图独立展开 $b$ 份探针。右侧抽去 $b$ 条有编号的路，选择各边副本和各点场腿恰消去相应阶乘，点分母中增加的是**合计**访问数。将其换成独立分母的乘积，$2$ 的幂相消，剩余因子即 $\Lambda_b$。这说明在固定图上直接平方与加两枚同号标签的区别所在。

若 $V_\cap$ 为被至少两条不同路访问的点上所有路的总访问数，则
$$
                      1\le\Lambda_b\le b^{V_\cap}.                   \tag{2}
$$
每点的比值随底数 $N/2+n_x$ 非增，在底数一处为多项式系数，至多 $b^{\sum_j v_{jx}}$。只有一条路访问的点因子为一。更细地，$b=2$ 时，
$$
         \log\Lambda_2
            =\sum_x\sum_{k=0}^{v_{2x}-1}
                 \log\left(1+\frac{v_{1x}}{N/2+n_x+k}\right).         \tag{3}
$$

## 四分量的全纯次数是哪些访问数

取[两种端场的复坐标](../../longitudinal-zero/phase.md#两个坐标系)之一。第一实轴场为 $2h_i$，第二实轴场为 $2k_i$，边强 $J_{ij}=2B_{ij}$。二分号只在复坐标的虚部取用。在[次数表概率](../../longitudinal-zero/probe-tilt.md#倾斜的路径核)
$$
                 \Pr(\mathbf q,\mathbf p)
                    =W(\mathbf q,\mathbf p)e(\mathbf q,\mathbf p)^2/
                                                          \mathcal Z
$$
下，整张 $\nu_i=q_i+p_i$ 的联合律等于 $P_H$ 下的 $n_i$ 联合律。确实在各点分别将全部自旋坐标乘形式变量 $u_i$ 再积分。全纯展开按正交性在两侧留下相同次数，给 $\prod u_i^{2\nu_i}$。实配对图的同一配分则给 $\prod u_i^{2n_i}$。两者在有限图都绝对收敛，比较系数即得。

因 $D_{4+2n}(v)=2^v(n+2)_v$ 和 $\sum_x v_x=|\gamma|+1$，有
$$
         \phi_i(\nu)=\sum_{\gamma:i\to y}
                h_y\prod_{e\in\gamma}B_e\prod_x(\nu_x+2)_{v_x}^{-1}
                      =\Phi_i(\nu) .
$$
故 (1) 给[全纯速度](../../longitudinal-zero/probe.md#两个端值)的实际各阶矩。对高分量分解后的确定四分量半径图也可逐表使用，只要把边强和场强换成其条件值。

## 在真实格点图上什么时候不能用原速度

取四分量三维齐次边强有序点 $\beta=e^s$，偶环面或自由盒，体积 $V=L^3$。场满足[稀疏场条件](../ordering/probe.md#定理)且 $\log\max_i(2h_i)=o(V)$。例如只在一个完整端面加固定正的第一轴场。由该定理与[一阶折角](../ordering/deletion.md#结论)，任意 $q>1$ 有
$$
       \lim_L V^{-1}\log\mathbb E\,\phi_i(\nu)^q
                          =\Psi(s,s,q)>0 ,\qquad
                       0\le\mathbb E\,\phi_i(\nu)\le1 .              \tag{4}
$$
不论选哪一个根都成立。整数 $b\ge2$ 时，将 (1) 两侧归一化，在由 $\phi_i^b$ 偏置后再独立取 $b$ 条探针路的律下，若 $a\log b<\Psi(s,s,b)$，则
$$
      \Pr\{V_\cap\le aV\}
          \le\exp\big(-V[\Psi(s,s,b)-a\log b+o(1)]\big).
$$
这是 (2) 及 $\mathcal A_b(1)\le1$ 的直接推论。这里读的是相交点上的访问总量，未将重访当成不同点。

另外在齐次弱正场、先取体极限再撤场时，[一阶矩分离](../ordering/rare.md#两份图律的分离)说明只截去极大速度，甚至可把全部一阶矩一起截掉。这些例子排除了对所有四分量图使用原速度的统一二阶矩对一阶矩上界。它们在有序点，不排除临界异常所需的特定半径表上的上界，也没有处理[允许停止的散度](../../longitudinal-zero/probe-stop.md#允许放开停止条件的二次型)的最优值。
