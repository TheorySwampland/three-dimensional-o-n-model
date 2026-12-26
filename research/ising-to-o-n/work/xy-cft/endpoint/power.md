# 真二荷壳在正下密度半径上有正幂下界

**定理，研究推导待复核。** 三维最近邻铁磁 XY 取 $\beta_\chi$ 的零场自由态。记
$$
    K(v)=E[z_0^2\bar z_v^2],\qquad
     W_R=R^3 K(R e_1),\qquad Y_R=\sum_{v\in Q_R}K(v).
$$
存在 $\eta>0$，使一组正下密度的二进指标 $j$ 满足
$$
                W_{2^j}\ge 2^{\eta j},                               \tag{1}
$$
且同一组半径具有[联合纪录](../virial/slope.md#两项同时的单向比较)上的非高斯亏损、普通历史及荷比幂降。特别有 $\eta'>0$ 使
$$
       \boxed{\qquad
                    Y_R\ge R^{\eta'}\qquad(R\text{ 充分大}).
               \qquad}                                              \tag{2}
$$
不假设场的全格距极限、指数存在或二荷二点正规变化。

## 一个缓慢增加的序列将给出所需半径

取[任意选层的费用 (1)](cost.md#半径序列)的全部 $R_j=2^{m_j}$，$w_j=W_{R_j}$。取 $q=e^{-\nu}$，置
$$
     L_0=1,\quad L_j=\min\{L_{j-1},\,w_j^{-1}+qL_{j-1}\},\qquad
                       h_j=-\log L_j.
$$
由[任意子集的最小值 (2)](../arm/ledger.md#将所有子集同时计入)，$h_j$ 非降，且 $w_j\gtrsim e^{h_j}$。将证明
$$
                     \liminf_{N\to\infty} h_N/N>0 .                 \tag{3}
$$
反设沿某列 $h_N=o(N)$。于是[母根选取 (4)–(6)](../arm/ledger.md)适用。该处从前缀最大值上界只用到 $h_N=o(N)$，所以本反设已足够。取其中一个保留根 $n$，母尺度 $R=R_n$ 有 $\log R\asymp N$，$W_R\asymp e^{h_n}=e^{o(N)}$。用[迟返的两个小半径](../arm/ledger.md#迟返所用的两个小半径)，得到满足[每次到访的占据](sequence.md)全部输入的 $s_l,t_l$，$1\le l\le J,\ J\gtrsim N$。特别
$$
   \log_2(R/s_l)\in[l,C l],\quad W_R/W_{s_l}\lesssim e^{\epsilon_N l},
                         \qquad \epsilon_N\to0.
$$
取该文的对角子列。根据[两档迟返 (2)](pairing.md#只在指定半径用二荷历史)，有固定 $\beta>0$，对固定的充分小 $h>0$ 和 $C'>0$，
$$
    \mathscr M\left[
       \frac{T^{\rm out}_{v,h}(x_v+Q_{\lceil C's_l\rceil})}
                  {\Gamma_{s_l}}\right]\lesssim_{h,C'} e^{-\beta l}.
                                                                    \tag{4}
$$
这里只在 $s_l$ 使用，$g_s=s^{-3}\sum_{Q_s}G$，$b_s=\sqrt{K(s e_1)}$，$\Gamma_s=s^3 b_s$。当 $l$ 各自固定后过极限，$W_R/W_{s_l}$ 的上极限有不依赖 $l$ 的固定上界。

## 一团的所有相遇都能留在首段

取[独立桥与内相遇 (2)](cost.md#半径序列)的 $P=\mu_{ff}\otimes\mu_{ff}$，$f=\mathbf1_{Q_R}/(R^3\sqrt{g_R})$。由[打包界 (2)](sequence.md#整个相遇集的打包)，将 $P$ 限制到 $E_R$ 后，$\mathcal I/R$ 的任何紧集律极限都几乎处处为有限集，且总质量有正下界。因此可再取一次子列及固定的 $\sigma,d_0>0$，$\sigma$ 充分小，使对任意固定 $r\in(0,\sigma)$，以下事件的质量下极限至少为 $4d_0$，
$$
    E_R,\qquad
    \forall i,j\in\mathcal I,\quad
             |i-j|<rR\quad\text{或}\quad |i-j|>8\sigma R .
$$
这是[分开不同相遇位置](chronology.md#隔开不同位置的相遇)中的开集论证。

给任意固定 $0<\lambda<\sigma/100$，取 $h=\lambda/100$。由[每次到访 (3)](sequence.md#每一次到访的游程)，可取固定 $a_*>0$ 及无穷多个趋零的 $r$，均不依赖 $\lambda$，使每次到访任一交点 $i$ 时，在两个方向首达 $hR$ 以前且位于 $i+Q_s$ 的实际时间至少为 $a_*\Gamma_s$，$s=rR=s_{m+1}$。在 $N\to\infty$、再沿这些 $r\downarrow0$ 的次序下，例外质量上极限至多 $d_0/2$。

若 $|i-j|<s$ 的两个交点在同一条桥上有两次到访之间的行程离 $i$ 达到 $\lambda R/3$，取恰好这两次到访的上述时间集合。于是从第一份集合的任一时刻 $v$ 至第二份集合的任一时刻，都走远了 $\lambda R/5$，两时刻位置却至多相距 $3s$。否则接回至原到访的两短段，不会有 $\lambda R/3$ 的远行。这里允许 $i=j$。若发生于第一桥 $A$，再取第二桥 $B$ 对 $i$ 的一份时间集合，失败样本对下式至少贡献 $a_*^2\Gamma_s^2$，
$$
     \int \mathbf1_{\{T^{A,\rm out}_{v,\lambda/5}
                       (x_v+Q_{5s})\ge a_*\Gamma_s\}}
                            \,T^B(x_v+Q_{5s})\,dv .
$$
只在交点附近的小盒计标记，并将四端分别限制到与盒有固定间隙的范围。用 (4) 与[逐点一访 (3)](cost.md#标记下尾)，如[团内往返 (3)–(4)](chronology.md#单团内也没有固定大小的往返)，得到失败质量至多
$$
                         C_{\lambda,a_*}\frac{W_R}{W_s}e^{-\beta m}.
$$
另一条路同样。按上述次序这趋于零。此处没有限制一处相遇的发生次数。

各桥取一枚时间标记，位置 $x=x_v,y=x_u$，用 $x$ 为共同中心。记 $L=\lfloor\lambda R\rfloor$，$S=\lfloor\sigma R\rfloor$。两路在标记前后两个方向各自首达 $\partial Q_L(x)$ 以前的部分分别为 $A_{\rm in}, B_{\rm in}$，其余为 $A_{\rm out},B_{\rm out}$；$A_{\rm mid}$ 为第一路两向首达 $\partial Q_S(x)$ 以前的部分。置
$$
    \mathcal J=(A_{\rm out}\cap B_{\rm in})\cup(A_{\rm mid}\cap B_{\rm out}).
$$
用 $D(x)$ 指 $|x|\le2 C_*R$ 且四端距 $x$ 都在 $[c_*R/2,3 C_* R]$。由上面留下的事件取任一交点 $i$，只在两路各自选好的 $i$ 附近时间集合中取标记。近团的所有到访都在 $A_{\rm in},B_{\rm in}$ 内，其他相遇不在 $B_{\rm in}$ 或 $A_{\rm mid}$ 内。因此如[移动标记 (5)](chronology.md#移动两枚根标记)，对每个 $\lambda$ 及上述足够小的固定 $r$，
$$
   \liminf_N
    \frac1{\Gamma_s^2}\int\!\!\int\!\!\int
       \mathbf1_{\{D(x),\ |x-y|\le 3s,\ \mathcal J=\varnothing\}}
                       \,dv\,du\,dP \ \ge\ 2d_0 a_*^2.              \tag{5}
$$

## 首达前取得两份时间

在给定的小盒内用 $\mathscr M$ 标记第一条桥，在 $D(x)$ 的端窗限制下，$v$ 前后两个方向分别首达 $\partial Q_S(x)$ 以前的时间记为 $S_v^\pm$。对每个 $\varepsilon>0$，有 $\tau_*>0$，使
$$
       \limsup_N \mathscr M\{\min(S_v^+,S_v^-)<4\tau_*\Gamma_R\}
                                      \le\varepsilon .              \tag{6}
$$
为保持 (4) 的区域与停点分离条件，先把 $x$ 的可能范围用固定多个母格覆盖，按每座格分别采用最宽的允许端窗，取 $\sigma$ 足够小。(6) 可对这样的各项相加，允许事先调整 $\varepsilon$。

事实上照[首达以前的两份时间](arrival.md#首达以前的两份时间)，先定足够大的 $p$，在连续 $p$ 个被查级用[完整下尾 (4)](cost.md#标记下尾)，除任意小的质量外至少一级有 $T(B_{j_l}(x_v))\ge 2u\Gamma_{s_l}$。在任一格内按本格累计时间标记，前后任一侧少于整格时间的 $\zeta$ 比例的标记只占至多 $2\zeta$，故可去除所有这些级上不合格的标记，费用 $O(p\zeta)$。固定 $\zeta$ 后，把这段级的起点移到充分深但固定的位置。由 (4)，其中某一级的迟返超过 $\zeta u\Gamma_{s_l}$ 的标记质量可以任意小，首达尺度可在 (4) 中取 $\sigma R/2$。故存在一级在首达以前的两侧各有 $\zeta u\Gamma_{s_l}$ 的时间。各 $d_l$ 为固定整数，$\Gamma_{s_l}/\Gamma_R\ge 2^{-3d_l}$，得到 (6)。

## 反向项不容许这一团

取 $\theta>0$ 充分小，令 $l_*=\lfloor\theta R\rfloor$。由[全程时间界 (3)](pairing.md#只在指定半径用二荷历史)，除上极限至多 $\varepsilon$ 的标记质量外，在 $x+Q_S$ 中任一位置的 $2l_*$ 盒内，第一路的整程时间都至多 $\tau_*\Gamma_R$。合并 (6)，在第一路前后两臂各取首达 $S$ 以前的一枚时间，可避开 $x+Q_{l_*}$ 并使所取两位置互距至少 $l_*$。各臂可选时间均至少 $\tau_*\Gamma_R$，合取时乘积积分至少 $(\tau_*\Gamma_R)^2$。当 $\lambda$ 充分小时，这是[反向配偶的分离选法 (1)](../virial/couple.md)，只涉及首达 $L$ 之后的中段。

对不合格标记，第二路在 $x+Q_{3s}$ 的时间积分至多 $C b_R s^3$，故 (5) 中未取极限的量由不合格项贡献的上极限至多
$$
           C\varepsilon\limsup_N
             \frac{\Gamma_R b_R s^3}{\Gamma_s^2}
                = C\varepsilon\limsup_N W_R/W_s\lesssim\varepsilon .
$$
其余标记固定 $x,y$，按[两份双臂的两个平方](../virial/palm.md#两个平方)，$\mathcal J=\varnothing$ 时相对振幅的下界为一。故每对位置的合格贡献在未除 $\Gamma_s^2$ 时至多为[反向配偶 (2)](../virial/couple.md#结论)的端窗平均上界
$$
            C b_R^2\lambda^{\epsilon_0}\theta^{-C_0}
                                         (1+1/\tau_*).
$$
此处取端距至少 $c_*R/2$、至多 $3 C_* R$，只改变固定的几何常数。两篇的母尺度均只要求联合纪录，历史包络按该纪录与 $g_R,b_R$ 比较，概率端窗改为 $f$ 乘 $g_R^{-2}$，同[共同回避的代价 (3)](coincidence.md#共同回避的代价)。位置对数至多 $C R^3 s^3$，除 $\Gamma_s^2$ 又只出现 $W_R/W_s$。故 (5) 左端至多为
$$
              C\varepsilon+C\lambda^{\epsilon_0}
                                    \theta^{-C_0}(1+1/\tau_*).
$$
先取 $\varepsilon$ 足够小，再相应取 $\tau_*,\theta$，然后令 $\lambda$ 足够小，最后取所需的固定 $r$，与 (5) 矛盾。

得到 (3)。因 $m_n\asymp n$，$w_n\gtrsim e^{h_n}$，所以 (1) 对所有充分大的 $j=m_n$ 成立。任一大 $R$ 取 $n$ 最大使 $2^{m_n}\le R$，有 $n\asymp\log R$。由[壳上的位置比较](../virial/charge.md#对数密度)，$Y_R\gtrsim w_n$，得到 (2)。
