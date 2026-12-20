# 压强交比只剩两端单侧荷源同时开启的代价

取[端场锁定](lock.md)和[有向截面](current.md)的设定。$N\ge5$，固定正逆温度，端面相距 $n$，横截面积 $S$，$D=S/n$。以下取 $S\asymp n^2$。两端的外延伸长度可任意且各图保持[四图](../ising-ii/center.md#两面加场和自由端的交比)的配套。约定
$$
   W=10^{-4} n\log n,\qquad \mu=e^{6W},\qquad
       \epsilon=n^{-8},\quad M=n^{24},\quad \delta=e^{-10W}.
$$
令 $\log\xi,\log\eta$ 独立，均在 $[4W,5W]+\log\epsilon$ 上均匀。继续用 $F$ 表示中段加 $z$、左右端只加 $\xi\bar z/2,\eta\bar z/2$ 的对数配分。则
$$
 \boxed{\quad
 \mathbb E|\mathcal D F(\xi,\eta)|\le C,\qquad
 \mathbb E|\mathcal D F(\xi,0)|+\mathbb E|\mathcal D F(0,\eta)|
                          \le C D .
 \quad}                                                               \tag{1}
$$
常数不依赖外延伸长度。每盘端场都取零时，额外中段荷源不改变配分。

## 延伸场强范围

在[多项式端场锁定 (1)](lock.md)中，限制 $W\le C_0 n$ 只用于中段额外源的压强代价和总次数。这里仍有
$$
            \log (Z/Z_0)\le C S n^2,\qquad
                    \mu\sum_{i\in B}\langle z_i\rangle\le C S n^2 .    \tag{2}
$$
$Z_0$ 去掉中段额外源。确实用[角积分平移](../infrared/null.md#中段的荷数总量)，在 $B$ 取平移 $6W+1$，两端及延伸取零，中间线性过渡。对中段荷源为 $\mu$ 或 $e\mu$ 都可用这个平移。每边平移差至多 $40W/n$ 对充分大 $n$ 成立，故双曲余弦至多 $n$。另有额外源取模代价的对数至多 $|B|$。这给第一式及 $e\mu$ 时的同一上界。由对数强度的凸性和 $Z\ge Z_0$ 得第二式。

在锁定证明中，(2) 只将 $c\sum_L N_i$ 的上界改为 $C S c^2+C S n^2/M$，而 $r=n^{-6}$ 仍使补荷代价 $O(n^{-4})$。平面外实轴的指数矩对数也只增至 $O(S n^2+S\log M)$，所以该证明的 (1) 仍成立。另一方面在 $0\le t\le\delta$，左端场可以直接换成零，代价至多
$$
        C\delta S (1+\mu |B|)\le C n^{-4}
$$
且与右端实场强度无关。由[整体转动](../infrared/null.md#单侧转动)知 $0\le N_i-M_i\le2\mu|B|$，又 $0\le M_i\le1$，全部平面外坐标的均值有界。对实场强度的导数积分即得。换右端相同。

## 对数端场矩形

仍以 $u,v\in[-2W,-W]$ 表示实端场方向投影的对数，且 $d=0$。有
$$
            \mathbb E_{u,v}|P_{xy}|\le C S/W^2                        \tag{3}
$$
对所有 $x=\log t,y=\log s$ 成立。这由[切向量计算 (5)](gram.md#两端的复切向量)和[净流删缝 (1)](current.md)得到。横核的过渡带只须能放进半径 $\lceil\log_2(2+\log\mu)\rceil=O(\log n)$ 的邻域。

取 $[t_0,M]\times[s_0,M]$，在对数变量中积分 (3)，含 $M$ 的三个角点均用锁定估计。取 $t_0=s_0=\epsilon$，代价至多 $C n^{-4}+C S\log^2(n)/W^2$。取 $t_0=\epsilon,s_0=\delta$，代价至多 $C n^{-4}+C S\log(n)/W$。将 $\delta$ 换成零。每个强度 $\epsilon$ 的实端场按[只留负荷的读数](lock.md#两端只留负荷的读数)去掉多余的实方向，每图误差至多 $2S\epsilon$。这就证明 (1)。

## 剩余量的符号

置
$$
    J_{ab}(\xi,\eta)=F_{ab}(\xi,0)+F_{ab}(0,\eta)
                       -F_{ab}(\xi,\eta)-F_{ab}(0,0).
$$
由[同号计数](charge.md)，
$$
       J_{ab}(\xi,\eta)=\int_0^\xi\int_0^\eta
             -\partial_l\partial_r F_{ab}(l,r)\,dr\,dl\ge0 .
$$
它对每个参数不减。在 $0\le l,r\le \epsilon e^{5W}$ 的整个区间，取两实场强度 $\epsilon$，中段正荷 $\mu$，端投影 $l/(\epsilon\mu),r/(\epsilon\mu)$，两端正交。从[净流删缝](current.md)和去掉这两个强度为 $\epsilon$ 的实方向得到 $J_{ab}\le C S+8S\epsilon$。这不要求净流估计对于固定 $n$ 和任意 $\mu$ 都一致。

记 $Q_{n,m}=\log(Z_n Z_{n+2m}/Z_{n+m}^2)$ 为未加任何源的自由柱交比，$m$ 为每次延伸的长度。由 (1)，
$$
        \boxed{\qquad
          0\le Q_{n,m}=\mathbb E[J_{01}+J_{10}-J_{00}-J_{11}]
                                      +O(D) .
        \qquad}                                                       \tag{4}
$$
当两侧延伸相同，期望中 $01$ 与 $10$ 两项相等。因此只须对两端一齐开启负荷时的**混合损失**比较同样延伸和不同延伸。若 (4) 右侧的期望一致至多 $o(D\log n)$，则先送 $m\to\infty$，按[柱长采样](../ising-ii/prism/sampling.md#临界常数)可得固定中心平移不变。单项 $O(S)$ 与非负性本身没有达到这一要求。
