# 每个格点都在单位球面上时的反向斜率例

**研究推导，待复核。** 本页把[两窗的反向斜率例](example.md)换成有限个单位球面自旋。保留全部点的独立场锥稳定逼近，且在一个坐标平面上展开时，所有正负源系数非负。这里改变了相互作用，不能把该例用作普通指数铁磁图的反例。

## 完整场表

取独立均匀单位向量 $s_i\in\mathbb R^N$，$N\ge2$，非负数 $c_i$ 满足 $\sum c_i^2\le c_*$，$c_*>0$ 充分小。把先验乘以
$$
       W=1+\sum_{i<j} c_i c_j s_i\cdot s_j
          =1-\tfrac12\sum_i c_i^2+\tfrac12\left|\sum_i c_i s_i\right|^2 .
$$
它严格正且均值为一。由单点球面矩，全部配对项带非负系数。每点可有自己的复矢量场 $H_i$。则
$$
  \boxed{\quad
         \mathbb E\big[W e^{\sum_i H_i\cdot s_i}\big]\ne0
          \qquad
          \big(\Re H_{i0}>|\Im H_i'|\text{ 对每个 } i\big).
     \quad}                                                         \tag{1}
$$
并有实稳定逼近，$c_*$ 可不依赖点数。

沿用[球面单点的记号及 (4)](example.md#整个场锥上的稳定逼近)，令 $H_i=(-\mathrm i v_{i0},v_i')$，$z_i=-Q(v_i)/2$。先将每个单点配分 $A$ 换成前 $m$ 个因子的积 $A_m$，其一次导数也同步替换。由 $W$ 的点积式，配分多项式为
$$
     \prod_i A_m(z_i)\left(1-\sum_{i<j}[w_i,w_j]\right),\qquad
           w_i=c_i\,v_i\,A_m'(z_i)/A_m(z_i) .
$$
零权点可先拿掉。写 $w_i=x_i+\mathrm i y_i$，$x=\sum x_i,\ y=\sum y_i$。单点界给
$$
       y_i\in\mathcal C,\qquad
       [x_i,y_i]^2/Q(y_i)-Q(x_i)\le C_1 c_i^2 .
$$
若 $\sum_{i<j}[w_i,w_j]$ 实，则 $[x,y]=\sum_i[x_i,y_i]$。由 $Q(y)\ge\sum Q(y_i)$，在时间方向 $y$ 上分解 $x$ 后用 Cauchy，
$$
 \begin{aligned}
    2\sum_{i<j}[w_i,w_j]
      &\le Q(x)-\sum_i Q(x_i)
       \le \frac{(\sum_i[x_i,y_i])^2}{Q(y)}-\sum_i Q(x_i)\\
      &\le\sum_i\big([x_i,y_i]^2/Q(y_i)-Q(x_i)\big)
       \le C_1 c_* .
 \end{aligned}
$$
取 $c_*<\min(2,2/C_1)$，括号不能为零。紧集收敛及 Hurwitz 给 (1)，取两根轴作正负荷源时各项由前述多项式直接换元，非负且总荷配平。故即使在取窗以前对非负的点腿作任意固定次源微分，也有相应的稳定性或恒零。

## 两窗极限

取 $m$ 枚普通自旋和一枚单独自旋 $Y$，置
$$
       X_m=\sqrt{N/m}\sum_{i=1}^m s_i,\qquad
       c_i=\sqrt{a N/m},\quad c_Y=b/\sqrt a,
              \qquad F_m=X_m+\epsilon Y.
$$
先固定 $a>0$ 使 $aN<c_*/2$，再取 $b>0$ 足够小使 $b^2/a<c_*/2$，$\epsilon=C_a b^3$。此时
$$
          W=1+\tfrac a2(|X_m|^2-N)+b\,Y\cdot X_m .
$$
原先验下，$X_m$ 的配分 $A(N\,U\cdot U/(2m))^m$ 在复紧集上一致趋于 $e^{U\cdot U/2}$，带一次及二次插入也如此。故固定 $b$ 先送 $m\to\infty$ 就得[两窗联合律 (1)](example.md#两窗联合律)，随后送 $b\downarrow0$ 给该文 (2) 及反向斜率。亦可按复紧集取足够快的对角列，使单端插入除以 $b$ 后仍具有该极限。

## 与真实图相差的一项

给定任一平面外全部坐标，真球面图保留的是带确定半径的铁磁圆周图。本例在给定同样资料后，角权为一项常数加若干角差余弦的一次和。只要两处 $c_i,c_j>0$ 且这两处平面半径为正，第一荷的两点期望严格正，第二荷的两点期望为零，直接违背[条件圆周的双角 Gram 式](../../infrared/sharpness/flow.md#平方恒等式)。即使两窗极限通过了[两端转角检验](test.md#两端相对角)，逐点冻结振幅以后的高荷性质也未得到。
