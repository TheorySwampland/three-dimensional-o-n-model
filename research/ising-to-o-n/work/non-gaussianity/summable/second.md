# 二荷的单对数幂上界与全部固定荷数的响应

**研究推导，待复核。** 采用[磁振幅上界](record.md)的三维最近邻球面模型，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)取平移不变态，先送热力学极限。无慢变或 Wick 假设。

## 结论

有固定 $\epsilon>0$ 使
$$
                  \boxed{\qquad R b_R\lesssim (\log R)^{-\epsilon}
                          \qquad (R\ge2) .\qquad}                  \tag{1}
$$
因此 $\sum_{x\in Q_R}\langle z_0^2\bar z_x^2\rangle\lesssim R(\log R)^{-2\epsilon}$。这里改善了[普通磁振幅的双对数幂](record.md#结论)所能直接给出的二荷上界。普通磁二点的单对数幂上界仍未得到。

记 $R_j=2^j$，$a_j=R_jg_{R_j}$，$B_j=R_jb_{R_j}$，$u_j=B_j/(\sqrt2 a_j)$。用[反端壳窗](../reconnect/polynomial.md#结论)的最小响应 $m_k(R)$。取任意固定充分大的 $C_0$，在满足 $X_{R_j}\le C_0 R_j^3g_{R_j}$ 的大半径上，对任意固定整数 $k\ge2$ 有
$$
                     \boxed{\qquad
                      m_k(R_j)\gtrsim_k B_j^{C_k}.
                            \qquad}                                   \tag{2}
$$
壳窗的高度常数 $C_*$ 固定得充分大，可依赖 $C_0$。注意幂的底是 $B_j$，不是普通磁振幅。

## 好点的代价

取固定 $1<\rho<3/2$，用[例外点计数 (1)](record.md#结论)选择二荷纪录的常数。仍以 $M_j$ 为[递减磁振幅](../arrival/radial.md)，写 $L(x,y)=\log(M_x/M_y)$。称 $j$ 好，若该处是上述二荷纪录且 $(M_j-M_{j+1})/M_j\le\tau$，$\tau$ 固定充分小，再舍去固定初段。由计数式，
$$
                 \#\{0\le j\le J:j\text{ 不好}\}
                             \lesssim 1+L(0,J).                      \tag{3}
$$
好点处 $a_j\asymp M_j$ 且 $X_{R_j}\lesssim R_j^3g_{R_j}$，故可令 $C_0$ 同时覆盖好点。若好点只有有限个，则 (3) 使 $M_J$ 至少按几何速度趋零，$B_J\lesssim M_J$。这时 (1) 已得，(2) 直接由[固定阶的轴值下界 (2)](../reconnect/gap.md#没有中间条件的一步)与普通比较给出。具体地取使 $h_i G_i\gtrsim R^{-3}$ 的点，则 $G_i\gtrsim g_R$，$m_k(R)\gtrsim R^{-3k} g_R^{k^2-k}$，而 $g_R\gtrsim b_R\gtrsim R^{-3}$。

设好点无穷，$j_0$ 是其中第一处。对于任一好点 $J\ge j_0$，用[跨段的计数 (8)–(10)](../reconnect/gap.md#每一段的代价)所给的划分。记 $H_j=1+\log(1/m_k(R_j))$。每一完整步或每个余段只需把 $H_j$ 加上固定常数。中间 $l$ 个不好点的间隔 $[t,j]$ 改用[固定高荷的跨距下界 (2)](../reconnect/polynomial.md#结论)，因两端都有普通比较，得
$$
           H_j-H_t
                 \le C_k\big(1+\log(g_{R_t}/g_{R_j})\big)
                 \lesssim_k 1+l+L(t,j)\lesssim_k 1+l .
$$
这里 $j-t=1+l$，且 $M_{i+1}\asymp M_i$。因此只需对间隔长度作加法。[两端之间的完整步数](../reconnect/gap.md#两端之间的响应)至多为 $C(1+L(0,J)+\log_+(u_{j_0}/u_J))$，已用 (3)。故
$$
            H_J\lesssim_k 1+L(0,J)+\log_+(1/u_J)
                           \lesssim_k 1+\log_+(1/B_J)               \tag{4}
$$
于全部好点。最后用 $B_J\asymp M_Ju_J$、$M_J\lesssim1$ 和 $0<u_J\le1$。这证明好点上的 (2)。

## 一般终点

给任意大整数 $J$，取 $i\le J$ 为 $2^{2i} b_{R_i}$ 在 $[0,J]$ 上的最大点。于是 $B_i\ge2^{J-i}B_J$，$J-i\lesssim1+\log_+(1/B_J)$。任一好点 $t\le i$ 都有
$$
                   B_t\gtrsim B_i\gtrsim B_J .
$$
确实 $i,t$ 均为指数二的宽纪录，由[单向荷比 (1)](../twoplane/regular.md#结论)有 $u_i\lesssim u_t$。又 $a_i\lesssim M_i\le M_t\asymp a_t$。固定初段若有需要可放大常数。

记 $L_J^*=1+\log_+(1/B_J)$，由 $B_J\lesssim M_J$，(3) 右侧为 $O(L_J^*)$。故 $[0,J]$ 内除了 $O(L_J^*)$ 个下标外，均有
$$
                    M_t\gtrsim B_J,\qquad
                 m_k(R_t)\gtrsim_k B_J^{C_k}.                      \tag{5}
$$
在 $J$ 也满足普通比较时，若前面没有好点或 $J\lesssim L_J^*$，直接用前节的 $R^{-O_k(1)}$ 初值即可。否则用最后一个不超过 $i$ 的好点，离 $J$ 至多 $O(L_J^*)$ 步。两端的普通轴值之比至多 $e^{C L_J^*}$，因 $g_{R_t}\lesssim 1/R_t$ 而 $g_{R_J}\gtrsim B_J/R_J$。再用一次固定高荷的跨距下界即可由 (5) 推得 (2)。

## 四荷接触

(5) 不要求 $J$ 处有普通比较。若 $J$ 大于充分大固定倍数的 $L_J^*$，则 $[J/2,J]$ 至少有 $J/4$ 个不超过 $i$ 的好点。用[四荷接触 (1)](third.md)和[体积窗下界](logarithm.md#对每个右端点使用接触和)，
$$
         1\gtrsim\sum_{t\ {\rm 好}}\frac{M_t^8 m_4(R_t)^2}{\sqrt t}
                          \gtrsim \sqrt J\, B_J^C .
$$
得 $B_J\lesssim J^{-\epsilon}$。若 $J\lesssim L_J^*$ 则有更强的指数上界。最后用轴向不增填入任意半径，并用最大坐标方向的反射及按壳求和，得到 (1) 和盒和界。
