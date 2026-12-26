# 普通半度数平方型的方向尾界

研究推导，待复核。采用[次数时间式](clock.md)的三维齐次偶周期图和真实半径律，不加预荷。$m$ 为被动块普通半度数，$n=m+K$ 还计入自环，$C^0(n,t)=\operatorname{Cov}(m\mid n)$。给定 $n$ 后，$m$ 和 $a$ 条件独立。辐角维数 $d=N-2$ 可为任意固定正整数。

## 确定方向的指数尾

给定非零确定实表 $v$，写 $k=|\operatorname{supp}v|$，$l=\log(2+k)$，令
$$
             Z_v=v^\mathsf T(m-\mathbb E[m\mid a]).
$$
存在统一正常数 $c,C$，对 $|\theta|\,l^2\|v\|_\infty\le c$ 有
$$
       \boxed{\qquad
          \log\mathbb E e^{\theta Z_v}
                             \le C\theta^2 l^4 |v|^2 .
                 \qquad}                                            \tag{1}
$$
于是对所有 $q\ge1$ 有
$$
       \boxed{\qquad
           \Pr\!\left\{v^\mathsf T C^0(n,t)v
                       > C l^4 (q|v|^2+q^2\|v\|_\infty^2)\right\}
                                \le 2e^{-q}.
             \qquad}                                                \tag{2}
$$
这里 $t>0$ 可任意大。

在 (1) 中用 Bernstein 尾积分得
$\|Z_v\|_{2q}\le C l^2(\sqrt q\,|v|+q\|v\|_\infty)$。又
$$
      v^\mathsf T C^0(n,t)v
          =\operatorname{Var}(Z_v\mid n,a)
          \le\mathbb E[Z_v^2\mid n,a].
$$
用条件 Jensen 及 Markov 即得 (2)。

## 大半径部分的真实计数

在给定 $a$ 后另抽活动普通半度数 $p$，它与被动表条件独立。给定 $p,m$ 后各点 $a_i$ 独立，服从 $\operatorname{Beta}(\alpha_i,\gamma_i)$，其中 $\alpha_i=1+p_i,\ \gamma_i=d/2+m_i$。用 $z_i=\log(a_i/b_i)$，$b_i=1-a_i$。记
$$
                 L_i=b_i\alpha_i-a_i\gamma_i .
$$
这是条件密度的对数导数。对任何确定有界函数 $g$，置 $Y=\sum v_i g(z_i)L_i$。若 $g$ 一阶导有界，$B=\|g\|_\infty+\|g'\|_\infty$，则
$$
 \log\mathbb E\exp\{\theta(Y-\mathbb E[Y\mid p,m])\}
               \le C\theta^2 B^2 |v|^2
               \qquad (|\theta| B\|v\|_\infty\le c).
$$
为之后的条件化，直接证明下列更适用的形式。令
$$
               Y_0=\sum_i v_i(g(z_i)L_i+g'(z_i)).
$$
给定 $p,m$，每个括号均值为零。对 $\operatorname{Beta}(\alpha,\gamma)$ 的单点，$L=\alpha-(\alpha+\gamma)a$，有
$$
        \mathbb E[e^{sL}\mid p,m]\le
                              e^{s^2(\alpha+\gamma)/8}.
$$
确实在 $z$ 坐标中对数密度二阶导数下界是 $-(\alpha+\gamma)/4$。将密度平移 $s$ 后用 Taylor 下界再积分，便得此式。于是 $g L$ 及 $gL+g'$ 在减去均值后都有次高斯参数 $C B^2(\alpha+\gamma)$。可由上式先取绝对值尾，再对中心化变量与其独立副本之差展开偶次矩级数。条件独立后只需估计
$$
           \mathbb E\exp\!\left(
                 C\theta^2 B^2 \sum_i v_i^2(\alpha_i+\gamma_i)
                            \right).
$$
将每个半度数参数 $c_i=C\theta^2 B^2 v_i^2$ 代回原配分，普通键和场腿分别多乘 $e^{(c_i+c_j)/2}$ 和 $e^{c_i/2}$。参数受限时，真实作用之差至多 $C'\sum_i c_i$。所以 $Y_0$ 及上述条件中心化的 $Y$ 都有要求的指数界。Lipschitz 的 $g$ 可在有界导数下平滑逼近。

现在取 $Y_0$ 给定 $a,m$ 的条件均值，再减去它给定 $a$ 的条件均值。$p$ 的贡献和 $g'$ 的贡献都消失，所得是
$$
                 -\sum_i v_i g(z_i)a_i(m_i-\mathbb E[m_i\mid a]).
$$
用 Jensen 和 Cauchy，对这个差仍有同型指数界。取[端点正交多项式](clock.md#固定方向的普通次数方差)的
$g(z)=(1-e_r(a))/a$，其中 $r=\lceil C_0 l\rceil$，得到 $B\le C l^2$。

## 余下的单点权

记 $w_i=v_i e_r(a_i)$。在给定 $a$ 后，
$\mathbb E[\exp(\theta w\cdot m)\mid a]$ 是把被动块平方长度改成 $b_i e^{\theta w_i}$ 后的角配分比。允许半径超过一，这是固定半径角图的参数代换。以 $T_i$ 表示[被动角配分的局部实读数](clock.md#固定方向的普通次数方差)，即
$$
       T_i=\tfrac12(f Z_i+\sum_{j\sim i}J_{ij}
                                   s_i^\perp\cdot s_j^\perp).
$$
固定各点角度后，真实作用的改变量为
$\theta\sum_i w_iT_i+O(\theta^2 |v|^2)$，只用 $|\theta|\|v\|_\infty$ 有界。并且 $\mathbb E[m_i\mid a]=\mathbb E[T_i\mid a]$。对余下的中心化角读数用条件 Jensen 和 Cauchy，只需证明 $\sum_i w_i T_i$ 去掉无条件均值后的次高斯参数至多为 $C|v|^2$。

按奇偶类分别求和。给定另一类的所有自旋后，该类各项独立且每项的绝对值至多 $C|v_i|$。按[小半径余项](clock.md#固定方向的普通次数方差)的单点正交式，各条件均值绝对值之和至多
$$
               C e^{-c r\log(r+1)}\sqrt{k}\,|v|\le C'|v|.
$$
故条件中心化部分与余下均值的波动均有要求的界，再以 Cauchy 合并两类即可。最后合用 $1-e_r$ 和 $e_r$ 两部分证明 (1)。

## 有限个可选方向

给定 $D$ 个确定实表 $v_j$，$|v_j|\le1$，各表的支撑至多为 $k$，$\|v_j\|_\infty\le b$。看过总次数后再选其中任意一个，写为 $v_*$，则
$$
       \mathbb E[v_*^{\mathsf T} C^0(n,t) v_*]
                 \le C\log^4(2+k)
                    [\log(2+D)+b^2\log^2(2+D)] .
$$
这是对 (2) 取并再作尾积分。仍需把[逆向鞅](clock.md#两个平方恒等式)的差分向量逼近到足够小的一族方向，或直接控制未逼近部分的平方型。
