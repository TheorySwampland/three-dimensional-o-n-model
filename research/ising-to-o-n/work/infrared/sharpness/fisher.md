# 端角四阶响应与边强的 Fisher 信息

本页加强[一条直达场腿的响应](pole.md)和[端角四阶导数](angle-four.md)。以下采用有限零场铁磁球面图，$N\ge3$，$n=N-1$。

## 两端核

取任意一个内部图，两个端点分别通过一条强度 $r,s>0$ 的直达边接到内点 $x,y$，允许 $x=y$。两个端点本身无其它作用。它们的方向点积为 $c$，积分其余点后，配分的对数记为 $H(r,s,c)$。以下导数取 $c=1$，假定两端连通，记
$$
   \lambda=H_c,\quad d=-H_{cc}/\lambda,\quad
     m=H_r,\quad \widetilde m=H_s,\qquad
        a=\frac{\lambda}{rm},\quad b=\frac{\lambda}{s\widetilde m}.
$$
则
$$
 \boxed{\begin{aligned}
  r\lambda_r&>\frac{\lambda^2}{rm}
                              +\frac{\lambda^2}{m^2}H_{rr},\\
  0<a,b<1,\qquad a+b&\le1,\qquad 3d<1-a^3-b^3 .
 \end{aligned}}                                                       \tag{1}
$$
第一式同样适用于 $s$。特别有
$$
            d<\frac{(1-a)(1-b)}{2-a-b}.                             \tag{2}
$$
最后一步由恒等式
$$
  3(1-a)(1-b)-(2-a-b)(1-a^3-b^3)
           =(1-a-b)^2(1-a^2+ab-b^2)\ge0
$$
得到。只在一个端点有一条直达边的图也能使用第一式和 $3d<1-a^3$。

## 直达边的导数

只保留第一条直达边的内端自旋，将其在已对齐方向的投影记作 $X$。其分布相对球面第一坐标先验正比于 $e^{rX}k(X)$。由[两端核](../../dimer-hit/cubic/angle.md#结论)及[端角荷展开](pole.md#端角导数)，$\log k$ 不减且凹，
$(1+X)h(X)$ 不减，其中 $h=(\log k)'$。两端连通使 $k$ 非恒定，且 $m=\mathbb E X>0$。写
$$
  \sigma^2=\operatorname{Var}X=H_{rr},\qquad
  y=\mathbb E(1-X^2)/n,\qquad u=\lambda/r=m-ry
                        =\mathbb E[(1-X^2)h(X)]/n.
$$
后式来自将直达边转动后取二阶导数及一次球面分部，故 $u>0$，$0<a<1$。第一式等价于
$$
     \frac{d}{dr}\left(\frac1\lambda-\frac1{rm}\right)
              =\frac d{dr}\frac{y}{mu}<0 .                          \tag{3}
$$
以 $\mathbb E_w$ 表示由 $w$ 归一化重权后的期望。由 $(1+X)h(X)$ 的单调性，
$$
 \frac d{dr}\log\frac{mu}{y}
      =\frac{\sigma^2}{m}
        +\mathbb E_{(1-X^2)h}X-\mathbb E_{1-X^2}X
      \ \ge\
         \frac{\sigma^2}{m}
                    +\mathbb E_{1-X}X-\mathbb E_{1-X^2}X.           \tag{4}
$$

令 $U=1-X$，$\alpha=\mathbb E U=1-m$。$U$ 的密度在 $[0,2]$ 上对数凹，因为球面先验的指数 $(N-3)/2$ 非负。我们用到
$$
                \sigma\le\alpha,\qquad
                   \mathbb E(U-\alpha)^3<2\sigma^3 .                \tag{5}
$$
为证第一式，将其与同均值的指数律比较，密度之比为对数凹函数，差的正区是一个区间。乘以两个交界点所给的首一二次式后逐点非正，由质量和均值相同可得二阶矩比较。若仅有一次变号则不可能同时满足这两个矩条件。对第二式，改与平移后的指数变量 $\alpha-\sigma+\sigma E$ 比较，$E$ 是均值一的指数变量。两者质量、一阶矩、二阶矩相同。在平移后指数律的支撑内，差的正区仍至多是一个区间；其支撑左侧原密度非负，远右端差为负。故至多三次变号，又因前三个矩匹配且分布不同，必须三次，依次为正负正负。乘以三个交界点所给的首一三次式，积分严格负，得到中心三阶矩严格比较。

(4) 的末式严格正等价于
$$
  m\big[\alpha \mathbb E U^3-(\mathbb E U^2)^2\big]
                      <\alpha(2\alpha-\mathbb E U^2)\sigma^2 .
$$
确实两种重权下的均值差为
$\operatorname{Var}_{1-X}(X)/(1+\mathbb E_{1-X}X)$。把不等式右侧减左侧并用 (5)，得严格大于
$$
          \sigma^2(\alpha-\sigma)
                         \big(\alpha-(2m-1)\sigma\big)\ge0 .
$$
因而 (3) 成立。

## 角四阶响应下界

固定两个端角为 $0,\theta$。以下只需 $r,s$ 两个边强，也可取任意一组接到固定端点的正边强。用 $\partial_\xi$ 记在这些边的对数强度上沿实列 $\xi$ 的导数，即沿 $J_e\mapsto J_e e^{t\xi_e}$ 微分。写
$$
              \kappa=\left.\partial_\theta^4
                     H(r,s,\cos\theta)\right|_{\theta=0}
                              =\lambda+3H_{cc}.
$$
则
$$
             \boxed{\quad
                 (\partial_\xi\lambda)^2
                           \le\kappa\,\partial_\xi^2 H(r,s,1) .
                   \quad}                                           \tag{6}
$$

先看圆周模型的[双副本 (4)–(5)](angle-four.md#圆周上的两副本)。用 $M$ 记总重数，$B_M$ 为该式中端荷的条件二次矩。于是 $\mathbb E B_M=2\lambda$，$\operatorname{Var}B_M=2\kappa$。对数强度的得分变量是
$S=\sum \xi_e M_e$ 减去其均值，$B_M$ 本身不含边强。故
$$
          2\partial_\xi\lambda=\operatorname{Cov}(B_M,S),
              \qquad\operatorname{Var}S=2\partial_\xi^2 H .
$$
Cauchy 不等式即给出 (6)。

一般 $N$ 下固定平面外变量，按零端角的真实概率平均。条件内的圆周读数加下标 $w$。因所变边接到平面内的端点，平面外的作用与这些边强无关。令 $A_w=\partial_\xi H_w$。则
$$
 \begin{aligned}
 \partial_\xi\lambda &=\mathbb E\partial_\xi\lambda_w+
                                     \operatorname{Cov}(\lambda_w,A_w),\\
 \partial_\xi^2H&=\mathbb E\partial_\xi^2 H_w+\operatorname{Var}A_w,\\
 \kappa&=\mathbb E\kappa_w+3\operatorname{Var}\lambda_w .
 \end{aligned}
$$
最后一式即[正混合 (7)](angle-four.md#球面图的正混合)。在第一行先用圆周不等式和 Cauchy，再把均值与波动两部分按二维 Cauchy 合并，即得 (6)。实际上右侧的 $\kappa$ 还可换成 $\mathbb E\kappa_w+\operatorname{Var}\lambda_w$。

## 两条腿合并

令 $X,Y$ 分别为两个内端自旋沿对齐方向的第一坐标，$X',Y'$ 为同一条横轴的坐标。分别转动两条腿，
$$
  \lambda=rs\,\mathbb E X'Y',\qquad
     r^2\mathbb E(X')^2=rm-\lambda,\quad
     s^2\mathbb E(Y')^2=s\widetilde m-\lambda .
$$
横轴上的 Cauchy 给出 $\lambda^2\le(rm-\lambda)(s\widetilde m-\lambda)$，等价于 $a+b\le1$。由 (6) 对任何 $\xi$ 有
$\kappa\ge 2\partial_\xi\lambda-\partial_\xi^2 H$。取 $\xi=(a^2,b^2)$。此时
$$
 \partial_\xi^2H=rm a^4+s\widetilde m b^4+
                              \operatorname{Var}(r a^2 X+s b^2 Y).
$$
用 (1) 已证的导数界，
$$
 \begin{aligned}
 2\partial_\xi\lambda
     &>2\lambda(a^3+b^3)+
          2r^2 a^4\operatorname{Var} X+
          2s^2 b^4\operatorname{Var} Y .
 \end{aligned}
$$
后两项足以支付整个方差，而 $rm a^4=\lambda a^3$，另端同理。故 $\kappa>\lambda(a^3+b^3)$，即得 (1)。只取第一条腿时相同证明给 $\kappa>\lambda a^3$。
