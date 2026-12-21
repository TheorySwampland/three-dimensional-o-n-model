# 临界 Wick 假设迫使的整段低能荷

取[相关体积的超界频率](volume-frequency.md)中的有限整数 $N\ge2$、临界温度 $\beta_*$ 或 $\beta_{\rm ord}$、零场选态及方差规范。沿用 W 表示每个磁场标度极限都满足四点 Wick 公式。取一个内部平面，$g$ 是该平面的体化学势增压，$e$ 是[体电荷能量](density-energy.md)。对边长 $L$ 的正方形横截面，$E_L(q)$ 记第 $q$ 荷的转移能量，真空能量归零。横向取自由或周期边界，纵向取无限长。以下为研究证明，待复核。

## 结论

用 $\underline d$ 记正整数中的下密度。置
$$
 U_i=2^{3i} g(2^{-i}),\qquad
 \sigma=\inf_{B>0}\underline d\,\{i: U_i>B\}.
$$
[频率定理 (1)](volume-frequency.md#结论)表明在 W 下，
$$
 \sigma\ge
 \begin{cases}
    1/150 &\text{任意有限 } N\ge2,\\
    1/3 & N=2,3,4,\\
    4/9 & \text{XY 自由磁化率端点}.
 \end{cases}                                                        \tag{1}
$$
总用适用的最大值。对任意 $\epsilon>0$，
$$
 \boxed{\quad
     \underline d\,\{j: e(2^{-j})<\epsilon\, 2^{-3j/2}\}
                   \ \ge\ \sigma .
 \quad}                                                             \tag{2}
$$
其实对 $\epsilon$ 取下确界就有等号。

给定 $4/3\le\alpha<2$、$0<c<C<\infty$。令 $L=2^k$，用 $\Delta E_L(q)=E_L(q)-E_L(q-1)$ 记增加一荷的能量。对下密度至少为 $\sigma$ 的指标 $k$，**同时**有两种边界、所有整数 $L\le l\le 2L$ 上的
$$
 \boxed{\begin{aligned}
   \Delta E_l(q)&<\epsilon\, l^{\alpha/2-1}
                                          &&(1\le q\le C l^\alpha),\\
   E_l(q)&<\epsilon\, q^{3/2}/l
                                          &&(c l^\alpha\le q\le C l^\alpha).
 \end{aligned}}                                                     \tag{3}
$$
指标集允许依赖 $\alpha,c,C,\epsilon$。对 $\alpha>4/3$，仅用第二行、仅一种边界和 $l=L$、甚至只保留单荷数 $q=\lceil L^\alpha\rceil$，关于 $\epsilon$ 的下密度下确界也恰是 $\sigma$。

因此给出一个原模型上的有限横截面充分条件。例如固定 $\alpha=4/3$，只要对每个充分大的二次幂 $L$，某种边界满足
$E_L(\lceil L^{4/3}\rceil)\ge c_0 L$，其中 $c_0>0$ 固定，便有无二点接触的非高斯重构子列。也可只要求这些指标的上密度严格大于一减 (1) 中的常数。此处的假设尚未证明。它只检验一个随截面变动的整数荷，不能换成先固定该荷再令 $L$ 增长。

## 一　从体压强到整段边际能量

令 $g_l$ 为有限截面上 $\sup_{q\in\mathbb Z}(\mu q-E_l(q))/l^2$。由[横截面拼接 (5)](density-energy.md#一扇区和横截面的拼接)的方块平铺，在两种边界下都有
$$
                  |g_l(\mu)-g(\mu)|\le C_\beta/l .                   \tag{4}
$$
可只取 $l$ 的整数倍为大边长。所有删边对固定荷和总荷上确界都只支付每边 $2\beta$，故 (4) 对实数 $\mu$ 一致。[整数荷凸性](charge-face.md)给 $\Delta E_l(q)$ 递增。若 $\mu>0$ 且 $g_l(\mu)>D\mu^3$，由 $E_l\ge0$ 知任何最优整数荷 $q_*$ 均大于 $D\mu^2 l^2$。最优性再给
$$
       0<\Delta E_l(q)\le \Delta E_l(q_*)\le\mu
                        \qquad (1\le q\le D\mu^2 l^2).             \tag{5}
$$
上确界由[超线性下界 (4)](density-energy.md#一扇区和横截面的拼接)取得。对体极限，若 $g(\mu)>D\mu^3$，同样有最优密度 $x_*>D\mu^2$，故由凸性和 $e(0)=0$，
$$
                   e(x)\le\mu x\qquad(0\le x\le D\mu^2).            \tag{6}
$$

在 (6) 取 $\mu=2^{-i}$，选正整数 $h$ 使 $2^{-h}<\epsilon$，取 $D=2\cdot4^h$。凡 $U_i>D$，指标 $j=2(i-h)$ 和 $2(i-h)-1$ 同时满足 (2) 的条件。两两一组保留下密度。反之若 $e(2^{-j})<\epsilon 2^{-3j/2}$，在体对偶式中取 $x=2^{-j}$、$\mu=2^{-\lfloor j/2\rfloor-h}$，则
$$
           U_{\lfloor j/2\rfloor+h}
                      \ge 2^{2h-1}(1-2^h\epsilon).
$$
对任意固定阈值先取大 $h$ 再取小 $\epsilon$，每个指标至多被读两次，便得 (2) 所述等号。

## 二　边长和荷数的同时取整

先记一条计数事实。对任意 $a>0$、固定实数 $b$，有
$$
       \inf_{B>0}\underline d\,\{k: U_{\lfloor ak+b\rfloor}>B\}
                                      =\sigma.                      \tag{7}
$$
将 $U$ 写成实变量的阶梯函数 $U_{\lfloor x\rfloor}$。由 $g$ 在正半轴不减，若 $j\le i$ 则 $U_j\ge 8^{-(i-j)}U_i$。因此在每个 $[ak+b,a(k+1)+b)$ 内只要有某一点的读数大于 $8^{\lceil a\rceil+1}B$，左端读数就大于 $B$。反向，若左端读数大于 $8^{\lceil a\rceil+1}B$，则**前一个**区间处处大于 $B$。将这些等长区间上的长度相加，初末区间的有界变化无影响。对阈值取下确界即得 (7)。

置 $a=1-\alpha/2\in(0,1/3]$，$i=\lfloor ak\rfloor+h$，$h$ 为稍后固定的正整数。对 $L=2^k,\ L\le l\le2L$ 有
$$
     2^{-h} l^{-a}\le\mu=2^{-i}\le 2^{1+a-h}l^{-a},
     \qquad l\mu^3\ge 2^{-3h}.
$$
取 $2^{1+a-h}<\epsilon\min(1,\sqrt c)$。若
$$
                U_i>C4^h+C_\beta 2^{3h},
$$
则 (4) 给 $g_l(\mu)>C4^h\mu^3$。由 $4^h\mu^2 l^2\ge l^\alpha$，(5) 给 (3) 第一行，求和得第二行。由 (7) 这些指标的下密度至少为 $\sigma$。这也是 $\alpha=4/3$ 可以保留的原因。此时 (4) 的误差和待检验能量除以面积同阶，故先在化学势端改变阈值，再用边际能量。

最后设 $\alpha>4/3$，有 $q=\lceil L^\alpha\rceil$、$E_L(q)<\epsilon q^{3/2}/L$。取上面的 $\mu$ 并令 $\sqrt2\,\epsilon<2^{-h-1}$，则 $E_L(q)\le\mu q/2$。由 (4)
$$
       U_i\ge \frac{q}{2L^2\mu^2}-\frac{C_\beta}{L\mu^3}
              \ge 2^{2h-3}-C_\beta 2^{3h} L^{3a-1}.
$$
固定 $h$ 时末项消失。由 (7) 再让 $h$ 任意大，得到单荷数的反向下密度比较。直接方向取 $c=1,\ C=2$ 即可。上述论证没有为 $\alpha=4/3$ 的单荷数给出这一反向比较。
