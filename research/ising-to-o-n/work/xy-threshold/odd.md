# 中性正弦的全图次高斯界

取任意有限无自环 XY 铁磁图，单点先验为圆周 Haar 概率。允许任意非负纵场。选一组有方向约定的底边 $E$，其耦合在 $[a,b]\subset(0,\infty)$。对整数表 $m=(m_e)_{e\in E}$ 记
$$
            P(\theta)=\sin\left(\sum_{e\in E}m_e\nabla_e\theta\right).
$$
若在任意多处复制该模板，只要每条底边至多出现于 $d$ 个模板中，就有
$$
 \boxed{\qquad
 \log\left\langle\exp\sum_x t_x P_x\right\rangle
         \le C_{a,b,E,m,d}\sum_x t_x^2
 \qquad}                                                             \tag{1}
$$
对所有实系数 $t_x$ 成立。复制不要求平移等价，只要求各自具有所述耦合界及同样的整数表。对平移复制时取 $d=|E|$ 即可。对每个固定的中性正弦，均可用普通近邻差实现，故结论传到任意温度的自由极限。固定多个模板的实线性组合用 Hölder 即可。这里不需温度满测集。

## 单个局部改动的 Fourier 代价

在一个模板中，先把各角差当作独立的圆周变量 $u_e$。写
$$
 W(u)=e^{\sum_e J_e\cos u_e},\qquad
 w_n=\prod_e I_{n_e}(J_e),\qquad
 b_n=\tfrac12(w_{n-m}-w_{n+m}).
$$
则 $W(1+t\sin(m\cdot u))$ 在 $n$ 处的 Fourier 系数为 $w_n-\mathrm i t b_n$。由于 $w_n>0$，
$$
       |w_n-\mathrm i t b_n|\le w_n+t^2 b_n^2/(2w_n).
$$
这里关键是改动的系数纯虚。置 $B(u)=\sum_n[b_n^2/(2w_n)] e^{\mathrm i n\cdot u}$。该函数实，且
$$
 \|B\|_\infty\le\prod_{e\in E}
         C_{a,b}^{\,1+|m_e|}|m_e|! .                                  \tag{2}
$$
为证，按 $b_n^2\le(w_{n-m}^2+w_{n+m}^2)/2$ 分开。对单边 $J\in[a,b]$，$l\ge0$，由 Bessel 级数
$$
 \frac{(J/2)^l}{l!}\le I_l(J)=I_{-l}(J)
                  \le e^{b^2/4}\frac{(J/2)^l}{l!}.
$$
故令 $k=|m|$，有
$$
 \sum_{n\in\mathbb Z}\frac{I_{n-m}(J)^2}{I_n(J)}
   \le C_{a,b}^{\,1+k}
       \sum_{l\ge0} C_{a,b}^{\,l}\frac{(l+k)!}{(l!)^2}
   \le (C'_{a,b})^{1+k} k!.
$$
第一步按 $l=|n-m|$ 分组，用 $||n|-l|\le k$。第二步用 $\binom{l+k}{k}\le2^{l+k}$。这就给出 (2)。

## 同时插入

先假定各模板没有公共底边。对全图用乘积
$$
                      \prod_x(1+t_x P_x)
$$
作插入。在每个模板的 Fourier 展开中逐项取模，上界由把局部权换为 $W+t_x^2 B$ 得到。确实，未用的边和场边都有非负 Fourier 系数，重新把 $u_e$ 取为实际角差再积分，只会保留一批满足线性等式的项。不同模板允许共用格点。由 $W\ge e^{-b|E|}$，这个上界除回原配分函数后至多为
$$
       \prod_x(1+K t_x^2),\qquad
       K=e^{b|E|}\prod_{e\in E} C_{a,b}^{\,1+|m_e|}|m_e|! .
$$
上界中即使 $W+t_x^2B$ 本身有负值，先对整个积分取绝对值再逐点控制仍然成立。

当 $|t_x|\le1/2$ 时，$e^{t_x P_x}\le(1+t_xP_x)e^{C t_x^2}$。其余位置直接用 $e^{t_xP_x}\le e^{2t_x^2}$。这证明了无公共边的 (1)，常数可取 $C+K$。一般情形把冲突图按至多 $1+|E|(d-1)$ 色分开，各色用刚得的估计，再用 Hölder，所付因子至多是颜色数。

于是任意有限 $k\ge1$ 有
$$
 \left\|\sum_x t_xP_x\right\|_k
 \le C_{k,a,b,E,d}\,C_{a,b}^{\sum_e|m_e|}
            \left(\prod_e |m_e|!\right)^{1/2}\|t\|_2 .
$$
均值为零由角反号得到。特别在平移不变态中，这些正弦的协方差在 $\ell^2$ 上是有界算子。不过 (1) 单独不保证其谱密度在原点连续，未据此断言任意中性正弦都给白噪声。
