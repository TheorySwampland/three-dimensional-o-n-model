# 有局部增边的净荷插入与贯穿迹的任意到访

**研究稿，待复核。** 三维零场最近邻铁磁 XY，在 $\beta=\beta_\chi$ 取全格自由极限，$G(x)$ 为点积。记 $\alpha=1+\varepsilon$，其中 $0<\varepsilon<1/2$ 来自[普通二点严格幂](magneticpower.md)，即 $G(x)\le C(1+|x|_\infty)^{-\alpha}$。在题设 $B_R=[-4R,4R]^2$ 取自由侧壁。以下也允许普通耦合逐边降到正数，沿时间重复，横边每个端层计半权。$P=K_R/\lambda_0$ 是相应传递，$E_p$ 为扇区范数定义的能量，$d_p=E_p-E_{p-1}$。用[整数凸性及整数倍比较](mass.md)。

## 结论

取整数 $p\ge1$，尺度 $L\ge1$ 为整数，满足
$$
                    d_p\le A/L,\qquad p\le A L .
$$
常数可依赖固定的 $A$ 和临界模型，独立于 $p,R,L$ 和削弱方式。将荷 $p$ 与零荷两份独立柱流在差方向配对，读出 $p$ 条贯穿迹。按[平稳柱](trajectory.md)，先固定截面和 $p$，令两端趋于无穷。对任意确定的 $S\subseteq B_R$，令 $\mu(S)$ 为第零层至少一次到访 $S$ 的不同贯穿迹数的期望除以 $p$。记 $a=|S|\ge1$，$D=a^{1/\alpha}$。若 $D\le L$，则
$$
 \boxed{\qquad
 \mu(S)\le C\frac{D}{L}\left[
     \sqrt{1+\log(L/D)}+
                   \left(\frac{L}{pD}\right)^{1/(1+2\alpha)}\right] .
 \qquad}                                                             \tag{1}
$$
这包括任意多次折返后的访问。只要 $a=o(L^{1+\varepsilon})$，到访比例就趋零，允许固定 $p$。在刚度纪录 $T=\mathcal T_R\ge 2$ 上可取 $L=R$，对 $1\le p\le\lfloor T\rfloor$ 同时适用。由[纪录谱窗](../lee/spectrum.md)、$E_{2p}\le4E_p$ 和凸性，$d_p\le E_{2p}/p\le C/R$，且均摊角差给 $T\le CR$。特别当 $a=O(R)$ 时比例有严格幂次下降。原[确定集合界](fraction.md)在代入普通二点幂界后给 $\mu^2\lesssim a/R^{1+\varepsilon/2}$（直接求和 $\sqrt{G}$），还要求 $p=\lfloor T\rfloor$。

关键是一个真实格点算子估计。取长 $2r$ 的传递，在正中层放 $k\ge1$ 个同号单位荷 $X$，允许重合，任意接触这些位置的边可以将耦合加倍。用未加倍的 $\lambda_0^{2r}$ 归一化，记算子为 $U_X$。则
$$
 \boxed{\qquad \|U_X\|\le \big(C k/r^\alpha\big)^{k/2}
                      \qquad(r\ge3).\qquad}                           \tag{2}
$$
(2) 的常数不依赖 $A$，没有 $p$ 或固定边界磁化的损失。没有局部增边时可由[整带张量](powerband.md)中的时间求和得到。增边引入任意多对相反荷。若将这些腿全部作 Wick 配对，在同一层内就可能产生大阶乘。

## 只抽跨组配对

在 $2r$ 段的中央三层，任意给一组 $k+s$ 枚正腿与 $s$ 枚负腿，$s\ge0$，以原边权取对应插入传递 $U$，仍按原 $\lambda_0^{2r}$ 归一化。置 $b=k+2s$。证明
$$
                     \|U\|^2\le [C b^2/(k r^\alpha)]^k .             \tag{3}
$$
在输入荷 $j$ 固定时，$U^*U$ 的 Fourier 矩阵元严格正，因为插入仅平移各层 Fourier 指标，且外段保留正步数。故对 $e_j=z_o^j$，$o$ 为任一横向点，
$$
 \|U|_j\|^2=\lim_{n\to\infty}\langle e_j,(U^*U)^n e_j\rangle^{1/n}.
$$
右侧括号为 $2n$ 组的同柱积分，端上另有 $|j|$ 对外腿，组中心间隔 $2r$，正负净荷交替。无荷归一化剩下的因子 $\langle 1,P^{4nr}1\rangle\le1$。下面所有 Fourier 矩均在这根有限自由柱上计算。

给当前剩余腿表 $F$，以 $I$ 标记初始净荷为正的 $n$ 组。若 $F$ 已抽去 $l<nk$ 对异号腿，$I$ 中剩余净荷之和至少为 $nk-l$。把 $C(F)$ 与真空叠加，在差方向均匀配对。每个样本中，由 $I$ 中某组的正腿连至**该组以外**负腿的开迹至少有 $nk-l$ 条。对每条候选开迹用[真空交换 (3)](dipole.md)，得到
$$
 (nk-l) C(F)
 \le \sum_{x,y} G^{\rm cyl}_{xy}\,C(F-x+y),
$$
$x$ 是上述正腿，$y$ 为异组负腿或端上负腿，按标签计。一次抽取不要求以后各次仍使用同一套配对。

无论此前抽了哪些腿，右边的系数和至多
$$
                    C r^{-\alpha}(n b^2+|j| b).
$$
事实上两组间距为 $t$ 个步段时，任意两腿的时间距离至少 $2rt-2\ge rt$。到端点时距离至少是距该端组序号（从一开始）乘 $r/2$。增边到全格，使用 $\sum_{t\ge1}t^{-\alpha}<\infty$，对固定端点还需将所有组的贡献先相加。反复抽 $nk$ 次，余矩的模至多一，故总上界为
$$
   \frac{[C r^{-\alpha}(n b^2+|j| b)]^{nk}}{(nk)!}.
$$
取 $n$ 次根并令 $n\to\infty$，再对 $j$ 取上确界，得 (3)。阶乘来自每次尚未满足的总净荷。

将加倍的额外指数展开，第 $s$ 阶系数绝对值和至多 $(C k)^s/s!$，每项恰多 $s$ 对反号腿。用 (3) 及 $(1+2s/k)^k\le e^{2s}$，各项的范数和至多
$$
 (C k/r^\alpha)^{k/2}\sum_{s\ge0}\frac{(C k)^s}{s!}e^{2s}
 \le (C' k/r^\alpha)^{k/2}.
$$
负净荷由共轭处理，得 (2)。

## 两层共同访问

对层距 $6\le h\le L$，令 $J$ 为同时访问 $(0,S),(h,S)$ 的不同贯穿迹数，$J^+,J^-$ 分别要求存在一次正序或反序访问。允许同一条迹符合两种次序。取 $3\le r\le h/2$，则对 $1\le k\le p$，
$$
 \mathbb E\binom{J^\pm}k
       \le e^{C rp/L}
          \left[\frac{C(a+k)^2}{(rh)^\alpha}\right]^k.               \tag{4}
$$
这里只用[两层反转 (5)](spread.md#任意到访与全部有序对)的计数和[保留真空跨层配对 (3)–(4)](fraction.md)，说明改动如下。

选 $k$ 条满足次序的不同迹，每条指定一对到访，反转两次到访间的差方向。两个切口层各有 $\binom{a+k-1}k$ 种落点重集。局部半度为 $d$、选中 $b$ 个断口时，重接逆像费用至多 $\binom{d+b}b\le2^{d+b}$，共由 $C^k$ 和加倍接触边支付。此计数允许把每条迹的所有有序访问对都计入，不必限制以前从未访问过。原荷零份用两组间的真空交换，不截断中间时间，由 $g(h-2)=G((h-2)e_1)\le C h^{-\alpha}$ 得 $C^k k!\,h^{-\alpha k}$。原荷 $p$ 份用两次 (2)，在中段保留 $p\mp k$ 的扇区范数。该份除去原分母后的上界为
$$
       (C k/r^\alpha)^k
          \exp\{4rE_p+(h-2r)(E_p-E_{p\mp k})\}.
$$
外段通过固定截面的两端首投影相消。由凸性 $E_p\le p d_p$，$E_p-E_{p\mp k}\le k d_p$，且 $h\le L$。合并并用 $\binom{a+k-1}k\le[e(a+k)/k]^k$ 即得 (4)。有限柱到平稳柱的过渡可先在观测窗口两侧各截到只有 $p$ 支正向红箭头、蓝箭头为空的再生割，参看[平稳柱构造](trajectory.md)，不要求截面一致的再生时间。

设 $C_0D\le h\le L$，其中 $C_0$ 取充分大的常数。有
$$
 \frac{\mathbb E J}{p}
 \lesssim \frac{D^2}{L h}+\frac1p\left(\frac D h\right)^{2\alpha}.   \tag{5}
$$
令 $b=D^2/h$。

* 若 $b\ge L/p$，取 $r=\max(3,\lceil b\rceil)$。因 $p\le AL$ 有 $r\asymp_A b$，且 $2r\le h$。取 $k=\lceil rp/L\rceil\le p$，则 $k\lesssim_A b\le D\le a$。此时 (4) 的 $k$ 次根至多常数。由 $j\le k+k\binom jk^{1/k}$ 和 Jensen 得 $\mathbb E J^\pm\lesssim k$，从而得第一项。
* 若 $b<L/p$，取 $r=\max(3,\lfloor\min(h/2,L/p)\rfloor)$，则 $rp/L\lesssim_A1$。只用 $k=1$。当 $h/2\le L/p$ 时直接得到第二项，否则上界为 $C (bp/L)^\alpha/p\le C b/L$。

## 由任意层对得到比例

在 $0,\ldots,L$ 每一层记录各条迹是否到访 $S$。第 $i$ 条的记录数记为 $l_i$。平稳性和 Cauchy–Schwarz 给
$$
 \mu(S)^2\le\frac{\mathbb E\sum_i l_i^2}{p(L+1)^2}.
$$
展开平方后，层距小于 $u$ 时用单层比例 $\mu(S)$ 控制共同到访比例，较大层距用 (5)。对 $C_0 D\le u\le L$ 得
$$
 \mu(S)^2\lesssim \frac{u}{L}\mu(S)+
 \frac{D^2}{L^2}[1+\log(L/D)]+
 \frac{D^{2\alpha}}{pL u^{2\alpha-1}} .
$$
取 $u=C_0 D\max(1,(L/(pD))^{1/(1+2\alpha)})$，末项至多 $C(u/L)^2$，解二次不等式得 (1)。若该选择超过 $L$ 则用 $\mu(S)\le1$。

## 观察全部轨迹以后选择窗口

给定 $0<\theta\le\varepsilon$，令 $\mathscr F$ 为非空确定有限集合族，每个成员大小至多 $L^{\alpha-\theta}$。对每个样本，$Z_t$ 是在第 $t$ 层可以选到的最大到访比例。则
$$
 \boxed{\quad
 \mathbb E Z_0\le C_\theta
 \left[L^{-\theta/(2\alpha)}
          +\frac1p\left(1+\frac{\log|\mathscr F|}{\log(2L)}\right)
 \right]^{1/2} .
 \quad}                                                               \tag{6}
$$
取 $r=\lfloor L^{1-\theta/(2\alpha)}\rfloor$，只处理 $L$ 充分大。令 $2r\le h\le L$，在 (4) 的两个切口使用不同集合，重集计数仍可用统一的大小上界。因 $p\le A L$，方括号至多 $C L^{-\theta}$。故某对集合有至少 $2k$ 条共同到访迹的概率至多
$$
  2|\mathscr F|^2 e^{C rp/L}(C L^{-\theta})^k .
$$
令 $k$ 等于 $C_\theta'[1+rp/L+\log|\mathscr F|/\log L]$ 向上取整，固定 $C_\theta'$ 充分大，概率至多 $L^{-2}$。若 $k>p$ 则直接用比例至多一。每层按固定破同分规则选择最大者，仍有平稳性。沿用上节层对求和，近层距用一，远层距用 $2k/p+L^{-2}$，即得 (6)。

在无界纪录 $p=\lfloor T\rfloor$ 上，对多项式多个候选集合，甚至可选任意平移的宽 $O(R^{\varepsilon/2})$ 的横贯条带，最大到访比例仍趋零。相比[原窗口界](concentration.md)，这里不需要正场二阶矩体积有界，也不需要荷数快过对数。全程在真实自由侧壁传递上操作，$\beta_\chi$ 的主要输入为严格幂次使跨组的时间求和收敛。此处控制的是在给定一层的到访，不能把它当作整个时间段避开切缝的概率，也还没有控制局部化各子柱时的能量损失。
