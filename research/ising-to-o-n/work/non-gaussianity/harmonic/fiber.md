# 全端点表后任意固定实场与余空间矩

**研究推导，待复核。** 使用[条件临界报告](catalog.md)的三维最近邻球面、偶周期磁化率端点的周期热力学极限、固定有限 $N\ge3$、W 和可积二荷纪录。沿用其中的记号。已经读出 $k$ 个实轴的竖边表 $I\sim\mathsf P_k$，$1\le k<N$，未读轴按 $\nu_I$。写 $m=M^B,\ x=X^B$，这对字母仅在本页表示未读部分的主、余列。$K_0$ 为初图 $x$ 的协方差，含 $n=N-k$ 个颜色。

## 全阶平方和

设 $b\in\mathbb C$，$\Re b<1$，$h\in\mathbb C^n$，$Q$ 为 $n$ 维固定多项式。令
$$
           f(m)=Q(m)\,e^{b|m|^2/2+h\cdot m}.
$$
以独立高斯 $g\sim N(0,I_n),\ G\sim N(0,K_0)$ 作比较。则
$$
 \boxed{\quad
       \mathbb E_{\mathsf P_k}\sum_{j=0}^\infty\frac1{j!}
        \left\|\nu_I[f(m)x^{\otimes j}]
                      -(\mathbb E f(g))\mathbb E G^{\otimes j}
                                               \right\|_{\rm F}^2
                       \longrightarrow0 .
       \quad}                                                     \tag{1}
$$
对参数的任意紧集，可在表内先取上确界，允许看完全部实际位置才选 $b,h$。特别给定任一未读轴，其条件二点核 $\nu_I[Y^a (Y^a)^{\mathsf T}]$ 在 $\mathsf P_k$ 的二次均值下以 Frobenius 范数回到 $K$。这里各阶的空间位置是一起求和，参数 $h$ 不放大到 $1/\eta$ 级。

## 压强比较

先记录[正交分解](partial.md#正交分解与积分不等式)的一项直接用法。对 $0\le b_0<1$，
$$
 \begin{aligned}
     &\frac1{Z_k}\mathbb E
         e^{H+\langle x,x'\rangle+b_0(|m|^2+|m'|^2)/2}
                   \longrightarrow D^n(1-b_0)^{-n},\\
     &\frac1{Z_k}\mathbb E e^{H+b_0(|m|^2+|m'|^2)/2}
                   \longrightarrow (1-b_0)^{-n}.
 \end{aligned}                                                    \tag{2}
$$
说明主模出现层内平方项的合法性。主模 $C$ 在已读轴上是两层交换，正一和负一特征空间分别为和、差方向。在未读轴上为 $b_0 I$。这正是所引证明的 $E$ 和 $E^\perp$ 直和，所用的分层投影在已读轴恰为一半。$C_{ii}=0$ 在原证明中只用于推出这个直和形式。在余空间，首式用全部跨层恒等，次式只在已读轴上用恒等。因此[该页逐层替换](partial.md#逐层替换)的积分恒等式和高斯收缩逐字适用，除以[单组归一](catalog.md#归一常数与平方)得到 (2)。

在按 $H$ 倾斜的律下，$(m,m')$、$x,x'$ 的每个固定模式及 $\langle x,x'\rangle$ 联合趋于相应高斯读数。事实上先只加 $M^A\cdot(M')^A$，再由[条数极限证明](catalog.md#归一常数与平方)补上其余项。两类未读主模均为标准高斯且独立于余模。
故 (2) 左侧去掉 $H$ 后的额外指数在该律下一致可积，因极限积分等于高斯积分。取 $b_0$ 略大于 $\max(\Re b,0)$ 后，这也允许两侧加 $f,\bar f$ 之类的权。

## 报告的平方

以 $w$ 为余模式的标准实高斯列，定义
$$
           A_I(w)=\nu_I\!\left[
            f(m)e^{\langle w,x\rangle-|x|^2/2}\right].
$$
读两份独立的 $\nu_I$，则
$$
   \mathbb E_{\mathsf P_k,\gamma}|A_I|^2
     =Z_k^{-1}\mathbb E
                       e^{H+\langle x,x'\rangle} f(m)\overline{f(m')}
           \longrightarrow D^n|\mathbb E f(g)|^2 .
$$
对只读固定有限个 $w$ 坐标的有界连续函数测试其期望，实高斯平移后是 $e^H$ 律下一层的联合极限，用 (2) 的第二个一致可积性即可。故
$$
        \mathbb E_{\mathsf P_k,\gamma}
          |A_I(w)-(\mathbb E f(g)) L_0(w)|^2\longrightarrow0,
                                                                    \tag{3}
$$
其中 $L_0$ 是[余报告](catalog.md#条数以外的信息消失)，其前缀逼近只在 $w$ 上作。可以先将 $L_0$ 换成当前图的高斯报告，有限个模式收敛、二阶谱尾消失即可。现在用 Hermite 等距，或直接用两份报告的内积等于 $e^{x\cdot x'}$ 展开，(3) 就是 (1)。

上述计算对每个较大紧集都有统一二次矩界，由 (2) 取稍大的 $b_0$ 即得。对 $b,h$ 的有限个复参数用多圆周 Cauchy 公式，在较大圆周积分误差的平方期望就能控制较小圆盘上确界的平方期望。用有限个圆盘覆盖，得 (1) 的表内一致版本。

## 任意看表后才选的余模二次作用

给定同一张 $I$，独立抽 $p\ge2$ 份 $\nu_I$，将相应主、余列拼为 $\mathbf m,\mathbf x$。取任意实对称矩阵 $C\preceq b_1 I$，$\|C\|\le B_1$，固定 $0\le b_1<1$ 和 $B_1<\infty$。取任意实对称余模收缩 $S$，不同份号间才可有非零块。则
$$
 \boxed{\begin{aligned}
   &\sup_{C,S}\left|
       \nu_I^{\otimes p}
             e^{(\mathbf m^{\mathsf T}C\mathbf m+\mathbf x^{\mathsf T}S\mathbf x)/2}
      -\det(I-C)^{-1/2}\det{}_2(I-\mathcal K^{1/2}S\mathcal K^{1/2})^{-1/2}
          \right|\to0
 \end{aligned}}                                                    \tag{4}
$$
在 $\mathsf P_k$ 概率下成立，$p=2$ 时按一次均值成立。$\mathcal K$ 是 $p$ 份 $K_0$ 的直和，右边直接用当前图的协方差，不要求看表所选的矩阵有极限。

事实上把余噪声的报告按[指数向量等距](fock.md#单层的全纯平方范数)换成圆复高斯的全纯向量。用 $b=b_1,\ h=\mathrm i c$，另引入 $p$ 份联合实高斯 $c$，协方差为 $b_1 I-C$。收缩余模式时，任一份向量的二次均值范数至多为 $c=0$ 时的范数。直接用两份该层展开内积，去掉相位即可。按 (1)，这份实数范数在 $\mathsf P_k$ 下二次均值有界，并收敛到相应的高斯值。在 $|c|$ 有界处，[有号收缩 (2)](fock.md#一个有限维的复高斯估计)将替换误差上界为一个 (1) 的范数误差乘另外 $p-1$ 个当前或高斯范数。高斯 $c$ 的尾部只需用它的概率乘 $p$ 份范数积，尾概率对所有 $C$ 一致趋零。因此总体误差依概率趋零，$p=2$ 时由 Cauchy 还是一次均值收敛。高斯信号的矩阵积分正是 (4) 中所写的值。
