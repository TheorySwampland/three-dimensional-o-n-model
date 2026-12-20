# 扣除增长内球后，两个泡图的乘积仍至少为对数平方

**研究稿，待复核。** 三维零场最近邻铁磁 XY，取 $\beta_\chi$ 的自由态，$z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_x\bar z_0\rangle$、$K(x)=\langle z_x^2\bar z_0^2\rangle$。$P(x)$ 是从零出发的[普通单端链](ordinarybubble.md)访问 $x$ 的概率。固定端点先取自由盒穷竭极限，再将远端送至无穷，最后才放大观测区域。用最大范数。对 $1\le s<R$ 置
$$
 B(s,R)=\sum_{s<|x|\le R}G(x)^2,\qquad
 D(s,R)=\min\left(\sum_{s<|x|\le R}K(x),\
                         \sum_{s<|x|\le R}P(x)^2\right).
$$
后一个和是两条独立普通单端链在环带内不同交点数的均值。

## 结论

存在模型常数 $c,\nu>0$，使一切充分大 $R$ 取 $s=\exp((\log R)^\nu)$ 时都有
$$
                \boxed{\quad B(s,R)D(s,R)\ge c\log^2 R .\quad}         \tag{1}
$$
更精确地，对每个 $\epsilon>0$ 存在固定 $0<\alpha=\alpha(\epsilon)<1$，使 $s=R^\alpha$ 时
$$
 \boxed{\qquad
     \left(\frac{B(s,R)}{\log R}\right)^{1+\epsilon}
                       \frac{D(s,R)}{\log R}\ge c_\epsilon .
 \qquad}                                                              \tag{2}
$$
[以前的环带下界](annularbubble.md)给普通泡图的三次幂，适用于更宽的 $\alpha$ 范围且有严格发散。这里将三次降到任意接近一次，代价是要求 $\alpha$ 充分小。式 (1) 将[整球乘积下界](kernelgain.md)中的两个内球同时删去，删去的部分本身也可以随 $R$ 发散。

## 环带上的单步估计

先取 $s=2^m$、$R=2^n$，$m\ge1$。下文 $m$ 也可取比实际内球更大的整数指标。沿用[完整浅层估计](fulldepth.md)的 $A_j,v_j,L_j,V_j,q_j,Y_R,\delta$，特别 $Y_R$ 为轴向加权和，$\eta=1/4$。置 $a_j=2^{3j/2}G(2^je_1)$。令
$$
 b=12(m+c_0),\quad W_t=\sum_{j=b}^t a_j^2,\quad
 D=D(2^m,2^n),\quad B=B(2^m,2^n),
$$
$c_0$ 为足够大的固定正整数。空和按零计。每层一范数壳 $2^{j-1}<|x|_1\le 2^j$ 的点有 $G(x)\ge G(2^je_1)$，当 $j\ge b$ 时该壳在环带内。所以 $W_n\le C B$。

首先对每个 $b\le t\le n$，
$$
                        q_t^2 W_t\lesssim D .                       \tag{3}
$$
实际上，$a_j\lesssim L_j$ 且 $q_t\lesssim q_j$ 对 $j\le t$，于是左边至多 $C\sum_{j=b}^t V_j^2$。每个 $j$ 选取达到 $V_j$ 最大值的 $l\le j$，有 $V_l=v_l$。若 $l\ge m+c_0$，按 $l$ 求和每个这样的纪录只付 $C v_l^2$。由[荷二纪录下界 (2a)](kernelvisit.md)，在
$$
                   2^{l-2}<|x|_1\le2^{l-1}
$$
上 $P(x)^2\gtrsim K(2^l e_1)$，且 $K(x)\ge K(2^l e_1)$。这些壳互不相交，在所求环带内。故这一部分至多 $C D$。

若 $l<m+c_0$，则 $v_l^2\lesssim 2^l$ 由 $K\le G^2$ 与红外界得到。这些早期纪录合计至多
$$
      C\sum_{j\ge b} 2^{m+c_0}2^{-(j-m-c_0)/2}\lesssim 2^{-2m}.
$$
而 $D\gtrsim2^{-2m}$。对 $K$ 在 $2^{m+1}<|x|\le 2^{m+2}$ 用[荷二轴下界 (11)](../infrared/sector.md) $K(ue_1)\ge u^{-4-o(1)}$ 和位置比较。对 $P$，链必穿过这些球面，所以该环中 $\sum P\gtrsim2^m$，再用 Cauchy–Schwarz 即可。这就证明了 (3)。

其次存在固定 $C_0$ 使 $C_0 b\le t\le n$ 时，
$$
            W_t\gtrsim t/q_{l(t)}\gtrsim t,\qquad
                          l(t)=\lfloor\delta t/2\rfloor .            \tag{4}
$$
为证，令 $Z_i=2^{-i/2}Y_{2^i}$。由[完整浅层 (1)](fulldepth.md)，$a_i Z_i\gtrsim1/q_{\lfloor\delta i\rfloor}$。轴值不增给 $a_i\lesssim Z_i$，故
$$
                     Z_i\gtrsim q_{l(t)}^{-1/2}
                       \qquad(\lceil t/2\rceil\le i\le t).
$$
此处仍用平滑荷比的单向比较。把 $Y$ 的和在 $2^b$ 截开后，
$$
 Z_i\le 2^{-(i-b)/2} Z_b
                     +C\sum_{j=b}^{i-1} 2^{-(i-j)/2} a_j .
$$
由红外界，$Z_b\lesssim2^{b/2}$，故对充分大的固定 $C_0$，首项至多为下界的一半，这里用 $q_{l(t)}\lesssim1$。将余下几何卷积平方并对 $i$ 求和得到 (4)。

## 保留同一内球反复迭代

若 $t$ 和 $l(t)$ 均至少 $C_0 b$，由 (3)–(4)
$$
            \frac{W_t}t\gtrsim\sqrt{\frac{W_{l(t)}}D}.
$$
取 $t_0=n$、$t_{j+1}=l(t_j)$，$\lambda=\delta/4$。只要 $\lambda^k n\ge C_0 b$，就可取 $t_j\ge\lambda^j n$ 至 $j=k$，增大 $C_0$ 吸收取整。迭代并在末步用 $W_{t_k}\gtrsim t_k$，得到
$$
   \frac{B}n\gtrsim \frac{W_n}n
    \gtrsim \prod_{j=1}^k(t_j/D)^{2^{-j}}
    \gtrsim (n/D)^{1-2^{-k}} .                                        \tag{5}
$$
常数与 $k,m,n$ 无关，因为 $\sum_{j\ge0}2^{-j}$、$\sum_{j\ge1}j2^{-j}$ 都有限。全程用同一个 $D$，同一个被扣除的内球。

给定 $\epsilon>0$，固定 $k$ 使 $1/(1-2^{-k})\le1+\epsilon$。取 $\alpha>0$ 充分小使 $12 C_0\alpha<\lambda^k/2$，令 $n=\lfloor\log_2 R\rfloor,m=\lceil\alpha\log_2 R\rceil$。由 (4) 有 $B/n\gtrsim1$，故 (5) 即给 (2)。

为得 (1)，取
$$
      0<\nu<\frac{1}{1+\log_2(1/\lambda)},\qquad
      m=\left\lceil(\log R)^\nu/\log 2\right\rceil,\qquad
      k=\lceil\log_2(m+\log(2n))\rceil .
$$
此时 $\lambda^k n/(m+c_0)\to\infty$，故 (5) 有效。由 $D\gtrsim 2^{-2m}$，
$$
                  BD/n^2\gtrsim(D/n)^{2^{-k}}\gtrsim1 .
$$
两个取整后的环带都包含于原题所取环带，扩大求和即完成证明。

还有一个由实际普通泡图决定的内半径。记 $\mathcal B_R=\sum_{Q_R}G^2$。若整数 $k\ge1$ 满足
$$
 2^k\ge 1+\log_+(\mathcal B_R/n),\qquad
       12 C_0 (m+c_0)\le\lambda^k n,\qquad \log_+x=\max(0,\log x),
$$
则 (5) 同样给 $B(2^m,R)D(2^m,R)\gtrsim n^2$。确实解出 $D$ 后只多损失 $(B/n)^{1/(2^k-1)}$，此量有一致上界。比如 $\mathcal B_R\le(\log R)^C$ 的尺度上，(1) 的内半径可提高至 $\exp[c_C\log R/(\log\log R)^{\log_2(1/\lambda)}]$。

临界性来自完整浅层估计、荷二纪录下界、红外及荷二轴下界。这里对固定正 $\alpha$ 尚未把 (2) 中的 $\epsilon$ 去掉。即使得到该端点，环带宽度仍随 $R$ 增长，不能直接推出固定倍率外壳占据普通泡图的固定份额。
