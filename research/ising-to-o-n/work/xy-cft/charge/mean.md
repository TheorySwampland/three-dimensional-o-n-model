# 二进尺度平均的扭转、增压和热迹

在三维最近邻铁磁 XY 模型的零外场固定 $0<\beta<\infty$。令 $R=2^i$，沿用[稀荷出现频率](../../continuity/charge-frequency.md)的标准柱固定端曲率 $T_i=\mathcal T_R$ 和化学势读数 $U_i=R^3g(1/R)$。对边长 $R$ 的周期立方体，令 $W_R$ 为一个坐标方向的绕数，$M_i(s)=\log\mathbb E e^{sW_R}$。写 $p_R$ 为每点对数配分函数，$p_\infty$ 为体压强，$H(a;b,c)$ 为[周期截面 $b\times c$ 在时间 $a$ 的归一化热迹对数](../../ising-ii/thermal.md)。

## 结论

对非负序列 $x$，记 $\mathcal A(x)$ 表示 $\sup_{n\ge2}n^{-1}\sum_{i=2}^n x_i<\infty$。下列条件等价。

* $\mathcal A(T)$。
* $\mathcal A(U)$。
* 对某一个固定 $s>0$ 有 $\mathcal A(M(s))$。
* 对每一个固定 $s>0$ 有 $\mathcal A(M(s))$。

任一项均推出

$$
 \mathcal A(F),\qquad
 F_i=2^{3i}(p_{2^i}-p_\infty),\qquad
 \mathcal A(B(D))\quad(D\ge1),                                     \tag{1}
$$

其中取偶数 $a,b,c\ge4$，

$$
 B_i(D)=\sup_{2^i\le a<2^{i+1},\ a\le D\min(b,c)}
            \frac{a^2 H(a;b,c)}{bc}.
$$

特别地，允许有孤立的大热迹。这里只给出向 (1) 的推论，没有把[一致有界时的全部等价结论](../../embedding/cover.md)原样搬到平均的情形。临界自由 XY 在 $\beta_\chi$ 是否满足这些条件仍待证明。

## 以固定倍数的回移吸收曲率的骤降

按[稀荷出现频率 (3) 至 (5)](../../continuity/charge-frequency.md#曲率的下跌)，$U_i\le C T_i$。固定任意 $A>1$，若 $T_i\ge8$ 且 $1+T_{i-3}\le A(1+T_i)$，则 $U_{i-h}\ge c_A T_i$，其中 $h=h(A)$ 固定。所用的试探荷为边长 $8R+1$ 的自由横截面上的 $\lfloor T_i/2\rfloor$。若第二个条件失败，直接用 $1+T_i\le A^{-1}(1+T_{i-3})$。合并得

$$
 T_i\le A^{-1} T_{i-3}+C_A(1+U_{i-h}).                              \tag{2}
$$

对足够大的 $i$ 起求和，移到左边后的系数 $1-A^{-1}>0$，从而 $\mathcal A(T)$ 与 $\mathcal A(U)$ 等价。又由[锁定一层和周期贴片比较 (7)](../../continuity/winding.md#全部指数矩与固定端曲率)，

$$
 M_i(s)\le C(\cosh s-1) T_{i-5}                                    \tag{3}
$$

对所有充分大的 $i$ 成立。这证明 $\mathcal A(T)$ 推出全部固定参数的条件。

## 逐次支付横向加倍的代价

固定 $s>0$。在任意矩形周期盒 $G$，记 $M_{G,j}=\log\mathbb E_G e^{sW_j}$，以 $G'$ 表示在 $j$ 方向加倍得到的双盖。由[双盖恒等式](../../continuity/winding.md#双盖恒等式)和[整数流的二次夹逼 (3)](../../continuity/cumulant.md#四阶张量)，

$$
 \begin{aligned}
 0\le a_j&=2\log Z_G-\log Z_{G'}\le 2D_{G,j}(\pi/2)
       \le\tfrac{\pi^2}{4}\operatorname{Var}_G W_j
       \le\tfrac{\pi^2}{2s^2}M_{G,j},\\
 M_{G',k}&\le 2M_{G,k}+a_j\qquad(k\ne j).                          \tag{4}
 \end{aligned}
$$

这里 $D$ 是实扭角的负对数配分比。第二行用[同号纯虚偏移双盖 (3)](../../embedding/cover.md#横向加倍下的概率比较)。这样每次传递只出现加法和固定倍数。若先以零绕数概率恢复全角一致界，再估下一次加倍，常数的增长可能破坏尺度平均。

从等边盒开始，三次加倍前各个尚未加倍方向的 $M_{G,k}$ 均至多 $C_s M_i(s)$。每次单位体积压强降低 $a_j/|G'|$。因此

$$
 0\le 2^{3i}(p_{2^i}-p_{2^{i+1}})\le C_s M_i(s),
 \qquad
 F_i\le C_s\sum_{l\ge0}8^{-l} M_{i+l}(s).                            \tag{5}
$$

右端对 $i\le n$ 求和，在 $\mathcal A(M(s))$ 下至多 $C_s'\sum_{l\ge0}8^{-l}(n+l)\le C_s'' n$。这就得到 $\mathcal A(F)$。由[逐方向压强单调性 (4)](../../continuity/winding.md#热迹和压强)，若 $d=\lceil\log_2 D\rceil$，则

$$
 B_i(D)\le 2^{3(d+1)}F_{i-d}\qquad (i-d\ge2).
$$

有限个小 $i$ 用同一压强界以及最短边至少四即可。

最后以 $\mu=s/2^i$ 在时间键上作纯虚偏移，由[横向加倍和平铺 (5)](../../embedding/cover.md#从小指数矩到三次增压)逐个 $i$ 得

$$
                  2^{3i}g(s/2^i)\le M_i(s)+F_i .
$$

这一步先加倍横截面，保留时间周期 $2^i$，再以最大本征值上界带偏移的无限时间压强，零偏移无限时间压强至少是 $p_\infty$。取固定 $h\ge0$ 使 $2^h s\ge1$，利用 $g$ 在非负半轴不减，得 $U_i\le 8^h(M_{i-h}(s)+F_{i-h})$，完成等价性。

## 同阶比较的代价

下游只需 $\mathcal A(F)$。对 $m\ge1$ 定义

$$
 L_m=1+\sum_{i\ge2}2^{-|i-\lfloor\log_2 m\rfloor|/4} F_i .
                                                                    \tag{6}
$$

由 $\sum_{i=2}^k F_i\le Ck$ 有 $\sum_{j=0}^{n-1} L_{2^j}\le C'n$，特别是 $L_m\le C''(1+\log m)$。并且

$$
 L_t\le 2^{1/4}\max(t/m,m/t)^{1/4}L_m,
 \qquad
 H(a;b,c)\le C_D\frac{bc}{a^2}L_a
 \quad(a\le D\min(b,c)).
$$

这允许直接把同阶几何上用到的常数合并，或在 $2^l m$ 级的估计后保留 $2^{-l}$ 的求和权。
