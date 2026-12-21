# 增长次数下的下降纪录剩余权

**研究稿，待复核。** 在三维临界自由 XY 的 W 反设下，用[下降纪录](../thin/weight.md)的记号
$$
 a_i=2^{-3i/2}X_{2^i},\qquad h_i=2^{3i/2}g(2^i),\qquad
 \mathcal R=\{i:2^ih_i\ge 2^u h_u\ (0\le u\le i),\
                                    h_{i+1}\le 2^{1/5} h_i\}.
$$
再取 $Y_s=\sum_{|x|_\infty\le s}\langle z_x^2\bar z_0^2\rangle$。用[增长次数试验](rate.md)中的 $T_L,\Delta_s$，置
$$
 \begin{aligned}
        T&=\min\left\{T_L,\
                 \left(\max_{\sqrt L/2\le j\le L/8,\ j\in\mathbb N}
                         \frac{\log(2+Y_{2^j})}{j}\right)^{-1}\right\},
       &m&=\lfloor T^{1/100}\rfloor,\\
     \ell&=\lceil 2\exp(m^{25})\rceil .
 \end{aligned}
$$
由[荷二增长判据](../../large-charge/chargecriterion.md)，$T\to\infty$，且 $\ell=L^{o(1)}$。下面不假设普通二点和有统一下增长。

存在独立于 $m,L$ 的正整数 $C_*$ 及 $c>0$，使在 $C_m=C_*m$、
$$
                  \sqrt L\le J,\qquad C_m J\le L/128
$$
时，对每个至多有 $m-1$ 枚整数的集合 $E$，都有
$$
 \boxed{\quad
  \sum_{\substack{i\in\mathcal R\cap[J,C_mJ]\\
                         |i-t|\ge\ell\ \forall t\in E}}
           a_i^2\ge cJ \min_{J\le i\le C_mJ}a_i^2 .
 \quad}                                                            \tag{1}
$$
$L$ 的起点与 $J,E$ 无关。相比[固定次数版本 (1)](../thin/weight.md#结论)，去掉该文 $Z_J$ 项，只保留所需的振幅下界。关键是异常步数即使随邻域长度增长，也只需按邻域**总长度**和少数跨出去的跳跃分开计费。

## 两种跨度的常数

记 $w_i=2^{3i}\langle z_0^2\bar z_{2^ie_1}^2\rangle$，$W_i,R_i,p_i,B_D$ 用[长步比较](../thin/jump.md)中的定义，$R_i=1+\log_2(1+W_i)$，$\mathcal I$ 是 $2^{i/4}a_i$ 的历史纪录。下面核对[对数振幅证明](../thin/weight.md#剩余权过小时全段的对数振幅)中随参数增长的四处。

1. 对 $J\le i\le C_mJ$，由[长步比较 (1)](../thin/jump.md)取上截指标 $2 C_mJ$，
$$
      R_i\le C\log(2+Y_{2^{2 C_mJ}})\le C m J/T=o(J/m).             \tag{2}
$$
同样 $w_{i-3}\le 2^{o(J)}$。二点振幅有[固定的双边粗界 (2)](../thin/weight.md#两种纪录的缺口)，可取 $1/6<\sigma<1/5$。

2. [局部重新起算 (5)](../thin/weight.md#从缺口端点附近的荷二权重新起算)仍成立。确实卷积满足 $W_i\le C\sum_{j\ge0}2^{-c_1|j-i|}w_j$，$c_1>0$ 固定。对 $j<\sqrt L/2$ 或 $j>L/8$ 用 $w_j\le2^{o(j)}$，该部分为 $o(1)$，因为 $\sqrt L\le i\le L/128$。余下有 $w_j\le C Y_{2^j}\le C e^{j/T}$，由[荷二位置比较](../../switch/visit/macro.md)即得。因此若 $W_i$ 超过足够大的固定常数，必有 $|j-i|\le C(1+mJ/T)=o(J)$ 满足 $w_j\ge1$。把该 $j$ 代入原证明，$a_i\le 2^J$ 时同样有 $p_i\ge 2^{-3J}$。此步所用中间半径偏移量的全部误差只在指数里付 $o(J)$。

3. 短步跨度取 $M=\lceil C_m+K_0+1\rceil$，$K_0$ 是[两种纪录之间的固定距离](../thin/weight.md#两种纪录的缺口)。[固定跨度 (7)](../../large-charge/conedrop.md#有界间距处用高斯四点)的误差可在本范围内统一控制。原证明使用窗口覆盖 $Q_{4s}$，这里用 $\psi$ 覆盖，支撑扩大到 $Q_{8s}$，仍距选定的远点至少 $90D$。四点亏损的和除以 $s^9 A_D A_s$ 至多 $C\sqrt{\Delta_s}$，再限制到相对点数至少 $c2^{-3M}$ 的三元组。于是坏三元组比例至多 $C2^{3M} e^{-T/2}=o(1)$。所以短步已经有统一的 $p_j\ge c p_i-C B_D$，不另要求 $L$ 超过未知的 $M$ 依赖起点。

4. 把距离 $E$ 不超过 $\ell+K_0$ 的区域及开头 $K_0$ 个指标合并成至多 $m$ 个整数区间。总长为 $O(m(\ell+K_0+1))=o(J)$。对起点、终点都在同一这种区间内的长步，使用[任意跨度的直接比较 (2)](../thin/jump.md#传递量和结论) $p_j\ge c2^{i-j}p_i$，其跨度和至多该总长。起点在区间内、终点跳到区间外的步至多 $m$ 个，以[缺口估计 (3)](../thin/jump.md#传递量和结论)每步付 $C(R_i+R_j)$，由 (2) 合计 $o(J)$。因此所有异常长步的对数损失仍是 $o(J)$，不必把 (2) 乘上 $\ell$。

## 剩余权

若左侧已超过 $J\min a_i^2$ 则无需再证。否则每个未删的下降纪录均有 $a_i\le\sqrt J\,a_J$。固定末纪录 $n\in\mathcal I\cap[J,C_mJ]$，按[对数振幅证明](../thin/weight.md#剩余权过小时全段的对数振幅)选取传递步。第一枚不小于 $J$ 的纪录在 $O(J)$ 以内。由直接比较及一个固定首纪录的正下界，可从 $p\ge2^{-CJ}$ 开始。总步数至多 $2 C_mJ/M+2\le 2J+2$。

对未归入第 4 条的长步 $i\to j$，其起点附近 $K_0$ 内有未删的下降纪录，故 $a_i\le C\sqrt J\,a_J\le2^J$，同样 $a_j\le C a_i\le2^J$，最后一个不等式在放宽常数后由固定粗界 $a_J\le C2^{\sigma J}$ 给出。若这两个端点有一个 $W$ 超过第 2 条的门槛，就可在那里用 $p\ge2^{-3J}$ 重新起算。选最后一次如此重启的端点。若在长步的左端，余下这一跳用 (2) 只付 $o(J)$。未重启的情形从首纪录开始。后续除第 4 条的异常长步外，长步都只用固定因子。与原证明相同，把传递因子缩小到至多 $1/2$，使减项之和至多 $2C B_D$。由 $p_n\le C B_D$ 得 $B_D\ge 2^{-C'J}$，常数与 $m,C_m$ 无关。

由 $B_D=2^{9/2}\sqrt{w_{n-3}}/a_n$ 及 (2)，所有这些纪录都有 $a_n\le 2^{C''J}$。非纪录不超过此前最近的纪录，结合[轴值下界 (3)](../thin/weight.md#两种纪录的缺口)得到
$$
                   2^{-K_1J}\le h_i\le2^{K_1J}
                             \qquad (J\le i\le C_mJ)
$$
且 $K_1$ 是固定常数。于是[删去邻域的证明](../thin/weight.md#去掉少数邻域)给出固定 $K_3$，每个长度 $K_3J$ 的子区间都含下降纪录。取 $C_*=4K_3+4$，能放 $m$ 个互距至少 $J$、各长 $4K_3J$ 的区间。$\ell=o(J)$，所以至少一个区间被完整保留。在其首、尾各 $K_3J$ 内取下降纪录 $k,l$。由同文 (9)，
$$
          \sum_{i\in\mathcal R\cap[k,l]}a_i^2
                  \ge c\sum_{i=k}^l a_i^2\ge c' J\min a_i^2 .
$$
这就证明 (1)。其中 $C_*$ 的选择可以放在最后，因为前面各步只要 $C_*$ 是固定常数就有相同的最终 $K_1,K_3$，允许起点变大。
