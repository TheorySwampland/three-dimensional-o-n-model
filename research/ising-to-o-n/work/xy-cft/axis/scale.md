# 用长段与短段覆盖全部过去的同号点裂

**研究推导，待复核。** 三维零场最近邻临界自由 XY，取 $\beta_\chi$。用[单向荷比](../virial/ratio.md)的 $G,C,a_s,b_s,A_s,B_s,\Theta_s$，其中 $b_s=\sqrt{C(2\cdot0-2se_1)}$，最大范数，$X_s=s^3a_s$。取[同一批非高斯纪录](../virial/slope.md)的 $\alpha,\delta>0,\ 3-\alpha<\rho<3$ 及 $R=2^j,\ j\in\mathcal E$。需要
$$
     X_k/X_R\lesssim(k/R)^{1+\alpha},\qquad
     \Theta_k/\Theta_R\lesssim(k/R)^\delta
                         \quad(1\le k\le R).
                                                               \tag{1}
$$
不要求 $\mathcal E$ 在靠近 $R$ 的区间上有正密度。将[相对梯度](../../large-charge/relativegradient.md)的对数区间稍取宽，置
$$
 h_t=1+\log[g(\lfloor t/8\rfloor)/g(8t)],\qquad
 T(x)=|x|/h_{|x|}^2,\qquad g(t)=G(te_1).
$$

固定 $c>0$。存在 $\eta>0$ 及 $c_0>0$，使对任意两远点 $x,x'$ 满足 $T(x),T(x')\ge cR$，以及 $u,v\in Q_{c_0 R}$，有
$$
 \boxed{\qquad
 C(u+v-x-x')\lesssim
       \left(\frac{1+|u-v|}{R}\right)^\eta G(x)G(x').
 \qquad}                                                        \tag{2}
$$
两远点可重合。尤其当 $|x|\asymp R,\ |x'|\asymp R'$，$R'\ge R$ 亦为上述纪录，可直接使用 (2)，由[合格壳的普通二点与一访 (3)](../../embedding/association/residence-power.md#结论)。此外可取正下密度的 $\mathcal E_*\subset\mathcal E$，使其上任意 $|x|,|x'|\ge R$ 均满足条件。事实上取[方向损失 (3)](../virial/signal.md#实际两个方向的版本)的 $H_R\le M$，充分大的固定 $M$ 仍保留正下密度，且 $h_t\lesssim H_t\lesssim M(t/R)^{1/4}$ 对每个 $t\ge R$ 成立。

## 在一个二荷纪录处接链

由相对梯度，若 $z\in Q_{2c_0 R}$，则 $G(x-z)\asymp G(x)$，$x'$ 同理。取 $c_0$ 足够小，[定向两端 (2)](../virial/ratio.md#定向两端)还给出
$$
      \frac{P(x-z)}{G(x-z)}+\frac{P(x'-z)}{G(x'-z)}
                   \lesssim 1/\Theta_R,
$$
其中 $P$ 是普通单臂的一访。这里 $|x-z|$ 在该文原始区间的对数损失由 $h_{|x|}$ 控制，因而有效半径仍至少为 $R$ 的固定正倍数。
故[无穷远三角](../drift/cone.md#小锥和两端)给出
$$
       C(2z-x-x')\lesssim G(x)G(x')/\Theta_R .
$$

记 $\mathcal K$ 为不超过 $R$ 的二进半径中满足 $B_k=b_k$ 的那些，包含 $1$。对任意 $k\in\mathcal K$，$k\le c_1 R$，取充分小的固定 $c_1$。由 (1)，$1/\Theta_R$ 小于所需小常数乘 $1/\Theta_k\asymp b_k/a_k$。故在 $Q_{c_0 R}$ 内两点间距至多 $k$ 时，[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)适用，得到 (2) 的右侧将幂因子换成 $C\Theta_k/\Theta_R$ 的版本。再由该文的不带倍数三角式 (3)，沿盒内格线分段，每段长至多 $k$，有
$$
   C(u+v-x-x')\lesssim G(x)G(x')
         \left(1+\frac l k\right)\frac{\Theta_k}{\Theta_R},
        \qquad l=1+|u-v|.
                                                               \tag{3}
$$
只在首尾对分母作可比，故接链不产生按段数指数增长的常数。

## 跨过没有纪录的区间

设 $l/R$ 足够小，否则 Wick 即可。取 $\lambda\in(0,1/4)$。若在 $[l,R(l/R)^\lambda]$ 中有 $k\in\mathcal K$，则 (3) 和 (1) 已给出 $(l/R)^{\lambda\delta}$。否则取 $k<l$ 为最后一个纪录，$t$ 为不超过 $R(l/R)^\lambda$ 的最大二幂。则
$$
                  B_t=(k/t)^\rho B_k .
$$
而 $A_k=a_k$ 至多差常数，由合格壳估计。由 (1) 及[滑动红外](../../infrared/scale.md)，有
$$
       A_k\lesssim (R/k)^{2-\alpha}a_R,\qquad
            A_t\ge a_t\gtrsim (R/t)a_R.
$$
故由 $\Theta_t\asymp A_t/B_t$ 及单调性，
$$
 \frac{\Theta_R}{\Theta_k}
   \gtrsim (t/k)^{\rho-2+\alpha}(t/R)^{1-\alpha}
   \gtrsim \frac lk (R/l)^{1-\lambda(2-\alpha)}.
$$
最后用 $\rho-2+\alpha>1$。这正好抵消 (3) 的段数，且仍剩正幂，证明 (2)。

因此在这批半径上，[首参数与首根留数](../pole/split.md#首参数和首根留数)也直接有 $(l/R)^\eta$ 的相对亏损上界，$l$ 可取内窗直径加一，内外窗仍按 (2) 的位置条件。
