# 磁上指数二时，指数小于二的二荷纪录也有正比例

**研究推导，待复核。** 采用[带窗三荷](third.md)的三维最近邻零场模型、偶周期磁化率端点 $\beta_*$ 及其周期热力学极限，固定有限 $N\ge3$。以下不用 W。记 $R_j=2^j$，$g_R=G(0,R e_1)$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$X_R=\sum_{y\in Q_R}G(0,y)$，$B_R=\max_{1\le h\le R}(h/R)^2 b_h$。

## 逐尺度下界

在任一足够大的二进半径 $R$，只要求 $X_R\le C_0 R^3 g_R$。则
$$
  \boxed{\begin{aligned}
       R^3 B_R &\gtrsim R^{3/11}\sqrt{X_R},\\
       R^3 b_R &\gtrsim R^{3/11}\sqrt{X_R}\,
                           (X_R/R^2)^2[\log(2R)]^{-C}.
  \end{aligned}}                                                   \tag{1}
$$
常数可依赖 $C_0$。因此当 $X_R=R^{2-o(1)}$ 且有这一磁比较时，当次尺度已满足 $R^3 b_R\ge R^{14/11-o(1)}$。

为证，注意[首交上界 (8)](third.md#再交换一次保留两枚分离的同号腿)中，普通历史纪录只用来保证 $g_d\gtrsim(R/d)X_R/R^3$ 于 $1\le d\le C'R$。当前假设由[轴值的尺度比较](../../continuity/prediction.md#逐点的尺度比较)给出 $d\le R$ 的部分。因 $g_{R/2}\lesssim X_R/R^3$，轴向对数凸性覆盖固定倍数的其余部分。因此该项仍适用。直接代入 $B_l\le (R/l)^2 B_R$，距离幂尚余 $1/9$，得
$$
     X_R\lesssim 1+R^3 B_R+
                   R^6 B_R^{22/9}(X_R/R^3)^{-2/9}.
$$
因 $X_R\gtrsim R$，取后两项之一即给首行。

对 $R=2^j$，取 $i\le j$ 最大化 $2^{2i}b_{2^i}$。令 $r=2^i$，则 $r^2b_r\asymp R^2B_R$，且 $i$ 是指数 $5/2$ 的二进纪录。用[二次幂端点 (6)](../continuation/alternative.md#时间矩和二次幂的端点)，窄纪录取零，宽纪录取 $i$，于是 $E_i=0$。取矩阶 $16+j$，以 $g_R\gtrsim R^{-2}$ 吸收 $2/\theta$ 中超过二的部分，得
$$
   b_R\gtrsim b_r(g_R/g_r)^2[\log(2R)]^{-C}
       \gtrsim B_R (R g_R)^2[\log(2R)]^{-C}.
$$
最后用 $r g_r\lesssim1$，代回首行即得。

## 在同一批磁尺度上计数

设 $x=\limsup\log_R X_R=2$，令 $J\to\infty$ 沿任意一列满足
$X_{R_J}=2^{2J-o(J)}$。固定 $19/11<\rho\le2$，置
$$
  \mathcal D_\rho=\left\{j:\ b_l\le 2^{\rho+2} b_{R_j}
                         (R_j/l)^\rho\quad(1\le l\le R_j)\right\}.
$$
则
$$
     \boxed{\qquad
          \liminf_J\frac{\#(\mathcal D_\rho\cap[0,J])}{J}
                       \ge\frac{\rho-19/11}{\rho-1}.
     \qquad}                                                       \tag{2}
$$
仍可只计相对频谱平坦、在自身方差单位有牛顿二点和 Wick 四点极限的尺度。具体地，可以删去每段的 $o(J)$ 个下标，使剩下各段中任取一个下标均有这些极限。特别 $\rho=2$ 时给至少 $3/11$ 的比例，所用历程终点仍是指定的 $J$ 列。

确实，记 $k_R=\kappa(1/R)$ 如[相对频谱](slice.md)。置 $d_i=\log_2(k_{R_{i-1}}/k_{R_i})$，$i\ge1$。由 $k_R\asymp X_R/R^2$ 及单调性，
$$
         d_i\ge0,\qquad \sum_{i=1}^J d_i=o(J).
$$
故可选 $\varepsilon_J\downarrow0$ 使 $d_i>\varepsilon_J$ 的仅有 $o(J)$ 个，再略去 $i<\sqrt J$。其余称为平坦点。由[轴向切线判据 (1)–(2)](slice.md#判据)，在每段内任取平坦点即有上述极限，且 $R_i g_{R_i}\asymp k_{R_i}$，于是满足 (1) 的假设。取 $j\le J$ 为最后一处平坦点，则 $j=J-o(J)$，且 $k_{R_j}\ge k_{R_J}=2^{-o(J)}$。写
$$
    V_i=\rho i+\log_2 b_{R_i},\qquad
    U_i=\max_{0\le l\le i}V_l .
$$
由 (1) 得 $U_j\ge(\rho-19/11)J-o(J)$。

称 $i$ 为纪录若 $V_i=U_i$。对任意固定正整数 $m$，充分晚的各段内，每个既为纪录又平坦的 $i$ 满足
$$
       |V_{i+h}-V_i-(\rho-1)h|\le1\qquad(0\le h\le m).             \tag{3}
$$
事实上这样的下标满足[宽纪录分离磁链 (3)](../tensor/apply.md#结论)的二荷条件，牛顿核及 Wick 只需对所取子列成立，见[所用 Wick 范围](../summable/tower.md#所用-wick-条件的范围)。按 $K(e_1)=1$ 和
$2\alpha^2G^2\le K\le4\alpha^2G^2$，比值 $b_{R_{i+h}}/b_{R_i}$ 的一切聚点均在 $2^{-h}[1/\sqrt2,\sqrt2]$ 内。有限个 $h$ 合用并取反证即得 (3)。它使 $[i,i+m-1]$ 内每个下标与此前最大值相差至多二，放回非二进历史后均在 $\mathcal D_\rho$。

从左至右读纪录。遇到非平坦纪录只计该项，$U$ 增量至多 $\rho$。遇到平坦纪录 $i$ 则一次读到 $i+m-1$，总增量至多 $(\rho-1)m+2$，所读 $m$ 个位置全部合格。不是纪录的空档不计增量，单独付最后不足 $m$ 步的常数。合计得到
$$
       (\rho-19/11)J-o(J)
           \le (\rho-1+2/m)\#(\mathcal D_\rho\cap[0,J])+o(J)+O_m(1).
$$
先沿 $J$ 取下极限，再令 $m\to\infty$，得 (2)。删去非平坦点仍不改变该下界。这里的纪录指数尚大于 $3/2$，不能直接代入需要二荷平方可积的步骤。
