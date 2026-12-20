# Q1　用平均穿越条数取代全穿越条件

全在三维偶周期立方体。沿用[两层标签](cross.md)的 $A=L^2$、偶数 $2\le q\le A$、$Z_0,Z_1,W=Z_0\bar Z_1$、$s=(\mathbb E|W|^q)^{1/q}$。现在每层仍放 $q$ 个独立均匀的有编号标签，**所有标签都取同一实分量 $X$**。即把
$$
          \mathbb E[(\Re Z_0)^q(\Re Z_1)^q]
$$
按球面矩配对，归一化得正权概率 $\mathbb P_X$。闭环权为 $N$，标签路径权为一。记 $C$ 为两端位于不同层的标签路径条数，$K$ 为全部格边副本数。端点恰在同一层的路径仍允许经过另一层。

## 一　结论

若将全部 $2q$ 个标签均匀随机地两两配对，每个零层标签的另一端在一层的概率为 $q/(2q-1)$。以这个均匀配对的期望为基准，有
$$
  \boxed{\quad
    c_1\,\frac{q^2}{A s}\ \le\
       \Delta:=\frac{q^2}{2q-1}-\mathbb E_X C
        \ \le\ c_2\,\frac{q^2}{A s}.
     \quad}                                                          \tag{1}
$$
常数在正逆温紧区间上只依赖区间及 $N\ge3$。尤其 $q=L$ 时，有序点的期望只比均匀配对少有界条，且亏损为 $m_*^{-2}$ 阶。无磁化点少的条数趋于无穷。固定有序 $a$ 和 $b>a$，
$$
   \boxed{\quad
     m_*(b)=0\quad\Longleftrightarrow\quad
        \int_a^b-\operatorname{Cov}_X(C,K)\,\frac{d\beta}{\beta}
                                 \longrightarrow+\infty
             \qquad(q=L).
    \quad}                                                           \tag{2}
$$
这里不再出现全穿越的稀有条件。确实 $\partial_{\log\beta}\Delta=-\operatorname{Cov}_X(C,K)$，另用[层矩极限](cross.md#六极限) $s\to m_*^2$ 即可。若目标磁化率有限，(2) 的积分为 $L$ 阶。

## 二　精确的角度表示

令 $\theta=\arg W$，用 $d\mathbb P_*=|W|^q\,d\mathbb P/s^q$。以 $p_r$ 记**均匀随机配对**恰有 $r$ 条异层路径的概率，定义
$$
          f(x)=\sum_{r=0,2,\ldots,q}p_r x^r,\qquad c_q=q^2/(2q-1).
$$
把第一层标签方向转过 $\phi$，每条异层路径多出 $\cos\phi$。另一方面，按自旋的共同平面转动平均两个实分量幂，得到
$$
   \mathbb E_X(\cos\phi)^C
     =\frac{\mathbb E_* f(\cos(\theta+\phi))}
             {\mathbb E_* f(\cos\theta)} .                            \tag{3}
$$
事实上，对夹角为 $\alpha$ 的两个单位向量，均匀圆周方向上两投影的 $q$ 次幂乘积的平均为常数乘 $f(\cos\alpha)$。这是二维圆周矩的配对公式，每个配对有相同分母。常数在商中消失。

从 $r$ 条异层路径增加到 $r+2$ 条，只须将两层各一对同层端点改作异层配对。有
$$
       (r+2)(r+1)p_{r+2}=(q-r)^2p_r,\qquad
       (1-x^2)f''(x)=q^2 f(x)-(2q-1)x f'(x).
$$
前式也可直接数配对。于是在 (3) 对 $\phi$ 求两次导数，令 $\phi=0$，得
$$
     \boxed{\quad
       \Delta=\frac{2q}{2q-1}
        \frac{\mathbb E_*[\sin^2\theta\, f''(\cos\theta)]}
             {\mathbb E_* f(\cos\theta)} .
      \quad}                                                         \tag{4}
$$
这也解释了为什么均匀配对给上界。多项式 $f''$ 只有非负偶次项。

## 三　相邻层夹角的上界

有
$$
             \mathbb E_*\sin^2\theta\le\frac1{\beta A s}.            \tag{5}
$$
这是只动平面常向量投影的转动估计。令 $b_0=\beta A$。从两层联合核拆出 $e^{b_0\Re W}$，剩余半正定，见[两层移项](cross.md#三上界)。在两层各乘 $|Z|^{q-2}$，仅将拆出的因子换成 $e^{b_0\Re(e^{\mathrm i\phi}W)}$，所得积分在 $\phi=0$ 最大。确实将指数按 $W,\bar W$ 展开，每一项除去 $e^{\mathrm i(k-l)\phi}$ 以后都是余核的非负二次型。二阶导数非正给
$$
   b_0\mathbb E[|W|^{q-2}(\Im W)^2]
             \le\mathbb E[|W|^{q-2}\Re W]\le s^{q-1},
$$
即得 (5)。结合[层矩下界](cross.md)式 (5) 有 $As\ge c q$，故 $q\mathbb E_*\sin^2\theta\le C_0$。

由 Markov 不等式，$\sin^2\theta\le M/q$ 至少有 $3/4$ 的概率，取固定 $M>4C_0$。当 $q\ge2M$，该事件上每个 $|\cos\theta|^r$ 至少为 $e^{-M}$（$r\le q$），而较小的偶数 $q$ 直接用 $p_0>0$。因此 $\mathbb E_* f(\cos\theta)\ge c$。由 $f''\le q^2$ 和 (4)–(5) 得 (1) 上界。

## 四　角度不能集中在更窄的区间内

用[角向分部积分](cross.md#四小损失的下界)中的 $w,H,V$。所用的结论为
$$
  0\le w\le1,\qquad V\theta=w,\qquad
   \operatorname{div}_* V=H,\qquad \mathbb E_* H^2\le C As .
$$
还可取 $\kappa>0$ 使 $\mathbb P_*(w<\kappa)\le1/8$ 对所有 $q\le A$ 成立。确实给定第零层黑点外的自旋，黑点独立且单点密度相对球面概率一致有界。因余维至少一，
$$
   \sup_i\mathbb E[e^{-\lambda w_i}\mid S^c]\le u(\lambda)
                             \longrightarrow0 \quad(\lambda\to\infty),
$$
其中 $w_i$ 是本点平面外分量的模平方，$w=A^{-1}\sum_{i\in S} w_i$。故原律下 $\mathbb P(w<\kappa)\le e^{\lambda A\kappa} u(\lambda)^{A/2}$。先取 $\lambda$ 大再取 $\kappa$ 小，指数率可任意大，足以抵消[换律代价](cross.md)式 (6) 的 $C_0^q$（此处 $C_0$ 取该式常数）。

对任一圆周弧集 $I$，长度为 $|I|$，有
$$
        \mathbb E_*[w\mathbf1_{\{\theta\in I\}}]
                      \le C |I|\sqrt{As}.                            \tag{6}
$$
取 $\mathbf1_I-|I|/(2\pi)$ 的周期原函数 $h$，使其上确界范数至多 $2|I|$。分部积分给 $\mathbb E_* wh'(\theta)=-\mathbb E_* H h(\theta)$，用二阶矩界即得。可先用光滑主函数从上逼近弧指标再减均值。相位在零点的问题可乘上仅依赖 $|W|$ 的光滑截断再取极限，因 $V|W|=0$ 且该零集在新律下无质量。

取充分小的常数 $\delta>0$。由 (6) 及小 $w$ 概率界，有
$$
     \mathbb P_*\{|\sin\theta|<\delta/\sqrt{As}\}\le1/4 .
$$
因此至少一半质量满足 $\delta^2/(As)\le\sin^2\theta\le M/q$。当 $q\ge2M$，该事件上
$$
 f''(\cos\theta)\ge e^{-M} f''(1)
      \ge e^{-M} (c_q^2-c_q)\ge c q^2 .
$$
中间用均匀配对条数的方差非负。对较小的有限多个 $q$，用 $f''\ge2p_2>0$。代入 (4) 得 (1) 下界。

## 五　尚需控制的部分

固定 $q=L$。若 $K=K_{\rm path}+K_{\rm loop}$，分别计全部标签路径和全部闭环的格边副本，式 (2) 要求控制的和为
$$
   -\operatorname{Cov}_X(C,K_{\rm path})
             -\operatorname{Cov}_X(C,K_{\rm loop}).
$$
即使穿越路径平均长于同层路径，也要处理不同路径之间及其与闭环之间的相关。式 (4) 只在每个固定逆温控制亏损的大小。本页不主张亏损对逆温单调。
