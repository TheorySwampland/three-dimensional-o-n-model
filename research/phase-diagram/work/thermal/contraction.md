# 三分量树记录下点时间的一致收缩

采用[固定的树记录](forest.md)。本页取 $N=3$，有限简单图，度数至多六，每条边强 $0<J_e\le19/25$，各场 $0<h_i\le1$。这里 $J_e$ 已含逆温度。允许任意活动点集、闭圈重数和有向树，只要求该记录可能出现。以下为研究推导，待复核，其中一个单变量界用[有限整数核算](variance.py)。

## 结论

固定 $\mathcal F=(z,C,S,\mathcal T)$，取两张边表 $J,J'$，记 $d_e=|\log(J'_e/J_e)|$，$d(i,e)$ 为 $i$ 至两端点的较短图距离。令 $\kappa=999/1000$。则有一个耦合，使几乎必然在全部 $i\in S$ 同时成立
$$
 \boxed{\qquad
     |\log(t'_i/t_i)|\le
       C\sum_{r=0}^{\infty}\kappa^r
                    \max_{e:\,d(i,e)\le r}d_e .
      \qquad}                                                       \tag{1}
$$
空集最大值取零。$J'\ge J$ 时还能保持 $t'_i\ge t_i$。特别记 $\widehat m_i=\mathbb E[t_i\mid\mathcal F]$，对所有整数 $R\ge0$，
$$
       0\le\sum_{e:\,d(i,e)\ge R}
                     \partial_{\log J_e}\widehat m_i
                      \le C'\kappa^R\widehat m_i.
                                                                     \tag{2}
$$
在齐次周期立方格上结合[固定记录正响应 (2)](forest.md#结论)，当前范围内有
$$
         c M_i\le
          \mathbb E\left[\partial_{\log\beta}
                        \widehat m_i\big|_{\mathcal F\text{ 固定}}\right]
                \le C'M_i ,
$$
其中 $c>0$ 还要求 $\beta$ 有正下界。又以 $d=\max_e d_e$，在上述耦合中对每个实点表 $f$，用[余圈给定后的能量 (3)](laguerre.md#结论)有
$$
              e^{-C''d}D_\omega(f)\le D'_{\omega'}(f)
                                            \le e^{C''d} D_\omega(f).
                                                                     \tag{3}
$$
实际上 (1) 控制 (1) 两侧点时间的所有相对变化，所以[边重数的导数界 (5)](laguerre.md#固定记录的微分)可以沿对数线段直接积分。收缩发生在给定记录后整个连续变量系统上，尚未推广到离散记录本身。

## 一点条件密度

给定 $i$ 以外全部点时间，记 $s=s_i$ 为该点的闭圈入度，$B=s+1$，$x=t_i$，$v=2h_i+\sum_{j\sim i}2J_{ij} t_j\le 11.12$。按[条件密度 (3)](forest.md#树的根与相互作用)，$x\in[0,1]$ 的条件密度正比于
$$
             x^a(1-x)^B e^{v x}
                 \prod_{e=ij}\prod_{\ell=1}^{u_e}(1+w_{e\ell}x).
                                                                     \tag{4}
$$
这里 $a$ 为非负整数。具体地，$u_e,v_e$ 用[余圈记号](laguerre.md#点时间与余圈)。若树边读 $l_e^*$，则 $\lambda F'_e(\lambda)$ 的多项式部分为 $\lambda u_e! L_{u_e}^{(v_e+1)}(-\lambda)$，这是将 Laguerre 系数相加。其它边用 $u_e! L_{u_e}^{(v_e)}(-\lambda)$。前一种情形先把一个 $x$ 并入幂次。于是 $w_{e\ell}=2 J_{ij}t_j/\xi_{e\ell}$，$\xi_{e\ell}$ 为相应 Laguerre 多项式的正根。即使邻点时间趋零，删去在该条件中与 $x$ 无关的因子后，(4) 仍给出连续的核。

写 $p$ 为 (4) 的归一密度，$\mu$ 为其均值。以下固定任一内部的分位数水平，$x$ 取相应分位点。将 $t_j$ 改变时，有
$$
 \begin{aligned}
   \partial_{t_j}x
       &=\frac1{p(x)}
             \int_0^x dy\int_x^1 dz\,p(y)p(z)
                               [D_j(z)-D_j(y)],\\
   D_j(z)&=2J_{ij}z\left(1+
          \sum_{\ell}\frac1{\xi_{e\ell}+2J_{ij}t_j z}\right),
                  \qquad \partial_{\log J_{ij}}x=t_j\partial_{t_j}x .
 \end{aligned}                                                       \tag{5}
$$
这是分布函数的隐式求导，考虑一条边时 $J_{ij}$ 只和 $t_j$ 一起出现。定义
$$
      I(x)=\sum_{j\sim i}\partial_{t_j} x,\qquad
      P(x)=\frac1{p(x)}\int_0^x(\mu-y)p(y)\,dy .
$$
$P$ 也可将 (5) 的差换成 $z-y$ 得到。我们证明
$$
          \boxed{\quad 0\le I(x)\le\kappa,\qquad I(x)\le C x .\quad}   \tag{6}
$$
各项导数在 (5) 单独非负。

## 从根得到的损失

置 $c=38/25$，
$$
              H(x)=\sum_{e,\ell}\frac{w_{e\ell}x}{1+w_{e\ell}x}.
$$
用到
$$
       I(x)\le\left[c(B+5)-\frac{H(x)^2}{12 x}\right]P(x),\qquad
                H(x)\le\sqrt{9.12 B x}.                             \tag{7}
$$
说明第一项中要保留的减数。对 $g(y)=L_u^{(b)}(-y)$ 记 $r=g'/g$，$b\ge0$。有
$$
           u-r(y)\ge y r(y)^2/2,\qquad y r(y)\le\sqrt{u y}.
$$
第二式按幂级数抽次数 $J$，相邻系数给 $\mathbb E J=yr(y)$、$\mathbb E[J(J+b)]=y(u-\mathbb E J)$ 即得。首式在 $u=0$ 显然。$u\ge1$ 时，$r(y)=\sum_\ell(\xi_\ell+y)^{-1}$，$-r'/r^2$ 由 Cauchy 随 $y$ 不增。首三项系数给它在零处等于 $(u+b+1)/(u(b+2))\le1/2+1/(2u)$。用 $r\le u$ 和 $yg''+(b+1+y)g'-ug=0$，故
$$
              u-r\ge y(r+r'+r^2)\ge y r^2/2 .
$$

在 (5) 的积分域内，
$$
    \frac{D_j(z)-D_j(y)}{z-y}
      =2J_{ij}\left[1+\sum_\ell
          \frac{\xi_{e\ell}}
            {(\xi_{e\ell}+2J_{ij}t_j z)(\xi_{e\ell}+2J_{ij}t_j y)}\right]
      \le 2J_{ij}[1+r_e(2J_{ij}t_j x)].
$$
这里 $r_e$ 指相应多项式的 $r$。用 $\sum u_e\le s$ 得到粗上界 $c(B+5)$。刚证明的首式还要从粗界减去至少
$$
       \tfrac x2\sum_j(2J_{ij})^2 t_j r_e(2J_{ij}t_j x)^2
                        \ \ge\ H(x)^2/(12x).
$$
对 $H(x)$ 的界直接用第二式及 Cauchy，证明 (7)。

## 分位点的三个上界

首先
$$
             P(x)\le\frac{x\mu}{a+1},\qquad B\mu<12(a+1).
                                                                     \tag{8}
$$
写 $p=x^a q$，$q$ 对数凹。把 $P-x\mu/(a+1)$ 乘 $p$ 再求导，得到 $xp[-1-\mu(\log q)'/(a+1)]$。方括号不降，原函数在两端为零，故首式成立。对 $xp$ 积分全导数，用 Jensen 及 (7) 得
$$
      \frac{B\mu}{1-\mu}\le a+1+11.12\,\mu+\sqrt{9.12 B\mu}.
$$
若 $y=B\mu/(a+1)\ge12$，则 $B>y$ 且
$y/(1-y/B)\le1+11.12 y/B+\sqrt{9.12 y}$，在 $y=12$ 已矛盾，左侧再除以 $y$ 递增，右侧除后递减。于是 (6) 的相对界已得。

其次令
$$
   T(B)=\sup_{n\ge0}\frac{1}{(n+B+2)Y_n},\qquad
       Y_n=\frac{n+2}{n+1}(n+2)^{1/(n+1)} .
$$
则
$$
                P(x)\le T(B),\qquad P(x)\le\frac{1-x}{B+1}.          \tag{9}
$$
事实上 $q_0=p/(1-x)^B$ 对数凹，且有非负系数幂级数。在 $y\le x\le z$ 令 $s'=y+z-x\in[0,1]$，有 $q_0(y)q_0(z)\le q_0(x)q_0(s')$。故在 $P$ 的双重积分中固定 $s'$，对 $y$ 从 $(x+s'-1)_+$ 积到 $\min(x,s')$，用 $\partial_y[(1-y)(1-z)]=z-y$。得到
$$
  P(x)\le\int_0^1 p(s')\,
            \frac{(1-x)(1-s')-
              (1-x-s')_+^{B+1}/[(1-x)^B(1-s')^B]}{B+1}\,ds'.
$$
丢掉减数得第二项。将 $q_0(s')$ 展成非负级数，按 $p$ 积分是按各个归一的 $s'^n(1-s')^B$ 混合积分。每个 $n$ 给出
$$
      \frac{1-x-(1-x)^{n+2}}{n+B+2}
              \le\frac1{(n+B+2)Y_n}.
$$
这就证明 (9)。

最后，若 $-(\log p)''\ge\lambda>0$，则 $P(x)\le1/\lambda$。在内部最大点用 $P'=\mu-x-(\log p)'P$ 再求导即得，$P$ 在两端趋零。因此
$$
                  P(x)\le(a^{1/3}+B^{1/3})^{-3}.                   \tag{10}
$$

## 合并为严格收缩

以下两条数值界用于 (9)，
$$
     \left[c(B+5)-B^2/768\right]T(B)<\kappa\quad(B\ge1),\qquad
       c(B+5)T(B)<\kappa\quad(1\le B\le49).
                                                                     \tag{11}
$$
第一条按 $n$ 固定，将关于 $B$ 的凹二次式在 $B\ge0$ 取最大，只需
$$
          192(c-\kappa Y_n)_+^2+5c<\kappa Y_n(n+2).
$$
第二条只须 $B=49$，因为 $c>\kappa Y_n$ 时该端最差，其余可用首个条件在 $B=0$ 处的界。$n\ge80$ 用 $Y_n\ge1$ 直接足够。$0\le n<80$ 在[有理数程序](variance.py)中以整数幂夹逼 $(n+2)^{1/(n+1)}$，使用下界检验。在本页目录执行

    uv run --no-project python variance.py

输出 $80$，即逐个通过两个严格不等式的次数数目。

反设 $I(x)\ge\kappa$。由 (7)、(9)、(11) 必有 $B\ge50$ 且
$$
        H(x)< B\sqrt x/8 .
$$
又 (7)、(8)、(9) 给 $0.049\le x\le0.41$。由 (10)，$50\le B\le200$ 时必须 $a=0$，在 $[50,100]$ 与 $[100,200]$ 分别用 $a\ge1$ 时的曲率下界即可。$B\ge200$ 时必须 $a/B<0.008$，否则分母至少为 $1.728 B$。因此
$$
           -(\log p)'(x)
              =\frac B{1-x}-v-\frac{a+H(x)}x
                 \ge B d(x),\qquad
         d(x)=\frac1{1-x}-0.2224-\frac1{8\sqrt x}.
$$
对 $B\ge200$ 用 $11.12/200+0.008/0.049<0.2224$。$d$ 在该区间递增且为正。用对数凹性在 $P$ 的右尾积分中取切线，
$$
    BP(x)=\frac{B}{p(x)}\int_x^1(y-\mu)p(y)\,dy
           \le x/d(x)+1/(B d(x)^2)<0.59 .
$$
最后一个严格界按端点 $0.049,0.06,0.10,0.20,0.41$ 划成四段，$d$ 在各段的下界分别用 $0.264,0.331,0.493,0.748$，分子用各段右端即可。于是 $I(x)\le c(1+5/50)\cdot0.59<\kappa$，矛盾。这完成 (6)。

## 在整张图上耦合

对两边表作同步的单点条件重抽，每次用同一个均匀分位数。由 (5)、(6)，若更新前各点绝对差为 $z_j$，则在 $i$ 更新后，
$$
        z_i'\le\kappa\max_{j\sim i}(z_j+d_{ij}),\qquad
        |\log t'_i-\log t_i|_{\rm 新}\le
                        C\max_{j\sim i}(z_j+d_{ij}) .
$$
这里 $d_{ij}$ 是边的对数增量，两条界均沿邻点时间的线性插值和边强的对数插值积分。若初始两侧相同，所有时刻有
$$
           z_i\le\kappa\sum_{r\ge0}\kappa^r
                              \max_{e:\,d(i,e)\le r}d_e,
$$
直接按每次更新归纳。对数界也随之成立，且有序参数下由 (5) 保持逐点次序。

固定有限图与记录，扫描全图的每一步核相对于相应的 Beta 基权上下界为正的有限常数，故边缘收敛到所需条件律。取耦合子列极限，有限图上 $S$ 内各点时间几乎必然严格为正，保持 (1)。最后只提高距 $i$ 至少 $R$ 的全部边同一对数增量，直接比较条件均值，取导数得到 (2)。
