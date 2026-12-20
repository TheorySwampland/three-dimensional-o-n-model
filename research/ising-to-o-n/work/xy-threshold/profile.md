# 单荷远端极限中的通量与能量

沿用[一荷的系数](rank.md)和[标记场腿](marked.md)的三维最近邻零场自由极限。设 $\beta_\chi<\beta<\beta_m$。以下结论在该区间的同一温度满测集上成立。$d=i-j$ 表示一条有向近邻键，$C_d=\cos(\theta_i-\theta_j)$，$S_d=\sin(\theta_i-\theta_j)$，$g_0=\mu_0 C_d$。置
$$
       b_d(x)=\tfrac12(a_{x+d}+a_{x-d})-g_0,\qquad
       j_d(x)=\tfrac12(a_{x-d}-a_{x+d}).
$$
这里 $x$ 是一个单位荷，$a_x=1$。这两项分别是无穷远单荷在局部键能和角流上的读数。本文为研究推导。

## 一致于全部位置和较小场的近似

记齐次场的磁化 $M=M_\beta(h)$，两荷响应 $H_0=c_h(2\delta_0)$。对任意逐点 $0\le f\le h$ 的场，用自由穷竭，记 $m_x(f)=\mu_f X_x$。当 $h\downarrow0$ 时有
$$
 \boxed{\begin{aligned}
 \operatorname{Cov}_f(X_x,C_d)&=m_x(f)b_d(x)+o(M\sqrt{H_0}),\\
 \mu_f(Y_x S_d)&=m_x(f)j_d(x)+o(M\sqrt{H_0}).
 \end{aligned}}                                                     \tag{1}
$$
误差对全部 $x,d,f$ 一致，包括 $x$ 与键的距离随场强任意增长的情形。

关键是一荷 $p=x+d$ 与 $x$ 只差一条普通键。由[场强全变差 (4)](marked.md#只用一个近邻增量)，
$$
     \sup_{x,d}|c_h(x+d)/M-a_{x+d}|=o(\sqrt{H_0}).
$$
确实，那里分子中的 $c_h(2x+d)$ 与 $H_0$ 可比只需移动一次近邻荷，常数只看总标签数与这条键的强度。温度级数也相同，故在每个固定位置辨认极限后，误差界仍同时适用。各 $a_{x+d}$ 也一致有界。

再用[两组场的 Gram 矩阵](donor.md#保留供体差的-gram-矩阵)，得到
$$
 |c_h(x+d)m_x(f)-M c_f(x+d)|^2
 \le [g(h)-\mu_f C_d][c_h(2x+d)-c_f(2x+d)]
 \le C\Delta(h)H_0.
$$
其中 $\Delta(h)=g(h)-g_0$，$g(h)=\mu_h C_d$。由[四次方积分](donor.md#倒数和转为场强可和性)，$\Delta(h)=o(M^4)$。将二进场填补到所有场只用单调性与 $M(2h)\le2M(h)$。所以
$$
                  c_f(x+d)=m_x(f)a_{x+d}+o(M\sqrt{H_0}).
$$
对 $-d$ 同理。两式相减得 (1) 第二行，相加后减去乘积项即第一行，额外误差至多 $M\Delta(h)$，可用 $\Delta(h)\le H_{e_1}(h)\le C H_0$ 吸收。第一条比较来自横向核随场下降，第二条来自有限移荷。

## 单位源和温度预算

对每个 $x$，有
$$
 b_d(x)\ge0,\qquad
           \beta\sum_{w\sim v} j_{v-w}(x)=\mathbf1_{\{v=x\}} .         \tag{2}
$$
前者由 (1) 的齐次版本和 Ginibre。后者用 $Y_x$ 在 $v$ 的分部积分，有限图上
$$
 \beta\sum_{w\sim v}\mu_h(Y_x S_{v-w})
      =\mathbf1_{\{v=x\}}\mu_h X_x-h\mu_h(Y_xY_v).
$$
先取自由极限，再除以 $M$，用 $h/M\to0$ 和 (1) 即可。另外
$$
  b_d(x)+g_0=\lim_{|y|\to\infty}
        \frac{\mu_0(C_{x-y} C_d)}{G(x-y)},\qquad
  j_d(x)=\lim_{|y|\to\infty}
        \frac{\mu_0(S_{x-y} S_d)}{G(x-y)}.
$$
这是[远点比值](rank.md)和 $G(y-x)/G(y)\to1$ 的结论，后一个比值本身对应单位荷的平移。因而由[能量平方公式](../embedding/energy.md#精确比较)也可得
$$
                     j_d(x)^2\le b_d(x)(2g_0+b_d(x)).
$$
具体地，固定 $x,y,d$ 时，用两套定向数之差与两套定向数之和作 Cauchy–Schwarz，它们的平方范数分别是 $2\operatorname{Cov}(C_{x-y},C_d)$ 与 $4G(x-y)g_0+2\operatorname{Cov}(C_{x-y},C_d)$，而内积为正弦积的两倍，允许整体反号。

下面的总量比对每个 $x$ 先取极限再逐项估计更小。对任意固定 $[a,b]\subset(\beta_\chi,\beta_m)$ 有
$$
 \boxed{\qquad
       \int_a^b\sum_{x\in Q_R} b_d(x)\,d\beta
                      \le C_{a,b}\log(2R).
 \qquad}                                                            \tag{3}
$$
为避免 (1) 中误差的可积性问题，先取闭温区上的可积上界
$$
 Z_\beta^2=1+\sum_{n\ge1}
             \frac{\Delta_\beta(2^{-n})}{M_\beta(2^{-n})^4}.
$$
这里 $Z$ 只在本节表示温度误差界。由 (4) 的全变差推导及 $H_0\le M^2$，齐次场下有一致界
$$
 b_d(x)\le \frac{\operatorname{Cov}_h(X_x,C_d)}{M}
                                      +C Z_\beta M .
$$
此处除法后只保留较粗的 $O(Z_\beta M)$，已足够。令 $t=R^{-20}$，在 $[t,2t]$ 对场积分并对 $x\in Q_R$ 求和。用 $\partial_h g(h)$ 包含这部分非负响应，得到
$$
 \sum_{x\in Q_R} b_d(x)
 \le\frac{g(2t)-g(t)}{t M(t)} + C |Q_R| Z_\beta M(2t) .
$$
第一项的温度积分由[压强预算](../lee/pressure.md#压强预算)至多为 $C\log(2R)$。由[五次方上界](field.md)，第二项在温度积分后为 $O(R^{-1})$。场微分只须在有限图积分，取指定有限组非负响应后过极限。于是得到 (3)。

## 同一壳上的放大要求

由 (3)，对每个 $\epsilon>0$，几乎处处有
$$
              \sum_{x\in Q_R} b_d(x)
                    =o_\beta(\log^{1+\epsilon}(2R)) .
$$
先在 $R=2^{2^n}$ 的序列上除以 $\log^{1+\epsilon}R$，温度积分后可和，再用相邻对数的有界比填补。另一方面，令 $A_l=\{x:2^l\le |x|_\infty<2^{l+1}\}$。由 (2) 对立方盒求通量，结合平移及立方对称，对固定有向近邻键 $d$ 有
$$
                 \sum_{x\in A_l}|j_d(x)|\ge c_\beta 2^l
$$
对充分大 $l$ 成立。确实固定源于原点，取 $5\cdot2^l/4$ 至 $7\cdot2^l/4$ 间的整数立方切面，每张切面至少传输单位净量，六面由对称性有相同的绝对总量。再平移到固定键，所得源点落在该壳内。由 Cauchy 和位置比较，
$$
 \sum_{x\in A_l}\frac{j_d(x)^2}{G(x)}
              \ge \frac{c_\beta}{2^l G(2^l e_1)}.
$$
由于[内壳求和](../os/temperature.md)给 $\sum_l 2^l G(2^l e_1)<\infty$，右端对 $l\le n$ 求和后除以 $n^2$ 趋于无穷，只须先删去固定前段再用 Cauchy。因此
$$
 \boxed{\quad
 \frac{\sum_{x\in Q_R} j_d(x)^2/G(x)}
      {\log^2(2R)}\longrightarrow\infty .
 \quad}                                                            \tag{4}
$$
若能在一组正测度候选温度上，把左侧分子估成 $O_\beta(\log^\eta(2R)\sum_{x\in Q_R} b_d(x))$，其中 $\eta<1$，则 (3)–(4) 排除候选温带。这里是同一单荷极限中两个局部读数的比较，不要求先在各张条件重图上建立同样的界。尚未证明这个比较。
