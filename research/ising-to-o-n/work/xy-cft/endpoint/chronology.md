# 一小团内的全部相遇可以同时留在四个首段里

**条件推导，待复核。** 延续[相遇集打包](packing.md)的三维临界自由 XY、非零全格距磁极限、三半反设、半径列 $R$、独立普通桥乘积 $P$ 及内相遇事件 $E_R$。沿一次子列，下文的 $R$ 极限都在该子列上。对根时刻 $t$ 所在位置记 $x_t$。

## 隔开不同位置的相遇

存在固定 $d_0>0$ 及 $0<\sigma<c_*/100$，使得对每个固定 $0<r<\sigma$，
$$
  \liminf_R P\left\{E_R,\quad
       \forall i,j\in\mathcal I,\quad
       |i-j|<rR\ \text{或}\ |i-j|>8\sigma R
                      \right\}\ \ge\ 4d_0 .                          \tag{1}
$$
确实，将 $P$ 限制在 $E_R$ 后，把 $\mathcal I/R$ 视为固定紧盒中的非空紧集，在 Hausdorff 距离下取有限测度弱极限，由[内相遇 (1)](packing.md#内部相遇)知总质量有正下界。互距严格大于 $r$ 的打包数下半连续，因任一有限组满足严格不等式的点在充分小的 Hausdorff 扰动后仍能选到。故由[打包上界 (5)](packing.md#整格与时刻分开处理)并令 $r$ 下降到零，极限集的点数期望有限。于是可选 $\sigma$ 使极限中所有不同点的距离都大于 $10\sigma$ 的质量至少为 $4d_0$，单点集亦计入。没有两点距离落在 $[r,8\sigma]$ 是开条件，因此得到 (1)。

## 单团内也没有固定大小的往返

给任何固定 $0<\lambda<\sigma/100$。以下存在 $a>0$，可统一于这些 $\lambda$，使对所有充分小的固定 $r>0$，在 (1) 的事件中还能要求下述性质，所剩质量的 $R$ 下极限至少为 $2d_0$。

* 每个交点 $i$ 可在两路各选一份经过 $i$ 的时刻。在前后分别首达距 $i$ 为 $hR$ 以前、且位置在 $i+Q_{\lfloor rR\rfloor}$ 的时间集合，记为 $\mathcal U_i^A,\mathcal U_i^B$。取 $h=\lambda/100$，两份长度均至少 $a\Gamma_{\lfloor rR\rfloor}$。
* 若 $i,j\in\mathcal I$ 且 $|i-j|<rR$，则在同一路上任一从 $i$ 的到访到 $j$ 的到访之间的步列，全部在 $i+Q_{\lfloor\lambda R/3\rfloor}$ 中。允许沿路任一方向。

第一条由[分游程的共同占据 (6)](packing.md#在一次固定的首达以内恢复两份质量)，误差取低于 $d_0/2$。第二条先对 $i=j$ 由[短弦的全体相遇限制 (1)](../virial/return.md)成立，代价 $o(1)$；还可要求每个交点两次到访之间的直径均小于 $R^{1/2}$。若第一条成立但第二条在 $A$ 上失败，则对所有 $t\in\mathcal U_i^A,\ t'\in\mathcal U_j^A$，从 $x_t$ 至 $x_{t'}$ 的行程必曾离开 $x_t+Q_{\lfloor\lambda R/5\rfloor}$。事实上，从任一个所选时刻到对应的失败到访，只经过首达以前的小段和同一点两次到访的短弦，离该交点至多 $hR+R^{1/2}+2$。若中间行程也不出所述盒，合并后就不会违反第二条。这里取 $r<\lambda/1000$ 即可。因而
$$
    |x_t-x_{t'}|\le 3rR,\qquad
       T^{A,\rm out}_{t,\lambda/5}(x_t+Q_{\lceil 4rR\rceil})
                           \ge a\Gamma_{\lfloor rR\rfloor}
                       \quad (t\in\mathcal U_i^A).                   \tag{2}
$$
两方向的迟返都已计入。

用固定多个小格 $U$ 分开 $i$ 的位置，略作加厚后，所有端窗仍可限制到距该格有固定正隙的部分。记 $s=\lfloor rR\rfloor$。每个失败样本为下述非负量至少贡献 $a^2\Gamma_s^2$，
$$
      \int_{\{x_t\in R U\}}
       \mathbf1_{\{T^{A,\rm out}_{t,\lambda/5}
                           (x_t+Q_{5s})\ge a\Gamma_s\}}\,
                        T^B(x_t+Q_{5s})\,dt .                       \tag{3}
$$
这是先把 $\mathcal U_i^B$ 的全部时间留给第二份桥，再在 $\mathcal U_i^A$ 上用 (2)。将 (3) 对独立两桥积分，$B$ 端由[逐点一访 (2)](arrival.md#三半端点下普通桥的时间标记与迟返)至多付 $C s^3 b_R$，$A$ 端由[迟返 (3)](arrival.md#走远以后)至多付 $C_{\lambda,a}\Gamma_R r^\eta$，因为 $\Gamma_{5s}\lesssim\Gamma_s$。故所求失败质量至多
$$
             C_{\lambda,a}\frac{s^3 b_R\Gamma_R}{\Gamma_s^2}
                                r^\eta
                  = C_{\lambda,a}\frac{W_R}{W_s}r^\eta .             \tag{4}
$$
先固定 $r$ 送 $R\to\infty$，再令 $r\downarrow0$ 即可使其任意小。$B$ 上的同一情形交换两桥。此处只用了实际时间的平均迟返，未将它直接解释为迟返事件概率。

## 移动两枚根标记

给独立两桥各取一枚时刻 $t,u$，位置记为 $x,y$。把各桥沿时间标记切成从标记点出发的两条臂。用同一中心 $x$、内半径 $L=\lfloor\lambda R\rfloor$，两桥各自两条臂在首达 $\partial Q_L(x)$ 以前的部分分别为 $A_{\rm in},B_{\rm in}$。从首达当次起的全部余路为 $A_{\rm out},B_{\rm out}$。还记 $A_{\rm mid}$ 为第一桥的两臂从根至首次抵达 $\partial Q_S(x)$ 以前的部分，$S=\lfloor\sigma R\rfloor$。定义
$$
         \mathcal J=(A_{\rm out}\cap B_{\rm in})
                       \ \cup\ (A_{\rm mid}\cap B_{\rm out}).
$$
位置按到访计，使用[两份前缀的收费范围](../virial/palm.md#两个平方)。下文将四个原端限制为到 $x$ 的距离均在 $[c_*R/2,3 C_*R]$，并取 $|x|\le 2 C_*R$，合记为 $D(x)$。有
$$
 \boxed{\qquad
    \liminf_R\frac1{\Gamma_s^2}
     \int\!\!\int\!\!\int
          \mathbf1_{\{D(x),\ |x-y|\le 3s,\ \mathcal J=\varnothing\}}
                                 \,dt\,du\,dP
                   \ \ge\ 2d_0 a^2 .
       \qquad}                                                       \tag{5}
$$
这里 $d_0,a,\sigma$ 都不依赖 $\lambda$。对每个充分小的 $\lambda$，$r$ 可再取任意充分小的固定值。

确实在前节留下的样本上取任一交点 $i$，只留 $t\in\mathcal U_i^A,\ u\in\mathcal U_i^B$。两根的距离至多 $2s$，四端条件成立。若另一交点 $j$ 离 $i$ 至多 $rR$，则它的所有到访都在两份桥的相应内段上，因为从 $t,u$ 到它只经首达以前的短段和直径受控的行程，沿途距 $x$ 均小于 $L$。其它交点距 $i$ 超过 $8\sigma R$，故不在 $A_{\rm mid}$ 或 $B_{\rm in}$ 中。因此 $\mathcal J$ 空。所留标记对质量至少 $a^2\Gamma_s^2$，即得 (5)。这一移动允许两枚根彼此不同，并在内段中保留任意多次旧相遇。
