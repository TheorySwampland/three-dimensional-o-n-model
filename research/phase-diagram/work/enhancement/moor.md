# 钉住一端的半径生成元与向量场

研究推导，待复核。沿用[左右扭转](oar.md)和[真实键二阶式](../resample/rotation.md)，四分量有限零场普通图，第一张平面半径平方记为 $r_i$。固定 $r_a=1$，以 $\nu$ 表示其余半径的条件律。可把 $s_a$ 直接钉成四元数一。记 $P_{ij},U_{ij},B_{ij}=P_{ij}U_{ij}$ 如[两圆周角核](oar.md#条件角核)，在 $r_a=1$ 处取值。对 $i\ne a$ 置
$$
                 c_i=\tfrac12 P_{ai}\sum_{l\sim a} J_{al}U_{li}.
$$
包括 $l=i$ 的项。对任意光滑实向量场 $\varphi_i(r)$，$i\ne a$，定义
$$
   \mathcal D_a\varphi
        =\sum_{i\ne a}\left[(2r_i-1-c_i)\varphi_i
                     -\sum_{j\ne a}B_{ij}\partial_j\varphi_i\right].
$$

## 条件分部

对任意真实键 $e$，包括试加的零强度键，有
$$
 \begin{aligned}
         \nu\,\mathcal D_a\varphi &=0,\\
    \operatorname{Cov}_{\nu}(P_e+U_e,\mathcal D_a\varphi)
        &=\nu\sum_{i\ne a} (\partial_{J_e}c_i)\varphi_i
            +\nu\sum_{i,j\ne a}(\partial_{J_e}B_{ij})\partial_j\varphi_i .
                                                                    \tag{1}
 \end{aligned}
$$
两种系数导数均非负，因条件为两张圆周，$\partial_{J_e} B_{ii}=0$。故只要
$$
      \varphi_i\ge0,\qquad
         \partial_j\varphi_i+\partial_i\varphi_j\ge0
                                      \quad(i\ne j)                   \tag{2}
$$
就保证非负号。没有要求向量场为某个标量函数的梯度。

证明时在未钉住的表密度 $\mu$ 上先用[半径分部](../resample/rotation.md#二阶式)，即
$$
            \sum_j\partial_j(\mu B_{ij})=\mu(1-2r_i).
$$
上式按闭方盒上的连续密度理解。只须计算 $r_a=1$ 时其中的 $j=a$ 项。第一张核直接取边界值，第二张在这个极限取走 $a$，有
$$
            \frac{U_{ai}}{1-r_a}\ \longrightarrow\
                                   \tfrac12\sum_{l\sim a} J_{al}U_{li}.
$$
这是对 $a$ 处第二张圆周角作一次小场展开，给一半的二维协方差。故 $B_{ia}=0,\ \partial_a B_{ia}=-c_i$ 于该边界。删去 $j=a$ 后的散度即为 $\nu(1-2r_i+c_i)$，其余每一坐标面的法向分量仍为零。按行分部，再求键导数，得到 (1)。

## 变分余项

给 $b\ne a$，令 $G=\langle C_{ab}\rangle$。在上述条件图上 $P_{ab}$ 的均值正是 $G$。任何 $e$ 都有
$$
       \operatorname{Cov}(C_{ab},C_e)=
           \nu[\partial_{J_e}P_{ab}]
                            +\operatorname{Cov}_{\nu}(P_e+U_e,P_{ab}).
$$
因此可任取满足 (2) 的向量场，从右边末项的 $P_{ab}$ 中扣掉 $\mathcal D_a\varphi$ 取得下界。这特别给出一个充分条件。若 $P_{ab}-G$ 在 $L^2(\nu)$ 中可由这样的 $\mathcal D_a\varphi$ 逼近，便有以 $ab$ 为一端的所有两键正性。此处和[无钉径向方程的反例](forked.md)有两个差别，一是允许向量场，二是多了 $c_i$ 的一阶项。尚未证明该充分条件一般成立。

例取只有第 $b$ 行非零，$\varphi_b=P_{ab}/r_b$。此商在边界光滑，且对其它坐标不减。直接计算得
$$
 P_{ab}-\mathcal D_a\varphi
      = c_b\,P_{ab}/r_b
                         +\sum_{j\ne a}(B_{bj}/r_b)\partial_j P_{ab}.
$$
余项逐项非负，仍和 $\nu$ 的总能量有一份未定号的协方差。

## 任意左扭转

在[左扭转设定](oar.md)下，仍可在 $r_a=1$ 处条件化，因为全图的共同右乘未被破坏。令
$$
    c_i(t)=\lim_{r_a\uparrow1} B_{ia}(t)/(1-r_a).
$$
极限仍由一次外场展开得到，不再需要其显式相位。由模比较，$c_i(t)\le c_i(0)$。对 $\nu_t$ 及相应 $\mathcal D_{a,t}$ 仍有上述条件分部。特别是满足 (2) 时，
$$
   \nu_t\,\mathcal D_{a,0}\varphi\le0,\qquad
   \operatorname{Cov}_{\nu}\big(v^{\mathsf T}Fv,\mathcal D_{a,0}\varphi\big)
                                                \ge0,
$$
其中 $F$ 是两张圆周角流的协方差矩阵之和，$v$ 为给扭角的任意实边列。前式是从当前算子扣去 $\mathcal D_{a,t}$，后式是在零处求二阶导数。

## 三分量及两块大小

在无扭转的 (1)–(2) 中，第一、第二块的大小可改为 $k,l\in\{1,2\}$，$N=k+l$。$P,U$ 改为相应的条件块点积，$B=PU$ 逐元相乘，$r$ 仍为第一块平方半径。$c_i$ 不变，只有算子中的 $2r_i-1$ 换成 $(Nr_i-k)/2$。事实上未钉住时
$$
          \sum_j\partial_j(\mu B_{ij})=\mu(k-Nr_i)/2 .
$$
在 $r_a\uparrow1$ 时，$U_{ai}/(1-r_a)$ 的极限改为 $l^{-1}\sum_{j\sim a}J_{aj}U_{ji}$。但 $\mu$ 比原来多出 $(1-r_a)^{l/2-1}$ 这一边缘幂次，故 $\partial_a(\mu B_{ia})/\mu\to-c_i$ 仍为同一常数。其余各坐标面的通量因相应指数 $k/2,l/2$ 严格正而消失。

上述单行例子的一般形式取
$$
 \rho(r)=r^{k/2-1}(1-r)^{l/2-1},\qquad
        H(r)=\frac{\int_r^1\rho(s)\,ds}{r(1-r)\rho(r)},
         \qquad \varphi_b=H(r_b)P_{ab}.
$$
$H$ 满足
$r(1-r)H'+(k-Nr)H/2=-1$，
故
$$
 P_{ab}-\mathcal D_a\varphi
     = H(r_b)\left(c_b P_{ab}
                          +\sum_{j\ne a} B_{bj}\partial_j P_{ab}\right)
                           \ge0 .
$$
$k=2$ 时 $H=2/(l r)$。$k=1$ 时虽在零附近 $\varphi_b=O(r_b^{1/2})$，仍可直接在截取的方盒上分部取极限，因 $\partial_b\varphi_b=O(r_b^{-1/2})$ 且对角乘子是 $r_b(1-r_b)$，边界通量消失。
