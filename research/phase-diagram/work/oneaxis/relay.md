# 两份 Ising 配对图之间的反色匹配

**研究推导，待复核。** 取[单色两份配对图](double.md)的 $P,\kappa_P,\pi_t$，每个到访是某点一对已配成的半边。下面的匹配在**到访**之间进行。它给出 (1) 的颜色律的正表示，也能把四倍式中负项的一个上界改成两份图之间的绕数比较。

## 正展开

在一个有 $d=m+n$ 次到访的点，$m,n$ 是两色次数。令 $(a)_j$ 为上升阶乘。有
$$
   \frac{(2d-1)!!}{(2m-1)!!(2n-1)!!}
      =\frac{(1/2)_{m+n}}{(1/2)_m(1/2)_n}
      =\sum_{k=0}^{\min(m,n)}
                  \binom mk\binom nk\frac{k!}{(1/2)_k}.             \tag{1}
$$
例如将 $(a+n)_m$ 关于 $n$ 作 Newton 展开。逐次前向差分给第 $k$ 个差分在零点为 $m(m-1)\cdots(m-k+1)(a+k)_{m-k}$，代 $a=1/2$ 后除以 $(a)_m$ 即得。

因此给定圈与颜色后，在各点独立挑一个部分匹配，匹配的每一对到访必须异色。每个有 $k$ 对的具体匹配在该点给权 $1/(1/2)_k$，以 (1) 归一。反过来，给定圈和这些匹配，把圈当作顶点，把每个被匹配的到访对当作一条连边。所得多重图必为二部图，其每个连通分量有两种二染色，独立公平选择。这是因为 (1) 与[原颜色权 (1)](double.md#固定配对后的颜色)相消，给定匹配后只留下异色约束。两份都加同一偏移 $t$ 时，额外权重 $U_t(P)$ 不依赖颜色，此结论不变。给定两色配对图，在有 $m,n\ge1$ 的点任取一对指定的异色到访，它们互相匹配的概率为
$$
                       \frac{1}{m+n-1/2}.
$$
固定这一对后，余下匹配数用 (1) 的 $a=3/2$ 版本，除以 $1/2$ 再除以原归一因子，便得此式。

还有一种忘却次序。在原始零偏移双图上，将未匹配到访保留为二腿组，将每一对已匹配的到访合为四腿组，遗忘四腿内的配对。给定分组后，标号边副本的两色分配在下列约束下均匀。
* 每个二腿组同色。
* 每个四腿组两正两负。

确实每个合格的边着色唯一确定被忘掉的配对。分组后某点有 $k$ 个四腿组时，留下的权恰为 $[(2d-1)!!(1/2)_k]^{-1}$，其中 $d$ 是原到访数。两份都加 $t$ 时须再乘由此恢复的配对图的 $U_t$，此时给定二腿与四腿分组的边着色一般不均匀。

## 连通分量内的两种绕数

用 $\widehat\pi_t$ 表示在 $\pi_t$ 下补入上述匹配及着色后的律。等价地，在两份独立的 $t$ 偏移图上按 (1) 独立挑各点匹配。对匹配连通分量 $C$，记
$$
      W_C^\pm=\sum_{\ell\in C:c_\ell=\pm1}|w_\ell|,
          \qquad \Delta=\sum_C|W_C^+-W_C^-| .
$$
这里两项交换不影响 $\Delta$。设 $M$ 为含非零绕圈的分量个数，$L$ 为全部非零绕圈条数。对 $0<t\le s\le1$，
$$
 \boxed{\quad
   b_s(x)\ge 2b_t(x)+(s/2-t)
                 \mathbb E_{\widehat\pi_t}\sum_\ell |w_\ell|
        +\frac s2 \mathbb E_{\widehat\pi_t}\Delta
        -(\log2)\mathbb E_{\widehat\pi_t}(M+L).
   \quad}                                                          \tag{2}
$$

为证 (2)，先在零偏移双图上只在正色用偏移 $s$，并给定 $P$ 和匹配。每个分量的条件因子为
$$
  \frac12\left(\prod_{\ell\in C:c_\ell=1}\cosh(sw_\ell)
              +\prod_{\ell\in C:c_\ell=-1}\cosh(sw_\ell)\right).
$$
对有绕圈的分量保留 $W_C^\pm$ 中较大的一侧，使用 $\log\cosh y\ge |y|-\log2$。故所有分量的对数因子之和至少为 $s\sum_\ell |w_\ell|/2+s\Delta/2-(M+L)\log2$。用 $\widehat\pi_t$ 在零偏移合图上作熵变分，由
$$
   D(\widehat\pi_t\Vert\widehat\pi_0)
      =\mathbb E_{\pi_t}\log U_t-2b_t(x)
      \le t\mathbb E_{\pi_t}\sum_\ell |w_\ell|-2b_t(x)
$$
得到 (2)。有限图内无需选择无穷体积极限或假设匹配无巨分量。由[副本总数的指数矩](color.md#逐色定向)，最后一项一致为 $O_\beta(V/T)$。

取 $s=2t$。由于 $t\mathbb E_{\pi_t}\sum_\ell |w_\ell|\ge2 b_t(x)$，又有
$$
     4b_t(x)-b_{2t}(x)
          \le 2t\,\mathbb E_{\widehat\pi_t}
                     \sum_C\min(W_C^+,W_C^-)+C_\beta V/T .          \tag{3}
$$
这只给两色都带绕数且通过匹配相连的分量计费。中间可以经过零绕圈。若能直接下界 $t\mathbb E_{\widehat\pi_t}\Delta$，在 (2) 中保留这一项可能优于 (3)。该量并不等于两份图的总绕数之差的绝对值，因为可以在各个匹配分量分别反号。

## 总绕数的条件方差

令 $J=\sum_\ell c_\ell |w_\ell|$。给定 $P$ 和匹配时，独立公平着色给
$$
       \mathbb E_{\widehat\pi_t}J^2
                =\mathbb E_{\widehat\pi_t}\sum_C(W_C^+-W_C^-)^2
                =2\operatorname{Var}_{x,t}
                                 \left(\sum_\ell |w_\ell|\right),
$$
最后一个方差在单份偏移图上计算。这个恒等式控制平方和，未给 (2) 所需的绝对值之和下界。

### 一次均值在长周期的局限

事实上在任意固定 $0<a<b<1$，一致于给定的 $x$，有
$$
             \frac1V\int_a^b
                    \mathbb E_{\widehat\pi_t}\Delta\,dt
                                  \le C_{a,b,\beta}/T .              \tag{4}
$$
由于各 $W_C^+-W_C^-$ 为 $T$ 的整数倍，上述平方和控制 $\Delta$ 乘 $T$。在单图律下，记
$$
   Q_t=\sum_\ell |w_\ell|\tanh(t|w_\ell|),\quad
   W=\sum_\ell |w_\ell|,\quad U=\text{全部边副本数}.
$$
两次求导给 $b_t''=\operatorname{Var}Q_t+\mathbb E\sum_\ell w_\ell^2\operatorname{sech}^2(tw_\ell)$，$b_t'=\mathbb E Q_t\le C_\beta V$。为免直接估计 $(W-Q_t)^2$ 带来 $V^2$，可以改在每个分量使用
$$
     Q_{t,C}^{\pm}=
       \sum_{\ell\in C:c_\ell=\pm1}|w_\ell|\tanh(t|w_\ell|).
$$
对这一读数同样有平方和恒等式。若 $d=|W_C^+-W_C^-|>0$，则 $d\ge T$。若 $|Q_{t,C}^+-Q_{t,C}^-|\ge d/2$，其平方乘 $4/T$ 即控制 $d$。其余分量以两色 $W_C^\pm-Q_{t,C}^\pm$ 之和的两倍为界。故
$$
     \mathbb E_{\widehat\pi_t}\Delta
           \le 8 b_t''/T+8e^{-2aT}\mathbb E_{x,t} U .
$$
对 $t$ 积分即得 (4)。因而仅用 (2) 中的平均不平衡量，无法在固定正偏移区间长周期极限下普遍得到体积阶的四倍改进。

### 保留指数矩

在 $0\le h\le t$、$t+h\le1$ 下，有一致于 $x$ 的
$$
 \boxed{\quad
     b_{t+h}+b_{t-h}-2b_t
       =\log\mathbb E_{\widehat\pi_t}
                    \prod_C \cosh\big(h(W_C^+-W_C^-)\big)
                                      +O_\beta(V/T).
      \quad}                                                       \tag{5}
$$
将右侧每个 $\cosh$ 用分量的公平反号展开，则乘积的均值恰是 $\mathbb E_{\widehat\pi_t} e^{hJ}$。另一方面，改用偏移 $t+h,t-h$ 时每圈的乘数为 $\cosh((t+c_\ell h)w_\ell)/\cosh(tw_\ell)$。非零绕圈上的乘数与 $e^{hc_\ell |w_\ell|}$ 的比在 $[1/2,2]$ 中，零绕圈上为一。与[全色比较](color.md#逐色定向)同样，在两种倾斜下总副本数的指数矩对数均为 $O_\beta(V)$，故对数误差为 $O_\beta(V/T)$。在 (5) 中取 $h=t$，达到单图四倍式所需的正是该对数矩母函数不小于 $2b_t$ 至接缝误差。一次均值趋小与此并不矛盾。
