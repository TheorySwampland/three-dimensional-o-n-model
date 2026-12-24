# 两圈测试的内部

研究推导，待复核。取[外部估计](outer.md)的温度与记号。以[反射作差](reflect.md)的 $\Delta$ 比较相距至少 $H$ 的两份远端（距离指到原点），
$$
       H\le N^{3/4},\qquad P=H^{2/3}\le\sqrt N .
$$
点源二点至少为 $N^{-14}$，也允许[光滑源](outer.md#远点和修正核)。则
$$
       \boxed{\qquad
          |\Delta D_0|\lesssim_* H^{-2} + Z H/N^2 .
       \qquad}                                                       \tag{1}
$$
这里 $D_0$ 在反射远点时不变，故 (1) 正是两端 $\beta\mathcal L g/g$ 的差，上述光滑源在这个比的分子、分母分别取相同平均。

## 先取点态的二点积差

令 $r=\lfloor c H/L^5\rfloor$。可假设 $P\ll r$，否则结论由粗界及增大固定对数幂得到。沿用[偏心的对称源](reflect.md#允许稍微偏心的对称源)，允许将两组反射源同时平移 $-v$，$|v|_\infty\le C P$，分母不改。则
$$
 \begin{aligned}
  |\Delta D_z|&\lesssim_* H^{-2}+N^{-1}
               +\frac{|v|^2}{H^2\langle z\rangle^2}\quad(z\in Q_{4r}),\\
  |\Delta R_{ij}|&\lesssim_* P^{-1}
                          \qquad(i,j\in Q_{C P}).                   \tag{2}
 \end{aligned}
$$
第一式按原文 (5)，用原[双窗口界](weak.md#结论)已足够，因为 $H\le N$。第二式用[混合差分](reflect.md#近对角的二点积响应差)，保留原计算中尚未代幂的项，得上界
$$
 C L^C\left[
        H^{-1}+N^{-1}+H^2/N^2+P(H^{-2}+N^{-1})+P^2/H^2\right]
                                            \lesssim_* P^{-1}.
$$
四份平移后的源仍有局部可比性，按[外部估计](outer.md#远点和修正核)用它们各自的平均和相对变化即可。

以下回到 $v=0$，直至处理原点接触行才再用第二式的偏心版。以 $T^0=T^{0,r}$ 表示[紧支撑对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)，以 $T^p=T^{p,P}$ 表示中心 $p$、半径 $P$ 的内测试。记
$$
 \begin{array}{ll}
    s\asymp\max(\langle p\rangle,\langle q\rangle),&
    u\asymp\langle p-q\rangle,\\
    t\asymp\max(\langle i-p\rangle,\langle j-p\rangle),&
    d\asymp\langle i-j\rangle.
 \end{array}
$$
都是光滑二进尺度，$s\lesssim r,\ u\lesssim s,\ t\lesssim P,\ d\lesssim t$。两圈的测试权 $T^0_{pq}T^p_{ij}$ 在同一组尺度上，绝对质量至多
$$
                       C\frac{u^2}s\frac{d^2}t .                    \tag{3}
$$
这是因为点对数至多 $C s^3 u^3 t^3 d^3$，权至多 $C s^{-4}u^{-1}t^{-4}d^{-1}$。使用[光滑分格](weak.md#矩形测试的计算)时，固定 $i$ 后，$p,q,j$ 可分别展宽到 $a=\min(t,u),u,d$。具体可先按 $p$ 的尺度 $a$ 和 $q$ 的尺度 $u$ 分格，保留相应的相对位置限制，再按 $j-i$ 的尺度 $d$ 分格。总绝对上界仍为 (3) 的常数倍。需展宽原点时用尺度 $u$，共同平移只影响外圈的权，其差分界允许这一尺度。

## 内部的总误差

以 $\sum_{\rm in}$ 表示保留 $s\le P$ 的层，使用光滑分界。证明
$$
                \left|\sum_{\rm in} T^0_{pq}\Delta E_{pq}\right|
                                             \lesssim_* P^{-1}.      \tag{4}
$$
先对[三点积方程 (3)](response.md#两次求导)的差施加内测试。要提取 $\Delta W_p^{pq}$；还须抵消 $\Delta R_{pq}$ 的主项。详列每项，因均为二进求和，固定层有右侧上界即足够。

**内测试的左端。** 对 $i,j$ 分部后未截断的主核只余零对角。截断产生的权在 $t\asymp P$ 处为 $O(P^{-5}d^{-2})$，质量 $O(d/P^2)$。固定 $p$，对 $i,j,q$ 各取尺度 $d,d,u$，于是 $B$ 额外给 $C/\sqrt{d\min(d,u)}$（不必再展宽原点）。乘外质量后为
$$
       \lesssim_* \frac{u^2}{sP^2}\sqrt{\frac d{\min(d,u)}}
                                                     \lesssim_* 1/P.
$$
修正项直接取 $d=P$，有同一界。

**四点积及换核。** 在 $N^{-1}$ 倍的三、四点积及 $\Delta W_i^{pq}(g(i-j)-G(i-j))$ 中，后面一项也有 $C/N$ 因子。原点接触的行除外，各项系数均在公共平移下不变（仅外测试需平移）。展宽 $0,p,q$ 至 $u,a,u$，固定 $i,j$，得额外因子 $C L^C/\sqrt{a u}$。故费用至多
$$
           C L^C\frac{u^2}{s}\frac{t}{N\sqrt{a u}}
                   \lesssim_* P/N\le P^{-1}.
$$
末步对 $t\le u$ 用 $\sqrt{tu}\le P$，否则用 $t\le P$。

**$\Delta D_i A^{pq}_{ij}$。** 此时 $\Delta D_i$ 至多 $C L^C P^{-2}$，固定 $i$，由 $A$ 的三个平均另得 $C/\sqrt{aud}$，故不超过
$$
       C L^C P^{-2}\frac{u^2}s\frac{d^2}{t\sqrt{aud}}
           \lesssim_* P^{-2}\sqrt{ut/a}\lesssim_* P^{-3/2}.
$$

**$\lambda_i^{pq}\Delta R_{ij}$。** 取出 (2) 中 $C L^C/P$，固定 $i,j$，用[局部化 (1)](outer.md#单次对角的局部化)估 $p,q$ 平均。若 $t\le u$，将 (3) 乘
$$
              C L^C\left(\frac1{t^2 u}+\frac{1}{\sqrt{Ntu}}\right)
$$
至多得 $C L^C (u/s)(1/t+\sqrt{tu/N})$，足够。若 $t\ge u$，在每个尺度 $u$ 的 $p,q$ 格对上用
$$
        \frac{C L^C}u\left(
             \frac1{(u+|i-p_0|)^2}
               +\frac1{(u+|i-q_0|)^2}+N^{-1/2}\right),
$$
其中 $p_0,q_0$ 为格心。再将 $i$ 求和，前两峰各按尺度 $t$ 的平均为 $O(1/t^2)$。确实固定这对格心，$i$ 在 $O(t)$ 盒中，每个 $i$ 对应的 $j$ 数至多 $C d^3$，故此处可先按相应的体积上界取平均。将 (3) 乘这个平均至多得 $C L^C(u/s)(1/t+t/\sqrt N)$，亦足够。

**原点行。** 它对 $j$ 的绝对和至多 $C/\langle p\rangle^2$。该行的源差至多 $C L^C/P$，由 (2) 用原点移到 $j$ 后的偏心版本，因所有内部位置均在 $Q_{C P}$。外圈权乘 $1/\langle p\rangle^2$ 的绝对和有界，故在 (4) 内。

**两个接触行。** $i=q$ 行的绝对和至多 $C/u^2$，各项差均为 $O_*(1/P)$，由 (2) 及 $N^{-1}$ 倍项的粗界。乘外圈质量后即够。$i=p$ 行按[两行抵消](weak.md#两行接触与主项抵消)。$N^{-1}B^{pj}_{pq}$ 及 $g(p-j)$ 换成 $G(p-j)$ 的误差直接用 $C P/N$。$g(p-q)\Delta R_{pj}$ 用 (2) 及 $g(p-q)\le C/u$。余下
$$
             \sum_j T^p_{pj}\Delta R_{qj}
$$
可把 $\Delta R_{qj}$ 换成 $\Delta R_{qp}$。固定 $j-p=w$，平移外权后以 $\pm w$ 作平均，外权在 $s,u$ 层的二次差的绝对和至多 $C(u^2/s)|w|^2/u^2$，两次差的路径上只会用 $Q_{CP}$ 内 $\Delta R$。内行关于 $w$ 的二次绝对矩为 $O(L)$，所以 (2) 仍给 $O_*(1/P)$。行和剩下 $D_0^*+O(P^{-2})$，与 $-1$ 一项合并，$D_0^*-1=1-\delta+O_*(1/N)$，总误差满足 (4)。$\Delta E$ 中 $\mathbf1_{p=0}\Delta R_{pq}$ 用 (2) 就够。至此证明 (4)。

## 外圈合并

在 $\sum T^0\Delta E$ 的 $s>P$ 部分，按[外部 (4)](outer.md#增强的双窗口)，每个 $u$ 用该尺度的两个窗口，费用至多
$$
 \begin{aligned}
  &C L^C\sum_{P\lesssim s\lesssim r}\sum_{u\lesssim s}
       \frac{u^2}s\left(u^{-2}+\frac1{u\sqrt N}+N^{-13/10}+Z/N\right)\\
  &\hspace{35mm}\lesssim_* P^{-1}+ Z H/N .
 \end{aligned}
$$
用了 $H^{5/3}\le N^{5/4}\le N^{13/10}$。回到[二点积差的方程 (4)](reflect.md#允许稍微偏心的对称源)，在原点施加 $T^0$。左侧分部和零行源项至多 $O_*(H^{-2})$。两段 $\Delta E$ 之和再除以 $N$，因 $NP\ge H^2$，正落入 (1) 右侧。

换 $g$ 为 $G$ 的代价也需改进。由 (2) 的第一式及[修正核的衰减 (3)](outer.md#远点和修正核)，至多
$$
       C L^C(H^{-2}+N^{-1})\sum_{s\lesssim r}\sum_{u\lesssim s}
                                     \frac{u^2}s\frac{Z+1/u}{N}
              \lesssim_* H^{-2}+ZH/N^2 .
$$
这给出 (1)。
