# 任意热核边上的离散频率与两端的同号荷

研究推导，待复核。有限零场球面图，$d=N\ge3$，$l=d-1$，$\lambda_n=n(n+d-2)$。已有一张连通铁磁图，选 $a,b,y$，允许重合，称为底图。在 $a,b$ 间另接一条时间 $T$ 的热核边，把 $x$ 放在距 $a$ 时间 $s$ 的位置，$0\le s\le T$。记
$$
        g(s)=h_1(x,y),\qquad q(s)=h_2(x,y),\qquad r=2d/l .
$$
$y$ 在底图，不是新增边的内点。以下各个频率的系数在整条边上不变，且只读**不含新增边**的图。内图不要求有两端串并联结构。

## 底图的同号插入

在底图取 $z=X+\mathrm iY$，固定 $s_a=e_X$ 后记
$$
  b_n=\langle z_b^n\rangle_a=h_n(a,b),\quad
  U_n^a=\frac{\langle z_b^n z_y\rangle_a}{b_n},\quad
  V_n^a=\frac{\langle z_b^n z_y^2\rangle_a}{b_n}.
$$
以 $a,b$ 互换定义 $U_n^b,V_n^b$，$b_n$ 不变。均为正数。由[同号逐次插入](../fieldpower/multipole.md#固定出发边的第一个点)，
$$
       0<V_n^a/U_n^a\le U_n^a\le1,\qquad
       U_n^a,\quad V_n^a/U_n^a
                        \quad\text{各自随 }n\text{ 不增}.           \tag{1}
$$
确实钉点后的场非负，正荷源多项式对 $b,y$ 的任意同号偏导仍有 Rayleigh 的负号，用到 $z_y$ 的一次和两次插入。下文允许底图也有热核边，先以指数链近似。(1) 的非严格部分直接传递。严格正也可用热核内积幂的[正展开](escape.md#收缩及正展开)，取所有外腿分别连到钉住点，系数为正。已在钉点的 $z$ 插入只给一。

置 $d_n=\dim\mathcal H_n^{(d)}$，
$$
  \pi_n=\frac{d_n e^{-\lambda_n T} b_n}{\sum_{m\ge0}d_m e^{-\lambda_m T} b_m},
 \qquad D_n=2n+l,\quad
        c_n=\frac{n+d-2}{2n+d-2},\qquad
        e_n=\frac{d}{d-1}\frac{(n+d-2)(n+d-1)}{(2n+d-2)(2n+d)} .
$$
有 $c_0=e_0=1$。定义四个函数，以下只写 $a$ 端，
$$
 \begin{aligned}
       g_a(s)&=\sum_{n\ge0}\pi_n c_n U_n^a e^{-D_n s},\\
       q_a(s)&=\sum_{n\ge0}\pi_n e_n V_n^a e^{-2(D_n+1)s}.
 \end{aligned}
$$

## 结论

存在非负常数 $q_\circ$，使
$$
          \boxed{\quad
            g(s)=g_a(s)+g_b(T-s),\qquad
            q(s)=q_a(s)+q_b(T-s)+q_\circ .
                    \quad}                                         \tag{2}
$$
特别地，$g''\ge l^2g$、$q''\ge4d^2(q-q_\circ)$。各端各还满足
$$
  \boxed{\begin{aligned}
      \frac{|q_a'(s)|}{r |g_a'(s)|}
              &\le e^{-(d+1)s}\frac{h_2(a,y)}{h_1(a,y)},\\
      \frac{q_a''(s)}{r^2 g_a''(s)}
              &\le e^{-(d+1)s}\frac{h_2(a,y)}{h_1(a,y)} .
         \end{aligned}}                                            \tag{3}
$$
右边两谐波在底图读取。事实上第一行的逐项比是
$$
           \frac{n+d-1}{2n+d-1}
                   \frac{V_n^a}{U_n^a}\,e^{-(D_n+2)s},
$$
再微分一次则多乘 $\frac{l(D_n+1)}{d D_n}\le1$，故由 (1) 得到。这里允许两端项的导数相消，(3) 不能直接换成整条边上 $q'/g'$ 的估计。

## 同一顶点的三个槽

在 $x$ 取[方向展开](slot.md#任意数目的槽)。两个普通槽放在 $a,b$，标记槽在 $y$。无标记时仅有次数 $(n,n)$，其底图积分为 $b_n/d_n$，将一个球谐从独立转轴上传到另一个即可。热核半群给出分母恰为 $\pi_n$ 的分母。插入 $P_k$ 时，若两普通槽的次数为 $n+k,n$，其底图积分为
$$
    I(n+k,n,k)=\frac{\kappa_n\kappa_k}{d_{n+k}\kappa_{n+k}}\,
                          \langle z_b^n z_y^k\rangle_a ,
       \qquad
   \kappa_m=[X^m]P_m^{(d)}(X)
                  =\frac{2^m((d-2)/2)_m}{(d-2)_m}.
                                                                    \tag{4}
$$
确实先给定 $s_a$，两枚关于比较方向 $e$ 的带状函数
$P_n(e\cdot s_b)P_k(e\cdot s_y)$ 的条件均值为关于 $e\cdot s_a$ 的次数至多 $n+k$ 的多项式。最高次系数来自 $\kappa_n\kappa_k$ 乘两个内积的相应幂。将该齐次项的 $e$ 换成与 $s_a$ 内积一的复零向量，除最高的 $(e\cdot s_a)^{n+k}$ 以外所有项含有 $e\cdot e$ 而消失，给所需同号矩。再用正交性对 $e$ 积分得 (4)。所以该端的权在除以 $\pi_n$ 后，只剩
$$
      e^{-(\lambda_{n+k}-\lambda_n)s}
               \frac{\kappa_n\kappa_k}{\kappa_{n+k}}\,
                  \frac{\langle z_b^n z_y^k\rangle_a}{b_n} .
$$
$k=1,2$ 分别给上述两个系列。由槽的可行次数，$k=1$ 时所有项均在这两端，$k=2$ 时还剩两普通槽次数相等的一组非负项，其时间因子只读 $T$。这证明 (2)。对各固定阶的逐项微分，时间 $T>0$ 给高斯尾，端点也无困难。
