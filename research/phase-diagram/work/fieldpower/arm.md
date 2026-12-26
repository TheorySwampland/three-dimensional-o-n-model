# 球面热核边内的两个一维比较

研究推导，待复核。以下只用[端点移动](cable.md)和[两组场的同号角矩](phase.md)。$d\ge4$，$l=d-1$，$r=2d/l$。在任意一条热核边的内部从固定端 $y$ 读出 $g(s),q(s)$，边的两侧长度都为正，开段内不含 $y$。写 $R_0=\langle L_A\cdot L_B\rangle$，则
$$
 \boxed{\begin{aligned}
        u=g^{(d-3)/(d-1)}:\quad&
          u''\ge\left[(d-3)^2+4\frac{d-3}{d-1}R_0\right] u,\\
        v=q^{1/2}:\quad&
          v''\le\left[d^2+4\frac d{d-1}R_0\right] v .
       \end{aligned}}                                                 \tag{1}
$$
这里 $R_0\ge0$ 且沿同一条边为常数。因此置
$$
       p_d=\frac{2d^2}{(d-1)(d-3)},
$$
对任意 $p\ge p_d$ 有
$$
    \boxed{\qquad
           \min_{s\in[a,b]}\frac{q(s)}{g(s)^p}
             =\min\left\{
               \frac{q(a)}{g(a)^p},\frac{q(b)}{g(b)^p}\right\}
            \qquad}                                                   \tag{2}
$$
其中 $[a,b]$ 可取到任一端的分支顶点，或经过任意多个二度点。$d\ge16$ 时 $p_d<8/3$，达到了[被动角判据](criterion.md#额外的球谐条件)中的指数要求，仍须控制分支顶点。

## 微分式

$R_0$ 是未插荷配分的对数沿本边总时间的负导数，将一侧热核的 Laplace 算子分部即可，故不读边内位置。其非负性由[端点移动 (1)](cable.md#顶点与边内的一阶式)的同一钉住及实配对论证，也可以把本边其余部分的两端核按球谐展开得到。

对两条臂沿 $A,B$ 向外的转角，仍记 $\mu,\mu_2$ 为[正测度 (3)、(5)](phase.md#一次谐波)，各按总质量归一。记 $z_1=M_B/(l g)$，$z_2=Q_B/(l q)$，$Z_j=z_j(1-z_j)$。位置坐标向 $B$ 移动。未假设 $z_1=z_2$。则
$$
       g'/g=l(2z_1-1),\qquad q'/q=2d(2z_2-1).
$$
一次角响应有
$$
       \frac{\langle TR\rangle}{g}
             =R_0-2l\mathbb E_{\mu} t(1-t)\ge R_0-2l Z_1 .
$$
二次角响应中 $\mathbb E_{\mu_2} t_1=z_2$，由[两枚荷的负协方差 (6)](phase.md#两次及更高谐波)，
$$
        \partial_{\alpha\beta}G_2(0,0)/q
          =-6Z_2+4\operatorname{Var}_{\mu_2}(t_1)
                          +2\operatorname{Cov}_{\mu_2}(t_1,t_2)
          \le-2Z_2 .
$$
故按[二次混合导数公式](phase.md#热核边上的混合导数)和[不同臂的出线 (6)](cable.md#两枚横荷的矩阵)，
$$
    \frac{\langle P(T)R\rangle}{q}
             -\frac{l-1}{l}\frac{D_{AB}}q
      =R_0 + l\frac{\partial_{\alpha\beta}G_2(0,0)}q
                -\frac{l-1}{l+2}\frac{D_{AB}}q
      \le R_0-l(l+1)Z_2 .
$$
上述角混合导数的计算对所有边内点成立，只有在[同一份额形式 (7)–(8)](phase.md#热核边上的混合导数)才使用驻点。代回 $g'',q''$ 得
$$
       g''/g\ge l^2+4R_0-8l Z_1,\qquad
       q''/q\le 4d^2+4r R_0-8d^2 Z_2.
$$
分别对所选幂求导即得 (1)。

## 比较与分支

令 $\nu=p(d-1)/(2(d-3))$，则 $\nu\ge d^2/(d-3)^2>1$。由 (1) 得
$$
         (u^\nu)''\ge\left[d^2+4\frac d{d-1}R_0\right]u^\nu .
$$
在两个端点取 $c$ 使 $v\ge c u^\nu$，若中间 $v-c u^\nu$ 有负的最小值，二阶导会严格为负，矛盾。这就给出 (2)。

在度为 $k$ 的顶点，若顶点不同于 $y$，则
$$
     \sum_{e\ni x}\partial_e\log(q/g^p)=(2-k)(2d-p(d-1)).
$$
对 $p>r$、$k>2$，此数严格为正，容许局部最小。因而只把 (2) 逐边使用不能得到全部顶点的下界。这里的结论也没有把按热核混合得到的图内最小端点换成混合以后同一个固定端点。
