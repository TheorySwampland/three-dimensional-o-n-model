# 任意有号无迹小形变的体压强与二阶余项

**条件定理，研究推导待复核。** 采用[逐格变化的应变与角流](vary.md)的三维临界自由 XY、标准柱曲率界和模板表 $D_x$。对全格中的任一格立方 $Q_N$ 置
$$
          T_N=\sum_{x\in Q_N} D_x,\qquad V_N=|Q_N|.
$$
存在 $\epsilon>0$ 和 $C_r<\infty$，使对每个 $N\ge1$、$|u|\le1$，
$$
       \boxed{\qquad
       \left|\log E e^{uT_N}-\frac{u^2}2 E T_N^2\right|
                          \le C_r V_N |u|^{2+\epsilon}.
           \qquad}                                                   \tag{1}
$$
这里没有要求 $V_N^{1/2}|u|$ 小，也不要求逐点模板有慢变性。$V_N$ 是包围盒体积，未换成非零模板的数目。

特别对固定齐次 $D_x=\tau_x D$，设 $P(u)$ 为在原作用上逐点加 $uD_x$ 后每格的热力学对数配分。则
$$
       \boxed{\qquad
         P(u)=P(0)+\tfrac12 \chi_D u^2+O_r(|u|^{2+\epsilon}),
            \qquad
           \chi_D=\sum_{x\in\mathbb Z^3} E[D\,\tau_x D].
          \qquad}                                                   \tag{2}
$$
该和绝对收敛。两侧任一方向导数均为 $\chi_D u+O_r(|u|^{1+\epsilon/2})$。特别可同时改变三个轴向的最近邻铁磁耦合，限制为增量之和为零，也可沿面对角方向作有号应变。此处不含均匀升降温的轴向迹分量。

## 小盒与中等参数

只须证明充分小 $a=|u|>0$ 的情形，其余按[权平方和 (2)](vary.md#任意模板表的盒壁一次项)。令 $\kappa$ 取该文 (1) 的指数，缩小使 $0<\kappa<1/100$，置
$$
     \delta=\kappa/10,\qquad
     n=\lceil a^{-2/3-\delta}\rceil,\qquad t=u\sqrt{V_n}.
$$
于是 $|t|\asymp a^{-3\delta/2}\to\infty$ 且 $|t|\le n^\kappa$。若 $N\le a^{-2/3+\delta}$，则 $|u|\sqrt{V_N}\le C a^{3\delta/2}$。由 $T_N/\sqrt{V_N}$ 的一致平方指数矩及零均值，三阶 Taylor 余项给 (1)，取任意 $\epsilon\le3\delta/2$。

若 $a^{-2/3+\delta}<N\le n$，对 $t_N=u\sqrt{V_N}$ 用[条件二次压强 (1)](vary.md)，此时 $|t_N|\le N^\kappa$，给出
$$
      \left|\log E e^{uT_N}-\tfrac12 u^2 E T_N^2\right|
                          \le C_r |t_N|N^{-2\kappa}.
$$
确实若 $\|W\|_{\psi_1}\le b\le1$，则 $|\log E e^W|\le b\log2$，用 Jensen 及 Hölder 即可。右边除以 $t_N^2$ 至多 $C_r a^{2\kappa(2/3-\delta)-3\delta/2}$，仍有正幂。

## 任意多小盒的条件积分

现设 $N>n$。将模板向外补零。按步长 $l_n=2n+2r+4$ 铺满 $Q_n$ 的平移，各方向有固定宽缝，即每个周期只保留长 $2n+1$ 的中心区。取涉及的子盒 $Q_{n,i}$，可包含一圈边缘的补零盒，总数 $M\le C_r V_N/V_n$。未覆盖的实际中心数至多 $C_r V_N/n$。写
$$
        T'=\sum_{i=1}^M T_i,\qquad
            T_i=\sum_{x\in Q_{n,i}}D_x,\qquad G=T_N-T'.
$$
按[任意权的平方指数界](../smoothing/weight.md#结论)，有
$$
          0\le\log E e^{vG}\le C_r v^2 V_N/n\qquad(v\in\mathbb R).
                                                                    \tag{3}
$$
由[四次衰减](vary.md#任意模板表的盒壁一次项)，跨盒协方差及遗漏项的支付为
$$
             \left|E T_N^2-\sum_i E T_i^2\right|
                             \le C_r V_N n^{-1}\log(2n).            \tag{4}
$$
实际未覆盖中心的整行协方差绝对和至多常数。各子盒的跨盒行和对距壁 $d$ 的中心至多 $C_r/(1+d)$，平均后即得 (4)。

以下任取 $|v|\le2a$。给定子盒共同外部，各子盒独立，故
$$
       E e^{vT'}=\exp\left(\tfrac12 v^2 \sum_i E T_i^2\right)
                                      E e^{\sum_i W_i},
\quad W_i=\log E[e^{vT_i}\mid s_{Q_{n,i}^c}]
                                      -\tfrac12 v^2 E T_i^2 .
$$
每个 $W_i$ 仅用本盒厚 $r+1$ 的壁。在全格和同心半径 $1024(n+r+1)$ 的自由图上，$\|W_i\|_{\psi_1}\le C_r |t| n^{-2\kappa}=o(1)$，由[条件二次压强](vary.md)。按固定模数给子盒分成 $B$ 色，使同色各自的大自由参考盒相距至少 $10n$。对每色用[多组删边](../smoothing/sum.md#两个比较)，再按颜色 Hölder，得
$$
               \log E e^{\sum_i W_i}\le C_r M .                     \tag{5}
$$
确实每个自由参考内只须 $E e^{B |W_i|}\le2$，而每删一座盒子只付固定的密度倍数。下界 $-C_r M$ 用全格上一阶矩及 Jensen。重要的是大自由参考只用于每盒的**随机余项**，二次主项已固定为真实全格的二次矩。

## 恢复缝和热力学极限

令 $p=1+n^{-1/2}$，$q=p/(p-1)$。由 Hölder 及 (3)，
$$
 \begin{aligned}
   \log E e^{uT_N}
       &\le p^{-1}\log E e^{puT'}+ C_r q a^2 V_N/n,\\
   \log E e^{uT_N}
       &\ge p\log E e^{uT'/p}- C_r q a^2 V_N/n .
 \end{aligned}
$$
第二式在 $T'=T_N-G$ 上用 Hölder。把 (4)、(5) 代入得
$$
        \left|\log E e^{uT_N}-\tfrac12 u^2 E T_N^2\right|
                   \le C_r a^2 V_N\left(n^{-1/2}+
                                             (a^2 V_n)^{-1}\right).
$$
括号至多 $C_r(a^{1/3+\delta/2}+a^{3\delta})$。三段合并可取 $\epsilon=\delta$。

对齐次模板，有限范围有界作用的每格对数配分有极限。具体地，用边长 $m$ 的小立方铺大立方，去掉跨盒作用及未铺满的边条，先送大立方边长趋于无穷，每格上下极限之差至多 $C_r/m$。全格中仅在 $Q_N$ 内加势，先给外部真角再作配分比，和两份自由盒配分之比相比，对数误差至多 $C_r N^2$，来自跨壁及厚 $r$ 的边条。故 $V_N^{-1}\log E e^{uT_N}\to P(u)-P(0)$。用 (4) 上游的四次衰减及支配收敛得 $V_N^{-1}E T_N^2\to\chi_D$，证明 (2)。凸性使任一单侧导数夹在步长 $|u|^{1+\epsilon/2}$ 的两道割线斜率之间，给出所述余项。同样的割线比较也适用于 (1) 的有限表。
