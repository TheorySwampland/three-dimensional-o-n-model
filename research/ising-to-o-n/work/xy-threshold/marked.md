# 一荷局部场强比的全变差与零场比值

取[一荷秩一](rank.md)中的三维最近邻自由极限。正场 $h>0$ 时记
$$
 c_h(u)=\mu_h(e^{\mathrm i u\cdot\theta}),\qquad
 M_p(h)=c_h(p)\quad\left(\sum p_i=1\right),\quad
 M(h)=\mu_h X_0,\quad H_0(h)=c_h(2\delta_0),\quad
 g(h)=\mu_h(s_0\cdot s_{e_1}).
$$
仍写 $G(x)=\mu_0(z_0\bar z_x)$，$X_R=\sum_{x\in Q_R}G(x)$，格点与对应的单位荷通用。下文只在候选中间带内作无限体积推论，有限图恒等式不需要这些假设。

## 结果

在 $\beta_\chi<\beta<\beta_m$ 内几乎每个 $\beta$ 处，对每个固定一荷 $p$ 有
$$
 \boxed{\quad
     \operatorname{Var}_{(0,h]}\!\left(\frac{M_p}{M}\right)
                        =o(\sqrt{H_0(h)}),\qquad
     M_p(h)=a_p M(h)+o(M(h)\sqrt{H_0(h)}) .
 \quad}                                                             \tag{1}
$$
$\operatorname{Var}_{(0,h]}$ 表示场强函数的总变差，$a_p$ 恰是[远点比值](rank.md)给出的系数，与所取场强序列无关。因 $H_0\le M^2$，后一误差尤其是 $o(M^2)$。

于是对任意固定局部实三角多项式 $F$，
$$
 \boxed{\qquad
      \frac12(\mu_h F-\mu_{-h} F)=u_F M(h)+o(M(h)^2).
 \qquad}                                                            \tag{2}
$$
这里 $u_F$ 是[磁窗投影](rank.md#任意有界局部读数)的纵向系数。本文不把 (2) 的误差推广到不限制次数的一般有界函数。以下为研究推导，尚待复核。

## 只用一个近邻增量

先取 $p,q$ 为任意两个固定一荷，$p-q$ 刚好是一条有向最近邻键。对 $h\ge k>0$，由[两组外场的 Gram 矩阵](donor.md#保留供体差的-gram-矩阵)取 $d=p-q$，$u=-p-q$，用 $v_d-v_{-d}$ 和 $(v_u-v_{-u})/2$ 得
$$
  |M_p(h) M_q(k)-M_p(k) M_q(h)|^2
  \le [g(h)-g(k)][c_h(p+q)-c_k(p+q)] .                               \tag{3}
$$
所有荷仍允许重合。由[有限移荷](../infrared/sharpness/charge.md#移动有限个单位荷)，$M_q(h)\asymp M(h)$ 且 $c_h(p+q)\asymp H_0(h)$，常数不依赖场强。右端两个差均非负。

取 $h_j=2^{-j}$。在 $[h_{j+1},h_j]$ 内对任意分划用 (3)，先用 $M(h_{j+1})\ge M(h_j)/2$，再作 Cauchy–Schwarz 求和。得
$$
 \operatorname{Var}_{[h_{j+1},h_j]} (M_p/M_q)
 \le C\left(\frac{g(h_j)-g(h_{j+1})}{M(h_j)^4}\right)^{1/2}
           [c_{h_j}(p+q)-c_{h_{j+1}}(p+q)]^{1/2}.
$$
又一次 Cauchy–Schwarz 及[场增量的可和性](donor.md#倒数和转为场强可和性)给出
$$
 \operatorname{Var}_{(0,h_n]}(M_p/M_q)
 \le C\sqrt{H_0(h_n)}
        \left[\sum_{j\ge n}\frac{g(h_j)-g(0)}{M(h_j)^4}\right]^{1/2}.
                                                                         \tag{4}
$$
对此处的 $h_n$ 也可换成任意 $h$，取 $h_{n+1}<h\le h_n$，仅在最上一段以 $h$ 截断第二个增量，则右端第一个因子相应换为 $\sqrt{H_0(h)}$。处理任意 $p$ 只需将 $p-\delta_0$ 沿有限条近邻边实现，逐步相加得到一列一荷。所有场强比一致有界且有正下界，故全变差估计对它们的有限乘积成立。这已给出 (1) 的第一式及第二式中某个正的极限系数。

## 在双角展开中标记一条指定场腿

还需把该系数辨认为零场远点比值。保持 $p-q$ 是一条近邻键，记 $\Delta=g(h)-g(0)$，$M=M(h)$。有限图上取一份场 $h$ 一份零场，使用[混合场 Gram 展开](field.md#两个不同场的-gram-矩阵)。把正场的每个 Fourier 系数再展开为正负两种场腿计数 $l_x^\pm$，权为
$$
                \prod_x\frac{(h/2)^{l_x^++l_x^-}}{l_x^+!l_x^-!} .
$$
在 $v_u$ 的角积分里，来自场的荷是 $\sum_x(l_x^+-l_x^-)x$。取
$$
 w=v_{p-q}-v_{q-p},\qquad
 V_x=l_x^- v_{2x-p-q}.
$$
由降阶直接得到
$$
 \begin{aligned}
 \langle w,V_x\rangle
   &=\frac h2[M_q(h)c_0(p-x)-M_p(h)c_0(q-x)],\\
 \langle V_x,V_y\rangle
   &=\frac{h^2}4 c_h(p+q)G(x-y)
      +\mathbf1_{\{x=y\}}\frac h2 c_h(x-p-q).
 \end{aligned}                                                       \tag{5}
$$
有限图中第一项 $G(x-y)$ 读作对应图的零场点积。确实，标记一次使两个角积分里的公共荷都减去 $x$，只改变物理正场一侧的荷。两个不同标记都降阶，对角则用 $(l_x^-)^2=l_x^-(l_x^--1)+l_x^-$，因此保留第二行的额外项。各有限子矩阵可先送自由极限。由 (5) 及 $\|w\|^2=2\Delta$，对任意有限非负权 $f$ 有
$$
 \begin{aligned}
 \left|\sum_x f_x[M_q c_0(p-x)-M_p c_0(q-x)]\right|^2
 \le 2\Delta\left[
    c_h(p+q)\sum_{x,y} f_x f_y G(x-y)
       +\frac2h\sum_x f_x^2 c_h(x-p-q)\right].
 \end{aligned}                                                       \tag{6}
$$
这里和 (3) 不同，两个空间函数都处在严格零场。

令 $B_p(R)=\sum_{x\in Q_R}c_0(p-x)$，$B_q(R)$ 同理。有限移荷给 $B_q(R)\asymp X_R$，并有
$$
 c_h(x-p-q)\le C_{p,q}c_h(x-2\delta_0)
      \le C_{p,q} M [G(x)+M^2] .
$$
第二步把场接到鬼点，用[同号配对](../switch/identity.md)和[正场响应界](../lee/response.md)。在 (6) 取 $f=\mathbf1_{Q_R}$，用 $X_{2R}\le C X_R$，得
$$
 \left|\frac{M_p}{M_q}-\frac{B_p(R)}{B_q(R)}\right|^2
 \le C \frac{\Delta}{hM}
    \left[\frac1{X_R}+\frac{M^2 R^3}{X_R^2}
                    +\frac{hH_0 R^3}{M X_R}\right].                 \tag{7}
$$
用场增压 $P_\beta(h)$ 取 $R$ 为首个不小于 $P_\beta(h)^{-1/3}$ 的二进整数。由 $P_\beta(h)\asymp hM$，有 $hM R^3\asymp1$。又 $H_0\le M^2$，$X_R\lesssim M^2 R^3$，后一界见[增压长度](donor.md#在增压长度上必有放大)的证明。因此方括号至多 $C M^2 R^3/X_R^2$。由[二点倒数和](../infrared/inverse.md)，$R^3/X_R^2$ 有界。由[局部增量证明](support.md#假设温带内的距离)，几乎处处 $\Delta/(hM)=O_\beta(\log^3(1/h))$，再用[五次方上界](field.md)，得 (7) 右侧趋零。由[零场比值](rank.md#比值有极限)，左侧中 $B_p(R)/B_q(R)$ 趋于 $a_p/a_q$。逐键相乘即把 (4) 的极限辨认完毕。

对 (2)，总荷为偶数的项严格相消。绝对总荷至少三的固定奇荷用有限移荷及[同点的多腿上界](quadrupole.md#归一化与各荷扇区)得 $O_F(M^3)$。其余项由 (1) 得到结论。

## 在相邻模板间取比可省去大幂次对数

也可在[零场秩一证明](rank.md)中始终只使用 $p-q$ 为一条近邻键的比值。以下说明可其余不变而将该证明中的温度条件简化到近邻能量。设 $p,q$ 为固定相邻模板，即 $p-q$ 为一条近邻键。与该文 (5) 相同，
$$
 G(x)G(y)
 \left|\frac{c_0(p-x)}{c_0(q-x)}-\frac{c_0(p-y)}{c_0(q-y)}\right|^2
       \le C\operatorname{Cov}(C_{p-q},C_{x-y}).
$$
因此在任何候选闭温带 $[a,b]$，
$$
 \int_a^b
 \left|\frac{B_p(R)}{B_q(R)}-\frac{B_p(2R)}{B_q(2R)}\right|^2\,d\beta
                   \le \frac C{X_{4R}(a)} .                            \tag{8}
$$
把行列式在两个盒子上分别求和，Cauchy–Schwarz 后右侧被积项至多
$C X_{4R}^{-2}\sum_{x,y\in Q_{2R}}\operatorname{Cov}(C_{p-q},C_{x-y})$。
对 $x-y$ 分组后，温度积分只需在有限图对 $-1/X_{4R}$ 作一次微分，再取 Fatou。这里不再支付模板长度的对数幂。对相邻比值作加权方差估计，得到[原文 (8)–(9)](rank.md#比值有极限)的同类结论。具体地，将原文 $r_p$ 换成此处左端的单点比值，以 $c_0(q-x)$ 为权，原文 (7) 中取 $l=1$。有限乘积的差由各项差的常数倍之和控制。

在[原文 (10)](rank.md#平方可和误差)中，也只需两端分别比较相邻模板。令 $p_0,\ldots,p_m$ 与 $q_0,\ldots,q_n$ 是从原点单位荷到 $p,q$ 的两条模板路径，每次相差一条近邻键，记 $L_{ij}=c_0(p_i-\tau_x q_j)$，均与 $G(x)$ 双向可比。由行列式
$$
 \left|\log\frac{L_{ij} L_{i-1,j-1}}{L_{i-1,j}L_{i,j-1}}\right|
 \le \frac C{G(x)}
   \sqrt{\operatorname{Cov}(C_{p_i-p_{i-1}},\tau_x C_{q_j-q_{j-1}})} .
$$
这里用两积的统一正下界 $c G(x)^2$ 以及 (4) 的相应版本。对矩形求和，左边先去绝对值再望远镜，只剩四角。四角交比本身有正上下界，故
$$
 \left|L_{mn}-\frac{L_{m0}L_{0n}}{G(x)}\right|
   \le C\sum_{i,j}
    \sqrt{\operatorname{Cov}(C_{p_i-p_{i-1}},\tau_x C_{q_j-q_{j-1}})} .
$$
因此只需要近邻键能量协方差的平移和有限。这由最近邻期望对温度有有限导数推出，见[白噪声二点输入](../infrared/noise.md)。该改写没有证明指定临界温度的热容有限。

## 只在增压长度积分的形式

同样的二进尺度 $R=R_\beta(h)$ 下，(7) 还给出不带额外温度异常集的上界
$$
 \int_a^b
 \frac1{M_\beta(h)^2}
 \left|\frac{M_p}{M_q}-\frac{B_p(R)}{B_q(R)}\right|^2 d\beta
 \le C\sum_{j\colon 2^j\ge c h^{-1/3}}
                     \frac{2^{3j}}{X_{2^j}(a)^2}
 \longrightarrow0 .                                                 \tag{9}
$$
事实上右端的 $j$ 枚举 $R$ 的所有可能值。固定 $R$ 时以 $X_R(a)$ 代替 $X_R(\beta)$ 作分母，再在该段温度内积分 $\Delta/(hM)$。因为 $\partial_\beta P_\beta(h)=3\Delta$ 几乎处处成立且 $P_\beta(h)$ 单调，固定 $R$ 的这段中 $\log P$ 变化量有统一上界。最后用[二点倒数和](../infrared/inverse.md)求尾。这样无需假设增压长度与零场二点首次越过 $M^2$ 的距离双向可比。
