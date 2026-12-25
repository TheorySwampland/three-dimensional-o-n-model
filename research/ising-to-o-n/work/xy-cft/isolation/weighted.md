# 逐项加权的反对称差与弱功原函数

**条件定理，待复核。** 在[有限维步长](reduction.md)的双向递推、常列分类和后向刚性下，允许任意多个中性方向。下面给出一个充分条件，其作用是代替 [Huang 更正版第 42–43 章](https://hexagonmath.org/2612.02399v2)在访问中对全外导数的 $O(d_i)$ 估计。证明沿用该文的收缩与梯度曲线，但同时保留各个坐标，并按每个二形式实际涉及的方向计费。没有从三维 XY 格点导出这里的一阶递推或配对条件。

## 简单形式

记 $x=x_i$ 为峰坐标，$v_i=x_{i+1}-x_i$，$d_i$ 为报告步长。设有实解析一形式 $\alpha$，$\alpha(0)=D\alpha(0)=0$，沿任意趋于 $P$ 的晚期折扣峰有
$$
 \begin{split}
       &|\alpha(x)|\le C d_i,\qquad
          \alpha(x)[v_i]\ge c d_i^2,\quad c>0,\\
       &\boxed{\quad
          (|x_j|+|x_k|)\,
          |\partial_j\alpha_k(x)-\partial_k\alpha_j(x)|
                       =o(d_i)\qquad(j<k).
                      \quad}                                        \tag{1}
 \end{split}
$$
则每次晚期访问 $[a,b]$ 有
$$
                   \sum_{i=a}^b e_i
                \le C'(e_a^\theta+e_b^\theta)                       \tag{2}
$$
对某个 $\theta>0$ 成立，故 $Y_i\to P$。特别是 $|x|\|d\alpha(x)\|=o(d_i)$ 已够。若反对称差只在两个较小的横坐标间，则连较大的切坐标也不计入。

例如 $\alpha=(u^2+uv^2)\,du+v^3\,dv$，$|\alpha|\asymp u^2+|v|^3$。外导数的模为 $2|uv|$，直接除以 $|\alpha|$ 在 $u=t^3,v=t^2$ 时发散。而 $(|u|+|v|)|uv|=o(u^2+|v|^3)$，因为 $|u|v^2\le (u^2+|v|^3)|v|^{1/2}/2$。另添一条不出现于 $\alpha$ 的切坐标 $y$，取 $y=t$，则 $|x|\|d\alpha\|$ 也不再是 $o(|\alpha|)$，但 (1) 不受影响。

## 原函数的误差

给任意实解析分解
$$
       d\alpha=\sum_{\nu=1}^m a_\nu\,db_\nu\wedge dc_\nu ,
                 \qquad b_\nu(0)=c_\nu(0)=0 ,
$$
定义
$$
 \begin{aligned}
      L^2 &=\sum_\nu |a_\nu|^2
           \left(b_\nu^2\|Dc_\nu\|^2+c_\nu^2\|Db_\nu\|^2\right),\\
      w^2 &=|\alpha|^2+L^2 .
 \end{aligned}                                                       \tag{3}
$$
则有局部 Lipschitz 函数 $H$ 和 $\theta>0$，满足
$$
 \begin{split}
       \left|H(y)-H(x)-\int_{[x,y]}\alpha\right|
                           &\le C\int_{[x,y]} L\,d\ell,\\
       |H(x)|&\le C w(x)^{1+\theta}.
 \end{split}                                                         \tag{4}
$$
若 $b_\nu,c_\nu$ 取两个坐标，$a_\nu$ 取对应反对称差，则 $L=o(d_i)$ 正是 (1) 的末行。

### 同时收缩

对有限多个解析标量 $p$，可在零附近选择次解析收缩 $r_s$，$0\le s\le1$，满足
$$
       r_0=0,\qquad r_1=\mathrm{id},\qquad
       \operatorname{Lip}(r_s)\le Cs,\qquad
       |\partial_s r_s(x)|\le C|x|,\qquad
       |p(r_s(x))|\le C|p(x)|.
                                                                    \tag{5}
$$
速度界指几乎处处。这里列入所有 $\alpha$ 的系数、$a_\nu,b_\nu,c_\nu$ 以及 $Db_\nu,Dc_\nu$ 的分量。取不在零点消失的分量时末式自动成立，其他分量用如下构造。

在较高维空间取这些零常数项分量的**共同图** $(x,(p(x))_p)$，并取各个新增坐标的零超平面。用 [Valette，定理 3.4.1 及其后的同时构造](https://guillaume-valette.u.matinf.uj.edu.pl/images/articles/subanalytic.pdf#page=102)，在小球上作同时保持这些集合的保半径 Lipschitz 圆锥化。由圆锥上的倍率 $s$ 诱导的收缩是 $Cs$-Lipschitz，关于 $s$ 的速度至多为初始半径的常数倍。限制到共同图再投影即得 $r_s$。将图上一点和只把某个新增坐标置零的点比较，由零超平面的保持性，得到 $|p(r_s(x))|\le Cs|p(x)|$。不需要逆圆锥化在原点 Lipschitz。

取
$$
              H(x)=\int_0^1 \alpha(r_s(x))[\partial_s r_s(x)]\,ds .
$$
由 (5)，$\alpha(x)=0$ 即有 $H(x)=0$。设 $l=|y-x|$，令
$$
           z(s,t)=(1-t)r_s(x)+t r_s(y),\qquad 0\le s,t\le1 .
$$
沿运动线段积分 $\alpha$，对 $s$ 求导并对 $t$ 分部积分，得到 (4) 第一行左端至多为
$$
                  \int_0^1\int_0^1
                 |d\alpha(z)[\partial_s z,\partial_t z]|\,ds\,dt .
                                                                    \tag{6}
$$
此处端点随 $s$ 是 Lipschitz 的，故可在可微的 $s$ 逐次计算，再积分。对每个固定 $t$ 及每个 $p$ 有
$$
          \sup_s |p(z(s,t))|\le C(|p(x)|+l),\qquad
          \int_0^1|\partial_s p(z(s,t))|\,ds\le C'(|p(x)|+l).
                                                                    \tag{7}
$$
首式用 (5) 及 $|z-r_s(x)|\le Cl$。第二式的关键是有界的**总变差**。函数 $s\mapsto p(z(s,t))$ 是一族次解析 Lipschitz 函数，单调区间数对 $x,y,t$ 一致有界。具体地对可微且导数正、零、负的集合及不可微集按 $s$ 为末变量作[有限柱形分解](https://guillaume-valette.u.matinf.uj.edu.pl/images/articles/subanalytic.pdf#page=12)，一条纤维上的不可微集无区间。逐段用首式即得第二式。不要求某一坐标的瞬时速度受该坐标本身控制。

在 (6) 的一项中，用 (7) 分别控制 $a_\nu(z)$ 的上确界和 $b_\nu(z)$ 的总变差，余下 $|\partial_t c_\nu(z)|\le Cl(\|Dc_\nu(x)\|+l)$。另一项交换 $b_\nu,c_\nu$。故 (6) 至多为
$$
            C l\sum_\nu |a_\nu(x)|
               (|b_\nu(x)|\|Dc_\nu(x)\|+|c_\nu(x)|\|Db_\nu(x)\|)
                      + O(l^2).
$$
对 $[x,y]$ 等分应用并求和，平方项消失，Riemann 和给 (4) 第一行。这也给 $H$ 的局部 Lipschitz 性。

### 梯度曲线

$G=w^2$ 为实解析，$G(0)=DG(0)=0$。由[解析梯度不等式](https://www.numdam.org/article/AIF_1998__48_3_769_0.pdf#page=2)，$\|\nabla G\|\ge c G^\lambda$，$1/2\le\lambda<1$。取从 $x$ 出发的负梯度曲线。在 $G>0$ 处，$G^{1-\lambda}$ 沿曲线下降速率至少为速度的 $c(1-\lambda)$ 倍，故总长至多 $C G(x)^{1-\lambda}$。起点充分近零时整条曲线留在上述邻域内，并以 $G=0$ 的某点为终点或极限点。该点 $H=0$。在每段有限曲线上用折线逼近及 (4) 第一行，得 $H$ 的变化至多为 $C\int w\,d\ell$。沿曲线 $w$ 不增，遂得 (4) 第二行，可取 $\theta=2(1-\lambda)$。

## 只在峰上使用

在一般分解 (3) 中，要求构成 $L$ 的各个解析分量 $a_\nu b_\nu Dc_\nu,a_\nu c_\nu Db_\nu$ 的一阶导数在零消失，且峰处 $L(x_i)=o(d_i)$。坐标分解自动有前一项。由 $|v_i|\asymp d_i$ 及 $D\alpha(0)=0$，整步上 $\alpha=\alpha(x_i)+o(d_i)$，$L=o(d_i)$。故 (4) 给
$$
         H(x_{i+1})-H(x_i)\ge c' d_i^2,\qquad
         |H(x_i)|+|H(x_{i+1})|\le C d_i^{1+\theta}.
$$
令 $h=\operatorname{sgn}(H)|H|^{\theta/(1+\theta)}$。其逆函数在这两个值之间的导数至多为 $C d_i$，故 $h$ 的一步增量至少为 $c''d_i$，两个端点的绝对值均为 $O(d_i^\theta)$。依[折扣中段及首出](radial.md#访问长度和首出)求和即得 (2)。

## 用额外限制消去反对称项

当[有限维余项](reduction.md#一个有限维余项) $f,g$ 解析时，可取
$$
              \alpha=(M(x) f(x)+B(x)g(x))\cdot dx
$$
其中 $M,B$ 为任意解析矩阵，$M(0)$ 的对称部只需在峰的单位步长聚点上严格正定。由 $g(x_i)=o(d_i)$，第一行 (1) 自动成立。验证末行时，微分后落在 $M,B$ 本身上的各项乘坐标后均为 $o(d_i)$。因此只要
$$
        (|x_j|+|x_k|)\big|
        \operatorname{skew}(M Df+B Dg)_{jk}\big|=o(d_i)
$$
即可。这里 $\operatorname{skew}(A)=A-A^{\mathsf T}$。来自其它方程的 $Dg$ 可补偿某些 $Df$ 的反对称分量，即使原步本身的外导数不小。此项保留了余核中的多余限制，也说明仅有 $g(x_i)=o(d_i)$ 不代表可忽略 $Dg$。
