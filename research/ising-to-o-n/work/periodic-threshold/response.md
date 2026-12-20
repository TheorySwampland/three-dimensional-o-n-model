# 仅在近邻响应为正时比较长键

取三维最近邻、零场的单位球面铁磁，$3\le N<\infty$。沿用[盒压强](field.md)的 $P_\beta(h),M_\beta(h)$。记 $\nu_{\beta,h}$ 为均匀正场的平移不变态，$\pi_\beta$ 为零场偶周期立方体极限。令
$$
 D_{\beta,h}(r)=
  \nu_{\beta,h}(s_0\cdot s_{r e_1})-\pi_\beta(s_0\cdot s_{r e_1})
                   \qquad (r\in\mathbb N).
$$
这里的 $h>0$ 直接进入 Gibbs 指数。以下是尚待复核的必要条件，没有把所需的跨距离上界当作已知。

## 主结论

若 $a<\beta_*<b<\beta_{\rm ord}$、$a>0$，则对每个充分小的 $h>0$ 都能选 $\gamma=\gamma_h\in(a,b)$，使得写 $P=P_\gamma(h),M=M_\gamma(h),D=D_{\gamma,h}$ 时
$$
 \begin{aligned}
 &(b-\gamma) P^{4/3}\ \ge\ (b-\beta_*) P_{\beta_*}(h)^{4/3},
       &&D(1)=\frac{P}{4(b-\gamma)}>0,\\
 &D(r)\ge M^2/2
       &&(r\ge C P^{-1/3}).
 \end{aligned}                                                      \tag{1}
$$
特别取 $R=\lceil C P^{-1/3}\rceil$，则
$$
 \boxed{\qquad
 \inf_{R\le r\le 2R}\frac{D(r)}{r D(1)}
 \ \ge\ c (b-\beta_*)\left(\frac{P_{\beta_*}(h)}{h^{3/2}}\right)^{4/3}
 \longrightarrow\infty .
 \qquad}                                                          \tag{2}
$$
这个比值的倒数的每个 $1+\epsilon$ 次幂在小场端对 $dh/h$ 可积，可取可测的最大点。事实上下文是在每个最大点同时得到 (1)–(2)。假设的区间内允许一部分温度二点可和，证明不需要先排除重入。

因此，证明 $\beta_*=\beta_{\rm ord}$ 的一个充分目标是，在每个满足 $m_*=0$ 并且位于 $\beta_{\rm ord}$ 严格下侧的正紧温区，对 $D(1)>0$ 及小正场，在 (2) 的尺度范围内找到某个 $r$ 满足
$$
       D(r)\le K r\,\log^\alpha(2+r)\,D(1),\qquad 0\le\alpha<1.      \tag{3}
$$
常数可依赖温区。只在上述温区包含 $\beta_*$ 为内点时需要此比较。还可只要求对 (1) 所用的某个最大点成立。即使 $D(1)$ 在别的温度为负，判据仍适用。

## 选逆温度

零场每点压强对逆温度可微，由[磁化长度分类](../continuity/sphere.md)，各平移不变态的键能相同。正场用[唯一性](../continuity/face.md)。故
$$
                 \partial_\beta P_\beta(h)=3 D_{\beta,h}(1).
$$
确实可用有限周期压强的两侧割线夹住导数。各温度的平移不变态在所取极限下有同一个键能，紧性也给出该读数连续。

在 $[a,b]$ 最大化 $(b-\beta)^{3/4}P_\beta(h)$。函数在 $b$ 为零。因 $a<\beta_*$，$P_a(h)=O(h^2)$，而[场的积分下界 (2)](field.md#不可和时的积分下界)在 $\beta_*$ 给 $P_{\beta_*}(h)/h^{3/2}\to\infty$，故小场下最大点均在开区间内。与 $\beta_*$ 比较，再在最大点求导，得到 (1) 第一行。若要选可测的 $\gamma$，可取最小最大点。它不超过 $s\in[a,b]$ 当且仅当限制到 $[a,s]$ 的最大值与全区间最大值相等。

## 正场尺度外的所有长键

本段适用于任意固定的 $m_*(\gamma)=0$。由[零场分类](../continuity/sphere.md)，$\pi_\gamma$ 平移混合且磁化为零。用[任意块最大相关](../continuity/maximal.md)有
$$
           X_L/L^3\le C X_l/l^3\cdot l/L\qquad(1\le l\le L).        \tag{4}
$$
具体地，取边长 $4L$ 的盒，以边长 $l$ 的小盒覆盖，允许稍微扩边使之整除。小盒的轴向自旋和方差至多 $C l^3 X_l$，盒指标相距 $d$ 时协方差至多 $C l^3 X_l/(1+d)$，近的用普通 Cauchy–Schwarz。逐壳求和，覆盖大盒的总方差至多 $C(L/l)^5 l^3 X_l$。又大盒方差至少为 $c L^3 X_L$，扩大只会增加方差。得 (4)。

令 $l=\lceil P^{-1/3}\rceil$，小场时 $P\le h<1$。由[盒压强 (1)](field.md#盒子比较)，$P l^3\le8$ 给
$$
    h^2 l^3 X_l\le C,\qquad X_l/l^3\le C(P/h)^2\le C M^2 .
$$
于是用 (4) 和[轴向平均](chord.md#一轴向读数和标签链)，当 $r\ge C_1 l$，零场轴向二点至多 $C l M^2/r\le M^2/2$。

正场写 $K$ 为任意一个横向坐标的二点，$H$ 为纵向协方差。由[协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)有 $|H|\le K$，故正场点积二点 $M^2+H+(N-1)K\ge M^2$。两边相减即得 (1) 第二行。这里 $C$ 可选为只依赖于 $N$ 的常数。

将 $M\ge P/h$ 与 (1) 合用，
$$
 \frac{D(r)}{r D(1)}
       \ge c (b-\gamma)P^{4/3}/h^2\quad (R\le r\le2R),
$$
故有 (2) 及积分结论。又 $P\ge c h^2$ 由固定单盒的 (1) 得到，因此 $\log(2+R)\le C\log(2/h)$。若有 (3)，选 $\epsilon>0$ 使 $\alpha(1+\epsilon)<1$，则 (2) 左边倒数的 $1+\epsilon$ 次幂对 $dh/h$ 不可积，矛盾。

## 只看非零动量的一个版本

记 $\rho_0$ 为零场点积二点的谱测度，$\rho_h$ 为正场中心化点积二点的谱测度。两者都不含零点原子，因为此处 $m_*(\gamma)=0$，且正场唯一平移不变态遍历。写 $\sigma=\rho_0-\rho_h$，取 Jordan 分解的正部 $\sigma_+$。有
$$
 \int d\sigma=M^2,\qquad
 D(r)=\int (1-\cos(rp_1))\,d\sigma(p).
$$
允许 $\sigma$ 变号。一个蕴含 (3) 的充分条件是对 $0<t\le\pi$，
$$
  \sigma_+\{t\le |p|_\infty\le 2t\}
         \le K D(1)t^{-1}\log^\alpha(2+1/t).                        \tag{5}
$$
将 $1-\cos(rp_1)$ 用 $C\min(1,r^2|p|_\infty^2)$ 控制，再在 $1/r$ 两侧作二进求和即得。例如谱差有密度且其正部至多 $K D(1)|p|_\infty^{-4}$ 就够了。

反过来，若两阈值分开，在 (1) 的每个最大点及每个小正场，至少有一个二进壳 $t=\pi 2^{-j}$ 满足
$$
 \frac{t\,\sigma_+\{t\le |p|_\infty\le2t\}}{D(1)}
   \ge c(b-\beta_*)\left(\frac{P_{\beta_*}(h)}{h^{3/2}}\right)^{4/3}.
$$
这是用上段求和的反向选择。这里只当作一个必要条件，尚未证明 (3) 或 (5)。
