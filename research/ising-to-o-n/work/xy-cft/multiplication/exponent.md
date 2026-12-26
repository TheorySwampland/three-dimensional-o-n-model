# 伸缩场同号磁团的全部主幂

**条件定理，研究推导待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[全格距非零磁极限 W](../normalization.md)，另用[标准柱曲率一致有界 H](../../os/vector/twist.md)。不预设共形、正场压强检验或真实高荷的极限。对[同号窗的镜面范数](../twoleg/width.md#两团的后果)写
$$
     a_t=\sqrt{E[z_0\bar z_{te_1}]},\qquad
     A_j(h,t)=\frac{N_j(h,t)}{a_t^j},\qquad A_0=1 .
$$
对每个 $b\ge C_*$ 有
$$
     A_j^*(b)=\lim_{t\to\infty}A_j(\lfloor bt\rfloor,t)>0 .
$$
这里 $C_*$ 是宽度引理的几何常数。由 W 有体积磁窗的联合收敛及矩收敛，盒边移动的误差用普通二点可积性及复 Wick，正下界用[宽度 (4)](../twoleg/width.md#两团的后果)。

则所有非负整数 $j$ 都有有限极限
$$
 \boxed{\begin{aligned}
   p_j&=\lim_{b\to\infty}\frac{-\log A_j^*(b)}{\log b},
       & p_0&=0,\quad p_1=\Delta,\quad p_2=D_2 ,\\
   p_{j+1}-2p_j+p_{j-1}&\ge0\quad (j\ge1),
       & p_j&\ge\lambda_j,\qquad p_j/j\to\infty .
 \end{aligned}}                                                     \tag{1}
$$
$D_2$ 是[二荷维数](../pole/exponent.md)，$\lambda_j$ 是[硬角谐波一致指数](../smoothing/ladder.md)。在严格凸点 $j$ 上还有 $b^{p_j}A_j^*(b)\to c_j\in(0,\infty)$。

因此在磁场极限中，先固定间距，再缩小同号团的尺度，有[相邻阶增量](../twoleg/angle.md#只要求对数尺度的增长率)的主幂 $\nu_j=p_j-p_{j-1}-\Delta$。该命题的极限次序尚不同于原格上的 $t\to\infty,\ h/t\to\infty$ 联合极限。

## 同号方向随镜距的变化

以二为底取对数。令
$$
 f_j(n)=-\log_2 A_j^*(2^n),\qquad
 g_j(n)= f_{j-1}(n)+f_{j+1}(n)-2 f_j(n).
$$
取 $n$ 足够大。固定 $j$ 后有常数 $C_j$ 使
$$
 \begin{aligned}
  |f_j(n)|&\le C_j n,\qquad
     |f_j(n+1)-f_j(n)|\le C_j,\qquad g_j(n)\ge-C_j,\\
  |f_j(n+2)-2f_j(n+1)+f_j(n)|&\le C_j 2^{-g_j(n)} .
 \end{aligned}                                                      \tag{2}
$$
第一行分别用宽度引理、将宽度从 $t$ 加倍到 $2t$ 的比较及 $a_{2t}/a_t\to2^{-\Delta}$、[相邻阶 (3)](../twoleg/angle.md#两项无条件的形状约束)。同一式的第二项又给出
$$
                \liminf_{n\to\infty} f_j(n)/n\ge\lambda_j .         \tag{3}
$$
确实左侧在该项中用的是 $a_h$，换到 $a_t$ 时须加回 $j\Delta$。

为证第二行，先在格上取 $h=2^nt$，记平面反射范数为 $\|\ \|_h$，$V_t=U_t^j/a_t^j$，其中 $U_t$ 是 $Q_t$ 上的均匀概率磁窗。由[夹角 (1)](../twoleg/angle.md#夹角)、同宽度比的可比性及归一化内积非负，
$$
 \left\|\frac{V_t}{A_j(h,t)}-\frac{V_{2t}}{A_j(h,2t)}\right\|_h
 \le C_j\frac{A_{j-1}(h,t)A_{j+1}(h,t)}{A_j(h,t)^2}.
$$
关于 $2h$ 的范数不大于关于 $h$ 的范数，由同一整层上的正转移收缩。分别取两项的新范数再相减，得
$$
 \left|\frac{A_j(2h,t)}{A_j(h,t)}-
        \frac{A_j(2h,2t)}{A_j(h,2t)}\right|
 \le C_j\,\frac{A_{j-1}(h,t)A_{j+1}(h,t)}{A_j(h,t)^2}.              \tag{4}
$$
先固定 $n$，令 $t\to\infty$，左边两项的极限由第一行都离零有固定余量。取对数得
$|f_j(n+1)-2f_j(n)+f_j(n-1)|\le C'_j 2^{-g_j(n)}$。将 $n$ 前移一格，再用第一行于相邻三荷，即为 (2)。

## 不收敛的荷数区间

置 $l_j=\liminf_n f_j(n)/n,\ u_j=\limsup_n f_j(n)/n$。$u$ 凸，因为 $2f_j(n)\le f_{j-1}(n)+f_{j+1}(n)+C_j$。另有
$$
           l_j<u_j\quad\Longrightarrow\quad
                        2l_j\ge l_{j-1}+l_{j+1}.                    \tag{5}
$$

反设右侧失败。取 $\eta>0$ 使 $4\eta<\min\{l_{j-1}+l_{j+1}-2l_j,u_j-l_j\}$。于是每个充分大的 $n$，若 $f_j(n)/n<l_j+\eta$，就有 $g_j(n)\ge c n$，$c>0$ 固定。考虑该严格不等式成立的极大连续整数区间 $\{a+1,\ldots,b-1\}$，取 $a$ 充分大。$b$ 有限，由上极限知。此时 $f_j$ 在 $[a,b]$ 距其端点线性插值至多
$$
     C\sum_{m=a+1}^{b-1}(m-a)2^{-c m}\le C'2^{-ca}.
$$
确实二阶差的反演核为 $(\min\{n,m\}-a)(b-\max\{n,m\})/(b-a)$，由逐次求和即得。端点处 $f_j(n)\ge(l_j+\eta)n$，故区间内亦有 $f_j(n)\ge(l_j+\eta)n-C'2^{-ca}$。这同趋于下极限的子列矛盾，得到 (5)。

若 $l_j<u_j$ 有解，取包含某一解的极大连续整数区间。其左端以前至少有 $0$，且区间不能向右无穷延伸，否则按 (5) 下极限列沿该尾巴至多线性增长，同 (3) 及 $\lambda_j/j\to\infty$ 矛盾。故存在 $a<b$，在 $a<j<b$ 时下极限列凹、上极限列凸，而 $a,b$ 处重合。用同一条弦即有 $l_j\ge u_j$，矛盾。此证法无需事先给出有严格间隔的荷数。

## 任意倍率和严格凸点

平面转移收缩使 $A_j^*(b)$ 随 $b$ 不增，所以 $f_j(n)/n$ 的极限给出全部倍率的 (1)。$j=1$ 用普通二点纯幂，$j=2$ 用[双端融合 (1)–(2)](../pole/exponent.md#结论)，取其格半径 $r$ 对应本页 $t/3$、$R$ 对应 $h/2$，或用固定倍率宽度比较换回二进半径。

若 $\delta=p_{j-1}+p_{j+1}-2p_j>0$，则 $g_j(n)\ge\delta n/2$ 于充分大 $n$。由 (2) 求和，有 $f_j(n)=n p_j+c+O(2^{-\delta n/2})$。为排除二进相位，令 $F(x)=-\log_2 A_j^*(2^x)$。在 (4) 中将 $2t$ 换成 $\lfloor 2^u t\rfloor$，$2h$ 换成 $\lfloor 2^v h\rfloor$，$h=\lfloor 2^x t\rfloor$，$0\le u,v\le1$。宽度比较常数可统一，镜距范数仍收缩。取极限所得各比值有统一正下界，由邻近的二进倍率夹逼。于是
$$
  |F(x+v)-F(x)-F(x-u+v)+F(x-u)|\le C2^{-\delta x/2}.
$$
对 $u=1$ 和任意 $v$，$F(n+v)-F(n)$ 有关于 $v\in[0,1]$ 一致的极限 $D(v)$。将一般 $u,v$ 的式子用在 $x=n+u$，得 $D(u+v)=D(u)+D(v)$ 于 $u+v\le1$。$D$ 单调且 $D(1)=p_j$，故 $D(v)=v p_j$，得所称常数极限。
