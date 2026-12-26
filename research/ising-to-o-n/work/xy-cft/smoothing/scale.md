# 普通磁化率的任意两尺度严格上界

**条件推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。写 $G(x)=E(s_0\cdot s_x)$，$X_r=\sum_{x\in Q_r}G(x)$。有常数 $C<\infty$ 和 $0<\epsilon<1/2$，使对所有 $1\le s\le R$，
$$
      \boxed{\quad
         \frac{X_R}{X_s}\le C (R/s)^{2-2\epsilon},
        \qquad
         G(x)\le C\frac{X_s}{s^3}(s/|x|_\infty)^{1+2\epsilon}
                         \quad(|x|_\infty\ge 16s).\quad}              \tag{1}
$$
与[普通二点的严格幂次上界](../../large-charge/magneticpower.md#结论)相比，这里加了柱曲率前提，取得**任意起点的尺度比**。不需要假定非零全格距极限。

## 两次使用小接线

以 $\tau$ 表两组各自接线的方向点积。由[严格幂次](pin.md)及 $\tau\le 2T$，$d\ge8s$ 时
$$
             \tau(Q_s,\partial Q_d)
                           \le C(s/d)^{1/2+\epsilon}.
$$
允许减小 $\epsilon$。若两组 $B_1,B_2$ 各在半径 $s_1,s_2$ 的盒中，中心距离 $d\ge32\max(s_1,s_2)$，在第一盒外取同心半径 $\lfloor d/2\rfloor$ 的分隔壳。由[接线串联 (1)](../../lee/series.md#串联与分片)，
$$
         \tau(B_1,B_2)\le C(s_1s_2/d^2)^{1/2+\epsilon}.             \tag{2}
$$
确实两端各自到壳的距离均至少 $d/3$，可增大远端至距该中心 $\lfloor d/3\rfloor$ 起的整个外部，剩下的读数只见该处第一道格层。两组有限图中的读数均可用全格补边。不足 $32$ 而至少 $16$ 倍最大半径时增大常数。

令 $W_s$ 为 $\partial Q_s$ 全钉一个方向时原点沿此方向的磁化。由[全体积一臂估计 (5)](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，$W_s^2\le C X_s/s^3$，只须在该估计中取半径 $\lfloor s/6\rfloor$ 并用单调性。小半径直接由 $W_s\le1$。在原点及 $x$ 处各用一张半径 $s$ 的壳，串联两次，
$$
           G(x)\le W_s^2\,\tau(\partial Q_s,x+\partial Q_s).
$$
结合 (2) 即得 (1) 的第二式。在 $Q_{16s}$ 中由[通常尺度上界](../../infrared/scale.md)有 $X_{16s}\le C X_s$，更外部分按二进壳求和给第一式。

## 两个直接用途

固定轴向直线与长度 $R$，第一分量沿线的协方差矩阵行和有一致常数界。尾部从距离 $s$ 起的行和至多 $C X_s/s^2$，由 (1) 沿线求和即可，前面 $[s,16s]$ 用坐标单调性或[两尺度点值](../../infrared/scale.md)。在一张坐标平面上，设 $A_R=\max_{1\le u\le R} X_u/u$。任意 $R\ge s$ 有
$$
                        A_R\le C (R/s)^{1-2\epsilon} A_s ,
$$
只需对 $s\le u\le R$ 使用 (1)。这些上界没有给出 $X_R/X_s$ 的下幂次。

另外对两处任意有荷二阶读数，可在[固定角型的整圈振幅 (6)–(7)](../locality/orbit.md#有荷二阶空间)中使用 (2)。若各端只含模至少 $k\ge1$ 的总荷，几何如 (2)，则其配对至多为
$$
        \frac{C^k}{k!}(s_1s_2/d^2)^{k(1/2+\epsilon)}
                    \|F_1\|_2\|F_2\|_2 .
$$
用 $T\le 2\tau/(1-\tau)$，当 $\tau$ 的上界还大于 $1/2$ 时，固定比例柱曲率给同一形式。删边子图也适用。这里仍保留零外场条件，亦不涉及零总荷读数。
