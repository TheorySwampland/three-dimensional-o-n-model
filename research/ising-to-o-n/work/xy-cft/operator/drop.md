# 从任意二荷纪录向外的普通严格幂

**研究推导，待复核。** 三维临界自由 XY，取 $\beta_\chi$。记 $X_R,Y_R$ 为零场点积及真二荷盒和，$u_R=X_R/R^3,\ g_R=\langle z_0\bar z_{Re_1}\rangle_0,\ b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle_0$。$0<\sigma<1$ 固定，$\mathcal E_\sigma$ 为[二荷盒和纪录](uniform.md)。不假设 W。

若 $i\in\mathcal E_\sigma,\ s=2^i$，则存在 $\eta>0$，对**任意** $R\ge s$ 有
$$
       \boxed{\quad
         X_R/X_s\lesssim_\sigma (R/s)^{2-\eta},\qquad
         \frac{\sum_{x\in Q_R}G(x)^2}{s^3 g_s^2}
                              \lesssim_\sigma(R/s)^{1-2\eta}.
       \quad}                                                       \tag{1}
$$
$G$ 为全格零场点积，$\eta$ 可取小于 $1/2$。这把[普通二点的严格幂次上界](../../large-charge/magneticpower.md)的初始一格改到任意二荷纪录。需要[二荷相对严格幂 (3)](relative.md#二荷盒和的相对严格幂)，不依赖该文的有场应用。

## 在起始盒保留一次二荷比

仍用所引证明的轴谱 $S_j\asymp 2^{-2j}X_{2^j}$、$d_j^*=\log_2(S_0/S_j)$、光滑磁窗四阶亏损 $e_j$。$d_j^*$ 非降且增量有界。从 $i$ 开始，以 $j-d_j^*$ 不低于从 $i$ 到 $j$ 的所有前值为局部纪录。于是 $i$ 也是局部纪录。在任何 $[i,n]$ 内，非局部纪录至多 $d_n^*-d_i^*$ 个。每个局部纪录 $l$ 都有
$$
                 X_r/X_{2^l}\lesssim r/2^l\quad(1\le r\le2^l).
$$
确实 $r\in[s,2^l]$ 用局部纪录；更早部分接上 $i$ 的[历史上界 (1)](../companion.md#一列半径和两套单位)。因此[锥内差分 (3)](../../large-charge/conedrop.md#纪录处的轴差分)及[单步传递 (3)–(4)](../../large-charge/magneticpower.md#单步传递只检验终点)对这些局部纪录仍然成立。下文写出首项的定标。

取末局部纪录 $n$，$D=2^n$。对所引证明的远窗 $\mathcal Y$ 和近锥 $U_r$，记
$$
      h_y(u)=\frac{\langle z_0^2\bar z_u\bar z_y\rangle_0}
                              {G(u)G(y)},\qquad
      p_l=\operatorname{med}^+_{u\in U_{2^l}}
                              \min_{y\in\mathcal Y} h_y(u),
        \qquad Q_D=b_{D/8}/u_D .
$$
则
$$
               p_i\ge c b_s/g_s-C Q_D,\qquad p_n\lesssim Q_D .     \tag{2}
$$
后一式及 $|h_y(u)-h_{y'}(u)|\lesssim Q_D$ 是[一次行列式损失 (5)](../../large-charge/conedrop.md#一次行列式损失)。对前一式，固定一个 $y$。若 $u,v\in U_s$ 且 $|u-v|_\infty\ge\delta s$，则
$$
      h_y(u)+h_y(v)
        \ge\frac{\langle z_0^2\bar z_u\bar z_v\rangle_0}
                        {G(u)G(v)}
        \gtrsim_{\sigma,\delta} b_s/g_s .
$$
第一步是[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，第二步只对起点用[合格壳三点](../../embedding/association/harmonic-bridge.md#结论)。因此低于右侧下界一半的点集直径小于 $\delta s$。锥的体积至少 $c_\sigma s^3$，取 $\delta$ 小使例外小于一半。再用远端差对所有 $y$ 同时取下界，即得 (2)。若 $i$ 有界只须用原来的[全半径上界](../../large-charge/magneticpower.md#结论)，可先令 $i$ 充分大。

## 只对区段长度计费

固定大整数 $m$。从 $i$ 走到 $n$，每次在随后 $m$ 档内取最远的局部纪录，若没有则取其后的第一个局部纪录。步数 $N\le2(n-i)/m+2$。长度大于 $m$ 的步用 $p_l\ge c 2^{-(l-k)}p_k$。长度至多 $m$ 的步，末点 $e_l\le\zeta_m$ 时用 $p_l\ge c p_k-C Q_D$，否则用前一估计。乘法常数可同取 $0<c\le1/2$，与 $m$ 无关。按[累计例外长度](../../large-charge/magneticpower.md#累计例外长度)，需付 $2^{-(l-k)}$ 的各步长度之和至多
$$
                L\le C_m(1+d_n^*-d_i^*).
$$
确实长步由全段非局部纪录数支付，短步的坏末点由该文 (2) 的轴谱下降支付。相加误差为几何级数。用 (2) 及[二荷相对幂](relative.md#二荷盒和的相对严格幂)，可设 $D\ge8s$，得到
$$
       c^N 2^{-L}\frac{b_s}{g_s}\lesssim Q_D
          \lesssim
           \frac{b_s}{g_s} (s/D)^\kappa 2^{d_n^*-d_i^*}.
$$
消去起点的二荷比，先固定 $m>4\log_2(1/c)/\kappa$，再移项，有 $d_n^*-d_i^*\ge c_\sigma(n-i)-C_\sigma$。任意末指标 $j$，取其前最后一个局部纪录 $n$，用 $d_j^*\ge d_n^*$ 和 $d_j^*-d_i^*\ge j-n$ 即可推广。由轴谱与盒和的比较及取整得 (1) 首式。平方和在起点以内由二荷纪录的普通历史控制，在以外用 $G(x)\lesssim u_{|x|_\infty}$ 及首式分壳求和，即得次式。

## 一个相对场估计

写 $W_R$ 为 $Q_R$ 外全正时中心的一荷磁化。对上述 $s$，有
$$
          W_R\lesssim_\sigma a_s(s/R)^{\eta/2}\quad(R\ge s),
         \qquad
          M(tH_s)\lesssim_\sigma a_s\,t^{\eta/4}\quad(0<t\le1),
                                                                    \tag{3}
$$
其中 $a_s=\sqrt{g_s}$。确实由[全纪录正场比较](uniform.md)及[从起点的化学势 (7)](relative.md#从起点的化学势传到较大半径)有 $\mathcal T_r\lesssim_\sigma r/s$ 于 $r\ge s$ 的二进半径。对 $R\ge10s$ 取 $R/10\le r\le R/5$，由[一臂估计](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)及 (1)，
$$
                W_R^2\le W_{5r}^2\lesssim
                  \mathcal T_r u_r\lesssim g_s(s/r)^\eta .
$$
$[s,10s]$ 内用全纪录的固定倍率曲率界。再用[内外场比较](../../large-charge/entropy.md) $M(tH_s)\le W_R+t H_s X_R/2$，取 $R=\lceil s t^{-1/2}\rceil$。第二项至多 $C a_s t^{\eta/2}$，第一项给所称指数。

(1) 要求**起点**有二荷纪录。还没有把终点附近允许一次记录改成任意无界的二荷历史落差。
