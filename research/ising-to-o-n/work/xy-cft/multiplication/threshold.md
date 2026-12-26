# 只给磁场极限时的两种同号主幂和实倾斜

**条件定理，研究推导待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[全格距非零磁场极限 W](../normalization.md)。本页不假设标准柱曲率界 H。沿用[镜面磁窗](exponent.md) $A_j^*(b)$ 及[一小一大的两个磁窗](lower.md) $B_j^*(b)$。两窗的中心距都是镜距的两倍。镜距与小窗半径之比为 $b$，星号表示先固定 $b$，再令小窗格点半径趋于无穷。写
$$
 \begin{aligned}
    l_j&=\liminf_{b\to\infty}\frac{-\log A_j^*(b)}{\log b},&
    u_j&=\limsup_{b\to\infty}\frac{-\log A_j^*(b)}{\log b},&
    \beta_j&=\lim_{b\to\infty}\frac{-\log B_j^*(b)}{\log b}.
 \end{aligned}
$$
这里 $\beta_j$ 是荷 $j$ 的单端主幂，区别于逆温度。对 $j=0$ 三者都置零。则 $\beta_j$ 全部存在，三列均凸，且
$$
 \boxed{\quad
   \frac{\beta_j+j\Delta}2\le l_j\le u_j\le\beta_j\le Cj^{3/2}.
 \quad}                                                            \tag{1}
$$
$C$ 与 $j$ 无关。三列在 $j=1,2$ 的值各为 $\Delta,D_2$。令 $\beta_\infty=\lim_{j\to\infty}\beta_j/j\in(0,\infty]$。

* 若 $\beta_\infty=\infty$，则 $p_j=l_j=u_j=\beta_j$ 对所有 $j$ 成立，因而全部镜面主幂存在且 $p_j\le Cj^{3/2}$。
* 若三列有不同之处，令 $k$ 为 $l_k<\beta_k$ 的最小序号。则 $k\ge3$，$\beta_\infty<\infty$，且对某个 $\alpha$ 有
$$
 \boxed{\begin{aligned}
       l_j&=\beta_{k-1}+(j-k+1)\alpha &&(j\ge k-1),\\
       (\beta_\infty+\Delta)/2&\le\alpha<\beta_k-\beta_{k-1}
                                                       \le\beta_\infty .
 \end{aligned}}                                                     \tag{2}
$$
此分支未证明 $l_j=u_j$。即使在此分支，任何有限张清单的 $l_j$ 可在同一个倍率子列上同时取到。

## 单端基本界

[单端下乘 (2)](lower.md#原格一侧的乘积下界)和该文的[单端指数](lower.md#单端指数)均只用 W，给 $\beta_j$ 存在、$B_j^*(b)\le C_j b^{-\beta_j}$ 以及 $u_j\le\beta_j$。取宽度比 $\eta$ 足够小固定，按[远模板比较 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)，镜面小负窗可换到宽度为镜距 $\eta$ 倍的大负窗作上界。将磁窗单位由 $a_t$ 改到 $a_h$，$h/t\to b$ 时其比趋于 $b^{-\Delta}$，故
$$
          A_j^*(b)^2\le C_j b^{-j\Delta} B_j^*(b).
$$
这给 (1) 最左侧。对 $\beta_j$ 的上界，直接用[互离的磁腿 (4)–(5)](power.md#互离的磁腿)。该节的锥只用 W，因而对其中宽度为 $h/8$ 的负窗直接给出
$$
           B_j^*(2^N)\ge c_j\exp[-C j\lceil\sqrt j\rceil(N+1)].
$$
负窗宽度换成 $\eta h$ 仍只需远模板比较，费用不依赖 $N$。固定 $j$ 先送 $N$，即得 $\beta_j\le Cj^{3/2}$。同样沿[回到格距](lower.md#回到未送极限的格距)可取 $B_j(t,h)\ge c_{j,\epsilon}(t/h)^{\beta_j+\epsilon}$。这些步骤都不用该文的两端伸缩展开。

按[两枚附点](../twoleg/angle.md#两项无条件的形状约束)分别加在任意两窗，零场极限中任意给定两窗 $D,E$ 的归一化矩 $M_j=E D^j\bar E^j$ 满足
$$
               M_{j+1} M_{j-1}\le C_j M_j^2 .
$$
故 $\beta_j,u_j$ 均凸。$j=1$ 用二点纯幂。$j=2$ 对两个小窗用[双端融合](../pole/exponent.md#结论)，对一大一小用[单端首项 (1)](../pole/asymptotic.md#结论)在两对互离的小片上积分作下界，配合 $u_2\le\beta_2$，得到 $\beta_2=l_2=u_2=D_2$。

## 严格的下极限曲率足以看到宽窗

设 $l_{j-1}+l_{j+1}>2l_j$。则
$$
                         l_j=u_j=\beta_j.                          \tag{3}
$$
事实上，[镜距二阶差估计和区间插值](exponent.md#不收敛的荷数区间)在推出该文 (5) 以前只用 W，给 $l_j=u_j$。其二进倍率足够，因为镜距反射范数单调。令
$$
        \delta=l_{j-1}+l_{j+1}-2l_j>0.
$$
在极限场中取镜距一，记 $e_n$ 为半径 $2^{-n}$ 的均匀复磁窗 $j$ 次方，除以对应镜距离一的反射范数。由 W 的伸缩性和[两宽夹角 (1)](../twoleg/angle.md#夹角)，
$$
     \|e_{n+1}-e_n\|_{\rm refl}
       \le C_j\frac{A_{j-1}^*(2^n)A_{j+1}^*(2^n)}{A_j^*(2^n)^2}
       \le C_j 2^{-n\delta/2}
$$
于充分大的 $n$。第一步只将相邻的两种宽度按固定倍比较。故有固定 $m$ 使 $n\ge m$ 时 $\langle e_n,e_m\rangle_{\rm refl}\ge1/2$。把 $2^{-m}$ 作固定外窗比例，再按远模板比较换回 $\eta$，得 $B_j^*(2^n)\gtrsim_{j,m} A_j^*(2^n)$，证 (3)。

## 下极限的尾部

如有首个差异 $k$，在 $l_j<\beta_j$ 的每一点都有 $2l_j\ge l_{j-1}+l_{j+1}$，由 (3)。若某个更高点又取等号 $l_b=\beta_b$，取最小的这样的 $b$，则在 $[k-1,b]$ 上 $l$ 凹而 $\beta$ 凸，端点相同，与 $l_k<\beta_k$ 矛盾。因此自 $k-1$ 起 $l$ 凹，有
$$
              l_j\le\beta_{k-1}+(j-k+1)(l_k-\beta_{k-1}).
$$
反向直接在每个倍率用矩凸性。置 $f_j(b)=-\log A_j^*(b)/\log b$，则固定 $j\ge k$ 时
$$
        f_j(b)\ge f_{k-1}(b)+(j-k+1)(f_k(b)-f_{k-1}(b))
                                     -C_j/\log b .
$$
由于 $f_{k-1}(b)\to\beta_{k-1}$，取下极限即有反向。令 $\alpha=l_k-\beta_{k-1}$，得到 (2)，下界和有限性用 (1)。再在 $k\ge2$ 时对 $f_{k-1}$ 用凸性即有 $\alpha\ge\beta_{k-1}-\beta_{k-2}$，故 $l$ 在接点仍凸。

对任意 $J\ge k$，沿 $f_J(b)\to l_J$ 的子列，$k-1\le j\le J$ 的内点由端点插值有上极限至多 $l_j$。这给出所称同时取到，亦可按对角法遍历全部固定阶。

## 固定剂量的实倾斜

用[双端实倾斜 (1)](bias.md#两端及三个参数)的 $F_{s,b}(\theta;a,d)$，两窗分别在 $Q_s$ 与半径 $bs$ 至 $3bs$ 的厚环，记
$$
       P_B(\theta)=\sup_{j\ge0}(j\theta-\beta_j).
$$
对 $a,d>0$ 以及允许随 $b$ 变化而 $|\log a|+|\log d|=o(\log b)$ 的剂量，有
$$
 \boxed{\quad
  \lim_{b\to\infty}\lim_{s\to\infty}F_{s,b}(\theta;a,d)
             =P_B(\theta)
  \qquad(0\le\theta<\beta_\infty\ \text{或}\ \theta>\beta_\infty).
 \quad}                                                            \tag{4}
$$
第一段在紧区间上一致收敛到有限值。第二段的值为 $+\infty$。端点 $\theta=\beta_\infty<\infty$ 若 $P_B(\theta)=\infty$ 也有同样的发散。若 $\beta_\infty=\infty$，则 $P_B(\theta)\gtrsim\theta^3$ 于充分大的 $\theta$。

证明沿用[指定跨配偶 (3)](bias.md#数一批指定的跨场配偶)的 $c_j$。固定 $j$ 后两窗矩指数为 $\beta_j$，仍用远模板比较。下界由 (3) 保留这一项，先将两个剂量各截到至多一，故只损失 $e^{o(\log b)}$。取 $j$ 上确界即可。上界也由该文 (3) 立即给出任意有限项的指数上界。余下只须说明有限区间的尾估计不需要 H。

设 $0\le\theta\le\theta_*<\beta_\infty$。选定固定 $J$ 使 $\beta_J/J>\theta_*+2\epsilon$，$\epsilon>0$。先对每个 $b$ 送 $s$，因 W 和复 Wick 全指数矩一致可积，记 $\pi_j=\lim_{s\to\infty} c_j/Z_{s,b}(0;a,d)$。仍由 (3)，$\pi_J\le b^{-J(\theta_*+\epsilon)}$ 于充分大的 $b$。同一公式及 Wick 给
$$
      \pi_j\le \frac{[C ad\, b^{-\Delta}]^j}{j!},\qquad
      \pi_0=1-o(1).
$$
这里 $j=0$ 的结论由 $j\ne0$ 求和得到。按[两端角的独立整数步](../../lee/spectrum.md#傅里叶系数与凸性)，$\pi_j$ 关于 $j$ 对数凹。于是 $j>J$ 时
$$
       b^{\theta j}\pi_j
        \le \pi_0\, b^{\theta j}(\pi_J/\pi_0)^{j/J}
        \le b^{-\epsilon j/2}.
$$
负阶由对称性处理。这一尾估计与有限项合并即可。最后的三次下界在 (1) 取 $j$ 为 $\theta^2$ 的充分小固定倍。

(4) 测的是正场剂量固定时的磁读数。没有把剂量送硬，故尚不能由三次下界或发散本身判定 H。
