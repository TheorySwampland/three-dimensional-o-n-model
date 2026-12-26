# 热核边上可在分支顶点拼接的充分条件

研究推导，待复核。用[边内的带权导数](slope.md)和该页记号，$d\ge4$，$l=d-1$，$r=2d/l$。在每条边 $e$ 取任意正时间 $t_e$。固定端点 $y$，另一端 $x$ 可以在度量图中移动。令
$$
    p=r(1+\kappa)>\frac{2d(d-2)}{(d-1)(d-3)},\qquad
    A=l-2-\kappa^{-1},\qquad
    B=\frac{(l+1)^2}{2(l+1)-A} .
$$
这里 $A>0$ 且 $B>A$，系数只读维数和目标指数。记 $Z$ 为不插荷的配分，对每条边定义
$$
    R_e=-\partial_{t_e}\log Z\ge0,\qquad
             b_e=\sqrt{B(A+4R_e/l)} .
$$
$R_e$ 就是[沿边不变的横向量](arm.md#微分式)。下标 $e$ 表示一条原边，内点读数不改变 $Z$。有需要时先在指定端点打断一条边。

## 条件

假设图上有严格正的顶点表 $v$，在 $i\ne y$ 有
$$
   \boxed{\qquad
       \sum_{e=ij}\frac{b_e}{B}
          \left(\coth(b_e t_e)v_i-
                          \frac{v_j}{\sinh(b_e t_e)}\right)
                        \ge (\deg i-2)v_i .
             \qquad}                                                \tag{1}
$$
各顶点度数计入平行边。则有
$$
    \boxed{\qquad
        q(x,y)\ge g(x,y)^p
                        (v_y/v_x)^{\kappa r l/B}.
            \qquad}                                                 \tag{2}
$$
其中 $g,q$ 是一次、二次归一球谐。对边内点也可这样读，此时用两端数值把 $v$ 延拓为 $v''=b_e^2 v$ 的解。特别若只须 $q(x,y)\ge g(x,y)^p$，能找到 $v_x\le v_y$ 即可。

在最大度 $D\ge2$ 时，一个充分条件是所有 $t_e\ge t$ 且
$$
          \sqrt{A/B}\,\tanh(\sqrt{AB}\,t/2)\ge 1-2/D .
$$
确实取 $v\equiv1$ 于顶点，(1) 左边为 $\sum (b_e/B)\tanh(b_e t_e/2)$。这个版本没有使用 $R_e$。在 (1) 只于 $i\ne y$ 检验，所以 $D$ 可以不包括场点的度。对非齐次图，(1) 可保留全部局部参数。

## 证明

在每条边按上述方式延拓 $v$，严格正性由双曲正弦插值直接得到。令 $\rho=-(\log v)/B$。此时 (1) 和边内方程分别是
$$
   \sum_{e\ni i}\partial_e\rho\ge\deg i-2\quad(i\ne y),\qquad
      \rho''+A+4R_e/l-B(\rho')^2=0,
$$
其中 $\partial_e$ 为由顶点沿该边走出的右导数。置
$$
           W=\log q-p\log g-\kappa r l\rho .
$$
由[顶点处的两条一阶公式](cable.md#顶点与边内的一阶式)，在 $i\ne y$ 有 $\sum_e\partial_e W\le0$。另一方面，按[带余项的微分式 (2)](slope.md#带余项的微分式)，在边内记 $u=g'/(l g)$，去掉非负项后有
$$
   -\frac{(g^r W')'}{\kappa r l g^r}
      \ge A+[2(l+1)-A]u^2+\frac{4R_e}l+\rho''+2(l+1)u\rho'\ge0 .
$$
末步是对 $u$ 配方，正好得到所取的 $B$。取 $(W(y)-W)_+$ 乘左边未除以正因子的带权负导数，在每条边分部并相加。顶点项非正，内部项是负的梯度平方积分。故该正部恒为零。由 $g(y,y)=q(y,y)=1$ 即得 (2)。

本页给出的是可用真实未标记配分逐边检验的条件。尚未证明当[插入两个高斯点](subdivide.md)后采用逐边热核混合时，能在被动磁化的高值事件上选取足够好的 $v$。特别不能把任意大的原键强当成都给出有统一下界的热核时间。
