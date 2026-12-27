# 原温度磁化率在增强后的几乎每张圆周表上保留

**研究推导，待复核。** 与[小幂损失](retain.md)相同，$N=3,4$，$m_*(\beta)=0$，$\beta\in\mathcal D_N$。按真零场平移不变态 $\pi$ 抽取平面长度 $r$。固定 $s>0$，再作 $\gamma=\beta+s$ 的自由圆周，键为 $\gamma r_i r_j$。不加单点势。记
$$
     C(x)=\pi(s_0\cdot s_x),\qquad X_R=\sum_{x\in Q_R} C(x),
     \qquad G^r_{D,\gamma}(x,y)
             =\langle\cos(\theta_x-\theta_y)\rangle_{D,\gamma}^r.
$$

## 固定端点的相对负矩

对 $0<p<2$，每个 $\epsilon>0$ 都有常数 $C_{p,\epsilon,s}$，使 $x,y\in Q_R$ 时，
$$
 \boxed{\quad
       \mathbb E_\pi\left[
       \left(\frac{\pi G^r_{Q_{2R},\beta}(x,y)}
                       {G^r_{Q_{4R},\gamma}(x,y)}\right)^p
                             \ \Big|\ r_{Q_{8R}^c}\right]
                           \le C_{p,\epsilon,s} R^\epsilon .
        \quad}                                                        \tag{1}
$$
分子是确定常数。分母按真零场表取样，允许在足够大偶周期上给定任意外半径。证明中下侧的 $\mathbb P,\mathbb E$ 均指这类条件核。

记分子为 $a_{xy}$，它至少为 $cR^{-A}$，见[同阶盒内下界](../allowance/link.md#只用同阶大小的自由盒)。任意固定 $\eta,D>0$，有
$$
                    \mathbb P\{G_P^*(x,y)< R^{-\eta}a_{xy}\}
                                      \le R^{-D}
                                                                      \tag{2}
$$
对充分大 $R$ 成立。否则将上表限制到 $G_H(x,y)\ge a_{xy}/2$，下表限制到左边事件。把[同时保留 (1)](retain.md#结论)的损失指数取为 $\eta/2$、概率指数取大于 $D$ 和 $A+1$，即得矛盾。

对 $|x-y|_\infty>16 b_*$，用 $F_{b_*}(x),F_{b_*}(y)$ 表示两端的[整盒对数损失](power.md#结论)，其中 $b_*=\lceil e^{(\log(eR))^{9/10}}\rceil$。三角式给 $G_P(x,y)\ge G_P^*(x,y)e^{-F_{b_*}(x)-F_{b_*}(y)}$。两座八倍盒互不相交，故其费用的 $p$ 指数矩相乘后仍只有 $R^{o(1)}$。较近时只用一座以 $x$ 为心的 $16 b_*$ 盒直接处理分母即可。最后，(2) 的例外由稍大 $p'<2$ 的原多项式负矩和 Hölder 控制，$D$ 足够大即可。令 $\eta p<\epsilon$ 即得 (1)。

若只要求全格自由二点，可将 (1) 的分子替成 $C(x-y)$，分母换成 $G^r_{\mathbb Z^3,\gamma}(x,y)$，先取表的无条件均值。确实 $C(x-y)\ge c R^{-6}$ 由[轴下界及三段正关联](../resample/trigger.md#结论)给出。用[多项式自由截断 (2)](../resample/shortcut.md#把全格核限制到多项式大的盒)在 $Q_{R^K}$ 取 $K$ 固定足够大，带端点长度的退火自由二点也至少为 $c C(x-y)$。再把 (1) 的指数先缩小 $K$ 倍即可。

## 同阶盒内的逐根行和

存在固定整数 $B$，使 $R\ge2$ 时
$$
  \boxed{\quad
      \mathbb E_\pi\left[
       \left(\frac{X_R}{\sum_{y\in Q_R} G^r_{Q_{B R},\gamma}(0,y)}\right)^p
                      \ \Big|\ r_{Q_{2B R}^c}\right]
                         \le C_{p,\epsilon,s} R^\epsilon .
         \quad}                                                       \tag{3}
$$
由[留盒步数 (1)](../percolation/step.md#结论)在改弱量为零时的估计，取 $B$ 足够大，有
$$
             \sum_{y\in Q_R}\pi G^r_{Q_{B R/2},\beta}(0,y)
                                                \ge c X_R.
$$
该处原有 $r_0 r_y/2$ 的权，直接去掉即可。令 (1) 的尺度为 $B R/4$，$B$ 取四的倍数。按这些分子的归一权对 $t^{-p}$ 用 Jensen，得到 (3)。若分母的各项要带 $r_0 r_y$，对每个 $p<1$ 也有相同结果。只须用 Hölder 分给一个略小于二的二点矩阶和一个略小于二的端点矩阶，并用给定其余表时的单点有界密度；$y=0$ 可另去掉，因为 $X_R$ 发散。

因此对几乎每张原表，在所有点 $x$，任意 $\epsilon>0$，所有充分大的 $R$ 都有
$$
       \sum_{y\in x+Q_R} r_x r_y G^r_{x+Q_{B R},\beta+s}(x,y)
                                   \ge R^{-\epsilon} X_R.
                                                                      \tag{4}
$$
取二进尺度、用 (3) 中更小的损失指数及 Borel–Cantelli 后，用 $X_{2R}\le C X_R$ 和单调性补齐。可对所有 $s>0$ 同时成立。因 $X_R\ge c R$，这已经证明原表上稍增键后的**逐根冻结圆周磁化率发散**，三、四分量都成立。条件圆周的零场正磁化仍待证明。
