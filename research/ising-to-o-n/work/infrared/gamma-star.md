# 星图的矩比与有符号核

沿用[星形协方差](radial-star.md)，允许所有参数 $a_i>0$ 彼此不同。以下对实 $\alpha\ge3$ 证明
$$
             Q_A(\mathbf1)\succeq0,\qquad
     A=\mathbf1\mathbf1^\top+\alpha^{-1}\operatorname{diag}(a_i).
                                                                         \tag{1}
$$
这是[有符号上界](radial-sign.md)在任意多叶点、一个指定正方向下的结论。与[相同参数的加强界](radial-star.md)相比，这里只求半正定。证明先建立一维矩比差的曲率估计，再验证消去常数方向后的矩阵非对角元非正。

## Gamma 矩的相邻比

给定任意多项式 $f(z)=\prod_l(z+c_l)$，$c_l>0$，允许空积。对 $t>0$ 令
$$
 \nu_t(dz)\ \propto\ z^{t-1}e^{-z} f(z)\,dz,\qquad
     m_t=\nu_t(z),\qquad b_t=m_{t+1}-m_t.
$$
则 $b_t\ge1$，随 $t$ 递减且凸，并有 $m_t\ge t b_t$。特别地，对 $t>1$，
$$
      \boxed{\qquad 0\le b_t-b_{t+1}
             \le\frac{2 b_t^2}{m_t+t b_t}.\qquad}                     \tag{2}
$$

**零点。** 置 $P(t)=\Gamma(t)^{-1}\int z^{t-1}e^{-z} f(z)\,dz$，这是首一多项式。全部根为单负根，间距严格大于一。按 $f$ 的因子数归纳。空积时 $P=1$。若旧多项式的根为 $-\theta_j$，$0<\theta_1<\cdots<\theta_n$，则
$$
  m_t=\frac{t P(t+1)}{P(t)}
       =t+\sum_j d_j\frac{t}{t+\theta_j},\qquad
        d_j=\frac{P(1-\theta_j)}{P'(-\theta_j)}>0.
$$

正号来自根间距。给 $f$ 添因子 $z+c$，新多项式为 $P(t)(c+m_t)$。在每个实极点之间及外侧区间，$m_t$ 严格递增并遍历实轴。最右新根位于 $(-\theta_1,0)$，其余各根在 $(-\theta_{j+1},-\theta_j-1)$，最左端取 $\theta_{n+1}=+\infty$。这里用了 $m_{-\theta_j-1}=0$。这证明归纳步，首个因子时新根为 $-c$。上式也给出
$$
   b_t=1+\sum_j\frac{d_j\theta_j}{(t+\theta_j)(t+1+\theta_j)},
$$
从而得到所述单调性、凸性及 $m_t\ge t b_t$。

**二阶正交多项式。** 固定 $t>1$，简写
$$
     x=m_{t-1},\quad a=b_{t-1},\quad m=m_t=x+a,\quad
     b=b_t,\quad c=b_{t+1}.
$$
方差为 $m b$。令 $\gamma=\nu_t((z-m)^3)/(m b)$，取
$$
       P_2(z)=(z-m)^2-\gamma(z-m)-m b .
$$
它与常数和一次式正交，故在开正半轴有两个变号点，否则乘上零次或一次的同号因子与正交性矛盾。因此 $P_2(-u)>0$ 于 $u\ge0$。多项式相除给出
$$
   \nu_t\left(\frac{P_2}{z+u}\right)
    =\frac1{P_2(-u)}\nu_t\left(\frac{P_2^2}{z+u}\right)>0.
$$
由分部积分，
$$
   \gamma=(t-1)\nu_t(P_2/z)+\sum_l\nu_t(P_2/(z+c_l))\ge0 .
$$

又 $\nu_t(1/z)=1/x$，故
$$
 \gamma\ge(t-1)\frac{m(a-b)+a\gamma}{x}
                   \ge(t-1)(b-c).
$$
第二步用 $m\ge x$ 和凸性 $a-b\ge b-c$。另一方面，前三阶矩依次是 $m,m(m+b),m(m+b)(m+b+c)$，于是
$\gamma=2b-(m+b)(b-c)/b$。两式合并恰为 (2)。

## 消去公共方向

写 $Q=Q_A(\mathbf1)$。用[星图公式 (3)](radial-star.md#径向随机变量)，把全部叶点的径向律记为 $\mu$，记 $R_i=\mu(p_i)$、$p_i=z/(z+a_i)$。令 $m_*=\mu(z)$、$\sigma_*^2=\operatorname{Var}_\mu z$，则
$$
 \begin{aligned}
    q_i:=(Q\mathbf1)_i&=m_* R_i/\alpha-\operatorname{Cov}_\mu(z,p_i),\\
    q:=\mathbf1^\top Q\mathbf1&=m_*^2/\alpha-\sigma_*^2>0.
 \end{aligned}                                                        \tag{3}
$$
确实当公共协方差由一改成 $\lambda$ 时，$(M\mathbf1)_i=\mu_\lambda(p_i)/\lambda$，且 $\sum R_i=m_*-\alpha$。微分得第一式。再用条件活动集 $S$，$z\mid S$ 为形状 $\alpha+|S|$、尺度一的 Gamma 律，所以 $\sum_i\operatorname{Cov}_\mu(z,p_i)=\operatorname{Var}|S|=\sigma_*^2-m_*$。严格正性在非空图由[共同方向的加强界](radial-star.md#同时平移全部叶点)得到。

只需证明每个 $i\ne j$ 有
$$
                         q_i q_j-q Q_{ij}\ge0 .                       \tag{4}
$$
因为 $Q-(Q\mathbf1)(Q\mathbf1)^\top/q$ 行和为零，且由 (4) 非对角非正，故为半正定。

## 四个矩的代入

固定 $i,j$，记 $u=a_i$，$v=a_j$，$k=\alpha$。以其余叶点组成 $f$，以 $\nu_k$ 的前四阶矩为 $x,y,z_3,z_4$。置
$$
 \begin{aligned}
 P&=y+(u+v)x+uv,&
 M_1&=z_3+(u+v)y+uvx,&M_2&=z_4+(u+v)z_3+uvy.
 \end{aligned}
$$
$\mu$ 即 $\nu_k$ 乘以 $(z+u)(z+v)/P$。将 (3) 和星图公式代入，有
$$
 \begin{aligned}
 k P^2 q_i&=(k+1)M_1(y+vx)-kP(z_3+vy),\\
 k P^2 q_j&=(k+1)M_1(y+ux)-kP(z_3+uy),\\
 k P^2 q  &=(k+1)M_1^2-kP M_2,\\
 k P^2 Q_{ij}&=(y+vx)(y+ux)+k(M_1 x-P y).
 \end{aligned}                                                        \tag{5}
$$
现在取上一节的 $t=k+1$，即
$$
 y=xm,\qquad z_3=xmn,\qquad z_4=xmn(n+c),\qquad
 m=x+a,\qquad n=m+b,\qquad h=b-c .
$$
其中 $a\ge b\ge c>0$，$x\ge k a$。由 (2) 及 $k\ge3$，
$$
        0\le h\le\frac{2b^2}{m+(k+1)b},\qquad
                hn\le2b^2,\qquad h(m+k b)\le(k-1)b^2 .               \tag{6}
$$

为便于核对，列出 $kP^4(q_iq_j-q Q_{ij})$ 按 $u,v$ 展开的各系数。每个系数为表中后两列的积，交换 $u,v$ 不变。记 $r=x-ka\ge0$。

| 次数 | 因子 | 余式 |
|---|---|---|
| $(2,2)$ | $x^2m$ | $rab+b^2((k+2)x-ka)-rhn$ |
| $(2,1)$ | $x^3m$ | $abn+(2k+3)b^2x+hn((k-1)a-2x)$ |
| $(2,0)$ | $x^4m^2$ | $(k+1)b^2-hn$ |
| $(1,1)$ | $x^3m^2$ | $abn+2kb^2n+(2k+3)b^2x+hn((k-1)a-kb-4x)$ |
| $(1,0)$ | $x^4m^2n$ | $2kb^2-h(2m+kb)$ |
| $(0,0)$ | $x^4m^3 n$ | $(k-1)b^2-h(m+kb)$ |

这是直接相乘 (5)，再除以 $k$ 的结果。第一行用 $hn\le2b^2$，余式至少为 $rab+b^2(kx+ka)$。第二、三行用同一界。第四行分别用 $h\le b$ 与 $hn\le2b^2$，余式至少为 $abn+kb^2 n+(2k-5)b^2 x$。最后两行用 (6) 末式。故各项非负，证得 (4) 及 (1)。

这里对 $k$ 的限制实质出现在末行。只用 (2) 不能直接将相同的逐系数比较推广到 $k=3/2$。
