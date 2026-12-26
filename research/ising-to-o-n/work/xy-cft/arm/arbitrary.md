# 任取一批尺度的标记桥占据

**研究推导，待复核。** 三维最近邻零场自由 XY，在 $\beta_\chi$ 假设[非零全格距磁极限](../normalization.md)和[标准柱曲率界](../../os/vector/twist.md)。采用[嵌套盒下尾](branch.md)的 $g_s,b_s,d_s,\Gamma_s$。其中 $g_s$ 是盒平均单位，以[普通二点保护](guard.md)的轴值换算时只差固定倍数。$\mu^q_{ff}$ 为质量 $G_q(f,f)$ 的普通桥，$T_i$ 是其实际时间，$f$ 为任意有限非负端窗。位置 $i$ 所在的第 $j$ 级二进格块写作 $B_j(i)$，其边长为 $s_j$。定义
$$
                        X_j(i)=T(B_j(i))/\Gamma_{s_j}.
$$

## 结论

取充分大的常数 $L_{\rm out},M,s_*$，设有限自由子图上已作任意削弱，起图 $q_1$ 在边长 $s_0$ 的 $B_0$ 的 $L_{\rm out}s_0$ 邻域完整。假设有正常数 $p_0,H_0$ 使对所有 $i\in B_0$，
$$
       P_i(s_0;q_1)\le p_0,\qquad
       C_{q_1}(2i-2f)\le C H_0,\qquad
                         d_{s_0}p_0^2\le C H_0 ,                    \tag{1}
$$
其中 $P_i$ 为[单弱腿上包络 (2)](inherit.md#传递上界)，$-2f$ 指两枚独立按 $f$ 求和的负腿。任意 $n\ge1$ 和任意一列二进半径
$$
              s_n\ge s_*,\qquad s_j/s_{j-1}\le e^{-M}
                                                      \quad(1\le j\le n)
$$
都有
$$
  \boxed{\quad
       \sum_{i\in B_0}\int T_i
             \exp\!\left(-\sum_{j=1}^nX_j(i)\right)\,d\mu^{q_1}_{ff}
                         \le C' |B_0|H_0 e^{-cn}.
  \quad}                                                            \tag{2}
$$
常数与各间隙的上界无关，不需[累计荷比条件](margin.md)。特别是当 $f$ 距 $B_0$ 至少 $100D s_0$，可取
$H_0=g_{s_0} b_{s_0}\|f\|_1^2$ 和 $p_0=C g_{s_0}\|f\|_1$，见[初始弱腿](branch.md#每格共同的比较量)。亦可用[已削弱两端的全正归一](../endpoint/nest.md)中的 $H_0=C b_R,p_0=C'\sqrt{g_R}$，此时 $s_0$ 为 $R$ 的小固定倍。因 $s_0/R$ 固定，允许 (1) 的常数依赖之。

## 测试与每个根的记录

使用[在全部时钟上选择跳动](select.md)，每个 $i$ 各自一份过程。写 $q_j$ 为第 $j$ 步起图，省略对 $i$ 的依赖。令
$$
             H_{j,i}=C_{q_j}(2i-2f),\qquad A_{j,i}=G_{q_j}(i,f).
$$
由[未来路径比较 (2)](select.md#两种代价)，取
$F(T)=T_i\exp(-\sum_{k>j} X_k(i))$，逐步使用，左侧 (2) 至多
$$
                      \tfrac12 e^{C\epsilon n}
                                      \sum_i \mathbb E H_{n+1,i}.   \tag{3}
$$
这里 $\epsilon$ 可预定任意小，$C$ 与保护参数无关。

取另一个充分大的 $L$，稍后固定。选 $t_j/s_j$ 为小固定二进比，保证[本格折扣](block.md)要求的 $d_{s_j}/d_{t_j}\le\epsilon_*$。选 $r_j/s_j$ 为取决于 $L$ 的大固定二进比，使 $r_j\ge100D s_j$ 且
$$
             d_{r_j}/d_{s_j}\le e^{-L}.
$$
这是因为 $d_r$ 的正规变化指数为 $2\Delta-D_2<0$。取 $M$ 足够大，保证 $r_j/s_{j-1}\le e^{-M/2}$。$s_*$ 足够大时，[条件延迟](delay.md)中的历史估计在这些半径上全都成立。起图的局部误差可以取到低于任意固定门槛，理由见[完整区的初始误差](../endpoint/nest.md#起始局部误差)。具体地，两点差用六面触及上界，三处互离的 $2i-u-v$ 先条件化至三座互离小盒界，在每盒付相应全正上界，盒界边缘的差用完整邻域外的远删边估计。对 $r_j$ 只用两点。所有测试同样满足[初始误差](guard.md#测试列)，取 $L_{\rm out}$ 充分大。

对该根的记录使用[共同量递推 (4)](branch.md#每格共同的比较量)，取 $\zeta=1/2$，$\xi=1/4$。即在 $B_j$ 同心半径 $5s_j$ 盒取 $A_{j,w}$ 的指定高分位数 $m$，这里对所有 $w$ 都用该根记录的同一张 $q_j$。若 $m\ge e^{-L/2}p_{j-1}$，则取 $p_j=e^{L/4}p_{j-1}$，否则取 $p_j=e^{-L/2}p_{j-1}$。记增加指示为 $b_j^+$，增加总数为 $N_j$。

按[单点历史误差](branch.md#单点的历史误差)，若第 $j$ 步局部误差过大，称为失效。令
$$
    J_j=L^{-1}\log_+\left(\frac{P_i(s_j;q_j)}{C_1p_j}\right),
                    \qquad J_0=0 .
$$
这里的 $J_j$ 只在本页指该比值的正对数。有效时
$J_j\le(J_{j-1}-1/4)_+$，失效时 $J_j\le J_{j-1}+1/2$。事实上增加时直接用上包络逐图单调，有效下降时用[弱腿传递 (5)](inherit.md#传递上界)，得到 $P_i(s_j;q_j)/p_j\le C+C e^{-L/2} P_i(s_{j-1};q_{j-1})/p_{j-1}$，先选 $C_1$ 再选 $L$ 即可。这一步只需 $\zeta+\xi<1$。

记 $\mathcal D_{j,i}$ 为失效或 $J_{j-1}>0$。增加且不在 $\mathcal D_{j,i}$ 时，$i$ 在[本格折扣 (1)](block.md#局部条件及结论)的好集 $I$，所需的 $K$ 与 $L$ 无关。确实 $A_{j,i}\gtrsim m$ 且
$$
      P_i(s_j;q_j)\le C A_{j,i}
                    +C C_1 e^{-L}p_{j-1}\le K A_{j,i}.
$$
这也说明可按该文次序先固定 $K$、$\epsilon_*$、$t_j/s_j$ 和局部误差门槛，再固定 $L$。由[选择过程上的条件延迟](select.md#同一格块的共同记录)，$\mathcal D_{j,i}$ 仍含于[历史误差 (7)](branch.md#单点的历史误差)的区间事件之并。
其中以第 $k$ 步开始的区间事件，在给定 $k$ 步以前记录时的概率至多 $e^{-c_1 M(j-k)}$。各步的失效次数之和超过 $n/8$ 的概率也至多 $C e^{-c_2 M n}$。这些都是该文的条件指数矩计算，间距在此处可取 $M/2$。

## 同格求和

取小固定 $\lambda>0$，置
$$
              F_j=\sum_{i\in B_0}
                         \mathbb E[e^{\lambda N_j}H_{j+1,i}],
                      \qquad N_0=0.
$$
给定第 $j$ 步以前记录，以 $D_i$ 记从 $q_j$ 不作选择地运行完整一步后的 $H_i$ 期望。恒有 $0\le D_i\le H_{j,i}$。按[单步选择 (3)](select.md#两种代价)，
$$
     F_j\le(1+C\epsilon)F_{j-1}+\sum_i\mathbb E K_i,
     \quad
     K_i=e^{\lambda N_{j-1}}
                          (e^{\lambda b_j^+}D_i-H_{j,i}).            \tag{4}
$$
对每个 $B_j$，先把该格的各根记录换成[共同参考记录](select.md#同一格块的共同记录)，所有量加波浪线。此时同格的 $N_{j-1},b_j^+$ 共用。在增加时由[本格折扣 (1)](block.md#局部条件及结论)与真实时间衰减，
$$
      \sum_{i\in B_j}\widetilde D_i
         \le(1-c_3)\sum_{i\in B_j}\widetilde H_{j,i}
                   +C\sum_{i\in B_j}
                         \mathbf1_{\widetilde{\mathcal D}_{j,i}}
                                                 \widetilde H_{j,i}.
$$
整格局部误差过大时所有点都计入右端第二项。取 $\lambda$ 使 $e^\lambda(1-c_3)\le1$。下降时只用单调性。于是
$$
       \sum_{i\in B_j}\widetilde K_i
            \le C\sum_{i\in B_j}e^{\lambda\widetilde N_{j-1}}
                        \mathbf1_{\widetilde{\mathcal D}_{j,i}}
                                               \widetilde H_{j,i}.   \tag{5}
$$

把 (5) 两侧逐项换回实际记录。若该根与参考在第 $k<j$ 步首次不同，则第 $k$ 步以前相同，故每一项的改动至多
$$
                  C e^{\lambda(j-k)}
                               e^{\lambda N_{k-1}}H_{k,i}.
$$
这是因为自该时起 $H$ 只减，且每步只增加至多一次。按[首次不同 (4)](select.md#同一格块的共同记录)的条件概率，相应总期望由
$C\sum_{k<j} e^{-(c_* M-\lambda)(j-k)} F_{k-1}$
控制。换回以后，(5) 右侧的实际 $\mathcal D_{j,i}$ 项亦按上节的区间条件概率作同样处理。代回 (4) 得
$$
          F_j\le (1+C\epsilon) F_{j-1}
             +C\sum_{k<j}e^{-(c_4 M-\lambda)(j-k)} F_{k-1}.
$$
这里 $C$ 对 $\epsilon$ 一致，$c_4>0$。用几何和及归纳，
$$
              F_n\le \exp[C(\epsilon+e^{-c_4 M/2})n]F_0 .
$$
因此 $N_n\ge n/4$ 的项在 (3) 中已满足 (2)，只需 $\epsilon$ 充分小且 $M$ 充分大，因为 $F_0\le C|B_0|H_0$。

## 用起始尺度的一根腿收尾

对固定 $i$ 的其余记录，再去掉失效多于 $n/8$ 次者，代价为 $C H_0 e^{-c_2Mn}$，仍由单调性和上述概率。现有
$$
         p_n\le e^{-5Ln/16}p_0,\qquad
         J_n\le n/16,\qquad
         A_{n+1,i}\le C_1 e^{-Ln/4}p_0 .
$$
对[测试所保留的 $y_0$](guard.md#测试列)，$|y_0-i|\asymp s_0$，所取 $D$ 足以使它进入初始包络。记末图为 $q=q_{n+1}$。由 (1) 的包络、单调性及正规变化，
$$
                    C_q(2i-y_0-f)\lesssim p_0 b_{s_0}.
$$
同号三角和[逐份保护 (1)](select.md#选择)遂给
$$
     H_{n+1,i}\le
         \frac{2 A_{n+1,i} C_q(2i-y_0-f)}{G_q(i,y_0)}
              \lesssim e^{(C_*-L/4)n}\,d_{s_0}p_0^2.
$$
这一步保留 $d_{s_0}$，未出现末级与初级间的荷比。

先按本格折扣选定 $\lambda$，再选 $\epsilon$ 足够小使 (3) 与 (4) 的增加记录费用合计小于 $e^{\lambda n/8}$ 中的指数预算。此时 $C_*$ 已固定。再选 $L\ge 8(C_*+1)$ 并满足传递估计，最后把 $M,L_{\rm out},s_*$ 取足够大。代入 (3) 即得 (2)。

## 共同的占据尺度

固定足够疏的等比二进列。将相继 $m$ 级并为一组，$m$ 是大固定常数。若组中有一级 $X_j(i)\ge c/2$，则组首级的 $X$ 至少为某个固定的 $u_m>0$，由格块嵌套及 $\Gamma$ 的固定倍比较。对任意给定 $l$ 组，其组首全都小于 $u_m$ 时，用 (2) 于这 $ml$ 个位置及指数 Markov，带标记的总质量至多
$C'|B_0|H_0 e^{-c ml/2}$。在 $N$ 组中取 $l=\lceil N/2\rceil$ 作并界，总代价至多 $C' |B_0|H_0 2^N e^{-cmN/4}$。固定充分大的 $m$ 后有指数下降。若末组不完整，最多舍一组，常数可调。这给[首个共同好级](../endpoint/synchronize.md#需要的下尾)所需的占据比例，且可把 $1/2$ 改成任意预定的正缺失比例。
