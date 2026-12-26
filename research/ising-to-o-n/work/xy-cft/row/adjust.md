# 每次硬删以后重新选正系数的代价

**研究推导，待复核。** 有限零场铁磁 XY。写 $q$ 为平方半径，$F_q$ 为带腿点积二点。用 $Z_w=\sum_i w_i\sqrt{q_i}z_i$，$w$ 可为实列。记 $\mu^q_{ij}$ 为总质量 $F_q(i,j)$ 的普通复桥，$t$ 为它的时间表。先给同号两枚根腿各自任取非负混合的四点界，再写出[完整面补偿](surface.md)的一步充分条件。

## 两根可以分开

对任意 $a,b\ge0$、实列 $w$，
$$
 \boxed{\quad
   \tfrac12\langle Z_a Z_b\overline{Z_w}^{\,2}\rangle_q
     \le F_q(a,w)F_q(b,w).
 \quad}                                                             \tag{1}
$$
和真实删时的联系要保留另一种配偶。准确地说，
$$
 \boxed{\quad
   \int F_{q-t}(w,w)\,d\mu^q_{ab}
    =\langle Z_a\overline{Z_b}|Z_w|^2\rangle_q
         -\tfrac12\langle Z_a Z_b\overline{Z_w}^{\,2}\rangle_q .
 \quad}                                                             \tag{2}
$$
确实，另一个配偶先把 $a$ 连到一枚 $w$，另一枚 $w$ 连到 $b$，反读第二条，得到 $a,b$ 各连到一枚 $w$ 的指定配偶。两枚 $w$ 相同，放开它们的配偶要求就乘二。以下硬删只用单点。

证明混合不等式时令
$$
  P(x)=\big\langle\exp(Z_x+\overline{Z_w})\big\rangle_q
$$
（实参数定义后对 $x$ 作整延拓）。由[两种平面荷源的稳定逼近](../../continuity/cone-source.md)，$P(x)$ 有实稳定多项式逼近。这里对 $w$ 没有正号要求。确实在原来的正负两组变量中取 $-\mathrm i x,\mathrm i w$，正负总次数相等，因而不改变多项式；第二组相当于在实稳定形式中把变量取为实列 $-w$，用边界特化。常数项趋一。于是对 $x=sa+tb$ 用二变量的 Rayleigh 不等式
$$
                 P P_{st}\le P_s P_t\qquad (s=t=0).
$$
可先将 $a,b$ 取严格正列。对每个逼近多项式，固定 $t=0$，$P_t(s,0)/P(s,0)$ 在上半平面虚部非正，因为沿 $t$ 的根均在闭下半平面。在零点趋近虚轴取一次导数即得不等式。取极限并用荷平衡，三项导数分别为 $\langle Z_a Z_b\overline{Z_w}^{\,2}\rangle_q/2$、$F_q(a,w)$、$F_q(b,w)$。这也说明为何两根不同时保持系数 $1/2$。

## 在每张已读图上重新优化

设 $S$ 是待删集合，$f\ge0$。以
$$
 V(q,S)=\min_{p\ge0,\ \operatorname{supp}p\subset S}
                        F_q(f-p,f-p),\qquad
 B(q,S)=F_q(f,f)-V(q,S)
$$
记剩余方差和预测方差。忽略零半径点，最优 $p$ 唯一，因正半径点上的二点核由角密度正性严格正定。令 $w=f-p$，在任意 $p_i>0$ 的点有 $F_q(i,w)=0$。从中任选一个 $i$，使用[无限时间根闭迹](../../non-gaussianity/row/erase.md#全部旧点用同一个随机改图) $\mathcal E_i$ 得 $q'$，$S'=S\setminus\{i\}$。置
$$
   H_i(g,k)=\langle z_i^2\overline{Z_g Z_k}\rangle_q,\qquad
   L_i=\mathbb E_i\!\left[F_{q'}(w,w)-V(q',S')\right] .
$$
这里 $z_i$ 是单位角，不带半径；$L_i\ge0$，因为 $q'_i=0$。有精确式
$$
 \boxed{\quad
 B(q,S)-\mathbb E_i B(q',S')
       = H_i(f,f)-H_i(w,w)-L_i,\qquad H_i(w,w)\le0.
 \quad}                                                             \tag{3}
$$
事实上 $\mathbb E_i F_{q'}(g,k)=F_q(g,k)-H_i(g,k)$，由[普通单访](../../switch/visit/ordinary.md)及硬避开得到。代入即得等式，符号由 (1) 在 $a=b=i$ 成立。另有
$$
 L_i\le \mathbb E_i\big[
   F_{q'}(S',w)^{\mathsf T} F_{q'}(S',S')^{\dagger} F_{q'}(S',w)
                      \big] .
$$
右边已经允许用任意带号调整，零点仍忽略。

因此只要对某个固定 $0<c\le1$，每张所得图中都可以在正系数点中选到一个 $i$ 满足
$$
      \boxed{\qquad L_i\le -H_i(w,w)+(1-c)H_i(f,f),\qquad}           \tag{4}
$$
便有 $\mu^q_{ff}\{\text{访问 }S\}\le B(q,S)/c$。可按所读随机图选择这个点。确实由硬删除，当前命中质量减去下一图的条件平均命中质量恰为 $H_i(f,f)$。没有正系数点时，$F_q(i,f)=0$ 于 $S$，由单访和 (1) 得命中质量为零。故至多 $|S|$ 步相加即得。若只在[完整面](surface.md#一张面)的两点源和相应实际删除历史下有 (4)，就已推出该处 (H)，进而由[提前换端](pass.md)得相对超三半增长。

这里在每个样本上求最小值，区别于先平均再作 Schur 补。[逐点 Schur 失败](../../non-gaussianity/fock/leaf.md#逐点迭代不能推广)不能直接用作 (4) 的反例。反过来，(1) 未能估计重选系数的费用，(4) 仍开。
