# 两端角分布的正号方向不等式

沿用[负号方向](stein-minus.md)的 $d=N-1\ge2$、$a=1+x,b=1-x$、$\mu,p,K,H,g,\tau$。本页只须 $K$ 在闭区间光滑严格正、$H=K'/K$ 正且不增，另假设
$$
           \sqrt a\, H(a)\ \text{不减},\qquad
                      a(2-a)H(a)\ \text{凹}.                        \tag{1}
$$
在[多条二边路径](parallel-edge.md)中这两项都成立。

**结论。** 对每个实 $C^1$ 函数 $Y$，
$$
  \boxed{\quad
      \mathbb E_\mu a\left[\frac{d\tau}{H}(Y')^2+(g-x)Y^2\right]
                   \ge-\frac1N(\mathbb E_\mu aY)^2 .
      \quad}                                                        \tag{2}
$$

## 二阶矩和三阶矩

写
$$
     v=\operatorname{Var}_\mu x,\quad
     M=1+g,\quad \lambda=\frac v{1-g^2},\quad C=1-\lambda,\qquad
                    d\nu=(a/M)\,d\mu .
$$
由于 $K$ 递增且对数凹，与同均值 $g$ 的单点指数倾斜比较得
$\lambda\le 1/N$，且 $g>0$。具体地，相对指数倾斜的密度比大于一的部分为区间，故二阶矩不大于指数倾斜的相应矩。后者的纵向方差不超过横向方差，见[单点核计算](loop-edge.md#单点核与横向响应)。

$\nu$ 的均值为 $g_+=g+v/M$，记其 Stein 核为 $\tau_+$。则
$$
        \tau_+\le C\tau,\qquad
             \kappa_3:=\mathbb E_\mu(x-g)^3
                        \le-\frac{4g v^2}{1-g^2+v}.                 \tag{3}
$$
证明用同一个变号次序。令 $W=\tau-(\lambda/C)ab$。由于
$\mathbb E_\mu\tau=v$ 和 $\mathbb E_\mu ab=1-g^2-v$，有 $\mathbb E_\mu W=0$。微分得到
$$
          (Wp)'=p\left[g-x+\frac{\lambda}{C}(d x-abH)\right].
$$
方括号为凸函数。因此 $Wp$ 只能依次递增、递减、递增，其中有些区间可为空。$Wp$ 两端都为零且积分为零，故 $W$ 至多从正向负变一次。直接用两个 Stein 核的微分式得到
$$
                [a p(C\tau-\tau_+)]'=C p W .
$$
从左端积分即证第一式。又 $\mathbb E_\mu[x W]\le0$，而
$$
        \mathbb E_\mu[x\tau]=g v+\kappa_3/2,\qquad
        \mathbb E_\mu[xab]=g\mathbb E_\mu[ab]-2g v-\kappa_3 .
$$
代入即得第二式。

还有一个方便的增强
$$
                    N\lambda\le 1-g^2/2 .                            \tag{4}
$$
只须对同均值的指数倾斜证明。在这族分布中，均值从零增至一，关于倾斜参数的导数为 $v$，而方差的导数为 $\kappa_3$。指数倾斜也适用 (3)。于是
$$
     \frac{d}{dg}\log v=\frac{\kappa_3}{v^2}
         \le-\frac{4Ng}{(N+1)(1-g^2)}.
$$
从 $v(0)=1/N$ 积分得 $Nv\le(1-g^2)^{2N/(N+1)}$。因 $(N-1)/(N+1)\ge1/2$，即得 (4)。

## 一条带权方差界

对任意 $Y$，
$$
                M\operatorname{Var}_\nu Y
                         \le\mathbb E_\nu[a\tau(Y')^2].              \tag{5}
$$
将 $z=b/a$ 作为新坐标，其在 $\nu$ 下的均值为 $(1-g)/M$。若 $f$ 光滑有界且导数有紧支撑，则
$$
 \begin{aligned}
 \mathbb E_\nu[(z-(1-g)/M)f(z)]
   &=-\frac2{M^2}\mathbb E_\mu[(x-g) f(z)]\\
   &=\frac1M\mathbb E_\nu[a\tau(z')^2 f'(z)] .
 \end{aligned}
$$
因此 $z$ 的 Stein 核为 $a\tau(z')^2/M$。对任意一维分布，若 $Z,\widetilde Z$ 是独立样本，则
$$
  [f(Z)-f(\widetilde Z)]^2
     \le (Z-\widetilde Z)\int_{\widetilde Z}^{Z} f'(u)^2\,du .
$$
取平均除二后，右边是 $Z$ 与 $f'^2$ 的一份原函数的协方差，也就是 Stein 核乘 $f'^2$ 的期望。只需一阶绝对矩有限，且可先取导数紧支撑再逼近。用于 $z$ 并换回 $x$ 即得 (5)。这里 $Y$ 为闭区间 $C^1$，可将其导数在两端截短再积分回去，右侧由支配收敛取极限。

## 常数方向的消去

置 $y=Y-\mathbb E_\nu Y$ 和 $\delta=M^2/N-v\ge 2gM/N>0$。把 (2) 的右侧移到左侧，对 $Y$ 的常数部分取最小值，再用 $x-g\le 1-g$，只须证明
$$
 \mathbb E_\nu\left[\frac{d\tau}{H}(y')^2\right]
    \ge (1-g)\operatorname{Var}_\nu y
             +\frac M\delta\operatorname{Cov}_\nu(x,y)^2 .           \tag{6}
$$
确实该常数的二次项系数为 $\delta$，线性项系数为 $-2M\operatorname{Cov}_\nu(x,y)$，配方后再将全式除以 $M$ 即得。

记 $D=\mathbb E_\mu[ab]/(2g)=(1-g^2)C/(2g)$。由球面分部积分
$d g=\mathbb E_\mu[ab H]$ 及 $H$ 不增，有 $d/H(2)\ge 2D$。利用 (1) 的第一条得到
$$
              d/H(a)\ge D\sqrt{2a}.
$$
另一方面，由 $\nu$ 的 Stein 核及 Cauchy 不等式，
$$
 \begin{aligned}
 \operatorname{Cov}_\nu(x,y)^2
 &\le\mathbb E_\nu\left[\frac{\tau_+^2}{\sqrt{2a}\,\tau}\right]
                          \mathbb E_\nu[\sqrt{2a}\,\tau(y')^2],\\
 \mathbb E_\nu\left[\frac{\tau_+^2}{\sqrt{2a}\,\tau}\right]
 &\le\frac{C^2}{M}\mathbb E_\mu[\tau\sqrt{a/2}]
              \le\frac{C^2 v}{M}\sqrt{M/2}.
 \end{aligned}
$$
最后一式在 $\tau\,d\mu/v$ 上用 Jensen，该律下 $x$ 的均值为 $g+\kappa_3/(2v)\le g$。结合 (5) 及 $a\le\sqrt{2a}$，要得 (6) 只须
$$
             D-\frac{1-g}M\ge\frac{C^2v}\delta\sqrt{M/2}.              \tag{7}
$$

## 标量估计

将 (7) 乘以 $2gM/(1-g)$，用 $\delta\ge2gM/N$、(4) 与
$\sqrt{M/2}\le(3+g)/4$，只须证明
$$
         M^2 C-2g-M C^2(1-g^2/2)(3+g)/4\ge0 .
$$
由 (4)，$(4+g^2)/6\le C\le1$。左侧关于 $C$ 为凹函数，只需代入两端。乘以 288 后，代入 $C=1$ 得
$$
               36g^4+144g^3+324g^2-288g+72 ,
$$
末三项构成严格正的二次式。代入 $C=(4+g^2)/6$ 得
$$
        g^8+4g^7+9g^6+24g^5+66g^4+96g^3+208g^2-320g+96 .
$$
它在 $[0,1]$ 上凸，在 $g=1/2$ 处值为 $1293/256$，斜率为 $43/16$，故该处切线在整个区间为正。至此得到 (7) 及 (2)。
