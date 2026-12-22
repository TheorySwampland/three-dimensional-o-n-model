# 普通桥真终点附近迟返的格点幂界

**研究推导，待复核。** 取[真实终点初段](../interiorbox/initial.md)的三维自由 XY、W、无纯接触及普通上纪录 $R$。用 $N=R^3,\ g=g_R,\ b=b_R,\ m=Nb$。固定一个边长为 $R$ 的固定正倍数的终点盒 $D$，起点 $z$ 与之相距 $R$ 的固定正倍数。对 $a\in D$ 的普通桥 $\mu_{za}$ 求和除以 $N g$，所得测度记为 $\mathbb M$。先在有限自由盒上计算再取穷竭上极限。记 $\mathcal P$ 为到任一未预读真实终点的停止步为止的步列，含停点 $u$，未读取其新的停留或是否终止。

存在 $P<\infty,\chi>0$，使 $R^{-1/2}\le\delta\le1$、$C_0\delta\le d\le c_0$ 时有
$$
 \boxed{\qquad
    \mathbb M\{\operatorname{dist}(a,\mathcal P)\le \delta R,\
                                |u-a|\ge dR\}
                   \lesssim d^{-P}\delta^\chi .
       \qquad}                                                     \tag{1}
$$
无停止则不计。因此从 $a$ 反读，先到达距 $a$ 为 $dR$ 的位置，其后再到距 $a$ 为 $\delta R$ 以内的质量，亦至多 $C d^{-P}\delta^\chi$，允许调整常数 $C_0$。这是[终点变差 (5)](../transport/variation.md#终点以未加权概率迟返)所用迟返事件的格点版本，幂次可以很小。

## 先保留终点附近一份时间

令 $D'$ 是将 $D$ 稍加厚的盒，与 $z$ 仍有固定比例的间隙。以 $T^+$ 表停后的实际时间。先证明
$$
        \frac1m\int
             \mathbf1_{\{\operatorname{dist}(a,\mathcal P)
                                          \le \delta R\}}
                       T_{D'}^+\,d\mathbb M
                                  \lesssim\delta^{\chi_0}            \tag{2}
$$
对某个 $\chi_0>0$。令 $E$ 为 $D$ 中距 $\mathcal P$ 不超过 $\delta R$ 的点集。由[小盒命中 (1)](../transport/box.md)，$\int |E|\,d\mathbb M\lesssim N\delta$。去掉 $|E|>N\sqrt\delta$ 的记录，费用至多 $C\delta^{1/4}$，因为 $T_{D'}/m$ 有一致二次矩。取 $e=\delta^{1/8}$、$f=\delta^{1/16}$，只须处理充分小的 $\delta$。

* 标记距已读步列至多 $C_1 e R$ 的时间由[任意停止体积 (2)](../clock/volume.md#结论)付 $C e^\gamma$。
* 标记距实际终点 $a$ 至多 $f R$ 的时间由同文的[近端矩 (3)](../clock/volume.md#近端碰撞和步列的体积)付 $C f^{5/4}$。
* 对其它标记 $y$，用[未动标记换端 (2)](../interiorbox/mark.md#每个未动标记点的相对换端)于半径 $l=\lfloor eR\rfloor$，取 $C_1$ 充分大。给定前缀后，$a$ 在 $E$ 内且距 $y$ 至少 $fR$，所以当前活动端至 $a$ 的未归一后段在 $y$ 的一访，对所有这些 $a$ 求和后，至多为
$$
                   C\frac{N\sqrt\delta\,g_{\lfloor fR\rfloor}}{X_l}
$$
乘同一前缀改用 $y+Q_l$ 上各终点的一访之和。换端时保留活动端半径，原终点半径可放大到一。$E$ 是不预读终点的集合，所以取出基数以后可放开其余限制，按前缀积分再按 $y$ 求和。近终点扩至 $D'$ 的稍大邻域，在这些完整桥上标记总和至多是该邻域的总时间，未归一积分至多 $C N g m$。前面系数由 $X_l/X_R\gtrsim e^2$ 及 $g_{\lfloor fR\rfloor}/g\lesssim f^{-3/2}$ 至多 $C\delta^{1/2-1/4-3/32}$。

于是 (2) 成立。这里不必将实际终点知晓以后的表再用于较早的停止。

## 把时间删去

取 $s$ 为 $dR$ 的小固定倍数的二进数。对 $D$ 用边长 $s$ 的格胞覆盖，重叠有界，胞的充分大倍数都不含 $z$。从 $a$ 反读至离开 $a+Q_s$ 的时间记为 $S_a$。由[真实终点统一下尾 (1)](../interiorbox/initial.md#真终点反读至第一次离盒的统一时间下尾)及该文最后的常数说明，
$$
                \mathbb M\{ S_a\le v m\}
                    \lesssim d^{-P} v^{\chi_1}\qquad(0<v\le1)
$$
对固定 $\chi_1>0$。确实将顶层从 $R$ 换成 $s$，两条尺度比较只多付 $d^{-1}$ 的固定幂，且 $m/m_s\lesssim d^{-2}$。逐胞相对界的质量之和至多 $C N g$。在 (1) 的事件上，$S_a$ 发生于停止以后，所计区域在 $D'$ 内。故 (2) 及 $v=\delta^{\chi_0/2}$ 给出 (1)。

## 反读发生迟返

反读迟返时，从 $z$ 正读到达 $a+Q_{\lfloor\delta R\rfloor}$ 的一处访问后，还须到达距离 $dR$，然后才是终端那一段 $S_a$。这次到达未必是某张预定面第一次被碰到。为保留正确的次序，先去掉 $S_a\le vm$ 和 $T_{D'}>m/v$，费用至多 $C(d^{-P}v^{\chi_1}+v)$。在 $D'$ 内的时钟依次达到 $j v m/8$ 后的下一到达步停止，$1\le j\le\lceil 8/v^2\rceil$。若 $v m\ge16$，至少有一次停止在终端那一段的前半部，前缀中已经有一次距 $a$ 不到 $\delta R$ 的访问，而且停止后仍有至少 $vm/4$ 的 $D'$ 内时间。只需逐次用 (2)，费用至多 $C v^{-3}\delta^{\chi_0}$。取 $v=\delta^{\chi_0/6}$，必要时先缩小 $\chi_0$，由 $\delta\ge R^{-1/2}$、$m\gtrsim R$ 保证所用时间大于常数。调整 $\chi$ 即得所述反读结论，不须按实际越面次数求和。
