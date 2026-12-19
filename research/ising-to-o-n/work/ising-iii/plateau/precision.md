# 不同观测精度之间的得分恒等式

这里以精度而非噪声幅度记参量。主要问题是[同尺度信息差](scale.md)能否只用[弱附加报告](information.md)控制。下列恒等式给出跨精度的精确增量、混合导数的符号结构及可直接控制的弱精度段。它们尚未消除高精度尾部。

## 一次及两次变分

先对有限个磁坐标操作。用 $a,b$ 区分报告组，各组信号为 $X_a$，线性变分为 $V_a^u$。以运动为例，一组的第 $i$ 个坐标是 $\Phi(f_i)$，对应 $V_{a,i}^u=\Phi(W_u f_i)$。在参数 $\theta=0$ 处取一阶导数，下标 $u$ 表示所选方向。精度 $t_a$ 的报告可用
$$
Z_{a,t_a}=t_a X_a+B_{a,t_a}
$$
实现，$B_a$ 是相互独立的布朗运动，独立于信号。所有已给定报告组成 $\mathcal F$，记
$$
m_a=\mathbb E[X_a\mid\mathcal F],\quad
C_{ab}=\operatorname{Cov}(X_a,X_b\mid\mathcal F),\quad
S^u=\mathbb E[L^u\mid\mathcal F],
\qquad
L^u=\sum_a V_a^u\cdot(Z_{a,t_a}-t_a X_a).
$$
允许不同组观察同一坐标。凡求参数导数时按固定数据变动其信号，后验本身亦随之变动。于是
$$
\dot m_a^u=\mathbb E[V_a^u\mid\mathcal F]+
                 \operatorname{Cov}(X_a,L^u\mid\mathcal F).
\tag{1}
$$
若另有一个信号法则的一阶得分，可直接加到 $L^u$ 中。固定其他精度，仅增长 $t_b$，写 $dI_b=dZ_b-m_b\,dt_b$。对高斯信号混合密度作 Itô 微分，再对参数求导，得
$$
dS^u=\dot m_b^u\cdot dI_b,\qquad
d\dot m_a^u=\dot C_{ab}^u\,dI_b-C_{ab}\dot m_b^u\,dt_b .
\tag{2}
$$
一种检验是从
$d\log p=m_b\cdot dZ_b-\tfrac12|m_b|^2dt_b$ 和
$dm_a=C_{ab}(dZ_b-m_bdt_b)$ 出发，先在固定数据路径下求导，然后才在真实律下使用创新布朗运动。高斯后验导数可由分子分母直接求导，增量区域有界时逐项用信号和速度的高阶矩作停时逼近。

令 $\mathcal I(u,v)=\mathbb E[S^u S^v]$ 为得分内积。则
$$
\begin{aligned}
\partial_{t_a}\mathcal I(u,v)
 &=\mathbb E[\dot m_a^u\cdot\dot m_a^v],\\
\partial_{t_b}\partial_{t_a}\mathcal I(u,v)
 &=\mathbb E[\langle\dot C_{ab}^u,\dot C_{ab}^v\rangle_{\rm HS}
  -\dot m_a^u\cdot C_{ab}\dot m_b^v
  -\dot m_a^v\cdot C_{ab}\dot m_b^u].
\end{aligned}
\tag{3}
$$
其中第一行用 $b=a$ 的第一次操作，第二行再改变任意组。在只增长指定报告组时，若另乘固定底层报告的有界可测权重，可直接将该权重放入 (3) 的各个期望。这是因为沿新增精度的随机积分对底层条件均值为零。特别地同一方向增量非负，混合导数则有符号相反的两类项，不能仅由普通后验协方差小断言得分增量可加。

另有一个精确交叉式。取 $u,v$ 在全部正在改变的报告中的支撑互不相交，或更一般地令 $\partial_u\partial_v X_a=0$ 且 $V_a^u\cdot V_a^v=0$ 对所有 $a$ 成立。对于任一有界数据测试 $F$，
$$
\mathbb E[F S^u S^v]-\left.\partial_u\partial_v\mathbb E_\theta[F]\right|_0
=-\mathbb E[F\operatorname{Cov}(L^u,L^v\mid\mathcal F)] .
\tag{4}
$$
确实混合密度导数此时恰是完全数据下 $L^uL^v$ 的投影。若有限磁坐标跨越两片支撑，空间分离本身并不保证上述正交条件，应先以支撑分割作有限投影。

## 真实外部的精度尾部

设速度 $u$ 支在球 $B$ 中。先给 $B$ 上精度 $t$ 的报告，得分为 $S_{B,t}^u$。再给薄外环 $A$ 的完整真实磁场记录，得分为 $U=\widehat S_{B,t}^u$。在 [scale](scale.md) 的分隔前提下，任意固定正宽的外环即够。$U\in L^2$ 的存在见 [fisher](fisher.md)。

取 $A$ 上能穷尽记录的有限测试列 $X_{A,n}$，加独立噪声，精度为 $s$。记底层球内数据及该外环报告的联合信息为 $\mathcal G_{t,s,n}$。由于 $u$ 在 $A$ 外，不会对附加信号再作变分，联合得分为
$$
S_{t,s,n}^u=\mathbb E[U\mid\mathcal G_{t,s,n}].
$$
由 (2)，沿 $s$ 的创新积分系数为 $\operatorname{Cov}(X_{A,n},U\mid\mathcal G_{t,s,n})$。因此
$$
\begin{aligned}
\|S_{t,s,n}^u-S_{B,t}^u\|_2^2
&=\int_0^s\mathbb E
 \|\operatorname{Cov}(X_{A,n},U\mid\mathcal G_{t,\lambda,n})\|^2\,d\lambda,\\
\|U-S_{B,t}^u\|_2^2
&=\lim_{n\to\infty}\int_0^\infty\mathbb E
 \|\operatorname{Cov}(X_{A,n},U\mid\mathcal G_{t,\lambda,n})\|^2\,d\lambda .
\end{aligned}
\tag{5}
$$
对仅平方可积的 $U$，先对有界截断证明第一行，再用 Itô 等距及条件投影收缩。第二行先在固定 $n$ 送 $s\to\infty$，因为 $Z_{A,n,s}/s$ 几乎处处恢复有限信号；再沿 $n$ 增加条件投影。这不要求完整磁场为空间 $L^2$ 函数。

令 $S_{t,s}^u$ 为整个外环精度 $s$ 的联合得分。对任意正函数 $s=s(t)$，准确的分解是
$$
\|U-S_{B,t}^u\|_2^2=
\|S_{t,s}^u-S_{B,t}^u\|_2^2+\|U-S_{t,s}^u\|_2^2 .
\tag{6}
$$
后一项是 (5) 第二行从 $s$ 起的尾积分极限。证明 (T) 可以针对两段分别估计。特别地，弱报告间的条件互信息衰减不控制第二段，也不直接控制第一段，因为 (5) 的一个端点是速度得分 $U$。

## 一个无须后验屏蔽的弱增量界

这条界针对**已经有基准精度的区域再添报告**。不能把它直接用于 (5) 中最初完全没有观测的外端。设 $D$ 有界，底层报告给定 $D$ 的统一精度 $t$。可再给任意子域 $A\subset D$ 上的独立精度 $p$，记得分为 $S_{t,p,A}^u$，无附加时记 $S_t^u$。动的是同一个信号形变，故
$$
0\le\|S_{t,p,A}^u-S_t^u\|_2^2
\le\|S_{t+p}^u\|_2^2-\|S_t^u\|_2^2 .
\tag{7}
$$
这只是精度 $t+p$ 的全域报告可生成两份报告及其最小精度子实验的条件投影关系。允许多个附加报告逐点总精度至多 $p$。对全空间白噪声先作同一组正交坐标信息的单调逼近，或按分块的高斯正交旋转直接合并。对任意与 $t$ 无关的固定速度积分，
$$
\frac1T\int_T^{2T}\|S_{t,p,A}^u-S_t^u\|_2^2\,dt
\le\frac pT \|S_{3T}^u\|_2^2,\qquad 0\le p\le T .
\tag{8}
$$
上界与 $A$ 无关，因而也控制每个 $t$ 单独所取的上确界。

取 $h=T^{-1/(3-2\Delta)}$，令 $u_h(x)=h\,v((x-x_0)/h)$，其中 $v$ 支于单位球并固定。由 [fisher](fisher.md) 的固定观察尺度增广得分及尺度变换，
$$
\|S_{3T}^{u_h}\|_2\le C_v .
$$
缩放后精度为三，给定真实外部的得分也只有固定二阶成本。于是 (8) 对单个这样的微区速度为 $O(p/T)$。对 $p=o(T)$，均方增量趋零。该结论对真实球面自旋的任意颜色数有意义，只要上面的磁场及分离输入成立。

## 量级限制

对固定宏观速度，(8) 右侧一般不能直接使用。一个固定区域可以铺成 $O(h^{-3})$ 个小块，每块速度若为 $O(1)$，其相对单位是 $O(h^{-1})$。即使先用分离增广得分的正交性，在每个分离颜色类中先求平方和，粗上界也只有 $O(h^{-5})$ 的全局 Fisher 信息。这里的分离正交来自两块得分的条件中心化，或 [scale](scale.md) 式 (6) 在 $F=1$ 下的结论。这个幂次代回 (8) 不能支付宏观速度的精度替换。

同样，若将总精度 $T$ 的报告拆成很多精度 $p$ 的独立小通道，只移动一份通道的信号，则在充分统计量上得到的是 $p/T$ 倍的信号速度。为了模拟全速位移，需要抵消这一个因子。只用[信息上界](information.md)式 (5) 对每对小通道求和，会留下 $T^{2-(3-4\Delta)/(3-2\Delta)}$ 的代价，不能据此宣称局域得分差已经消失。
