# 每荷谱底上方的初级态数超任意多项式

**条件定理，研究推导待复核。** 在[高荷球态](patch.md)的临界自由 XY 假设下，取纯磁径向 Hilbert 空间。以 $N_j(T)$ 表荷 $j$ 在 $[L_j,L_j+T]$ 的总维数，$P_j(T)$ 表其中同时被三枚特殊共形降能算子湮灭的初级维数，计入转动重数。则对每个 $d>0$ 有 $c_d,C_d>0$，使
$$
      \boxed{\quad
        N_j(T)\ \ge\ P_j(T)\ \ge\ c_d T^d ,
                   \qquad T\ge C_d\sqrt{1+|j|},\quad j\in\mathbb Z.
      \quad}                                                       \tag{1}
$$
特别对任意 $w(j)\to\infty$，$P_j(w(j)\sqrt{|j|})$ 在 $|j|\to\infty$ 时超过任意给定的 $|j|$ 固定次幂。除去转动多重度后同样成立。这里是**增加的能量**只须为 $\sqrt{|j|}$ 乘任意慢发散因子。与[总能量内的计数](primary.md)相比，本页能量窗可远窄于 $L_j\asymp |j|^{3/2}$。没有证明 $w$ 为固定常数时的超多项式结论，也没有断言窗内能量取值互不相同。

## 一张稀疏角片表

固定任意正偶数 $k$。取 $L$ 足够大，稍后只依赖 $k$。在单位球上选 $n\asymp (Ls)^{-2}$ 个中心，间距至少 $10 Ls$，设 $s\le c_k (1+|j|)^{-1/2}$，$c_k$ 可最后选得足够小。每片取[局部磁迹](excitation.md) $X_i$，即半径 $s$ 球冠的普通复磁平均乘 $s^h$。整个表在 $\mu_j=|\Omega_j|^2\mu$ 下的律记为 $p$，$\mu$ 为真空概率。

有独立乘积参考 $\nu=\bigotimes_i\nu_i$，满足
$$
   D(p\Vert\nu)\le C(1+|j|)+C n L^{-\kappa/2},\qquad
      \int x\,d\nu_i(x)=0,\qquad
      c\le\int |x|^2\,d\nu_i(x)\le C,\qquad
           \int |x|^4\,d\nu_i(x)\le C .                            \tag{2}
$$
各 $\nu_i$ 有内部转动对称性。确实按[小片的乘积比较 (3)–(5)](patch.md#正间隙删边与相对熵)，在原格用薄体近似，单盒自由边缘的各阶矩有真空 Wick 上界，故可不截断而取弱极限，再送薄层宽度到零。参考律对每份有限表另取子列即可，真空的同时支配及单盒支配传到极限。参考的二阶下界由单盒支配和真空的正二点积分给出，后者在这份单位下有绝对正下界。再用 $\log\|\Omega_j\|_\infty^2\le C(1+|j|)$ 和数据处理即得 (2)。另外在 $p$ 下每个 $X_i$ 的所有固定阶矩一致有界，由[背景配对 (3)](excitation.md#角片的范数)允许同一片重复出现。

对每个大小为 $k$ 的子集 $I$，按编号递增，前一半取正腿，后一半取负腿。记此乘积为 $Y_I$，置
$$
                Y=(Y_I)_{|I|=k}\in\mathbb C^M,\qquad M=\binom nk .
$$
$Y_I$ 在切面上是荷零乘法。下证有 $\eta_k>0$，对每个维数不超过 $\eta_k M$ 的复线性空间 $V\subset\mathbb C^M$，
$$
                        E_p\,\operatorname{dist}(Y,V)^2
                                             \ge\eta_k M .          \tag{3}
$$
对 $V$ 所作的概率估计是逐个使用，常数统一，不对全部子空间取并。

## 乘积参考中低维逼近的代价

先将每个 $X_i$ 径向截断于模 $K$，得到 $X_i'$，相应乘积表为 $Y'$。按 (2)，从固定的绝对门槛 $K_0$ 起，参考律下 $X_i'$ 的二阶矩仍在固定正区间。故 $E_\nu Y'(Y')^*$ 为对角阵，对角元介于 $a_k>0$ 和 $b_k<\infty$，二者不依赖 $K\ge K_0$。非对角项至少有一个未匹配的点，独立性与中心化使其为零。于是凡 $\dim V\le a_k M/(2b_k)$，
$$
           E_\nu\operatorname{dist}(Y',V)^2\ge a_k M/2.
$$
又 $\|Y'\|^2\le K^{2k}M$，故距离至少 $\sqrt{a_k M}/2$ 的事件 $G$ 在 $\nu$ 下概率至少为 $c_{k,K}>0$。

在截断后的乘积空间，若改动 $b$ 个坐标，$Y'$ 的二阶欧氏距离至多
$$
                      2K^k\sqrt{b\binom{n-1}{k-1}}
                      =2K^k\sqrt{bkM/n}.
$$
所以事件 $F=\{\operatorname{dist}(Y',V)\le\sqrt{a_k M}/4\}$ 与 $G$ 的 Hamming 距离至少 $c'_{k,K}n$。在独立参考下，至 $G$ 的 Hamming 距离改变一个变量时至多改变一。其逐坐标鞅差的条件值域长度至多一，故两侧偏离均值 $t$ 的概率分别至多 $\exp(-2t^2/n)$，由条件指数界相乘得到。事件 $G$ 有固定正概率，故该距离的均值至多 $C_{k,K}\sqrt n$，从而
$$
                            \nu(F)\le e^{-c''_{k,K}n}
$$
对充分大 $n$ 成立。可在各坐标的闭圆盘上计算，$G$ 闭，因而这些有限坐标距离事件可测。

先固定 $K$ 大到 $E_p\|Y-Y'\|^2\le a_k M/256$，由每项固定高矩和 Hölder 即可，此选择与 $L,n,j,s$ 无关。再固定大 $L$，随后取小 $c_k$，使 (2) 的熵上界加 $\log2$ 不超过 $c''_{k,K}n/2$。对事件 $F$ 的二元熵不等式
$$
        p(F)\log(1/\nu(F))\le D(p\Vert\nu)+\log2
$$
给 $p(F)\le1/2$。从而 $E_p\operatorname{dist}(Y',V)^2\ge a_k M/32$，按二阶范数三角不等式撤去截断，得 (3)。

## 真实低能秩

取线性映射 $U:\mathbb C^M\to\mathcal H$，$Ue_I=Y_I\Omega_j$。所有列皆在荷 $j$ 内。置 $\Pi=\mathbf1_{[L_j,L_j+B/s]}(D)$。因这些词荷零，超额能量恰为 $D-L_j$，由[实时间尾界 (1)](excitation.md)，
$$
                   \|(1-\Pi)U\|_{\rm HS}^2
                                  \le C_k B^{2h-2}M .
$$
取固定大 $B$ 使右端小于 $\eta_k M$。若 $\Pi U$ 的秩至多 $\eta_k M$，令 $P$ 为 $(\ker\Pi U)^\perp$ 上的投影。则
$$
     \|U(1-P)\|_{\rm HS}^2\le\|(1-\Pi)U\|_{\rm HS}^2<\eta_k M ,
$$
而左端按芽上的真实乘法定义恰为 $E_p\operatorname{dist}(Y,\overline{\operatorname{ran}P})^2$，上横线表示逐坐标复共轭，与 (3) 矛盾。

给定 $T$ 取 $s=B/T$，对 $T\ge C_k'\sqrt{1+|j|}$ 即得 $N_j(T)\ge c_k' T^{2k}$。最后用[截能升降与后裔计数](primary.md#初级部分的大小)，每枚初级分量向上只需计平移总阶数至多 $\lfloor T\rfloor$ 的后裔，故
$$
       N_j(T)\le\binom{\lfloor T\rfloor+3}{3}P_j(T).
$$
$k$ 可取任意固定偶数，证成 (1)。去掉转动重数时每枚至多另付 $2(L_j+T)+1=O(T^3)$，仍可用更大固定 $k$ 吸收。
