# 随弱场增大的被动自环

研究推导，待复核。取[真实半径和次数](radius.md)的双实场图，$N\ge3$，$f=h/\sqrt2$，$M$ 沿真实场计。固定 $t_0>3\beta$，允许 $t\ge t_0$ 随磁化趋零而增大。$\mathbb E_t$ 包括真实平方半径 $a$ 及其条件下的总次数 $n$。在 $\mu_t^a$ 下，各点在 $t_0$ 以后独立加入速率 $b_l=1-a_l$ 的 Poisson 计数。使用该页的 $W_i(t,n)$，其条件均值始终是
$$
         \bar W_i(a)=f+\sum_l C_{il}(t_0)\mathbb E[Z_l\mid a].
$$
$Z_l$ 是第一根被动轴上的自旋坐标。

## 结论

沿[弱场原幂同阶序列](pressure.md)，$M=u^5$，$h\asymp u^{11}$，$h(M-h M')\gtrsim u^{16}$。固定 $i$，记 $x_i(a)=\mathbb E[X_i\mid a]$。有常数 $c>0$，不随 $s\ge t_0$ 改变，使 $H=\{x_i(a)\ge c u\}$ 满足
$$
 \boxed{\qquad
     \mathbb E_s\left[\mathbf1_H W_i(s,n)
                   \mathbf1_{W_i(s,n)\ge c u^3/s}\right]
                                      \gtrsim u^{11}.
          \qquad}                                                     \tag{1}
$$
特别在 $N=3,4$，若
$\operatorname{Ent}_\lambda(\bar W_i)=o(M\log(1/u))$，则对任意固定 $0<\delta<2$，在 $s=u^{-2+\delta}$ 时有
$$
 \boxed{\qquad
      \int_H \bar W_i(a)\,
            D(\nu_{i,s}^a\Vert\mu_s^a)\,d\lambda(a)
                          \gtrsim_\delta u^{11}\log(1/u).
          \qquad}                                                     \tag{2}
$$
这里 $\nu_{i,s}^a$ 是以 $W_i(s,n)/\bar W_i(a)$ 改权的次数律。等价地，在[固定真实半径后的熵耗散 (2)](radius.md#固定半径的次数过程)中只取 $s$ 以后的时间，仍须给出这一量级。此时各点都已加了独立均值 $(s-t_0)b_l$ 的计数。

## 给定次数后再固定一个长度

给定 $n,t$，用括号表示[软圆周](diagonal.md#同一张表的两个读数)期望。各处先验乘了自环，故相对 $da_l$ 为
$$
              b_l^{k_l-1} e^{t a_l},\qquad k_l=d/2+n_l,\quad d=N-2.
$$
真实场在活动块上是 $fX$。令 $z=X+\mathrm iY$，$S=\sum_l X_l$，
$$
    m_i=\langle X_i\rangle,\quad r_i=\langle b_i\rangle,\quad
    \kappa_i=f\frac{\operatorname{Cov}(a_i,S)}{r_i}.
$$
再指定 $a_i=v\in[0,1]$ 时，其余点的软先验不动。令 $C_j(v)$ 为该模型中 $\langle z_i^j\rangle$，$C_j^*=C_j(1)$，$F_i(v)=f\langle S\rangle_{a_i=v}$。有
$$
       C_j(v)\asymp_j v^j C_j^*,\qquad
       0\le F_i'(v)\le C C_2^*,\qquad
       0\le\kappa_i\le C C_2^*/t .
                                                                    \tag{3}
$$
所有比较常数不读 $n$ 和 $t$。

先固定其余点的活动长度。角图中带 $j$ 枚 $z_i$ 的分子在 $v$ 上有非负幂级数，从 $v^j$ 起，因为同号外腿各需配到普通端。将其余至少 $j$ 枚普通端以外的本点次数求和，给第一式的上界。下界可只用恰有 $j$ 枚普通端的项。确实在角模型中删去 $i$ 的入边及场，记
$$
                    L=f+\sum_{l\sim i}J_{il} z_l.
$$
对 $i$ 的角积分后，所求分子为删点配分乘
$$
             \sum_{p\ge0}
             \frac{v^{j+p}}{2^{j+2p}p!(j+p)!}
                     \langle L^{j+p}\bar L^{p}\rangle_{\rm del}.
$$
有
$$
       \langle L^{j+p}\bar L^p\rangle_{\rm del}
                 \le C_j^p (j+p)!\,\langle L^j\rangle_{\rm del}.
$$
展开 $L$，逐个将 $p$ 枚负荷沿路接到正荷或场。前者的正荷可选，后者已含场强求和。每条路的总质量至多为一个固定的角二点或单点均值乘收缩常数，沿路削弱后的余荷读数由圆周 Ginibre 至多为原半径的同一读数，可有两种符号。每步在有 $q$ 枚负荷时至多有 $j+q+1$ 种终端选择，累计至多 $C_j^p(j+p)!$。留下至少 $j$ 枚正荷，若超过 $j$ 枚，再按同号比较去掉多余的。选取留下哪 $j$ 枚以及被消去标签的系数和只花 $C_j^p$，因 $j$ 固定且 $f+\sum_l J_{il}$ 有界。这就得到所述上界。代回级数后各项合计至多为 $p=0$ 的项乘固定常数。
本点角配分分母只变有界倍。以上把其余长度积分回来仍可用，因给定 $v$ 的其余长度未归一化权中，只有角配分读 $v$。

在 $0<v\le1$，单点参数求导给
$$
  F_i'(v)=\frac f{2v}\partial_f
      \left(f C_1(v)+\sum_l J_{il}\langle X_i X_l+Y_iY_l\rangle_{a_i=v}\right).
$$
对混合的硬、软圆周模型，上式非负由角 Ginibre 和长度 FKG。横向二点随 $f$ 不增，而同号一、二次荷的 $f\partial_f$ 导数至多为自身的一倍、两倍。理由同[软先验的单点比较](binary.md#单点比较)，指定 $i$ 的长度只在该点恢复普通圆周。其余点在 $k_l=1/2$ 的单点比较中，$e^{t a_l}$ 所添的第二符号平方长度因子仍有非负幂级数，故对任意 $t\ge0$ 有同样的单调性。稳定性则给硬点用普通圆周的单点逼近，给软点施加自环的正负荷配对算子。因而
$$
       F_i'(v)\le
          \frac{f C_1(v)+\sum_l J_{il}
                     \langle z_i z_l\rangle_{a_i=v}}{v}
             \le C\,\frac{C_2(v)}{v^2}\le C C_2^* .
$$
中间一步是[角荷二的普通度数 (4)](../disorder/average.md#微分后的路径传播)，先给定其余长度应用再积分。

本点 $b_i$ 的边缘密度是 $b^{k_i-1}e^{-t b}$ 在 $(0,1)$ 上归一后的密度乘以统一有界且有正下界的函数，因为本点普通作用有界。对未乘这个函数的变量 $B$，写
$D=e^{-t}/\int_0^1 b^{k_i-1}e^{-t b}\,db$。分部给
$$
         t\mathbb E B=k_i-D,\qquad
         t\mathbb E B^2=(k_i+1)\mathbb E B-D,
         \qquad t\operatorname{Var}B\le\mathbb E B .
$$
故 $\operatorname{Var}(a_i)\le C r_i/t$。将 $f\operatorname{Cov}(a_i,S)$ 写成 $\operatorname{Cov}(a_i,F_i(a_i))$，用已证导数界即得 (3)。

## 把单点参照读数还原到真实半径

对 $j=1,2,3$，有
$$
 \begin{aligned}
  \mathbb E_t[W_i C_j^*]
      &\le C\,\mathbb E_\lambda\!\left[
          \bar W_i(a)\frac{\mathbb E[z_i^j\mid a]}{a_i^j}\right]
          \le C_j M^{j+1},\\
  \mathbb E_t[W_i C_j^*\mathbf1_{r_i<\epsilon}]
      &\le C_j\epsilon^{d/2} M^{j+1} \qquad(0<\epsilon<1/4).
 \end{aligned}                                                       \tag{4}
$$
第一步先固定 $n$ 用 (3) 的第一式，再固定 $a$ 取 $W_i$ 的条件均值。为去掉分母，先对完整配对式按项去掉 $a_i^j$，因活动普通端至少有 $j$ 枚，Beta 积分只多付一个本点普通度数的固定多项式。[指定跨线数](../pressure/interval.md#指定跨线数)用零条跨线及局部放大，或直接同号上界，给出 $O(M^{j+1})$。这里每一项被动标记只有一枚 $Z$ 外腿，它与 $z_i$ 正交，故均去场端。常数项用 $f M^j\lesssim M^{j+1}$。

第二行在 $r_i<\epsilon$ 处可同时限制 $b_i\le2\epsilon$，因给定 $n$ 时此事概率至少一半。用指定 $a_i$ 的 (3) 第一式即可保留该限制并将 $C_j^*$ 换为实际角矩除以 $a_i^j$。固定其它长度时，被动分子随 $b_i$ 不减，活动块除以 $a_i^j$ 后与中等长度时的值可比，故该部分相对全积分至多 $C_j\epsilon^{d/2}$。这就证明了 (4)。

## 在任意固定倍时间上截断

令 $\mathcal E_s$ 在 $[s,2s]$ 上均匀再取原表平均。由[按被动轴接回的前缀](dual.md#给所选高斯轴加均值)及全方差，每个 $t$ 有
$$
       \mathbb E_t[\widehat s_i m_i\kappa_i]\gtrsim u^{16},
          \qquad W_i\le\widehat s_i\le(t/t_0)W_i .
$$
这里只用恒等式，未用依赖时间上界的比较常数。于是 (3) 给
$$
       u^{16}\lesssim\mathcal E_s[W_i m_i\,t\kappa_i]
                   \le C\mathcal E_s[W_i m_i C_2^*].
$$
由 $m_i\le C_1^*$、$C_2^*\ge (C_1^*)^4$ 和 $C_3^*\ge C_1^*(C_2^*)^2$，最后的均值按 (4) 至多 $C u^{16}$。像[同表响应](pressure.md#在同一张表上)那样截断，先舍去 $m_i/u$ 过小、$C_1^*/u$ 过大、$C_2^*/u^4$ 过大，再由 (4) 第二行舍去 $r_i$ 过小，最后舍去 $t\kappa_i/u^4$ 过小。留下
$$
        m_i\asymp C_1^*\asymp u,\qquad
        C_2^*\asymp t\kappa_i\asymp u^4,\qquad r_i\gtrsim1 ,
$$
该事件的 $\mathcal E_s$ 下 $W_i$ 加权质量与 $u^{11}$ 同阶。

另一方面，[Poisson 鞅的二次变差](diagonal.md#逐点的-poisson-记录)在不把 $r_i$ 替换成常数时给
$$
                        \mathcal E_s[r_i\kappa_i^2]\le C u^{16}/s .
$$
故保留事件的普通概率至多 $C s u^8$。再要求 $W_i\ge c_1u^3/s$ 仍保留固定比例。此处给定 $n$ 后 $x_i(a)$ 的均值是 $m_i$，四次矩至多为 $C_2^*$，由 Hölder 可再要求 $x_i(a)\ge cu$，仍保留固定比例。给定 $a$ 后对凸函数 $(W_i-c_1u^3/(2s))_+$ 用逆向鞅，便将这段时间的平均下界传到起始时刻，得到 (1)。

最后由 (1) 在 $s=u^{-2+\delta}$ 得到
$$
    \mathbb E_s[\mathbf1_H W_i\log(W_i/M)]
                                     \gtrsim_\delta u^{11}\log(1/u).
$$
其中负部至多 $CM\lambda(H)\le C u^{11}$。按[两种熵的分解](radius.md#三四分量的两种可能)，三、四分量真实被动权的熵假设使来自 $\bar W_i$ 的贡献为小量，余项即为 (2)。
