# 一次真实访问内的两槽差

**条件定理与临界反例，研究推导待复核。** [Ising II 的实际配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean)在驻定的切向上交换两槽。[R1–R3](README.md#真实访问的两个端点)把这种比较接到解析漂移。下面直接把**真实一步**放进左槽和右槽。只用有限距离的一侧比较，再用真实一步同两个固定目标的比较。后一项允许任意正幂的增益，甚至只增益一个对数因子。不需要知道漂移的函数式、阶数或所在空间的维数。两种检验与解析漂移路线之间未证相互蕴含。

## 目标和步长

沿用[角势三项输入](../isolation/passage.md#轨道和角势)的 $Y_i,E$。对每个非空完美集 $A\subset E$ 只需在一处 $P\in A$ 的邻域检验。以下先考虑这一处。不涉及势的估计本身。

在三维最近邻临界自由 XY 上，可以取[两枚有界报告的相关曲线](../column/bit.md#双侧报告)。固定正实紧区间 $J$，长度非零，给归一 Lebesgue 测度。令
$$
 y_i(t)=\rho_{\lfloor e^i\rfloor}(t),\qquad
 y(S)(t)=\rho_S(t),\qquad t\in J,\quad
 v_i=y_{i+1}-y_i,\qquad D_i=\|v_i\|_{L^2(J)} .
$$
由[两份试验的一个信息差](../column/bit.md#两份试验的一个信息差)，$D_i^2$ 与相邻两次试验的 Jensen 差相当。$Y_i\to S$ 时 $y_i\to y(S)$，且 $S\mapsto y(S)$ 单射。此处轴距单位与方差单位按[两种单位的对应](../column/choice.md#单位随倍率的变化)识别。不同时刻都用原格实测读数，不要求已有全列极限。

一般地 $y_i$ 可取任何有界实 Hilbert 读数，满足上述收敛和对 $A$ 的局部单射。可以增添有同样连续性的读数。设 $K$ 是有界对称实函数，两槽均可放指标 $i$ 或目标 $S\in A$。要求 $Y_i\to S$ 时对每个固定目标 $T$ 有 $K(i,T)\to K(S,T)$，且
$$
 H_i=K(i,i),\qquad B(a,b)=K(a,a)+K(b,b)-2K(a,b),
 \qquad B(S,T)>0\quad(S\ne T).
$$
最简单取 $K(i,j)=\langle y_i,y_j\rangle$，目标也同样取。还可加两臂 $h_i+h_j$，其中 $h_i$ 有相应连续性。这时 $B(i,j)=\|y_i-y_j\|^2$ 不变。定义
$$
 R_{ij}=K(i+1,j)-K(i,j+1),\qquad
 R_{i,S}=K(i+1,S)-K(i,S).                                    \tag{1}
$$
内积情形 $R_{ij}=\langle v_i,y_j\rangle-\langle y_i,v_j\rangle$。后一式将已固定场 $S$ 的一步取为恒等。

## 只在一个固定间隔内的一侧比较

取 $0<q<q'<1$，$e_i=\max(q^i,\sup_{j\ge0}q^{|i-j|}D_j)$。只在 $i\to\infty$、$Y_i\to P$ 且 $e_i=D_i$ 的峰上要求
$$
 \begin{split}
 D_{i\pm1}&\ge q'D_i,\\
 2\sum_{l=1}^L R_{i-l,i+l-1}
             &\le B(i-L,i+L)-cD_i^2 ,
 \end{split}                                                   \tag{2}
$$
其中 $L\ge1$ 固定、$c>0$。例如 $B(i,j)=\|y_i-y_j\|^2$ 时，以下条件足够。

* 对每个固定整数 $r$，峰上 $v_{i+r}=v_i+o(D_i)$。
* 对每个固定 $l\ge1$，峰上 $R_{i-l,i+l-1}\le(C_l+o(1))D_i^2$，其中 $\liminf_L L^{-2}\sum_{l=1}^L C_l<2$。

确实对固定 $L$ 有 $B(i-L,i+L)=(4L^2+o(1))D_i^2$。只要有一个 $L$ 使常数和严格小于 $2L^2$ 即可。特别地，共同常数不必小。第一条在所有趋于 $P$ 的指标均有 $v_{i+1}-v_i=o(D_i)$ 时成立，因有界偏移仍趋于 $P$。也可直接在某个 $L$ 检验 (2)，不用逐个证明这些条件。

**加权平方步长。** 在充分小邻域内的任何晚期访问 $[a,b]$ 上，置 $m_i=1+\min(i-a,b-i)$。有
$$
                 \sum_{i=a}^b m_i D_i^2\le C .                   \tag{3}
$$
常数独立于访问长度。若两端分别趋于邻域内的 $S,T\in A$，则对于任意有界非负非减函数 $\omega$，只要
$$
          \int_0^1 \omega(t)^2\frac{dt}t<\infty ,
          \qquad\text{就有}\qquad
          \sum_{i=a}^b D_i\omega(D_i)\longrightarrow0 .         \tag{4}
$$

**证明。** 沿反对角逐项相消，严格有
$$
 \begin{aligned}
 \sum_{l=1}^L R_{i-l,i+l-1}
       &=H_i-K(i-L,i+L),\\
 H_{i+L}+H_{i-L}-2H_i
       &=B(i-L,i+L)-2\sum_{l=1}^L R_{i-l,i+l-1}.
 \end{aligned}                                                   \tag{5}
$$
由序列反证可在某处邻域内的全部晚期峰使用 (2)。在访问内令 $b_i=\max(q^{i-a}e_a,q^{b-i}e_b)$。由[折扣峰的传递](README.md#真实访问的两个端点)，严格满足 $e_i>b_i$ 的指标构成一个可能空的区间 $I=[u,w]$，且其中全部是峰。其余指标有 $e_i=b_i$。当 $I$ 非空，$u$ 的前一个指标和 $w$ 的后一个指标都在补集。

先在 $I$ 使用权 $n_i=1+\min(i-u,w-i)$，区间外延为零。此三角权的单位二阶差分绝对和至多四，因一阶差分只在两端和顶点改变。间隔 $L$ 的二阶差分是单位二阶差分的 $L^2$ 个平移之和。由 (2)、(5) 和分部求和，
$$
             c\sum_{i\in I} n_iD_i^2\le4L^2\sup_j|H_j|.         \tag{6}
$$
在 $I$ 外 $D_i\le b_i$，其 $m_i$ 加权平方和由几何级数直接上盖。$I$ 内要将 $n_i$ 换成 $m_i$。在 $m_i\le 4 n_i$ 时用 (6)。否则取 $I$ 外最近的下标 $j$，则 $|i-j|=n_i$，$m_j\ge m_i-n_i$。记 $C_0=\sup e_k$，有
$$
   D_i\le q^{-n_i}e_j=q^{-n_i} b_j
       \le C_0 q^{m_i-2n_i-1}\le C_0 q^{m_i/2-1}.
$$
按 $m_i$ 的几何级数求和即得 (3)。

两端趋于等式场时 $e_a,e_b\to0$，由固定偏移稳定性和折扣尾得到。对任意固定的 $m_i$ 有 $D_i\to0$。由 (3)，$D_i\le C'/\sqrt{m_i}$。在 $m_i\ge N$ 的部分用 Cauchy 不等式，
$$
 \sum D_i\omega(D_i)\le
 C''\left(\sum_{n\ge N}\frac{\omega(C'/\sqrt n)^2}{n}\right)^{1/2}.
$$
右端由积分条件趋零。先固定 $N$ 处理两端，再送 $N$ 至无穷，即得 (4)。

## 同两份固定场的比较

在同一个邻域充分晚的峰上，另要求对每对 $S,T\in A$ 有
$$
             |R_{i,S}-R_{i,T}|\le C_{S,T}D_i\omega_{S,T}(D_i),   \tag{7}
$$
其中 $\omega_{S,T}$ 满足 (4) 的积分条件。例如可在零附近取 $t^\epsilon$ 或 $\log(1/t)^{-1/2-\epsilon}$，$\epsilon>0$。常数、模和门槛可依赖这对场。对非峰只须 $|R_{i,S}-R_{i,T}|\le C_{S,T}D_i$。后一项在内积加两臂时由 Cauchy 自动成立。

**结论。** 任何这样的晚期访问，其两端极限 $S,T\in A$ 必相同。事实上在峰上用 (4)，其余指标用两端几何和 $O(e_a+e_b)=o(1)$。故
$$
 \begin{aligned}
 0&=\lim\sum_{i=a}^{b-1}(R_{i,T}-R_{i,S})\\
  &=\lim [K(b,T)-K(a,T)-K(b,S)+K(a,S)]=B(S,T).
 \end{aligned}
$$
邻域可按 $P$ 选一次，(7) 的两目标只需在它里面。对样本集的任意 Hausdorff 极限，截出其中任意两个 $A$ 点之间的子访问，遂知交至多一枚。由[完美集选择](../isolation/passage.md)得到全列选择。

这里只比较两目标的差。即使 $K(i,j)$ 增加任意两臂，(7) 不变。等价地，在内积情形只需真实一步投到每一条等式弦 $y(S)-y(T)$ 上的分量按 (7) 缩小。也可把 (7) 换成对一族固定有界线性读数的同样上盖，只要它们在 $A$ 上共同单射。非峰估计仍自动成立。

## 可以不用固定目标的一种情形

仍保留 (2)。另设在同一邻域的晚期峰上，对某个共同常数 $H_*$ 和有界非负非减函数 $\eta$ 有
$$
                  |H_i-H_*|\le\eta(D_i)^2,\qquad
                  \int_0^1\eta(t)\frac{dt}t<\infty .             \tag{8}
$$
即使 $H_*$ 取决于一次访问也够，只须常数界和模一致。此时无需 (7)，有
$$
                       \sum_{i=a}^bD_i\longrightarrow0            \tag{9}
$$
于两端趋于等式场的访问。

事实上补集和 $I$ 首末固定步数仍按几何数列处理。在 $I$ 内按 $M\le n_i<2M$ 分组，$M$ 取大于 $8L$ 的二次幂。取一份非负权 $\lambda_i$，在该组为一，在 $n_i<M/2$ 或 $n_i>4M$ 为零，中间作分段线性插值。其单位二阶差分绝对和至多 $C/M$，因为只有有限个折点且斜率至多 $C/M$。间隔 $L$ 的二阶差分支在 $I$ 内 $n_i\ge M/4$ 处。这里由 (6) 有 $D_i\le C'/\sqrt M$。以 $H_i-H_*$ 代替 $H_i$，按 (5) 分部求和，有
$$
 \sum_{M\le n_i<2M}D_i^2
      \le C M^{-1}\eta(C'/\sqrt M)^2,\qquad
 \sum_{M\le n_i<2M}D_i\le C''\eta(C'/\sqrt M).
$$
后一式用了每组至多 $2M$ 个指标。右端按 $M$ 的二次幂可和，先处理固定端段再去尾，得 (9)。这给另一种端点判同，不再要求 $K$ 分开目标，只需 $y$ 能分开。

## 对数门槛不能直接放宽

给一份有界五维内积例子。只说明上述判据的范围。对充分大的整数 $i$ 置
$$
 \begin{aligned}
 l_i&=\log i,\qquad m_i=\log l_i,\qquad
 \phi_i=\log m_i,\qquad
 \psi_i=\int_{i_0}^i\frac{\sqrt{\log s}}{s\log\log s}\,ds,\\
 y_i&=\left(e^{\mathrm i\phi_i},\ l_i^{-1}e^{\mathrm i\psi_i},
                                    \sqrt{6/m_i}\right)
              \in\mathbb C^2\oplus\mathbb R .
 \end{aligned}
$$
这里 $\mathrm i$ 是虚数单位，复坐标按两个实坐标计。$K$ 取普通实内积。第一坐标绕遍单位圆无穷次，其余趋零，故聚点是整圆。逐步线性插值有有界偏移稳定性，角势可恒取零。计算得
$$
       D_i\sim\frac1{i\sqrt{l_i}\,m_i},\qquad
       H_i=1+l_i^{-2}+6/m_i,\qquad
       H_{i+1}+H_{i-1}-2H_i\sim6D_i^2.
$$
确实主速度来自第二坐标的转动，其余速度分别是 $1/(i l_i m_i)$、$1/(i l_i^2)$ 和 $O(1/(i l_i m_i^{3/2}))$。固定步数内各速度的相对变化趋零，两个角的变化也趋零。$H$ 的主二阶导数是 $6/(i^2 l_i m_i^2)$，其余项低一阶。因此 (2) 对 $L=1$ 成立，甚至每个固定 $k\ge1$ 都有
$$
      2R_{i,i+k}
        =\Delta H_i-\Delta H_{i+k}
             +B(i,i+k+1)-B(i+1,i+k)
        =(-2k+o(1))D_i^2 ,
$$
$\Delta H_i=H_{i+1}-H_i$。但与两个固定目标比较时只看到第一坐标，至多能对所有目标统一给出
$$
        |R_{i,S}-R_{i,T}|\lesssim
                 D_i/\sqrt{\log(1/D_i)} .
$$
这个临界模的平方积分按 $dt/t$ 发散。故把 (7) 改成该上盖，甚至有任意固定距离的一侧互易也不够。对每个大 $i$ 仍有相邻步长之比趋一，不能把失败归因于高频跳变。

**XY 缺口。** 真实读数、步长及判等已有[两位试验](../column/bit.md)。未取得使 (2) 成立的两槽核，也未证明 (7) 或 (8)。特别是不能把真实微分的存在换成 (2) 的相对界，或把两个等式场各自固定换成一步与等式弦的 (7)。这是与 [R1](README.md#真实访问的两个端点) 并行的判据。
