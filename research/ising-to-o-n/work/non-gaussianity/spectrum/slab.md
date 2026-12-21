# 用较宽的横向磁窗检测有限时间内的非线性预测

**研究稿，待复核。** 三维临界零场 XY 自由态，采用[荷比传递](transfer.md)的 $G,X_R,a_R=X_R/R^3$ 和 W。写 $x=(n,v)\in\mathbb Z\times\mathbb Z^2$。$P$ 为给定全部非正时间自旋的条件期望，$L_l$ 为向 $-l\le n\le0$ 上全部自旋 $z_{n,v},\bar z_{n,v}$ 的复闭线性张成空间的正交投影，横向不作任何截断。整层 Markov 性给 $P$ 在未来测试上只读零层。单用一次时间的线性投影与 $L_l$ 不同。

## 结论

在 W 下，有同一列整数 $S=S_R\ge R\to\infty$，满足
$$
 \begin{gathered}
    X_r/X_R\le C(r/R)^{3/2}\quad(1\le r\le R),\qquad
                \frac{S}{R}=o(X_R^2/R^3),\\
     \sum_{|v|_\infty\le K S}G(0,v)\le C_K X_R/R
                    \qquad\text{每个固定 }K\ge1 .                    \tag{1}
 \end{gathered}
$$
特别地，时宽 $O(R)$、横宽 $O(S)$ 的整个长方体内，全空间二点核的行和至多是 $C X_R$。给定非负非零 $b\in C_c^\infty((0,\infty))$、非零 $A\in C_c^\infty(\mathbb R^2;\mathbb C)$，令
$$
       b_n=\frac{b(n/R)}{\sum_j b(j/R)},\qquad
       f_v=S^{-1}A(v/S),\qquad
       U=\sqrt{R/X_R}\sum_{n,v} b_n f_v z_{n,v}.
$$
则对充分大 $R$，
$$
 \boxed{\qquad
    \|U\|_2^2\le C_{b,A},\qquad
         \|(P-L_l)U\|_2^2\ge\frac{c_{b,A}}{1+l/R}
                           \qquad(l\ge0) .\qquad}                    \tag{2}
$$
固定 $b$，还可让 $A$ 取任意固定有限维横向测试空间的 $L^2$ 单位球，常数对该球一致。$U$ 在 (1) 的长方体中有[渐近高斯矩](rectangle.md)，甚至允许 $S/R\to\infty$。与[上纪录处的无限过去预测](rank.md)相比，(2) 不预设没有纯接触子列，代价是只与有限时间的线性预测比较。取 $l=\lfloor TR\rfloor$，任何固定 $T$ 都有一致正下界。

困难情形是普通上纪录的三维极限恰为[有质量局域核](mixture.md#每种二点极限)。此时 $S/R\to\infty$，在横频约 $1/S$ 处，时间按 $R$ 缩放后同时能读到一个正质量和一个趋零的质量。关键在于从不将趋零的质量当作可在有限时间样本中精确看见的常数。

## 选原始半径

取固定 $5/3<\tau<2$。由[严格端点](../../large-charge/strictendpoint.md)取 $2^{-3i/2} X_{2^i}$ 趋于无穷的历史纪录 $j$。由 [W 下的增长上界 (1)](../../large-charge/conedrop.md)，在 $i\ge j$ 上最大化 $2^{-\tau i}X_{2^i}$ 的指标 $i$ 存在，且仍为前一种历史纪录。令 $R=2^i$，有
$$
       X_r/X_R\lesssim (r/R)^{3/2}\quad (1\le r\le R),\qquad
       X_s/X_R\lesssim (s/R)^\tau\quad(s\ge R),\qquad
       X_R^2/R^3\to\infty .                                         \tag{3}
$$
按[质量谱表示 (3)–(4)](rank.md#从格点轴谱到质量谱)抽取极限。因 (3)，谱无接触项且无无质量原子，故为
$$
        \phi(|p|_2^2)=\int_{(0,\infty)}
                              \frac{d\mu(\lambda)}{|p|_2^2+\lambda},
                         \qquad \mu\ne0 .                            \tag{4}
$$
允许 $\mu$ 只支撑在一个正点。

## 逐横频的转移谱

用弧度频率及概率 Haar 测度。对几乎处处的 $k\in[-\pi,\pi]^2$，
$$
 C_j(k)=\int_{-\pi}^{\pi}e^{\mathrm i j\omega}
                   \widehat G(\omega,k)\frac{d\omega}{2\pi}
       =\int_{[0,1]}u^{|j|}\,d\nu_k(u) ,
                                                                    \tag{5}
$$
$\nu_k$ 为有限正测度。这是[整层反射的两个 Hankel 矩阵](../../infrared/scale.md#频率比较)在横向 Fourier 变量中局部化的结果。对有限组时间的反射型任取横向三角多项式，再用可数个有理时间系数向量，得几乎处处的两个半正定矩阵。用 $|C_j(k)|\le C_0(k)$ 按该文的多项式内积证明 (5)。

写
$$
                   H_R(k)=R C_0(k)/X_R .
$$
另用[轴谱比较 (3)](../../large-charge/exponent.md#轴向谱的单步降幅)的 $F$。在正频率八分体内部可用逐坐标递减的连续代表，且把某坐标从 $p_i$ 增至 $p_i'$ 后，谱密度至多下降 $2(1-\cos p_i')/[2(1-\cos p_i)]$ 倍。确实，在可和的亚临界点逐坐标用 (5) 对应的 Poisson 核表示即可。该比值界给离开坐标面的局部等度连续性，按高温侧收敛及红外界辨认临界代表。故 $H_R$ 在两个坐标均正时连续，也有相同比值界。

固定 $x\ne0$，若 $Rk\to\xi$ 且 $\xi$ 两坐标都正，则
$$
         \widehat G(x/R,k)/X_R\longrightarrow
                                \phi(x^2+|\xi|_2^2).
$$
这由上述局部等度连续性及极限径向性得到。若 $\xi=0$，结论仍成立，用 $F((|x|+R|k|_1)/R)-C$ 和 $F(|x|/R)$ 上下夹逼。这里可按 (4) 同时使 $F(t/R)/X_R\to\phi(t^2)$ 在 $t>0$ 的紧集上一致成立。且当 $1\le|x|\le\pi R$ 时，不论横频，
$$
             \widehat G(x/R,k)/X_R\le C|x|^{-3/2}.                   \tag{6}
$$
由 $F(|x|/R)\lesssim X_{\max(1,\lfloor R/|x|\rfloor)}$ 和 (3) 可见。对 $\xi$ 两坐标正的情形，在 $|x|\le1$ 也有常数界，故每个整数 $j\ge0$ 有
$$
 \frac R{X_R} C_{jR}(k)\longrightarrow
      \int_{(0,\infty)}
       \frac{\exp[-j\sqrt{|\xi|_2^2+\lambda}]}{2\sqrt{|\xi|_2^2+\lambda}}
                                                       d\mu(\lambda).
                                                                    \tag{7}
$$
左边是 $(R/X_R)\nu_k$ 在 $u\mapsto u^R$ 下的推前测度 $\nu_{R,k}$ 的 $j$ 次矩。在 $[0,1]$ 上这些矩已确定弱收敛。

## 两个保持正质量的谱带

要取得如下结论。存在 $s_R\le1/R$、固定 $0<\epsilon<1/4$ 和两个有正间距的闭区间 $I_1,I_2\subset (0,1]$，使在频率方框
$$
                    E_R=[(1-\epsilon)s_R,(1+\epsilon)s_R]^2
$$
内对几乎处处 $k$ 一致有
$$
              H_R(k)\le C,\qquad
              \nu_{R,k}(I_1),\ \nu_{R,k}(I_2)\ge c>0 .              \tag{8}
$$
若 $\mu$ 的支撑含至少两个点，取 $s_R=1/R$，在 $\xi=(1,1)$ 附近用 (7)，对两个不同支撑点各取小邻域即可。取极限时可用 $I_i$ 内部的连续测试给出一致性，若失效先抽取 $Rk$ 的极限。

设只剩 $\phi(x)=a/(x+m^2)$，$a,m>0$。令 $H_*=a/(2m)$。在 $k=(1/R,1/R)$，(7) 给 $H_R(k)\to a/(2\sqrt{2+m^2})<H_*$。另一方面，对每个固定 $R$，$H_R(s,s)\to\infty$ 当 $s\downarrow0$。事实上在 $s\le\omega\le 2s$ 用 $F(4s)-C$ 从下比较，得到 $C_0(s,s)\gtrsim s X_{\lfloor1/(4s)\rfloor}\to\infty$，末步用[临界反射下界](../../os/reflection.md)。故可选 $s_R<1/R$ 使
$$
                         H_R(s_R,s_R)=2H_* .
$$
由 (7) 必有 $R s_R\to0$。取 $\epsilon$ 足够小，用谱的比值界使 $3H_*/2\le H_R(k)\le 5H_*/2$ 在整个 $E_R$ 成立。若 $k\in E_R,\ H_R(k)\to h$，则
$$
          \nu_{R,k}\Longrightarrow
                   H_*\delta_{e^{-m}}+(h-H_*)\delta_1 .              \tag{9}
$$
确实，在 (7) 的积分中将相位换为 $e^{\mathrm i jx}-1$。$|x|\ge1$ 用 (6)，$0<\delta\le|x|\le1$ 用轴谱夹逼，$|x|<\delta$ 的代价至多 $j\delta H_R(k)$。这给出 $j$ 次矩减总质量的极限 $H_*(e^{-jm}-1)$，故有 (9)。这也证明了 (8)，靠近一的区间按 $[0,1]$ 的相对拓扑取邻域。

## 控制横向面积

令 $S=1/s_R$，格点盒按向下取整理解，若改取 $S=\lceil1/s_R\rceil$，以下比较及频带极限均不变。写 $q=|k|_\infty$，有
$$
                H_R(k)\le C\max(1,s_R/q) .                           \tag{10}
$$
先在对角频率 $k_*=(s_R,s_R)$ 用 $F(|\omega|+2s_R)-C$ 从下比较，按 $F$ 的固定倍率比较得
$$
       s_R F(s_R)+\int_{s_R}^{\pi} F(\omega)d\omega
               \lesssim 1+C_0(k_*)\lesssim X_R/R .
$$
对任意 $k$，$\widehat G(\omega,k)\le F(\max(|\omega|,q))$。在 $|\omega|\ge s_R$ 用上式，其余部分用 $F(v)\lesssim(s_R/v)^2 F(s_R)$ 对 $v\le s_R$，积分即得 (10)。

于是对支在 $Q_{KS}^{\mathbb Z^2}$ 的任一横向权 $f$，
$$
      \int |\widehat f(k)|^2 H_R(k)\frac{dk}{(2\pi)^2}
                              \le C_K\|f\|_{\ell^2}^2 .              \tag{11}
$$
在 $q\le s_R$ 用 $|\widehat f|\le C_K S\|f\|_{\ell^2}$，其余用 Parseval。取两倍方盒的归一指示并保留内部位移即得 (1) 的行和估计。其余时间用 $0\le G(j,v)\le G(0,v)$。记 $Y_S=1+\sum_{j=1}^{\lfloor S\rfloor}j g(j)$。由一范数内球比较 $S^2g(\lfloor S\rfloor)\lesssim Y_S\lesssim X_R/R$。故
$$
         1\ll S g(\lfloor S\rfloor)Y_S
                 \lesssim (X_R/R)^2/S ,
$$
左侧表示趋于无穷，见[全深度 (1)](../../large-charge/fulldepth.md)和[零融合](../../xy-threshold/zero.md)。这就给出 $S/R=o(X_R^2/R^3)$。由 W 的增长上界还能取 $S\le R^{4/3+o(1)}$。

## 有限过去的线性代价

令 $b_R(u)=\sum_n b_n u^n$，取任意有限支撑的线性预测 $V=\sum_{j=0}^l\sum_v c_{jv} z_{-j,v}$，允许复系数。共轭自旋张成的空间与 $U,PU,V$ 正交。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)和反射，$\|PU\|_2^2$ 用时间 $n+n'$ 的核计算，而 $\langle PU,V\rangle=\langle U,V\rangle$。代入 (5) 得
$$
 \|PU-V\|_2^2=
  \int\frac{dk}{(2\pi)^2}\int d\nu_k(u)\,
                   d(u,k)^* B_l(u)d(u,k),
 \qquad
 \begin{cases}
 B_l(u)_{ij}=u^{|i-j|},\\
 d_j(u,k)=\sqrt{R/X_R}\,\widehat f(k)b_R(u)\mathbf1_{\{j=0\}}
                                      -\widehat c_j(k).
 \end{cases}                                                        \tag{12}
$$
对 $0\le u<1$，
$$
       \mathbf1^*B_l(u)^{-1}\mathbf1=1+l(1-u)/(1+u).
$$
例如逆型在 $x$ 上为 $|x_0|^2+\sum_{j=1}^l |x_j-u x_{j-1}|^2/(1-u^2)$，由三角乘法直接验证。故
$$
   d^* B_l(u)d\ \ge\
               \frac{|\sum_j d_j|^2}{1+l(1-u)/(1+u)} ,
$$
$u=1$ 时取等。当 $u^R\in I_1\cup I_2$，分母至多 $1+C l/R$。此外 $b_R(u)$ 在两个区间对应的值相隔固定正距，因为以 $v=u^R$ 为变量时一致趋于严格递增的 $\int b(t)v^t dt/\int b(t)dt$。$\sum_j\widehat c_j(k)$ 不能同时接近这两个值乘同一非零系数。故 (8) 和 (12) 给
$$
         \|PU-V\|_2^2\ge
           \frac{c_b}{1+l/R}
                  \int_{E_R}|\widehat f(k)|^2\frac{dk}{(2\pi)^2}.
$$
末项横频积分趋于 $|\widehat A|^2$ 对固定方框 $[1-\epsilon,1+\epsilon]^2$ 的积分乘 $(2\pi)^{-2}$，由实解析性严格正。有限维单位球上收敛一致且最小值为正。取闭包后对 $V$ 取下确界即可。$\|U\|_2$ 的上界由 (11) 和时间权总和一得到。

有限厚度是实质限制。特别在 (9) 的极限中，趋于一的谱点在时间上表现为随机常数，可由无限长过去的平均精确读出。这里没有把 (2) 当作全部过去线性预测的下界，也未将任意宽长方体的高斯矩收敛提升为全体带噪微观记录的总变差收敛。
