# 非磁自三点严格正时的速度方向

**实变量及原格研究推导，待复核。** C206 沿用 [C205 (1)–(2)](strip.md#结论)，附加 $c>0$。$M$ 可以是向量。只用这两式和 $D$ 一致有界，所有导数按局部绝对连续及几乎处处不等式读取。在 $[0,T]$ 上记
$$
    I(r)=\left\{t:\min\left(\int_0^t v,\int_t^T v\right)>r\right\},
              \qquad R=\sup_{[0,T]} |h|+H^{-6}.
$$

## 结论

给任意固定小 $\varepsilon>0$，将 C205 中的小量取充分小、$H$ 取充分大。则存在 $C_\varepsilon$，使得在 $I(C_\varepsilon R)$ 上
$$
 \boxed{\begin{gathered}
                h>0,\qquad |q|< c h/8,\qquad
                     -5c h/8<d<-3c h/8,\\
            |X|\le\varepsilon |M|+p^{-10},\qquad
          |V-P_{\rm m}V|\le 2\varepsilon v+C p^{-10}.
 \end{gathered}}                                                       \tag{1}
$$
实际固定小邻域内的 $R$ 随初端及 $H$ 趋于无穷而消失。取 $\varepsilon$ 后才固定该邻域。结论不用 $\sup|d|$ 趋零，不限制全段的总长。

## 小速度朝近端

记 $\delta=c/8$，在 $|q|\le\delta |h|$ 使用 C205 (2)。若某点 $s$ 在此范围且 $|h(s)|\le 1/p(s),\ v(s)\le p(s)^{-10}$，则
$$
                        s\notin I(C_2 H^{-6}).                       \tag{2}
$$
取 $p_0=p(s)$，从 $s$ 走向最近的端点，记行走时间为 $l$，$p=p_0-l$。在这一路上不再要求 $|q|\le\delta|h|$。由 $u=|P_A V|$ 及激发速度界有 $v\le2u+C\tau$。用固定投影和 C205 第一行，
$$
      \partial_l u\le k u+C_3 u^2+C_3\tau,\qquad
        k=2\|P_A D\|,\quad
                  |\partial_l k|\le C_3(u+\tau),\qquad k(0)\le C_4/p_0 .
$$
故 [朝近端估计 (4)](../comparison/stop.md#朝近端估计) 仍给 $u\le C_5 p^{-7}$。只须将该处积分上盖的一换成 $C_4$，自举常数相应乘固定倍数，得 (2)。

## 先去掉快区

对 $\sigma=\pm1$ 置 $L_\sigma=\sigma q-\delta h$。在 $L_\sigma\ge0$ 处，
$$
             -\sigma h'\ge c_6 v-C_6\tau,\qquad
                  L_\sigma'\ge c_6 v-C_6\tau .                       \tag{3}
$$
确实 $h\ge0$ 时有 $\sigma q\ge\delta h$，C205 (1) 给 $v\lesssim |q|h+\tau$，继而 $-\sigma X\ge c_7 v-C_7\tau$。$h<0$ 时 $v\lesssim\tau$，同式亦成立。因为 $L_\sigma'=-(\sigma c/2+\delta)X+o(v)+O(\tau)$，得到 (3)。

从任意 $L_\sigma(t)\ge0$ 出发，取向右保持此不等式的最大闭段 $[t,s]$。第一式给 $\int_t^s v\le C_8 R$。若 $s=T$，$t$ 不在 $I(C_8 R)$。否则 $L_\sigma(s)=0$ 且 $v(s)\le C_9\tau(s)$。说明最后一句，包括 $s=t$ 的可能。在 $L_\sigma=0$ 时 $|q|=\delta|h|$，由 C205 及 $h\ge-C\tau$ 有 $v\ge c_9 h^2-C_9\tau$。若 $v(s)$ 比 $\tau(s)$ 大充分多，则 $h(s)>0$，在 $s$ 两边的一个小开段都保持 $\sigma q>\delta h/2$ 和 $v>C_{10}\tau$。在该更宽的区域同样有 (3)，只改变常数。选定 $C_{10}$ 后 $L_\sigma$ 在此严格递增，与最大性矛盾。故 $|h(s)|\le C_{11}\sqrt{\tau(s)}$，(2) 可用。

这样 $t$ 若已在 $I(C_{12}R)$，$C_{12}>C_8+C_2$，$s$ 必也在 $I(C_2H^{-6})$，矛盾。故在 $I(C_{12}R)$ 中两个 $L_\sigma$ 都严格负，证得 (1) 首行。

## 慢区中的前向增长

在上述开段置 $G=|X|-\varepsilon |M|$。在 $G>0$ 处有 $v\le C_\varepsilon(|X|+\tau)$，$X$ 不为零。由 $-d\ge 3c h/8$ 及 C205 (2)，将小门槛收紧后得
$$
       \frac{d}{dt}|X|\ge c_{13} h |X|-C_\varepsilon \tau,\qquad
                 G'\ge c_{13} h |X|-C_\varepsilon\tau .             \tag{4}
$$
任意保持 $G>0$ 的区间内 $X$ 同号，故由 $h'=X+o(v)+O(\tau)$ 得 $\int v\le C_{14,\varepsilon} R$。在距两端绝对长度大于 $(C_{12}+2C_{14,\varepsilon})R$ 的 $t$ 处，若 $G(t)>0$ 且 $v(t)>p(t)^{-10}$，向右必先在开段内遇到 $G(s)=0$。

由 (4) 第二式及连续性，$h(s)|X(s)|\le C_\varepsilon\tau(s)$。否则 $G$ 在 $s$ 之前的一段严格递增。因 $G(s)=0$，仍有 $h(s)v(s)\le C_\varepsilon\tau(s)$。再用 $v(s)\le C(h(s)^2+\tau(s))$，
$$
                     v(s)\le C_\varepsilon p(s)^{-200/3}.
$$
(2) 迫使 $h(s)>1/p(s)$。下文要排除接近右端时余量的增长可能淹没起点。

记 $P=p(t),\ S=p(s)$。由 (4) 第一式和 $|X(t)|\ge c_\varepsilon P^{-10}$，
$$
         c_\varepsilon P^{-10}
             \le C_\varepsilon\big(S^{-200/3}+\min(P,S)^{-99}\big).
$$
这里 $p$ 在两半各单调且斜率模一，故区间上的尾积分只取决于两端较小者。$H$ 充分大时必有 $S<P^{1/3}$，特别 $s-t\ge P/2$。从 $s$ 向左，在 $h\ge h(s)/2$ 的区间由 (4) 积分得
$$
         \int |X|\le C_\varepsilon h(s)^{-1}
                                (S^{-200/3}+S^{-99})=o(1/S).
$$
在此 $|h'|\le C_\varepsilon(|X|+\tau)$，故 $h\ge h(s)/2$ 一直保持到 $t$。再用 (4) 第一式的积分因子，
$$
   |X(t)|\le e^{-c_{15}(s-t)/S}|X(s)|
              + C_\varepsilon\int_t^s e^{-c_{15}(r-t)/S}\tau(r)\,dr .
$$
前 $P/4$ 长的尾积分为 $O(P^{-99})$，剩余部分和端点项至多为 $C_\varepsilon e^{-c_{16}P^{2/3}}$。这与起点下盖矛盾，证明 (1) 第二行。

这里 (2) 既处理从快区返回慢区时的低速边界，也处理慢区内 $h$ 很小的转向。没有把 $X/v$ 的导数延伸到 $v=0$。
