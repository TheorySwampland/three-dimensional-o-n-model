# 一点固定后的横向比较与无条件两步补偿

**有限图定理，研究推导待复核。** 任意有限零场自由铁磁 XY，$z_x=e^{\mathrm i\theta_x}$，独立 Haar 概率，边作用 $2T_{ij}\operatorname{Re}z_i\bar z_j$，$T$ 对称、逐项非负、零对角。写
$$
       G_{ij}=\mathbb E z_i\bar z_j,\qquad
       m_i=\sum_j T_{ij}G_{ij},\qquad
       P_{ij}=\mathbf1_{i\ne j}\sum_b \frac{T_{ib}T_{bj}}{1+m_b}.
$$
对每点 $x$ 定义
$$
                p_x=\frac{2P\delta^{(x)}}{1+G(x,P\delta^{(x)})}.
$$
这里 $\delta^{(x)}$ 是单位点质量。则
$$
 \boxed{\begin{aligned}
         G(x,v)&\le G(p_x,v) &&(v\ge0,\ \operatorname{dist}(x,v)\ge2),\\
         G(p_x,g)&\le 2G(x,g) &&(g\ge0).
 \end{aligned}}                                                      \tag{1}
$$
没有度、边强、出口数或外接图限制。对非负表 $u,v$，取 $w=\sum_x u_x p_x$。若两支撑的图距离至少二，则
$$
     \boxed{\qquad 2G(u,v)\le 2G(w,u+v)-G(w,w).\qquad}               \tag{2}
$$
由 (1) 分别在 $v,w$ 上重称相加即可。$w$ 只支在从 $u$ 经两步不立即折返能到达的点上。在无三角形图上，对单点源这就是距离二的面。一般可有邻点落在表内。

[原两步表](second.md)使用实际停留，借[回返](return.md)和[正场斜率](elasticity.md)在不同局部条件下得到常数二。本页改用 $1/(1+m_b)$，并把固定 $x$ 后第二层上的磁化扣掉一部分。下述两个逐点比较是关键。

## 从横向核的两端读同一条路

全局旋转到 $z_x=1$，写
$$
 K(i,j)=2\mathbb E[\operatorname{Im}z_i\operatorname{Im}z_j\mid z_x=1]
       =G_{ij}-\mathbb E z_i z_j\bar z_x^2 .
$$
约定 $K(x,\cdot)=0$。由[单点横向核](../../embedding/association/port-sine.md#删去其余出口的充分条件)，$K$ 是原图真空下不经过 $x$ 的普通桥质量，且 $\sum_b T_{xb}K(b,y)=G(x,y)$ 于 $y\ne x$ 成立。由[双份终点 (3)](../../lee/partner.md#两次独立配对)和[同汇点界](../../embedding/association/port-sine.md#一个半正定且逐项非负的差)，
$$
        G_{ij}-G_{ix}G_{xj}\ \le\ K(i,j)\
               \le\ G_{ij}-\frac{(G_{ix}G_{xj})^2}{G_{ij}} .       \tag{3}
$$
右式因 $G_{ij}\mathbb E z_i z_j\bar z_x^2\ge G_{ix}^2G_{jx}^2$，零分母取零。也有 $G_{ij}\ge G_{ix}G_{xj}$，见[单点比较](site.md#两个局部比较)。

取任意 $b\ne x$，不要求 $b$ 与 $x$ 相邻。令 $S_b=\sum_{j\ne x}T_{bj}\delta^{(j)}$。有
$$
 \boxed{\begin{aligned}
    G(S_b,g)-G(S_b,x)G(x,g)&\le (1+m_b)K(b,g)  &&(g\ge0),\\
    (1+m_b)K(b,v)&\le 2G(S_b,v)-G(S_b,x)G(x,v)
          &&(v\ge0,\ v_b=0).
 \end{aligned}}                                                      \tag{4}
$$

### 先从对端读到 $b$

只将 $b$ 的平方半径取为 $q\in(0,1]$，每条邻边和外腿都带 $\sqrt q$。记配分为 $Z(q)$，核为 $G^q,K^q$。则
$$
                K^q(b,y)/q\ \text{随 }q\text{ 不增}.                 \tag{5}
$$
当 $y=b$ 时，这个比为 $1-\mathbb E_q e^{2\mathrm i(\theta_b-\theta_x)}$，由 Ginibre 即得。$y=x$ 时为零。否则在[普通桥首达](../../large-charge/firstsurface.md#证明与精确余项)中从 $y$ 起步，限定不经过 $x$，读到第一次到达 $b$，不读该次停留。给定前缀，$b,x$ 均未削弱。到达步及此前的步权和时间微元与 $q$ 无关，若端点半径计在步权里，入步的 $\sqrt q$ 与续路起点的因子相消。剩下的 $q$ 依赖正是
$$
        \frac{Z^p(q)}{Z(q)}\ \frac{K^{p,q}(b,b)}q,
$$
其中 $p$ 是前缀造成的半径削弱。第一比值随 $q$ 不增，因对数导数只含 $b$ 的入射边，削弱其余点使每个点积读数与边端半径均不增。第二比值用 $y=b$ 的结论。积分即得 (5)。

反过来从 $b$ 读第一份停留。按[端点公式 (2)](../../non-gaussianity/fock/mass.md#端点公式)，避开 $x$ 只需去掉走到 $x$ 的步，并对余路保留同一限制，
$$
   \partial_q[Z(q)K^q(b,y)]
       = Z(q)\left[\mathbf1_{y=b}+\sum_{j\ne x}T_{bj}K^q(j,y)\right].
                                                                    \tag{6}
$$
两端都是 $b$ 时也保留当场停止。取 $q=1$，用 (5) 及 $(\log Z)'(1)=m_b$，得
$$
            \sum_{j\ne x}T_{bj}K(j,y)\le(1+m_b)K(b,y).
$$
结合 (3) 左侧即得 (4) 第一行。

### $b$ 的削弱对其它二点的影响

对 $i,j\ne b$，有
$$
                  qG_{ij}\le G^q_{ij}\le G_{ij}.                    \tag{7}
$$
上界为 Ginibre。下界从 $i$ 按普通桥读到 $b$ 或终止。完全不碰 $b$ 的部分只随 $q$ 减小而增，因为只有前述配分比变化。读到 $b$ 时前缀的配分比也不减，剩余因子是削弱图上的 $G^{p,q}(b,j)$，带起点的 $\sqrt q$。由[端点径向上界 (1)](../../non-gaussianity/fock/mass.md#端点的径向导数)，该因子至少是 $q$ 乘 $G^{p,1}(b,j)$。加回全部前缀证明 (7)。

### 保留第二层的磁化

取 $y\ne b$。若 $G(S_b,y)=0$，由 (6)、(3) 及 Ginibre 有 $K(b,y)=0$，(4) 成立。否则令
$$
        z=\frac{G(S_b,x)G(x,y)}{G(S_b,y)}\in[0,1].
$$
由 (3)、(7)，对每个 $j\ne b,x$，
$$
   K^q(j,y)\le G_{jy}-q^4\,\frac{(G_{jx}G_{xy})^2}{G_{jy}}.
$$
按 $T_{bj}$ 求和用 Cauchy，再对 (6) 从零积分到一，得
$$
          K(b,y)\le G(S_b,y)
              \int_0^1 \frac{Z(q)}{Z(1)}(1-q^4 z^2)\,dq.           \tag{8}
$$
由[单点首步的指数界](site.md#两个局部比较)，$Z(q)/Z(1)\le e^{-m_b(1-q)}$。对 $m\ge0$ 有
$$
  (1+m)\int_0^1 e^{-m(1-q)}\,dq\le\tfrac32,\qquad
  (1+m)\int_0^1 e^{-m(1-q)}(1-q^4)\,dq\le1 .
$$
第一式可用[回返中的单变量界](return.md#两次局部比较)。第二式同乘 $e^m$，比较指数型级数。左侧常数项为 $4/5$，从 $n=1$ 起 $m^n/n!$ 的系数为
$$
           \frac4{(n+1)(n+5)}+\frac4{n+4}.
$$
该列递减，首两项为 $17/15,6/7$，故右侧减左侧至少为 $1/5-2m/15+m^2/14>0$。按 $1-z^2,z^2$ 混合这两个界，得
$$
        (1+m)\int_0^1 e^{-m(1-q)}(1-q^4 z^2)\,dq
            \le\tfrac32-\tfrac12 z^2\le 2-z .
$$
代回 (8)，得到 (4) 第二行。

## 消去起点

将 (4) 按 $T_{xb}/(1+m_b)$ 求和，记 $w_0=P\delta^{(x)}$。由固定 $x$ 后的整体旋转，
$$
 \begin{aligned}
         G(w_0,g)-G(w_0,x)G(x,g)&\le G(x,g),\\
          G(x,v)&\le 2G(w_0,v)-G(w_0,x)G(x,v).
 \end{aligned}
$$
第一行对 $g$ 在 $x$ 的质量仍成立，第二行只需 $v$ 支撑离 $x$ 至少两步。这正是 (1)。

通过 (5) 得到的上界对 $K$ 只排除了一个点。排除任意集合以后，起点处的零步及回返总质量没有在本页获得同样的径向单调性。因此仍不能在一般实心盒上不损常数地重复本页的消元。
