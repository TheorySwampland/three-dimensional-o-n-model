# 远处反转中的偶读数与振幅重抽样

沿用[条件符号](split.md)及[环层反转](annulus.md)的假设。特别地，$\mu$ 是非参考的 XY 极端 Gibbs 态，全对齐边界磁化为零。记 $K=K_X$ 为给定振幅和符号尾后第一色的极端 Ising 态，$\check K$ 为反号像。以下一切陈述对第二色也成立。

## 两端同律的偶读数在途中必须改变

给定几乎任一 $(r,K)$ 和任意 $\epsilon\in(0,1/4)$，存在两个固定的递增奇柱函数 $f,g$，值在 $[-1,1]$，使
$$
                      Kf>1-\epsilon,\qquad Kg<-1+\epsilon .           \tag{1}
$$
函数可依赖样本。确实，由[不可比性](annulus.md#有序外符号的障碍)先取两个递增柱函数使 $K$ 与 $\check K$ 的期望差严格异号。各取奇部，这保持递增性。再用冻结 $r$ 下的零场 Ising 更新 $\gamma_n^r$ 作用在两个函数上，所得仍递增且为奇。由 $K$ 的极端性，在 $K$ 下两更新均值分别趋于正、负常数。对更新均值取符号，约定 $\operatorname{sgn}0=0$，再固定充分大的 $n$ 即得 (1)。

取 $b$ 使两函数都支在 $Q_b$，并对 $n\ge b$ 定义
$$
              B_n=(\gamma_n^r f)(\gamma_n^r g).
$$
这是只读 $Q_n$ 外邻一层符号的偶函数，$\|B_n\|_\infty\le1$。由 $K$ 满足 Gibbs 更新和 $(1-a)(1+b')\ge0$ 对 $|a|,|b'|\le1$ 成立，
$$
                         KB_n=\check K B_n\le -1+2\epsilon .           \tag{2}
$$

令 $L>b+1$。仅在 $Q_L$ 外有限一点集上连续改变振幅，始终保持 $(0,1)$ 内取值。令 $K_t$ 是对应的有限重加权核，$K_0=K$。若 $K_1 f<0$，则有同一个 $t_*$ 使
$$
       \boxed{\qquad K_{t_*} B_n\ge0
                              \quad(b\le n<L).\qquad}                \tag{3}
$$
事实上可连续取到 $K_{t_*}f=0$。所有这些 $\gamma_n^r$ 都未变，$K_{t_*}$ 对两条递增的更新均值正关联，故
$K_{t_*} B_n\ge(K_{t_*} f)(K_{t_*} g)=0$。由 (1) 和[远处反转](annulus.md#远处反转)，单在 $Q_L$ 外的连续改动总能到达所需的另一端。送 $L\to\infty$ 取中间态的局部极限 $K_*$，它是同一冻结环境的正关联 Gibbs 态，并对**全部** $n\ge b$ 满足 (3)。特别是它在每个这样的单壳上和 $K$ 的偶读数总变差至少为 $1/2-\epsilon$。这里的偶读数总变差是对反号不变事件取概率差上确界。

还可只测同一壳面上的边符号。确实 $B_n$ 支在 $Q_{n+1}\setminus Q_n$，该壳的最近邻图连通。沿一棵生成树，只读 $\sigma_i\sigma_j$ 就能恢复壳内所有符号至多差共同反号，故也能读出 $B_n$。例如若在某组典型振幅上，所有正关联 Ising 态在越来越大的单壳上的边符号分布直径上极限严格小于 $1/2$，则不可能出现这里的非参考态。此结论不要求 $K_*$ 极端。

## 重抽远处振幅时必有两个稳定区域

下面给出另一项必要条件。它只允许使用**原条件律**来衡量振幅区域的大小。固定点 $i$。对 $Q_n$ 包含 $i$ 的情形，记
$$
       f_n=\operatorname{sgn}(\gamma_n^r\sigma_i),\qquad
       U_n=K f_n,\qquad U_{n,l}=\gamma_l^r f_n\quad(l>n+1).
$$
$f_n$ 只需内盒振幅 $r_{Q_{n+1}}$ 和最外一层的第一色符号。对 $l>n+1$，固定数据
$$
             \mathcal B_{n,l}=\mathcal R_{Q_{n+1}}
                                     \vee\mathcal F_{Q_l^c}.
$$
在这些数据下，把 $U_{n,l}$ 看成 $A=Q_l\setminus Q_{n+1}$ 上振幅 $a$ 的函数。其连续版本 $u_{n,l}(a)$ 只用这个有限盒的第一色 Ising 更新，取给定的外符号。特别地， $U_{n,l}=\mu(f_n\mid\mathcal R\vee\mathcal F_{Q_l^c})$。记 $\xi_{n,l}$ 为 $a$ 在这些数据下的真实条件律。则存在确定的 $\delta_n\downarrow0$ 和整数 $l_n>n+1$，使对任意 $l\ge l_n$，
$$
 \boxed{\quad
    \xi_{n,l}(u_{n,l}>1-\delta_n)\longrightarrow\tfrac12,\qquad
    \xi_{n,l}(u_{n,l}<-1+\delta_n)\longrightarrow\tfrac12
 \quad}                                                              \tag{4}
$$
在 $L^1(\mu)$ 中成立，收敛一致于所列 $l$。

确实由极端性及[条件单点均值非零](split.md#必要条件)，
$$
       U_n\longrightarrow S=\operatorname{sgn}(K\sigma_i)
                 \quad\text{几乎处处且在 }L^1\text{ 中}.
$$
可取确定的 $\delta_n\downarrow0$ 使 $\mu(|U_n-S|\ge\delta_n/2)\to0$。又因同时转过 $\pi$ 保留 $\mathcal R$，$\mu(S=1\mid\mathcal R)=1/2$。

固定 $n$ 时，[有限记录的尾交换](annulus.md#有限个振幅读数与原尾)给
$\mu(S=1\mid\mathcal B_{n,l})\to1/2$ 于 $L^1$，送 $l\to\infty$ 即可。固定 $n$ 另有 $U_{n,l}\to U_n$ 于 $L^1$，这是给定全部振幅后的逐盒极限。取 $l_n$ 使前一误差和 $\mu(|U_{n,l}-U_n|\ge\delta_n/2)$ 对所有 $l\ge l_n$ 均至多 $1/n$。两个事件的指示函数分别与 $\mathbf1_{\{S=\pm1\}}$ 的 $L^1$ 误差趋零，再用条件期望压缩即得 (4)。

这两个区域之间的坐标改动代价满足确定性下界。若 $a,a'$ 分属 (4) 的两个区域，记 $J,J'$ 为相应的第一色边强，则
$$
 \boxed{\quad
   \sum_{e}|J'_e-J_e|
       \ \ge\ \log\frac{2-\delta_n}{\delta_n},\qquad
   \sum_{v\in A}|a'_v-a_v|
       \ \ge\ \frac1{6\beta}\log\frac{2-\delta_n}{\delta_n}.
 \quad}                                                             \tag{5}
$$
在两核中额外抽取一枚符号，给定第一色自旋后取正的概率为 $(1+f_n)/2$。两份边际正概率分别大于 $1-\delta_n/2$ 和小于 $\delta_n/2$。正负概率比的对数改变量绝对值至少为 $2\log((2-\delta_n)/\delta_n)$。而重加权的未归一化对数绝对值至多为 $\sum|J'_e-J_e|$，故对数比改变量不超过它的两倍。最后每个顶点接六条边且 $0<a_v<1$，得第二个下界。

## 可以整块更新的限制

还有不依赖 (5) 中改动大小的结论。定义只取两值的壳符号
$$
                 H_n=2\mathbf1_{\{f_n>0\}}-1 .
$$
给定 $\mathcal B_{n,l}$，它只读 $Q_{n+1}\setminus Q_n$ 的第一色符号。取任意 $l\ge l_n$。由上节证明，
$$
       \mu(H_n\ne S)\to0,\qquad
       \mu\big(H_n\ne\operatorname{sgn}U_{n,l}\big)\to0,\qquad
       \mu(H_n=1\mid\mathcal B_{n,l})\to\tfrac12 \ \text{于 }L^1 .
$$
特别，环层的**纯振幅**和单壳的**纯符号**，在给定 $\mathcal B_{n,l}$ 后有一份几乎完全相同的公平二值读数。按自然对数计量，条件互信息满足
$$
 I_\mu(H_n:r_A\mid\mathcal B_{n,l})\longrightarrow\log 2,\qquad
 I_\mu(H_n:r_A\mid\mathcal R_{Q_{n+1}})\longrightarrow 0 .            \tag{6}
$$
第一式由二值熵的连续性和上述趋零的误判率，第二式由 $S$ 对整份 $r$ 独立及 $\mu(H_n\ne S)\to0$。在第二式中若改用奇的三值 $f_n$，其零值也只占趋零概率。这里前后两项都不需要在 $\mathcal R$ 上交换两个极限。

给 $\xi_{n,l}$ 定义一步转移。由当前 $a$ 和 $\mathcal B_{n,l}$，按真实条件律抽取整份单壳第一色符号，再给定这些符号和 $\mathcal B_{n,l}$ 重新独立抽取**整个** $a'$。这个可逆转移保持 $\xi_{n,l}$。起点取稳态，则
$$
   \Pr\big(\operatorname{sgn} u_{n,l}(a)\ne
                    \operatorname{sgn} u_{n,l}(a')\big)=o(1).
$$
这是因为两次都能以同一个 $H_n$ 预测，误判率的和趋零。上式对给定数据的条件概率在 $L^1$ 中成立。用 $\operatorname{sgn}u_{n,l}$ 在谱隙的变分定义中测试，由 (4) 其条件方差在概率下趋于一，而一步差平方在条件均值下趋于零，故这个整块转移的谱隙在概率下趋零。即便每步重抽不受改动点数限制，若壳符号留在两次振幅之间作为共同数据，也有这一限制。

以上是非参考态必须具备的条件。远处振幅作为一个整体能在两个区域间重新选择，与保留壳符号时很难转移这两点可以并存。这里没有证明该谱隙保持正下界。
