# 齐次实稳定计数的逐对四阶上界

**有限多项式定理，研究推导待复核。** 继续使用[逐位置三阶分解](loewner.md)的记号。给定非零齐次实稳定多项式 $P$，系数非负，在指数为 $n$ 的单项式上按其系数给概率。任意实对数偏移均可吸收入 $P$ 的自变量。写 $p=\log P$，在全一点按原变量取导，记
$$
    K=-p'',\quad L=\operatorname{Cov}(n,n),\qquad
    a_g(f)=K(g,f^2)-\tfrac12 p'''(g,f,f).
$$
幂按坐标取。对 $g\ge0$，$a_g(f)$ 是[式 (3)](loewner.md#一个逐点的正二次型)中的 $\sum_i g_i a_i(f)$。对任意两张实表 $f,g$，定义
$$
       H(f)=\tfrac12\sum_{i,j} K_{ij}(f_i-f_j)^4,\qquad
       D(f)=H(f)-\kappa_4(n\cdot f).
$$
有
$$
   \boxed{\qquad
        D(f)\ge0,\qquad
         6a_g(f)^2\le K(g,g)D(f).
   \qquad}                                                       \tag{1}
$$
这里 $K(g,g)\ge0$，且 $K_{ij}\ge0$。因此 $H(f)\le(\operatorname{osc} f)^2 L(f,f)$。若 $g$ 为一个标号集合的示性函数，费用 $K(g,g)$ 恰为这组**总占位均值减去总占位方差**，可在极化取补时只选真实正号一侧。

## 双曲根的比较

令 $d=\deg P$，以下可设 $d>0$。对实 $u$ 用
$$
        P(z\mathbf1-u)/P(\mathbf1)
                       =\prod_{j=1}^d(z-\lambda_j(u))
$$
定义实根。稳定性给出实根性，齐次性给出
$$
       \sum_j\lambda_j(u)^r
          =\frac{(-1)^{r-1}}{(r-1)!}\,p^{(r)}(u,\ldots,u)
                       \qquad (r\ge1).                              \tag{2}
$$
特别 $K(u,u)=\sum_j\lambda_j(u)^2$。异点 $K_{ij}\ge0$ 见[互补分解 (5)](loewner.md#全部变量取补)，同点用半正定性。

对固定实 $f,v$，先在一般位置给 $\lambda_j(f+t v)$ 的局部解析编号，记 $t=0$ 处导数为 $\mu_j$。有
$$
                    \sum_j\mu_j^2\le K(v,v).                       \tag{3}
$$
这也可由[三元确定表示](../../non-gaussianity/overlap/matrix.md#所用的双曲锥性质)在 $\mathbf1,f,v$ 上直接得到。下面给一个只使双曲方向复化的论证。

对 $1\le k\le d$，记 $B_k$ 为 $\lambda_j(v)$ 中最大的 $k$ 个之和。在 $t$ 的上半平面，取 $\lambda_j(f+t v)$ 的虚部中最大的 $k$ 个之和 $S_k(t)$。它连续、在实轴为零且次调和。确实去掉判别式零点时这是有限组调和函数的最大值，其余点由连续性移除。若有恒重根，先在有理函数域上将首一多项式按重数作平方自由分解，再将相应重数带回。各因子的有穷多个系数极点和判别式零点按同法处理。由根的连续性，在 $|t|=R$ 的上半圆有
$$
                 S_k(t)\le B_k\Im t+o(R).
$$
因为除以 $t$ 后的根列趋于 $v$ 对应的实根列。上半圆盘内，弧的调和测度为
$\frac2\pi\Im\log[(R+t)/(R-t)]$，对每个固定 $t$ 为 $O_t(R^{-1})$。最大值原理及 $R\to\infty$ 因而给 $S_k(t)\le B_k\Im t$。取 $t=\mathrm i s$，除以 $s\downarrow0$，得到 $\mu_j$ 的前 $k$ 大和至多为 $B_k$，全和由 (2) 相等。对每个实 $b$，取 $k=0,\ldots,d$ 的最大值得 $\sum_j(\mu_j-b)_+\le\sum_j(\lambda_j(v)-b)_+$。在含两组根和零点的对称区间积分，再用全和相等即得 (3)。

上面所需的局部解析编号可先将 $f$ 换成 $f+\epsilon v$，避开同一族的有穷个例外参数，最后在下式中取极限。由 (2) 对 $r=3$ 微分，
$$
 \begin{aligned}
    K(v,v)-p'''(v,f,f)-p''''(f,f,f,f)/6
      &= K(v,v)-\sum_j\mu_j^2+
                      \sum_j(\mu_j-\lambda_j(f)^2)^2
       \ \ge\ 0 .                                                \tag{4}
 \end{aligned}
$$
左边连续，故不再需要局部编号条件。

## 对数权的四阶

由 $\sum_j K_{ij}=p_i$，对数代换给出
$$
 \begin{aligned}
     H(f)&=p'(f^4)-4K(f^3,f)+3K(f^2,f^2),\\
     \kappa_4(n\cdot f)
       &=p'(f^4)-4K(f^3,f)-3K(f^2,f^2)
                +6p'''(f^2,f,f)+p''''(f,f,f,f).
 \end{aligned}
$$
故在 (4) 中取 $v=f^2+t g$，左边为
$$
              D(f)/6+2t a_g(f)+t^2 K(g,g) .
$$
对所有实 $t$ 非负即证 (1)，也包括 $K(g,g)=0$。用三元确定表示写
$P(\mathbf1+x f+y f^2)/P(\mathbf1)=\det(I+xA+yB)$，则
$$
              D(f)=6\operatorname{tr}(B-A^2)^2.
$$
这是代入 (4) 左端所得的另一写法，不需要假定 $B-A^2$ 半正定。

若 $f$ 为示性函数，令 $q_j=\lambda_j(f)(1-\lambda_j(f))$。特化 $P(\mathbf1+(z-1)f)/P(\mathbf1)$ 有非负系数及实根，故 $0\le\lambda_j(f)\le1$，有
$$
          H(f)=L(f,f)=\sum_j q_j,\qquad
                            D(f)=6\sum_j q_j^2 .                   \tag{5}
$$
一般表的 (1) 允许直接使用同一张表上的其它方向 $g$。

## XY 端点

在[强 Rayleigh 极化表](../operator/cover.md#负号场端改读空位)上，原每枚正号读占位，负号读空位。取两号相同的 $f$，则 $n\cdot f$ 与真实净计数 $Q(f)$ 只差常数。各处均可拆出任意多类。记每类总剂量 $w_i$，两向各为 $w_i/2$，类的位置为 $x_i$。令 $K_w(x,y)=E_w[\sin\theta_x\sin\theta_y]$。由[角 Hessian](acute.md#真实方向)的异类系数，
$$
    H(f)=\tfrac12\sum_{i,j}w_i w_j K_w(x_i,x_j)(f_i-f_j)^4 .         \tag{6}
$$
对于 (1) 中的 $a_g$，用[互补分解 (4)](loewner.md#全部变量取补)表达成真实累积量及异类协方差。$g$ 限于正号时，$K(g,g)$ 也只涉及真实的均值和协方差。故这些结论在有限图取稳定逼近的极限后保持。由[整数流四阶正性](../../continuity/cumulant.md#四阶张量)，真实对称无外荷时有
$$
                  0\le \kappa_4(Q(f))\le H(f).
$$
右端的逐对上界对任意实偏移和给定部分精确枚数的余表也适用，此时按异点协方差读 $H$，不沿用 (6) 的实场公式或零偏移的下界。此处四阶始终指**净端点计数**，不是自旋磁矩。
