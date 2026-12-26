# 真实协方差计量下混合频率累积量的幂衰减

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的磁极限。二点无接触，纯幂 $1/2<\Delta<3/2$，不要求高阶标度律、柱曲率或真磁场 Markov 性。固定 $n\ge2$ 和 $0<c<C$。记 $U_n$ 为联合累积量，$\mathcal H$ 为[真协方差空间](packet.md)。若
$$
         \operatorname{supp}\widehat f_i
              \subset\{c2^{j_i}\le |k|\le C2^{j_i}\},\qquad j_i\in\mathbb Z,
$$
则对某个 $\epsilon_n>0$，
$$
      \boxed{\qquad
           |U_n(f_1,\ldots,f_n)|
            \le C_n 2^{-\epsilon_n(\max_i j_i-\min_i j_i)}
                                      \prod_i\|f_i\|_{\mathcal H}.
                     \qquad}                                       \tag{1}
$$
常数可依赖 $c,C,\Delta$。极端频率之间不要求存在预先给定的空档。

## 一组高频窗和任意低频背景

先取 $m$ 枚[带中心的高频窗](isolate.md) $u_i$，半径均至多 $r$，及 $n-m$ 枚低频窗 $g_j$，其中 $1\le m<n$。取 $T\gg1$，令
$$
        \|g_j\|_{\mathcal H}\le1,\qquad
                  \operatorname{supp}\widehat g_j\subset\{|k|\le C/(rT)\}.
$$
则有
$$
                     |U_n(u_1,\ldots,u_m,g_1,\ldots,g_{n-m})|
                                    \le C_n T^{-\Delta/2}.           \tag{2}
$$
不论其余中心怎样分布，取第一中心为原点。设 $\delta$ 为[远处有号窗界 (3)](cell.md#远处的任意有号磁窗)对至多 $n$ 枚外窗所需的小常数。在 $[r\sqrt T,C_n r\sqrt T]$ 中选择 $R$，使每个高频中心都在 $B_{\delta R/2}$ 内或在 $B_{4R}$ 外。确实取 $m$ 段互不相交的闭环带 $[\delta R/2,4R]$，只有 $m-1$ 个其余中心。将每枚高频窗光滑截在其自身中心半径 $\delta R/4$ 内，截去误差由[快速衰减的单窗矩](packet.md)和 Hölder 为 $O_N(T^{-N})$，任意 $N$ 均可。

对每枚低频窗有 $\|g_j\|_\infty\le C(rT)^{-(3-\Delta)}$，由 Fourier 逆变换及带权 Cauchy 即得。将它在 $B_R$ 内光滑截去，改动只在 $B_{2R}$ 内。改动的 $\mathcal H$ 范数至多
$$
                   C \|g_j\|_\infty R^{3-\Delta}
                         \le C_n T^{-(3-\Delta)/2}.
$$
由[定阶有号磁矩](packet.md)这也是累积量的误差上界。因 $3-\Delta>\Delta$，该项可略。内组至少有第一枚高频窗，外组至少有低频窗。每枚内窗的 $L^1$ 范数至多 $C r^\Delta$，绝对值二点范数至多 $C$，外窗只需有号二点范数有界。故由[中心化板的混合累积量界](cell.md#远处的任意有号磁窗)，剩余项为 $O_n((r/R)^\Delta)$，证明 (2)。

## 按高频中心求和

设所有 $\|f_i\|_{\mathcal H}\le1$，$j_1\ge\cdots\ge j_n$。假设某个 $1\le m<n$ 满足
$$
 T=2^{j_m-j_{m+1}}\gg1,\qquad
 r=2^{-j_m},\qquad
               2^{j_1-j_m}\le T^\gamma ,
$$
其中 $\gamma>0$ 将取得充分小。若 $m=1$，总动量不可能为零，整个累积量为零。设 $m\ge2$。将各高频 $f_i$ 按[频率分层中的立方卷积](packet.md#频率分层)写为
$$
       f_i=\sum_{\alpha} a_{i,\alpha} u_{i,\alpha},\qquad
                          \sum_\alpha |a_{i,\alpha}|^2\le C .
$$
窗 $u_{i,\alpha}$ 有半径 $r_i=2^{-j_i}$，中心在 $r_i\mathbb Z^3$，其 Fourier 支撑仍在相应的固定倍环带，满足上述带中心的窗条件。余下低频窗不分解。

对一个中心组合，令 $D$ 为各高频中心到其余高频中心的最近距离的最大值再除以 $r$。结合 (2) 和[孤立高频窗消去 (1)](isolate.md)，取几何平均得
$$
             |U_n(u_{1,\alpha_1},\ldots,u_{m,\alpha_m},
                                      f_{m+1},\ldots,f_n)|
                         \le C_{n,N} T^{-\Delta/4}(1+D)^{-N}.        \tag{3}
$$
把所有中心补入最细一档的共同网格，间距至少 $r T^{-\gamma}$；各系数在新增位置补零。若 $D\le L$，$L\ge1$，则以距离至多 $Lr$ 连边的高频图没有孤点。每一分支内相对根的偏移至多 $n Lr$。固定分拆时这些网格偏移总选择数至多
$$
                               C_n (L T^\gamma)^{3n}.
$$
每个分支至少两枚窗，故给定偏移后按根位置求和时，取两个系数用 Cauchy，其余用上确界，得 $C_n$。对 $D\le1$ 及各二进档用 (3)，取 $N>3n$，得到
$$
                   |U_n(f_1,\dots,f_n)|
                                \le C_n T^{-\Delta/4+3n\gamma}.     \tag{4}
$$
对有限立方和先用这个证明，再按[立方和的范数收敛](packet.md#频率分层)取极限。

## 选频率差

固定 $0<\gamma<\Delta/(24n)$，写 $d_i=j_i-j_{i+1}$、$L=j_1-j_n>0$。存在 $m$ 使
$$
          d_m\ge c_{n,\gamma} L,\qquad
                              \sum_{i<m}d_i\le\gamma d_m .
$$
否则 $S_k=\sum_{i\le k}d_i$ 满足
$S_k\le (1+\gamma^{-1})S_{k-1}+c_{n,\gamma}L$；
取常数充分小与 $S_{n-1}=L$ 矛盾。用这一处的 (4) 即证 (1)。有界的 $L$ 直接用[有号磁窗矩](packet.md)。

特别地，若 $P_j$ 为光滑二进环带分割，$f_i\in\mathcal H$ 任取，全部分层累积量绝对可和，而且
$$
 \sum_{\max j_i-\min j_i\ge L}
            |U_n(P_{j_1}f_1,\dots,P_{j_n}f_n)|
               \le C_n' 2^{-\epsilon_n L/2}\prod_i\|f_i\|_{\mathcal H}. \tag{5}
$$
固定相对最低频层的各偏移，至少两槽用 Cauchy 及 $\sum_j\|P_j f_i\|_{\mathcal H}^2\le C\|f_i\|_{\mathcal H}^2$，其余槽用上确界。偏移数只按频率层差的固定次幂增长，可由 (1) 的指数衰减吸收。

## 混合固定窗和弱趋零窗

若全部窗支在某一有界开球内，一些槽固定、另一些槽沿各自有界列在 $\mathcal H$ 弱趋零，且两类均非空，则联合累积量趋零。事实上选一枚固定窗，先用 (5) 略去频率差大的项。该固定窗的充分低或充分高频率具有任意小的二阶和范数，仍可按分层绝对求和略去。余者只有有限个频率层。在每层上，弱趋零窗经投影后强趋零，理由是有共同紧支撑，平面波可乘固定光滑截断后与窗配对，见[固定正距的紧性](distance.md#固定正距的紧性)。由普通有号磁矩界完成证明。

因此对任意固定有限个这样的弱趋零窗 $g_{i,j}$，
$$
              \prod_i\Phi(g_{i,j})-E\prod_i\Phi(g_{i,j})
                                \rightharpoonup0
                                    \quad\text{于真场的 }L^p
                            \quad (1<p<\infty).
$$
先对任意固定磁窗多项式配对，按矩的累积量分拆只余含混合块的项。整体的任意固定阶概率范数一致有界，故只需固定紧支光滑磁窗多项式在对偶空间稠密。由普通绝对值 Wick 界，每个固定光滑窗有全部线性指数矩，故这些多项式可逼近任一有限窗表的特征函数。按 Fourier 唯一性和有限表生成真场即得稠密性。此结论同样不需要柱曲率。
