# 稀疏磁窗与大实场二点的非负矩阵上界

**研究推导，待复核。** 取[两种荷的斜率](slope.md#每一行的平方积分)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点原温度的周期热力学极限、W 及 $1<\rho<3/2$ 的可积二荷纪录。沿用其 $K,f,h,D,s=t^2/2,H=sD^{3/4},B,J_s,R_s$。实场沿第一轴。这里将协方差的控制落实到每一根非负空间列，允许支撑稀疏至单个格点。

## 同一个界在算子范数与迹中的用法

用[格盒阵](collar.md#结论)的主特征列 $v$ 和 $U_r$，置
$$
             \mathcal K_\tau=\sum_r r^{-\tau} U_r
                           \qquad(\rho\le\tau<3).
$$
以 $B$ 同时表示二次型 $S(\cdot,\cdot;f,f)$ 及其矩阵。它半正定且逐项非负。对 $9/4<\tau<3$ 及任意非负列 $g$，有
$$
     \boxed{\qquad
           B(g)\lesssim\min\{D^{2/3} K(g,g),\ D\mathcal K_\tau(g,g)\}.
          \qquad}                                                    \tag{1}
$$
令 $A_t$ 为 $T_t$ 或 $C_t$，即横向二点或纵向协方差。对任意实列 $u$ 和 $0<\delta\le1$，
$$
 \boxed{\qquad
       |(A_t-K)(u,u)|
             \lesssim\delta K(|u|,|u|)+
                            (s+\delta^{-3}s^4D^2) B(|u|).
          \qquad}                                                    \tag{2}
$$
特别当 $|t|\le C D^{-1/3}$，
$$
     A_t(g,g)\lesssim K(g,g),\qquad
         |(A_t-K)(u,u)|\lesssim
             \delta K(|u|,|u|)+\delta^{-3}D^{-2/3} B(|u|).          \tag{3}
$$
所以 (3) 右端在一组非负列上取迹时，按 (1) 第一项只多付 $\delta^{-3}$。但若在该组列的所有非负单位组合上，$\mathcal K_\tau$ 仍有有用的算子界，便可改用 (1) 第二项，保留 $D^{1/3}$ 的增益。取 $\tau$ 略大于 $9/4$ 正好适用于[内部符号簇的质量界](band.md#空轴的格盒几何)。

事实上由[真实单腿](fourier.md#结论)有 $m_g=S(g,f;f,f)\lesssim D K(g,f)$。由[有限图的三分之二次幂 (1)](../frame/slope.md#结论)，
$$
           B(g)^{3/2}\lesssim K(g,g)m_g
                          \lesssim D K(g,g)^{3/2}.
$$
原文复轴除以 $\sqrt2$，两侧同倍变化。这证明 (1) 第一项。非负列用[平方根比较 (1)](slope.md#有限图)，得
$$
 \begin{aligned}
       |(J_s-K)(g,g)|
            &\lesssim s B(g)^{1/4} D^{1/2} K(g,g)^{3/4}
                    +s^2 B(g)^{1/2}D K(g,g)^{1/2}\\
            &\lesssim \delta K(g,g)+\delta^{-3}s^4 D^2 B(g).
 \end{aligned}
$$
再用 $R_s(g,g)\le s B(g)$ 和 $A_t=J_s\pm R_s$。对有号列，用正负部和绝对值的三份二次型还原，右边两张矩阵均逐项非负，故有 (2)。代入 $s\lesssim D^{-2/3}$ 便有 (3)。

## 球质量和总质量

记 $|g|_1=v^\top g$，$\nu_g$ 是质量为 $v_i g_i$ 的离散测度，位置取除以 $R$ 的格坐标。给定
$$
        9/4<\sigma<\tau,\qquad
        [g]_\sigma=\sup_{x,\,R^{-1}\le r\le C_0}
                          r^{-\sigma}\nu_g(B_r(x)),
$$
其中 $C_0$ 大于盒直径。断言
$$
           \boxed{\quad B(g)\lesssim D [g]_\sigma |g|_1 .\quad}    \tag{4}
$$
因 $v_i\asymp n^{-1/2}$，测度可等价换成每点 $g_i/\sqrt n$。下面把整个原盒置于固定倍大盒内部，在其中允许小幅平移。所用各窗磁单位及四阶单位的比较见[固定倍大盒](fourier.md#结论)。

归一 $[g]_\sigma=1$。取 $9/4<\sigma'<\sigma$。按[同时控制所有格球](pack.md#同时控制所有格球)，存在 $L\asymp1/|g|_1$ 份平移 $g_l$，使 $[\sum_l g_l]_{\sigma'}\lesssim1$。这里可略去零列，总质量有固定上界，超过一时保留一份即可。取有界体窗 $a$ 支配 $f$ 的所有对应平移 $f_l$。逐项两次用[两对型的符号](../traceaxis/exchange.md#正交亏损的符号)，
$$
     L B(g)=\sum_l S(g_l,g_l;f_l,f_l)
              \le\sum_l S(g_l,g_l;a,a)
              \le S\left(\sum_l g_l,\sum_l g_l;a,a\right)
              \lesssim D .
$$
最后用[球质量窗的四阶界](thin.md#结论)。这里取一个略大于 $3/2$ 的宽纪录指数 $\rho'$，使 $3\rho'/2<\sigma'$ 即可。由齐次性得到 (4)。

## 由球质量转成二次型

为证 (1) 第二项，归一 $\mathcal K_\tau(g,g)=1$，故 $|g|_1\lesssim1$。令
$$
        M(x)=\sup_{R^{-1}\le r\le C_0}
                        r^{-\sigma}\nu_g(B_r(x)).
$$
对充分小的 $\epsilon>0$，
$$
              \int M^{1+\epsilon}\,d\nu_g\lesssim 1 .               \tag{5}
$$
事实上只须取二进档。每个尺度 $r$ 以有界重叠的放大格盒 $B'$ 覆盖，使一点及其整个 $r$ 球落在同一个 $B'$ 内。用 $\mathcal K_\tau$ 中 $Cr$ 档，最大几档用总质量，得
$$
          \sum_{B'}\nu_g(B')^2\lesssim r^\tau .
$$
因此 (5) 的这一档至多
$$
       C r^{-\sigma(1+\epsilon)}
              \sum_{B'} \nu_g(B')^{2+\epsilon}
              \lesssim r^{\tau(1+\epsilon/2)-\sigma(1+\epsilon)} .
$$
选 $\epsilon$ 令指数严格为正即可求和。

把 $g$ 限在 $2^{j-1}<M\le 2^j$ 上记为 $g_j$，$j\ge1$，首档 $g_0$ 取 $M\le1$。则 $|g_j|_1\lesssim2^{-j(1+\epsilon)}$ 且 $[g_j]_\sigma\lesssim2^j$。后一式只需从给定球与该层的交中取一个点，改用以它为心的二倍球。按 (4) 和 $B$ 的半正定性，
$$
        B(g)^{1/2}\le\sum_{j\ge0} B(g_j)^{1/2}
                \lesssim\sqrt D\sum_{j\ge0} 2^{-j\epsilon/2}.
$$
即得 (1) 第二项。

上述二次型只在非负列上比较。尤其当某张稀疏表在小盒上有良好的总平方质量时，可以用于算子范数，但并未将 (1) 右边逐项取小后当成矩阵再比较。
