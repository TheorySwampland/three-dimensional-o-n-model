# 双层重叠在高斯极点处的双向定量比较

[一般谱判据](pole.md)在二点矩阵平方尾紧时，从最高模式的四阶亏损推出高斯极点以外的一段有界性。若最高模式存在逐项的一致正下界，这一步可以改成定量比较。极点处的发散幂次精确，且不需要谱尾紧。最近邻三维临界自由盒窗只需要一个尺度上的平方泡图界即可应用本页的结果。

## 量与结论

有限零外场自由铁磁 Ising 或 XY 图上取非负有限支撑权 $w$。也可先取自由态热力学极限再取窗。令 $C_{ij}=\mathbb E s_i^1s_j^1$，$N=1,2$ 分别表示这两个模型的分量数。令
$$
\lambda=\|\sqrt w C\sqrt w\|_{\rm op}>0,\quad
Y_i=\sqrt{w_i/\lambda}\,s_i,\quad
K=\sqrt w C\sqrt w/\lambda,\quad r=\operatorname{tr}K^2 .
$$
权为零的坐标略去。假定 $K$ 有严格正的单位最大特征向量 $v$，$Kv=v$。记
$$
M=\sum_i v_i Y_i,\quad
d=-\kappa_4(M^1)/3,\quad
Z(q)=\mathbb E\exp\Big(q\sum_iY_i\cdot Y'_i\Big)
$$
其中 $Y'$ 是独立同分布副本。$\operatorname{Var}M^1=1$，$0<d\le1$。假定有 $0<\alpha\le1/2$ 满足
$$
K_{ij}\ge \alpha v_i v_j\quad\text{对每对顶点成立。}                 \tag{1}
$$

**定理。** 有只依赖 $N$ 的正数 $c_N,C_N$ 满足
$$
\boxed{
c_N d^{-N/4}\le Z(1)\le
 C_N\alpha^{-N/2}\exp\left(\frac{N(1+N/2)r}{2\alpha}\right)d^{-N/4}.}
\tag{2}
$$
在 $r$ 有上界、$\alpha$ 有正下界时，还存在一致 $c,C>0$ 使
$$
 Z(\sqrt{1+c\sqrt d})\le C d^{-N/4}.                                 \tag{3}
$$
这给出了一个厚度正比于 $\sqrt d$ 的单侧区间。下界取自[重叠的极点下界](../loop/overlap.md)，不需要 (1)。下面证明上界。

## 先加有界的余项

依[一层高斯化](pole.md)，对 $Q(A)=\sum A_{ij}Y_i\cdot Y_j$，
$$
Z(1)\le\mathbb E e^{Q(K)/2}.
$$
分解 $K=B+\alpha vv^{\mathsf T}$。$B$ 是半正定且逐项非负的矩阵。又 $Bv=(1-\alpha)v$，由 $v$ 严格正，$B$ 的谱半径至多 $1-\alpha$。

以 $e^{Q(B)/2}$ 调整单层 Gibbs 权重，记调整后的期望为 $\mathbb E_B$，相对配分函数为 $P_B$。这是铁磁扰动，因为所有 $B_{ij}\ge0$，对角项只是常数。由逐项 Wick 上界，
$$
P_B\le\det(I-BK)^{-N/2}\le e^{N r/(2\alpha)} .
\tag{4}
$$
这里 $BK$ 的特征值非负，至多 $1-\alpha$，和不超过 $r$。故最后一步由 $-\log(1-x)\le x/\alpha$ 得到。

**最高模式的方差。** 置 $C(t)_{ij}=\mathbb E_{tB} Y_i^1Y_j^1$。微分并按[分量比较](../os/cluster.md)逐项估计。单分量的四点协方差受两条跨腿 Wick 项控制，XY 正交分量的两组二腿协方差非正，故
$$
C'(t)\le C(t) B C(t)
$$
逐项成立。$C(0)=K$，比较解 $A(t)=K(I-t B K)^{-1}$ 对 $0\le t\le1$ 逐项非负。由方程 $A'=ABA$ 和
$CBC-ABA=(C-A)BC+AB(C-A)$，最大正部满足积分 Gronwall 界，得到 $C(t)\le A(t)$。因 $v$ 非负，
$$
V_B=\operatorname{Var}_B M^1\le v^{\mathsf T} A(1)v=1/\alpha.
\tag{5}
$$

**未归一化亏损的单调性。** 置 $d_B=-\kappa_{4,B}(M^1)/3$，这里不除以 $V_B^2$。则
$$
P_B^2 d_B\ge d .                                                       \tag{6}
$$
有限图上，XY 的 $Z_{\rm single}^2 d$ 对所有边耦合是非负系数级数，其中 $Z_{\rm single}$ 是单层原配分函数。这由[两副本的定向计数 (3)](../switch/identity.md)逐项成立，外腿乘的权均非负。Ising 同一事实来自双随机流切换，四个标号外腿的负四阶累积量乘配分函数平方为接通质量的两倍。具体在一对独立有源流中取来源 $ab$ 与 $cd$，若两源分量分离，翻转 $cd$ 段把四源集中到第一份；将三个配对相加恰覆盖四源加真空时端点分离的质量。若四端全通，则三个来源分割的质量都等于四源加真空全通的质量。相减只剩后者两倍。翻转在总流上沿一条固定标号路径换色，保留所有边次数与权。因此同样有逐项非负展开，允许重合外腿。对角扰动只额外乘正的常数指数，亦保留 (6)。此处没有假设 XY 的**归一化**四阶亏损随耦合单调。

所有外源与矩阵在有限窗口上固定时，有限体积扰动后的期望是有界连续函数的期望之比。上述各式可在给定窗口上通过自由极限传递。特别在 (5) 也可先取极限后直接对有限窗口扰动求导。

## 最后加入秩一项

调整后的单层模型仍有外场方向 Lee–Yang 乘积。以 $p_j$ 表示沿 $M^1$ 的谱权，因 $V_B$ 无须归一，乘积及其矩为
$$
\mathbb E_B e^{s M^1}=\prod_j(1+p_j s^2/2),\qquad
\sum_jp_j=V_B,\qquad \sum_jp_j^2=d_B .
$$
取 $N$ 维标准实高斯向量 $u$ 线性化 $|M|^2$，由旋转不变性，
$$
\mathbb E_B e^{\alpha |M|^2/2}
=(2\pi)^{-N/2}\int_{\mathbb R^N}
e^{-|u|^2/2}\prod_j (1+p_j t)\,d^N u,\qquad t=\alpha|u|^2/2 .
$$
由 $x-\log(1+x)\ge x^2/[2(1+x)]$ 及 $\max p_j\le\sqrt{d_B}$，对数被积函数至多
$$
(\alpha V_B-1)|u|^2/2 - \frac{d_B t^2}{2(1+\sqrt{d_B}\,t)}.
$$
首项由 (5) 非正。取 $z=\sqrt\alpha d_B^{1/4} u$，余项给可积函数
$\exp[-|z|^4/(8+4|z|^2)]$，故
$$
Z(1)\le P_B\,C_N\alpha^{-N/2}d_B^{-N/4}
\le C_N\alpha^{-N/2}P_B^{1+N/2}d^{-N/4}.
$$
结合 (4) 即得 (2)。

对 (3)，取 $\delta=q^2-1\in[0,\alpha/2]$，先加
$B_\delta=(1+\delta)K-\alpha vv^{\mathsf T}$。矩阵仍逐项非负且半正定，$\|B_\delta\|_{\rm op}\le1-\alpha/2$，$P_{B_\delta}\le P_*:=e^{2N r/\alpha}$。同样推导得 $V_{B_\delta}\le1/(\alpha-\delta)$ 与 $d_{B_\delta}\ge d/P_*^2$。改变量 $z$ 后的额外正项至多 $\delta P_* |z|^2/(\alpha^2\sqrt d)$。取 $\delta=c\sqrt d$，例如 $c=\alpha^2/(16P_*)$，此项至多 $|z|^2/16$，保留可积性，得到 (3)。

## 三维盒窗

对三维临界自由 XY 立方体窗 $D=\{1,\ldots,R\}^3$，用 $G=2C$、$n=R^3$、$X_R=\sum_{|x|_\infty\le R}G_{0x}$。假设在所选半径上
$$
\sum_{|x|_\infty\le R}G_{0x}^2\le C_0 X_R^2/R^3.
\tag{7}
$$
由[两尺度估计](../infrared/scale.md)，$X_{\lfloor aR\rfloor}\le O(\sqrt{C_0} a^{3/2})X_R$，可取固定小 $a$ 使右边不超过 $X_R/2$。轴向对数凸性遂给全部窗内二点函数下界 $cX_R/n$。由位移计数和粗倍增，$\|G|_D\|_{\rm op}\asymp X_R$，而 (7) 给出每行平方和上界 $C_0 X_R^2/n$。因此 $r$ 一致有界，且最大向量的坐标由特征方程及点积下界夹在 $c/\sqrt n,C/\sqrt n$ 之间。故 (1) 在这列尺度上成立，不需另加谱尾条件。

以 $d_D$ 表示立方体整窗磁化和的归一化亏损。由 $v$ 的逐点双向界与负四阶累积量的逐项非负性，$d(v)\asymp d_D$。本页结论于是给出
$$
\log\mathbb E\exp\left(\frac{2}{\|G|_D\|_{\rm op}}\sum_{x\in D}s_x\cdot s'_x\right)
=\tfrac12\log(1/d_D)+O(1).
$$
同样的谱假设下 Ising 的系数为 $1/4$，极点为单分量协方差算子范数的倒数。式 (7) 只是一个尺度上的条件。尚未证明三维 XY 在此极点的压力一致有界。
