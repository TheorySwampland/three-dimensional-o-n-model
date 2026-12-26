# 固定单轴后的两份配对图与颜色费用

**研究推导，待复核。** 在[单轴增压](color.md#一维与二维块) $b_t(x)$ 中固定整份绝对值表 $x$。以下把圆周的[两流倍乘](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)换成单色图的准确余项。取两份独立的零偏移 Ising 偶图，各份在每点独立均匀配对。两份称为正、负两色，合并每条边的副本，独立均匀打乱编号，保留配对，遗忘颜色。未分色配对图的律记作 $\pi$。圈的任一预定方向上的时间位移为 $w_\ell$。

## 固定配对后的颜色

图 $P$ 的点 $i$ 有 $2d_i$ 条半边，圈 $\ell$ 在该点有 $k_{i\ell}$ 次到访。给圈选颜色 $c_\ell\in\{+1,-1\}$，置 $m_i(c)=\sum_{\ell:c_\ell=1} k_{i\ell}$。给定 $P$ 的颜色律 $\kappa_P$ 满足
$$
     \kappa_P(c)\ \propto\
       W_P(c)=\prod_i
       \frac{1}{(2m_i(c)-1)!!\,[2(d_i-m_i(c))-1]!!},
           \qquad (-1)!!=1 .                                      \tag{1}
$$
确实固定各边副本总数后，正负两色原有的阶乘由编号的均匀混合消去。剩下的均匀配对概率即 (1)。给定配对后两色的偶度条件自动满足。

记
$$
  U_t(P)=\prod_\ell\cosh(tw_\ell),\qquad
  B_{s,t}(P)=\mathbb E_{\kappa_P}
             \prod_\ell\big[1+c_\ell\tanh(sw_\ell)\tanh(tw_\ell)\big].
$$
用两份图分别加 $s+t$ 和 $s-t$，由双曲余弦的加法公式得
$$
  \pi U_t=e^{2b_t(x)},\qquad
  \pi(U_s U_t B_{s,t})=e^{b_{s+t}(x)+b_{s-t}(x)} .                 \tag{2}
$$
令 $d\pi_t=e^{-2b_t(x)}U_t d\pi$、$d\eta_t=e^{-b_{2t}(x)}U_t^2 B_{t,t}d\pi$。于是
$$
 \boxed{\quad
    b_{2t}(x)-4b_t(x)
       = D(\pi_t\Vert\pi)+D(\pi_t\Vert\eta_t)
                                +\mathbb E_{\pi_t}\log B_{t,t} .
      \quad}                                                       \tag{3}
$$
只需相加两份对数密度比即可。固定有限图时各项可积，由总边副本数有任意阶指数矩和 $|\log(1-\tanh^2 z)|\le 2|z|$。这里 $\pi_t$ 也能由两份分别加偏移 $t$ 的 Ising 配对图独立生成，再删去颜色。$\eta_t$ 则从一份偏移 $2t$、一份零偏移生成。

## 只给部分绕圈换色

将 $P$ 的圈当作顶点，两圈经过同一格点时连边。各连通分量的颜色律相互独立，在每个分量中可以同时反号。设 $\mathcal W$ 是非零绕圈的集合。对每个含有绕圈的连通分量，在其绕圈中选一条留下，记所有未留下的绕圈为 $\mathcal S$。则
$$
 \begin{aligned}
   -\log B_{t,t}(P)
   &\le -\log\kappa_P\{c_\ell=+1\text{ 对所有 }\ell\in\mathcal W\}\\
   &\le |\mathcal W|\log 2
       +\sum_{\ell\in\mathcal S}\sum_{i:d_i>0}
                                  k_{i\ell}\log(2d_i-1).
 \end{aligned}                                                      \tag{4}
$$
事实上先限制每条留下的圈都是正色，按分量各付概率 $1/2$。再把 $\mathcal S$ 中的负色改成正色，每份像至多有 $2^{|\mathcal S|}$ 份原像。某点的正色次数从 $m$ 增为 $m+1$ 时，(1) 中权重之比为 $(2(d_i-m)-1)/(2m+1)\ge 1/(2d_i-1)$。逐点相乘得 (4)。实际可以在每个分量留下该加权长度最大的绕圈。只含最多一个绕圈的分量对 $B_{t,t}$ 的因子恒为一，连 $\log 2$ 费用也可以删去。

有别于均匀独立的公平圈色，(1) 可能使 $B_{t,t}<1$。例如两条简单绕圈仅共用一个点，标号和配对已经给定。该点同色的权是异色的 $1/3$，由此 $\mathbb E_{\kappa_P} c_1c_2=-1/2$，若两圈的时间位移均为 $T$，则 $B_{t,t}=1-\tfrac12\tanh^4(tT)$。若两条简单绕圈共用 $j$ 个点，仍只有这两条圈，则
$$
       B_{t,t}=1-\frac{3^j-1}{3^j+1}\tanh^4(tT).
$$
这说明逐图只控制绕圈条数不足以估计负项。固定一条时间周期直线上的两份边副本，在每点各自接续为两条简单绕圈，即可取 $j=T$。

## 加权累计

回到[一根有利实轴](spare.md)的 $\lambda_*^t$、$K=2^k$、$u=Kt$ 与末轴绝对值 $x$。对每份 $x$ 及每个偏移 $s$，令
$$
         R_s(x)= -\mathbb E_{\pi_s}\log B_{s,s}
                    -D(\pi_s\Vert\pi)-D(\pi_s\Vert\eta_s) .
$$
(3) 逐次相加给出
$$
  \frac{1}{nK^2}\mathbb E_{\lambda_*^t} b_u(x)
     = g_n(t)+\frac1nD(\lambda_*^t\Vert\mu)
       -\frac1{4n}\sum_{j=0}^{k-1}4^{-j}
                        \mathbb E_{\lambda_*^t} R_{2^j t}(x)
       +O_\beta(1/T) .                                             \tag{5}
$$
这里用 $0\le c_t(x)-b_t(x)\le C_\beta n/T$。两份相对熵来自给定 $x$ 后重取样的配对图，另外保留的 $D(\lambda_*^t\Vert\mu)$ 是真实单轴表的相对熵，三者不可直接混同。(4) 中的绕圈条数在固定 $t,k$ 后送时间周期趋于无穷只付接缝费用。尚缺的是将 (5) 中剩下的颜色费用与这三项相对熵比较，特别要控制处于同一连通分量中的多个绕圈。
