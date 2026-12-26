# 按删圈实际到达的深度移动半径

**原格条件推导，待复核。** 沿用[完整盒内点与尺度比](../saddle/average.md)的 W、H、$B$、$A_y=G(w,y)$ 和 $a(s)=G(w,f_s)$。$f_s$ 是 $Q_s$ 的均匀概率，有限自由原格图在 $Q_{B s}$ 内完整，外部可任意删弱，$w$ 在 $Q_{B s}$ 外。用同一上确界
$$
      M(K)=\sup_{\substack{1\le r\le s\le K r\\a(s)>0}}
                      \frac{a(r)}{a(s)} .
$$
此处 $s$ 没有上限。下述增长下限省去该文的双对数分母。

## 结论

若 $A_0\le C a(s)$ 没有统一常数，则有固定 $c>0$ 使每个充分大整数 $K$ 都满足
$$
                     \boxed{\qquad M(K)\ge c\log K.\qquad}         \tag{1}
$$
因此 $\liminf M(K)/\log K=0$ 与统一内点上界等价，且任一成立即有整个内盒中任意两点到 $w$ 的响应相互可比。最后一句可在稍小的平移盒上用内点上界，再用[逐点下界 (2)](../arm/point.md#固定起点只增加一个三点项)传递。以下未得到任何固定正幂的增长下限。

## 半径比的两个准备

假设 $\liminf M(K)/\log K=0$。对正整数 $K,L$ 有 $M(KL)\le M(K)M(L)$。在一个比值中以 $s'=\min(s,Lr)$ 分开，$s'$ 仍有足够的完整邻域。若 $a(s)>0$，盒内每点与外端都有正二点。由此每个 $\delta>0$ 都有
$$
                        M(K)\le C_\delta K^\delta .                \tag{2}
$$
确实固定足够大的 $K_0$ 使 $M(K_0)\le K_0^\delta$，再分成 $K_0$ 的各次幂。

另外，取一枚充分大的整数 $K_*$，使 $M(K_*)\le\log K_*$。于是[远处一次标记 (6)](../saddle/average.md#在远处标记一次)成立。具体地，在原来的
$$
                      D=Q_{\lfloor s/16\rfloor}
                                     +\lfloor s/2\rfloor e_1
$$
按 $\mathbf1_D/\Gamma_s$ 作[实际时间删圈](../fractal/protect.md#先读一条普通桥)。以 $A'_y=G'(w,y)$ 记所得图的响应，$a'(r)=G'(w,f_r)$，均带删后的读数振幅。由该处的精确恒等式放开保护事件，有
$$
   0\le A'_y\le A_y,\qquad
   \kappa a(s)\le A_y-E A'_y\le C a(s)
        \quad(y\in Q_{\lceil s/K_*\rceil},\ s\ge2K_*).              \tag{3}
$$
第一项逐份由 Ginibre 得到。$\kappa>0$ 可依赖 $K_*$，以下固定。

## 读出第一座还完整的内盒

固定整数 $\Lambda$ 充分大，特别令 $\Lambda\ge2K_*$ 且 $\Lambda\ge 1000 B$。对任意 $s\ge\Lambda$ 置
$$
     s_j=\max(1,\lfloor s/\Lambda^j\rfloor),\qquad
     J=\inf\{j\ge1: Q_{B s_j}\text{ 没有被动过}\}.
$$
没有这样的 $j$ 时令 $J=\infty$。取 $n=\lfloor\log_\Lambda s\rfloor$。由[越过大间隙的圈 (1)](../fractal/protect.md#单色连通上界)，有某个 $\gamma>0$ 使
$$
   \Pr(J>j)\le C_B \Lambda^{-\gamma j}\quad(1\le j\le n),
         \qquad \Pr(J=\infty)\le C'_B s^{-\gamma}.                 \tag{4}
$$
确实发生破坏须有圈同时碰 $D$ 和 $Q_{B s_j}$。$n$ 后半径已至多为固定数，第二式只需用 $j=n$。若 $J<\infty$，从 $s_J$ 重新开始取整所得的半径恰是 $s_{J+i}$，$i\ge0$。

令 $N\ge1$ 为稍后选定的大整数，定义
$$
          b(s)=\frac1N\sum_{j=0}^{N-1} a(s_j).
$$
取 $s\ge2\Lambda^N$。逐份在 $J<\infty$ 上有
$$
       \sum_{j=J}^{J+N-1}a'(s_j)
          \le \sum_{j=1}^N a'(s_j)
              +\sum_{i\ge1}\mathbf1_{\{J>i\}} a(s_{N+i}).
$$
这里允许 $J>N$。先以非负性把从第一项开始漏掉的各项都加回，新增尾项按未删图上盖。因为 $s/s_j\le2\Lambda^j$，由 (4)、$J<\infty$ 时 $J\le n+1$ 及次乘性，
$$
 \begin{split}
   E\!\left[\mathbf1_{\{J<\infty\}}\sum_{i\ge1}
                   \mathbf1_{\{J>i\}}a(s_{N+i})\right]
       &\le C_B M(2\Lambda^N)a(s)
                       \sum_{i=1}^{n}\Lambda^{-\gamma i}M(\Lambda^i)\\
       &\le C_1 M(2\Lambda^N)a(s).
 \end{split}                                                        \tag{5}
$$
末步用 (2) 的 $\delta=\gamma/2$。$C_1$ 不依赖 $N$。因此用 (3) 估计未移动前的第一份和，再用 $a(s_N)\le M(2\Lambda^N)a(s)$ 得
$$
 E\!\left[\mathbf1_{\{J<\infty\}}\frac1N
                       \sum_{j=J}^{J+N-1}a'(s_j)\right]
     \le b(s)+\left[\frac{(1+C_1)M(2\Lambda^N)}{N}-\kappa\right]a(s).
                                                                    \tag{6}
$$
固定移动一级会把保护失败概率乘上整份 $b(s)$，而 (5) 中按实际深度付费的只有尾项。

## 取上确界

沿假设中的整数 $K\to\infty$ 取 $N=\lfloor\log_\Lambda(K/2)\rfloor$。可固定一枚 $N$ 使 (6) 方括号至多 $-\kappa/2$。记 $L=M(2\Lambda^N)$。对 $s\ge2\Lambda^N$，$b(s)\le L a(s)$。再固定 $s_0\ge2\Lambda^N$ 使 (4) 的末项至多 $\kappa/(8L)$ 于 $s\ge s_0$。

令 $U_T$ 为上述图、$s\le T$ 上 $A_0/b(s)$ 的上确界，由体积比有限。对 $s_0\le s\le T$，在 $J<\infty$ 的每份图上按尺度 $s_J$ 应用 $U_T$。外部振幅吸入边，外端振幅作为公共因子，断开时两侧为零。(3)、(6) 给出
$$
       (1-\kappa/(8L))A_0-C a(s)
                       \le U_T[b(s)-(\kappa/2)a(s)] .
$$
若 $U_T>4C/\kappa$，则所有这样的图都满足
$$
                 A_0/b(s)\le
                  U_T\,\frac{1-\kappa/(4L)}{1-\kappa/(8L)} .
$$
右侧系数严格小于一，小尺度 $s<s_0$ 又由体积比控制。故 $U_T$ 有与 $T$ 无关的上界。由 $b(s)\le L a(s)$ 及小尺度的直接估计，统一内点上界成立。这证明了 (1)。逆向由逐点下界在原盒平均即可。
