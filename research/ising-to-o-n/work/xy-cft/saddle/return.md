# 在第二层扣除回到源点的部分

**有限图定理，研究推导待复核。** 沿用[两步补偿](second.md)的有限图、$m_i,a_i,T,Q$，图可有三角形，所有边强非负且有限。本页取消中间点的能量条件。固定源点 $x$，令
$$
 \begin{gathered}
   e_x=m_x-\sum_b T_{xb}^2 a_b,\qquad
   \delta_x=\max\{1/2,\ m_x/(e^{m_x}-1)\},\\
   c_x=\max\{1,\delta_x+e_x\},\qquad p_x=Q\delta^{(x)}/c_x .
 \end{gathered}
$$
$\delta^{(x)}$ 是单位点质量，零能量处取 $\delta_x=1$。有 $e_x\ge0$ 及
$$
 \boxed{\begin{aligned}
  G(x,v)&\le G(p_x,v) &&(v\ge0,\ \operatorname{dist}(x,v)\ge2),\\
  G(p_x,g)&\le\frac{13/10+2e_x}{c_x}\,G(x,g)
               \le \tfrac{23}{10}G(x,g) &&(g\ge0).
 \end{aligned}}                                                      \tag{1}
$$
若仅在源点有 $m_x\le4/5$，则 $\delta_x\ge13/20$，(1) 第二行的系数至多为二。对非负源 $u$ 取 $w=\sum_x u_x p_x$，就有
$$
       2G(u,v)\le 2G(w,u+v)-G(w,w)
$$
只要两源距离至少二且 $u$ 的支撑点均满足此能量条件。一般情形，最大化 $2G(h,u+v)-G(h,h)$ 时仅取 $h$ 为 $w$ 的非负倍数，也至少得到 $(20/23)\cdot2G(u,v)$。直接在 (1) 取 $g=w$ 再用 $h=(20/23)w$ 即得。

## 保留一条指定边的停留时间

固定 $b\sim x$，省略下标，记
$$
  t=T_{bx},\qquad u_0=r(2t),\quad r(s)=I_1(s)/I_0(s),\qquad
  k=\frac{u_0}{1-u_0^2},\qquad \tau=G_{bx}\ge u_0,\qquad
  n=m_b-t\tau\ge0 .
$$
定义
$$
 D=\frac{1-u_0/t}{u_0^2}.
$$
先证
$$
     \boxed{\qquad
        \frac1{a_b}\ \ge\ \frac t{u_0}+ D\big(t(\tau-u_0)+n\big),
                       \qquad \tfrac12\le D\le1 .
           \qquad}                                                \tag{2}
$$

把 $b$ 的全部边乘 $l\in(0,1]$，记新二点为 $G_l$。固定 $z_b=1$，则 $G_l(b,j)$ 是余图在场 $lh$ 下的磁化，$h_i=2T_{bi}$。由[单点纵横比 (1)](../../non-gaussianity/extension/ratio.md#纵横响应比)和整体旋转，
$$
        l\,\partial_l G_l(b,j)\le q(l h_j)G_l(b,j),\qquad
        q(s)=s r'(s)/r(s)\le1,\quad q(0)=1.
$$
确实对纵向协方差按 $lh_i$ 求和，横向核同权求和正好是磁化。于是 $G_l(b,j)\ge lG_{bj}$，且在 $j=x$ 上，$G_l(b,x)/r(2lt)$ 随 $l$ 不增。由于 $r(2lt)\ge l u_0$，
$$
       G_l(b,x)-r(2lt)\ge l(\tau-u_0).
$$
以 $l=\sqrt z$ 代入，在 $\mathcal Z_b(z)$ 的对数导数中去掉单边贡献，得到
$$
     \partial_z\log\frac{\mathcal Z_b(z)}{I_0(2t\sqrt z)}
                           \ge \lambda:=t(\tau-u_0)+n .
$$
从 $z$ 积到一，再用 $s=1-z$，得
$$
  a_b\le A(\lambda),\quad
  A(\lambda)=\int_0^1 e^{-\lambda s}
                \frac{I_0(2t\sqrt{1-s})}{I_0(2t)}\,ds.
$$

$1/A$ 凸。事实上被积函数 $f$ 对 $s$ 对数凹，因 $r(v)/v$ 不增，对 $\log I_0$ 求导即可。令 $S(s)$ 为以 $f$ 为密度归一后的尾概率，密度区间外延零。因 $f(s+t')/f(s)$ 随 $s$ 不增，有 $S(s+t')\le S(s)S(t')$。对两个非负变量积分得 $A'' A\le2(A')^2$。又由级数积分，
$$
      A(0)=u_0/t,\qquad -A'(0)=\frac{I_2(2t)}{t^2 I_0(2t)}
                                  =\frac{1-u_0/t}{t^2}.
$$
因此零处切线即得 (2)。在 $\lambda=0$，$f\le1$ 给 $\int s f(s)\,ds\ge(\int f)^2/2$，故 $D\ge1/2$。由 $S(s)\le e^{-s/A(0)}$ 得 $D\le1$，这个尾界来自 $f(s)/\int_s^1 f\ge f(0)/A(0)=1/A(0)$。

## 两次局部比较

令 $B_b=\sum_j T_{bj}\delta^{(j)}$。对 $g\ge0$，用[单点横向核](../../embedding/association/port-sine.md)和[单点纵横比](../../non-gaussianity/extension/ratio.md#全图的两个局部精度)有
$$
 \begin{aligned}
   R_b(g)&:=G(b,g)-\tau G(x,g)\ge0,\qquad
                    \sum_{b\sim x} k R_b(g)\le G(x,g),\\
   G(B_b-t\delta^{(x)},g)
      &\le (1+k\tau+n)G(b,g)-k G(x,g).
 \end{aligned}                                                       \tag{3}
$$
第一行沿 $b$ 求和时，$t,k,\tau$ 均随这条边改变。第二行只在 $bx$ 使用 $k$，其余边沿用 $T$。具体在固定 $b$ 的横向核 $K^b$ 上，
$$
       k(G(x,g)-\tau G(b,g))\le t K^b(x,g)
$$
由 $\smash{1+q(2t)=2t/k}$ 及纵横比得到。对 $j\ne x$ 则用 $G(j,g)-G_{bj}G(b,g)\le K^b(j,g)$，加权求和用 $\sum T_{bj} K^b(j,g)\le G(b,g)$。$K^b$ 在 $b$ 处的行列取零，所列界在 $g$ 含 $b$ 时仍成立。第一行同理，在固定 $x$ 的核上对各邻点都使用相应的 $k$。

设 $l_b=1+k\tau+n$。有
$$
         \frac{t a_b l_b}{k}\le\frac{13}{10},\qquad
            a_b(l_b\tau-k)\le2(\tau-t a_b).                        \tag{4}
$$
第一式用 $k\ge t$，故左端至多为 $a_b(1+m_b)$，再用[单点首步的指数估计](site.md#两个局部比较)，得到 $(1+m_b)(1-e^{-m_b})/m_b$ 的上界。这个函数在 $m>0$ 的最大值取在 $e^m=1+m+m^2$，因为 $(e^m-1-m)/m^2$ 从 $1/2$ 严增到无穷。正根大于 $16/9$，由指数级数计至八次、余项以九次项除以 $1-16/90$ 上控可核对。最大值为 $(1+m)^2/(1+m+m^2)$ 在该根的值，至多 $625/481<13/10$。这里必须保留实际停留系数 $a_b$，不能把它换成单点表用的 $1/d(m_b)$。

第二式中
$$
       l_b\tau-k=n\tau+(\tau-u_0) k(1/u_0+\tau).
$$
由 (2)，只需 $2D\ge1$ 及
$$
           k(1+u_0\tau)\le 2t(1+D u_0\tau).
$$
因 $D\le1$，最紧处为 $\tau=1$。代入 $D$ 及 $k$ 后等价于 $2t/k\ge2-u_0$，由[单点斜率](../../non-gaussianity/extension/ratio.md#一维方差)的
$q(2t)\ge(1-u_0^2)/(1+u_0^2)\ge1-u_0$ 即得。

现在对 (3) 第二行乘 $t a_b$，代入 $G(b,g)=R_b(g)+\tau G(x,g)$，由 (4) 及 (3) 第一行得
$$
       G(Q\delta^{(x)},g)
        \le \sum_{b\sim x}\left[\tfrac{13}{10} kR_b(g)
                          +2 t(\tau-t a_b)G(x,g)\right]
        \le (13/10+2e_x)G(x,g).
$$
且 (2) 给 $t a_b\le u_0\le\tau$，所以 $e_x\ge0$。

## 回到起点的项

对距离至少为二的 $v$，首先由[不立即折返的两步](second.md#有限图的两步算子)有 $G(Q\delta^{(x)},v)\ge G(x,v)$。其次由[单点 (1) 与 (3)](site.md#两个局部比较)，
$$
 \begin{aligned}
      (m_x+\delta_x)G(x,v)&\le\sum_b t G(b,v)
         \le\sum_b t a_b G(B_b,v)\\
         &=G(Q\delta^{(x)},v)+\sum_b t^2 a_b G(x,v).
 \end{aligned}
$$
因此可以用 $c_x$ 除这份两步表。利用 $\delta_x\ge1/2$，$13/10+2e_x\le(23/10)\max(1,1/2+e_x)$，得到 (1)。当 $m_x\le4/5$ 时，用 $e^{4/5}<29/13$ 即得 $\delta_x\ge13/20$。

例如[两个接线点](second.md#两个接线点)的临界原格上，只须 $x$ 无直接接线且两枚接线点各自与 $x$ 的新图二点至多为 $1/16$。因为其它端点只需用二点至多一，$m_x$ 相对接线前至多增加 $3\beta_\chi\cdot2/16<1/5$。这样不再限制第一层、第二层的磁化或第一层向新点的直边。对于更深的转移，(4) 只扣掉了一次回到源点的部分，本页还未控制成串的回返。
