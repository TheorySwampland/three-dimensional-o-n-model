# 近终点小盒首次入步以后的全部局部时间

**研究推导，待复核。** 三维最近邻临界自由 XY 固定 $\beta_\chi$。用最大范数、$Q_s(o)=o+[-s,s]^3$ 的格点、$z_j=e^{\mathrm i\theta_j}$ 及全格读数
$$
 G(i-j)=\langle z_i\bar z_j\rangle,\quad
 X_s=\sum_{Q_s(0)}G,\quad a_s=X_s/s^3,\quad
 b_s=\sqrt{\langle z_0^2\bar z_{s e_1}^2\rangle},\quad
 d_s=b_s/a_s,\quad \Gamma_s=s^3 b_s .
$$
假设只有普通二点的超一次相对增长
$$
           X_l/X_M\lesssim (l/M)^{1+\alpha}
                     \qquad(1\le l\le M),\qquad 0<\alpha<1.        \tag{1}
$$
这项输入仍开。下文给一个不依赖荷比降幂的停后估计，供[处理迟返](return.md)使用。

## 一次停步

设 $M$ 二进，$1\le r\le M/100$，$x\in Q_{2r}(o)$，$M\le |p-o|\le 4M$。取 $p\to x$ 的普通桥，按二点归一。由 $p$ 出发首次进入 $B=Q_r(o)$ 就停，$T^+$ 记从此次停留开始的实际时间。若未停，置 $T^+=0$。则存在固定 $\chi>0$ 使
$$
 \boxed{\qquad
       \mathbb E_{px}\frac{T^+(Q_{M/8}(o))}{\Gamma_M}
                    \lesssim (r/M)^\chi .
       \qquad}                                                     \tag{2}
$$
所有上界均可先在大有限自由盒内使用桥，再读自由穷竭上极限。结论允许 $x$ 在 $B$ 内，此时停步必发生。这里对**停后**时间有约束，没有推断从另一端出发必须在给定半径内积累足够时间。

由[普通历史传给二荷 (2)](../pole/history.md)及滑动红外，固定 $\max(3/2,3-\alpha)<\rho<3$ 后有
$$
 \begin{gathered}
   G(u)\asymp a_l\quad (|u|\asymp l),\qquad
   M/l\lesssim a_l/a_M\lesssim (M/l)^{2-\alpha},\\
   M/l\lesssim b_l/b_M\lesssim(M/l)^\rho\qquad(1\le l\le M).
 \end{gathered}                                                     \tag{3}
$$
按[单纪录上的停后小集 (2)、(4)](../axis/cell.md)，对所用停点及已读位置集 $\mathcal P$（含停点），有
$$
 \begin{aligned}
    \mathbb E_{px}T^+\{i\in Q_{M/8}(o):
                   \operatorname{dist}(i,\mathcal P)\le H\}
        &\lesssim \Gamma_M ((1+H)/M)^\theta ,\\
    \mathbb E_{pw} T(Q_{M/4}(o))^2 &\lesssim \Gamma_M^2
                                      \qquad(w\in Q_{M/4}(o)).
 \end{aligned}                                                     \tag{4}
$$
这里 $0<\theta<1-\rho/3$，第二行读**全程**时间。两行都允许固定两端。取 $L=M/r$，$h=\lfloor M L^{-1/20}\rfloor$。只须处理任意充分大的 $L$。以下 $H=K h$，$K$ 为充分大固定整数。

## 远离前缀时在一个标记上换端

按[实际时间切口](../../non-gaussianity/interior/damping.md)在到达步读出传递权 $d\nu$、停点 $u$ 和余平方振幅表 $q$。余图的 $G_q(v,w)$ 及 $H^q_{vw}(i)=\langle z_i^2\bar z_v\bar z_w\rangle_q$ 均带实际外腿半径 $\sqrt q$，内部边也乘两端半径。给定停步资料，
$$
            i\in Q_{M/8}(o),\qquad
                     \operatorname{dist}(i,\mathcal P)>K h         \tag{5}
$$
保证 $i+Q_{Kh-1}(0)$ 未动，且 $|i-x|\ge h$，因为 $|x-u|\le3r$。对于 $h/2\le |w-i|\le h$，
$$
   G_q(i,w)\gtrsim a_h,\qquad G_q(i,x)\lesssim a_h,\qquad
                       H^q_{xw}(i)\lesssim a_h b_h .
$$
第一式用[完整小盒内的自由二点](../../non-gaussianity/speed/arm.md)或直接用[六面截断](../../non-gaussianity/mirror/window.md)。在全格的自由逼近中，去掉离开上述盒的步列损失至多 $C a_{\lfloor Kh/2\rfloor}\lesssim a_h/K$，留下的步列切去外边时权不降，再由 Ginibre 恢复到剩余图。第三式先恢复全格再用[一枚远端 (2)](../../large-charge/onefar.md)，其二荷历史由 (3) 保证。

把[同号三角式 (3)](../../large-charge/collisionlimit.md)用于这张余图，得
$$
 H^q_{ux}(i)G_q(i,w)
      \le H^q_{uw}(i)G_q(i,x)+H^q_{xw}(i)G_q(i,u).
$$
两侧所带的振幅完全相同。三项都在同一个图上。于是沿用[未动标记换端](../../non-gaussianity/interiorbox/mark.md)的三角计算，**保留**最后的一条普通腿，
$$
       H^q_{ux}(i)
            \lesssim h^{-3}\!\!\!\sum_{h/2\le |w-i|\le h}\!\!\!
                   H^q_{uw}(i)+ b_h G_q(u,i).                     \tag{6}
$$
这里不用全格距弱极限。停后 $i$ 处的时间积分为第一项相应三点的一半，即对 $p\to x$ 的未归一桥为 $\frac12\int H^q_{ux}(i)d\nu$。规则和 (5) 不读真正终点，故右侧积分可改用 $w$ 或 $i$ 作终点。旧终点 $x$ 只用于一开始确定集合和几何常数。

## 两种新终点都能使用小盒命中

令 $\mu_{pv}$ 为未归一普通桥，$\mathcal H$ 为命中 $B$。对 (6) 涉及的 $v=w,i$，均有 $v\in Q_{M/4}(o)$ 和 $|v-o|\ge h$。由[块最大相关的小盒界 (1)](../../non-gaussianity/transport/box.md)，
$$
         \mu_{pv}(\mathcal H)
             \lesssim (r/h) a_h\lesssim a_M L^{-1+3/20}.
                                                                    \tag{7}
$$
记 $P=L^{-1+3/20}$。在 (6) 对 $d\nu$ 积分并求和 $i$。第一项固定 $w$ 以后，把满足 (5) 的 $i$ 上的时间放宽到全程在 $Q_{M/4}(o)$ 的时间，仍保留 $\mathcal H$ 和刚才的 $w$ 范围。由 (4)、(7) 和 Cauchy，该项总计至多
$$
       C (M/h)^3\,a_M\Gamma_M\sqrt P .
$$
第二项只读命中质量，对各 $i$ 用 (7)，总计至多 $C M^3 b_h a_M P$。除以 $G(p-x)\Gamma_M\asymp a_M\Gamma_M$，再用 (4) 处理未满足 (5) 的标记，得到
$$
  \mathbb E_{px} T^+(Q_{M/8}(o))/\Gamma_M
    \lesssim L^{-\theta/20}+L^{3/20}\sqrt P+L^{\rho/20}P .
$$
三个指数都严格负，证明 (2)。
