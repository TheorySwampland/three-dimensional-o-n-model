# 用平均速度的凸函数加强普通桥的增长下界

**研究推导，待复核。** 模型、端点、术语及全部记号见[多次切口](velocity.md)前四节。任意固定有限 $N\ge3$，不要求 W、幂律或二荷纪录。这里只用该文 (3)、(4) 和 $M\lesssim B$。改进在于计入**所有步**，包括平均速度很小的步，而每层只在路径接近直线的部分使用格点多次访问估计。

## 结论

令 $X_R=\sum_{Q_R}G$，$A(R)=1+\max_{1\le r\le R}r^2g_r$，$B(R)=1+\max_{1\le r\le R}r^2b_r$。对全部充分大的 $R$ 有
$$
 \boxed{\qquad
            \log R\le C B(R)(1+\log A(R))^C .
 \qquad}                                                        \tag{1}
$$
特别地，
$$
             A(R)\gtrsim\frac{\log R}{(\log\log R)^C},
       \qquad
        \limsup_{r\to\infty}\frac{X_r}{r}
                             \frac{(\log\log r)^C}{\log r}>0 .    \tag{2}
$$
如只使用普通配对，把全文 $B$ 放大为 $C A$，仍得 (2)。这些结论没有给出 $X_r\gtrsim r^{1+\epsilon}$。

取[环带内的路径段](velocity.md#一段至少走出固定距离的路) $P_0,\ldots,P_n$，同文选 $R^{1/2}\le S\le R$，$g_{S/16}\lesssim g_S$，简记 $A=A(S), B=B(S)$，$M=\mathbb E n/S\ge1/4$。$S$ 和奇数 $p\ge5$ 固定以后取充分大的偶周期图。路上位置距离以下用欧氏模，盒仍用最大模。

## 在小盒里停留的步数

对边长 $l$ 的二进格胞 $J$ 记 $n_J=\#\{0\le k<n:P_k\in J\}$，只计选段。对 $l\le S/8$ 有
$$
     \sum_{J:\ {\rm side}=l}\mathbb E n_J^p
              \le (Cp)^{Cp} S A^2 B^{p-2}l^{p-1},                 \tag{3}
$$
求和取一层不交格胞。事实上先证单胞界
$$
           \mathbb E n_J^p
              \le (Cp)^{Cp}g_S A B^{p-2}l^{p+2}.                 \tag{4}
$$
在单个点 $x$ 上，[多次切口 (3)](velocity.md#指定步的删边)允许所有 $p$ 个位置都等于 $x$。合并标签后只比单访多出 $|z_x|^{2(p-1)}$。给定振幅，角矩非负，此因子可去掉。故
$$
                  \mathbb E\binom{n_{\{x\}}}p
                   \le (Cp)^{Cp} B/S^2 .
$$
当 $n_{\{x\}}\ge 2p$，其 $p$ 次幂至多是此二项系数的 $(2p)^p$ 倍。其余用一次矩乘 $(2p)^{p-1}$。由 $g_S\gtrsim S^{-2}$，得到 (4) 的单点情形。

令 $H\asymp C_0 p^4$ 为二进数。$l<H$ 时用单点和幂均值，所有额外因子至多 $(Cp)^{Cp}$。若 $l\ge H$，令 $d=l/H$。在一条给定路径的 $n_J$ 个下标中有放回抽取 $p$ 个。若有至少半数概率位置两两距离不小于 $d$，则 $n_J^p$ 由分离的有序下标组数乘 $2p!$ 控制。由[多次切口 (4)](velocity.md#指定步的删边)及位置计数，期望贡献至多
$$
           (Cp)^{Cp}l^{3p}g_S A B^{p-2} d^{-2(p-1)}.
$$
否则由逐对并集界，某个边长 $d$ 的子胞至少有 $c n_J/p^2$ 个下标，因为一点的 $d$ 邻域至多遇到常数个子胞。此时期望贡献可用 $(Cp^2)^p\sum_{J'\subset J}\mathbb E n_{J'}^p$ 控制，和取这一级子胞。除以 (4) 右边的尺度因子后，递推系数为 $(Cp^2)^p H^{1-p}\le1/2$，取 $C_0$ 充分大即可。得 (4)。再用环带所遇格胞数 $O((S/l)^3)$ 和 $S^2g_S\le A$ 得 (3)。

## 不贴近弦的区间

以下是逐路不等式。令 $0<\lambda<1/4$，$\eta=\sqrt\lambda/(1000p)$。对长度为二进数 $D$ 的步区间 $I=[k,k+D)$，$0\le k\le n-D$，记
$$
 U_I=(P_{k+D}-P_k)/D,\quad v_I=|U_I|,\quad
 e_I=D^{-1}\max_{0\le j\le D}|P_{k+j}-P_k-jU_I|.
$$
称 $e_I>\eta\sqrt{v_I+\lambda}$ 的区间为弯曲区间。则
$$
   \sum_{D\ {\rm 二进}}\#\{k:[k,k+D)\text{ 弯曲}\}
          \ \le C n\,\eta^{-2}(1+\log(p/\lambda))^2 .            \tag{5}
$$

取 $m$ 为使 $2^{1-m}\le\eta\sqrt\lambda/2$ 的最小正整数。在单位球上用凸函数
$$
   F(u)=\int_0^{|u|}\log(1+t/\lambda)\,dt .
$$
其径向特征值为 $1/(\lambda+|u|)$，其余特征值至少一样大。令 $I$ 的细分为等长的 $2^{\min(m,\log_2 D)}$ 段 $J$，记
$$
          \Delta_I=D^{-1}\sum_J |J|F(U_J)-F(U_I)\ge0 .
$$
若 $I$ 弯曲，在某个细分点处归一偏差仍至少为 $\eta\sqrt{v_I+\lambda}/2$。当 $D\ge 2^m$ 时只须把原下标移动至相邻细分点，偏差至多改动 $2^{1-m}$。当 $D<2^m$ 时直接用原下标。因而 $a=D^{-1}\sum_J |J|\,|U_J-U_I|\ge\eta\sqrt{v_I+\lambda}/2$。扣掉 $U_I$ 处的一阶项，用 Hessian 下界，再用 Cauchy，得
$$
     \Delta_I
       \ge\frac1{2D}\sum_J |J|
            \frac{|U_J-U_I|^2}{\lambda+v_I+|U_J-U_I|}
       \ge\frac{a^2}{2(\lambda+v_I+a)}
       \ge c\eta^2 .
$$
末步用 $\eta\le\sqrt\lambda$。

把整条单位增量列在两端延零。在每一级用同一整数平移的二进分割，先对一层全部区间求和 $D\Delta_I$，再对长度不超过 $n$ 的各层求和。逐层的 $\sum_I D F(U_I)$ 在变粗时递减，各层非负，最细一层至多 $n\log(1+1/\lambda)$。所以相隔至多 $m$ 层的上述差总计至多 $m n\log(1+1/\lambda)$。在模最大二进长度下均匀取平移，每个完整区间入选概率恰为 $1/D$，放开延零部分的非负贡献即得 (5)。

## 贴近弦的区间

取 $C_2p^2/\lambda\le D\le S/1000$，其中 $C_2$ 为充分大的固定常数。对所有不弯曲区间，计其左端数。期望满足
$$
   S^{-1}\mathbb E\#\{k:[k,k+D)\text{ 不弯曲}\}
             \le (Cp)^{Cp} A^2 (B\lambda)^{p-2}.                  \tag{6}
$$
分两种速度处理。

* $v_I\le\lambda$ 时，这 $D$ 步的所有起点都在以 $P_k$ 为心、半径 $2\lambda D$ 的球内。取二进 $l\in[4\lambda D,8\lambda D)$，将 $P_k$ 所在的格胞 $J$ 连同相邻胞并成 $J^*$，则 $n_{J^*}\ge D$。所有此类左端数至多为
$$
    \sum_J n_{J^*}\mathbf1_{\{n_{J^*}\ge D\}}
     \le D^{1-p}\sum_J n_{J^*}^p
     \le C^p D^{1-p}\sum_J n_J^p .
$$
用 (3) 得 (6) 右边再乘 $\lambda$ 的上界。

* $v_I\in(v/2,v]$ 且 $v_I>\lambda$，其中 $v$ 取二进数。令 $x_0=P_k$，再对 $1\le a<p$，在 $[aD/p,(a+1/4)D/p]$ 中独立均匀取整数 $h_a$，记 $x_a=P_{k+h_a}$。由于
$$
         |x_a-x_0-h_a U_I|\le D\eta\sqrt{2v},
$$
各位置相互距离至少 $c vD/p$。$x_0$ 有 $O(S^3)$ 种选择，$x_1$ 有 $O((vD)^3)$ 种。其余各点距过 $x_0,x_1$ 的直线至多 $C pD\eta\sqrt v$，距 $x_0$ 至多 $C vD$，各有至多 $C p^2 D^3\eta^2 v^2$ 种。确实可用 $x_0+(h_a/h_1)(x_1-x_0)$ 作比较点。按 $D$ 的下限，管半径可取到至少一。

每个下标组的抽取概率至多 $(Cp/D)^{p-1}$。对这些几何条件用[多次切口 (4)](velocity.md#指定步的删边)，放弃位移和步距的其余条件。该档的期望左端数除以 $S$ 至多
$$
 \begin{aligned}
 & C S^2(Cp/D)^{p-1}(vD)^3
       (C p^2D^3\eta^2 v^2)^{p-2}
       (Cp)^{Cp} g_S A B^{p-2}(vD/p)^{-2(p-1)}\\
 &\qquad\le (Cp)^{Cp} A^2 (B\eta^2)^{p-2}v .
 \end{aligned}
$$
对 $v$ 求和便证 (6)。这里最大偏差用整段的弦定义，数位置时没有按未知弦的方向另付并集因子。

## 合并

若 $B\ge\log S$，(1) 已成立。否则令 $p$ 是不小于 $5+2\log A$ 的最小奇数，取
$$
                      \lambda=(C_1p)^{-C_1}/B .
$$
由 $A^{2/(p-2)}\le e$，可固定足够大的 $C_1$ 使 (6) 右边小于 $1/16$。对每个 $D\le S/1000$，全部完整区间数为 $n-D+1\ge 0.99 n$，且 $M\ge1/4$，故每个合格 $D$ 的弯曲区间期望数至少为 $\mathbb E n/2$。由 $p=O(\log S)$、$B<\log S$，步数下限 $C p^2/\lambda$ 至多是对数的固定次幂，合格二进长度至少有 $c\log S$ 个。代入 (5) 后 $\mathbb E n$ 约去，得
$$
       \log S\lesssim \eta^{-2}(1+\log(p/\lambda))^2
                    \lesssim B(1+\log A)^C.
$$
再由 $S$ 的选法得 (1)。若 $A(R)\le\log R$ 则 (1) 及 $B(R)\le C A(R)$ 给出 (2) 第一项，反之直接成立。第二项按[轴值和比较](../../large-charge/tensorhardy.md#轴值和与盒内和)，取实现最大值的无穷子列。特别是无穷多个二进半径为 $X_r/r$ 的真正向上纪录。
