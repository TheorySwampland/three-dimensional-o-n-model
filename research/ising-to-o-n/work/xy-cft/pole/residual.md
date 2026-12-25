# 抽去最高荷以下一条的路径组

**研究推导，待复核。** 采用[单端集中的外窗](channel.md)及其 $d,c_1,\ldots,c_d$。$f$ 集中在半径 $r$，外窗支在半径 $R$ 以外，均按 $G(f,h)=1$ 称重。以下先固定全部连续窗，沿实现该伸缩协变场的格距列取极限，再令 $r/R\to0$。格点抽路可先在有限自由盒进行，再取自由耗尽。所有 $o(1)$ 表示按该次序取上极限后趋零。没有预设随机余图的极限存在。

## 余图的精确矩

用各格距下相同的磁场单位，将它包含在涂抹权中。记
$$
    C_k(h_1,\ldots,h_k)
        =\left\langle Z(f)^k\prod_{i\le k}\bar Z(h_i)\right\rangle,
       \qquad M_k=C_k(g,\ldots,g).
$$
取 $n=d-1$。在 $M_n$ 的一份物理有向流中均匀配对，抽去全部 $n$ 条从 $f$ 到 $g$ 的开迹，包括[删迹的连续标记](../../large-charge/twotrail.md#一条和两条开迹的权)。抽取按总质量 $M_n$ 归一，用 $\mathbf E_n$ 表示。余图振幅记为 $p$，其二点、磁矩、整函数、参数都用下标 $p$，余图的每个标签也乘 $p$。$n=0$ 时取原图。则对任意 $k$ 和非负窗，
$$
      \mathbf E_n C_{k,p}(h_1,\ldots,h_k)
               =\frac{C_{n+k}(g^{[n]},h_1,\ldots,h_k)}
                      {\binom{n+k}{k} M_n} .                        \tag{1}
$$
$g^{[n]}$ 指 $n$ 次列入参数表。事实上先给所有腿编号，同一正窗上的 $n+k$ 枚标签可任意排列。在右端分子的总质量中，前 $n$ 枚正端恰接到那 $n$ 枚指定负端的份额为 $\binom{n+k}{k}^{-1}$，即使位置重合也如此。先抽这组路径，逐点配对的阶乘比正是连续标记积分，剩下的负端与其对边按余图读数，给出左边乘 $M_n$。

## 首参数吸收余图二点

对每个外窗 $h$，设 $V_p(h)=G_p(f,h)$。则
$$
 \begin{split}
     &c_d-o(1)\le\mathbf E_n V_p(h)\le c_1+o(1),\\
     &\mathbf E_n C_{2,p}(h,h)=o(1),\qquad
             \mathbf E_n\big[V_p(h)-\Lambda_p(f,h)\big]=o(1).
 \end{split}                                                        \tag{2}
$$
所有误差对 $g,h$ 一致。事实上 $M_n/(n!)^2$ 由[外窗 (1)](channel.md#结论)一致离零，第二行首式由 (1) 和[全外域 $d+1$ 腿消失](channel.md#两个后果)得到。又由正参数表，
$$
   V_p(h)^2-\tfrac12 C_{2,p}(h,h)=\sum_j\lambda_j(f,h;p)^2
                                      \le\Lambda_p(f,h)V_p(h).
$$
故 $(V_p(h)-\Lambda_p(f,h))^2\le C_{2,p}(h,h)/2$。

说明第一行的常数。令 $e_k(g)=M_k/(k!)^2$，则 (1) 给
$$
                \mathbf E_n V_p(h)=\frac{\partial_{g;h}e_d(g)}
                                              {e_{d-1}(g)} .
$$
用[正矩阵压缩](channel.md#正矩阵的压缩)的有限逼近，$A,B$ 对应 $g,h$。分子为 $\sum_i B_{ii}e_{d-1}(\lambda(A)_{\ne i})$，这里右侧 $e_j$ 为初等对称式。前 $d$ 枚方向的 $B_{ii}$ 都介于 $c_d-o(1),c_1+o(1)$，其余总和为 $o(1)$。前 $d$ 枚对应的系数之和是 $e_{d-1}(g)+o(1)$，因为只用前 $d$ 枚中的 $d-1$ 枚时恰好各计一次，涉及尾项的总量为 $o(1)$。故得 (2)。

还有方向版本。以 $\tau^p_{g;h}$ 表示在 $(f,g)$ 沿外窗 $h$ 变化的负槽测度，质量为 $V_p(h)$。对 $\Lambda_p=\Lambda_p(f,g)>0$ 的余图记 $D_p(h)=\tau^p_{g;h}(\{\Lambda_p\})$，无根时置零。则
$$
               \mathbf E_n\left[V_p(g)\big(V_p(h)-D_p(h)\big)\right]
                       =o(1).                                      \tag{3}
$$
由方向展开，$V_p(g)V_p(h)-\int\lambda\,d\tau^p_{g;h}=C_{2,p}(g,h)/2$。首根以外的每个参数至多为 $V_p(g)/2$，因而 (3) 左端至多为 $\mathbf E_n C_{2,p}(g,h)$，用 (1) 即得。特别地，若按**再能抽一条**的质量 $V_p(g)$ 加权，(2) 保证分母不小，(3) 表明全方向质量在平均意义下由首参数吸收。无需声称逐份余图均有统一正下界。

## 中间小窗内的真实磁矩亏损

这里允许 $n$ 为任意固定整数。$F$ 为 $k$ 枚正标签 $a_i$ 和 $k$ 枚负标签 $b_i$ 的非负窗磁词，用 $C(F)$ 表示它的期望。记 $W(F)$ 为按每个正负双射求积再求和的 Wick 上界。令 $\widehat F_{ij}$ 表示去掉正 $i$ 和负 $j$。在任意有限图上，
$$
 \begin{split}
   0\le M_n\mathbf E_n\big[C(F)-C_p(F)\big]
   &\le C_n G(f,g)^{n-1}\sum_{i,j} W(\widehat F_{ij})\\
   &\qquad\cdot\big[G(f,b_j)G(a_i,g)+G(f,a_i)G(b_j,g)\big]
                    \qquad (n\ge1).
 \end{split}                                                       \tag{4}
$$
右侧 $C_n$ 仅依赖 $n$。左侧由 Ginibre 及振幅变小得到。

先证 $n=1$。用标签点值的余弦 Ginibre 不等式，再作涂抹，
$$
   2 G(f,g) C(F)\le
      C(Z(f)\bar Z(g)F)+ C(Z(f)\bar Z(g)\bar F) .
$$
按 $f$ 的实际配偶展开每项。直配到 $g$ 时，恰给 $G(f,g)\mathbf E_1 C_p(F)$。否则必有 $f$ 到外词和外词到 $g$ 的两条配对，放大余图给右侧的交叉费用。这一证明也适用于已经削弱过的图。

对一般 $n$，按指定的正端顺序依次抽取开迹。在前 $l$ 步的削弱 $p_l$ 下，余下的路径组总质量为 $M_{n-l,p_l}\le(n-l)!G(f,g)^{n-l}$。每一步指定终端的选择数为剩余负端个数。把 $C(F)-C_p(F)$ 写成 $n$ 个非负单步差。对每步先用上界放大其后的路径组总质量，再用单条估计，全部二点继续用原图上界。前序各步每次固定终端的质量至多 $G(f,g)$。相加即得 (4)，可取 $C_n=n n!$。

例如 $f,g$ 是相距 $L$、宽度分别为 $r,o(L)$ 的概率窗，本段撤去 $G(f,g)=1$ 的称重，不改变路径律。$r\ll s\ll L$，$z$ 距 $f$ 中心为 $s$。在 $B_{\epsilon s}(z)$ 内选半径 $\epsilon s$ 单位的任意固定有界窗族，每腿作 $(\epsilon s)^\Delta$ 的概率窗称重，密度至多 $C(\epsilon s)^{-3}$，$0<\epsilon<1/4$。对 $n\le d$，利用 $M_n\gtrsim G(f,g)^n$，得到
$$
                0\le \mathbf E_n[C(F)-C_p(F)]\le C_{n,k}\epsilon^q .
                                                                    \tag{5}
$$
确实两条跨边的相乘费用至多 $C(\epsilon s)^{2\Delta}s^{-q}L^{-q}$，余下 Wick 积一致有界。二点和四点均包括在内。这里可先固定 $L,s,\epsilon$，再收缩端窗。类似地对固定局部窗对的首参数，有
$$
             \lim_{\epsilon\downarrow0}\limsup
                \mathbf E_n\big|\Lambda_p-\Lambda\big|=0 .
$$
因为每个固定阶系数依 (5) 在均值中接近原图，二点有界给整函数紧集上的一致尾界，局部根计数给首参数连续性，首参数又受二点控制。未用首参数关于任意边的单调性。

(2) 与 (5) 分别控制含集中端的余图读数和远离集中端的局部磁矩。对中间格点 $z$，两端分别为 $f,g$ 的读数 $\langle z_z^2\bar Z(f)\bar Z(g)\rangle_p$ 同时有一条腿到达每一端，尚不能从 (2) 的同端两条腿消失直接推出它相对原读数消失。
