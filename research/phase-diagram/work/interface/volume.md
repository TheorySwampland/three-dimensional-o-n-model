# 冻结移荷似然比平方的体积和常返

**研究推导，待复核。** [冻结电网](walk.md)用的是似然比平方根作为顶点质量。这里改用**似然比本身**。每一点的质量期望都恰为一，因此期望体积在任何温度都等于格点数。改在一盒内随机抽取根，并用抽根后的条件概率，可得下面的平方根体积界。全页不要求 $\mathcal D_N$ 单调。

## 任意平移族

先取一族概率 $P_i$，$i\in\mathbb Z^3$，两两等价，以平移相互得到，即有可测群作用将每个 $P_i$ 送到 $P_{i+x}$。写
$$
       h(i-j)=\int\sqrt{dP_i\,dP_j},\qquad
       w_i=\frac{dP_i}{dP_0},\qquad Q_R=[-R,R]^3\cap\mathbb Z^3 .
$$
$P_0$ 为此族中标号为零的概率。以下 $R\ge1$ 为整数。令 $W_R=\sum_{i\in Q_R}w_i$、$X_R=\sum_{i\in Q_R}h(i)$。则
$$
 \boxed{\qquad
    \mathbb E_{P_0}\sqrt{W_R}\le\sqrt{8 X_{2R}},\qquad
    \mathbb E_{P_0}\left(\sum_{i\in Q_R}w_i^p\right)^{1/(2p)}
           \le (8X_{2R})^{1/(2p)}\quad(1/2\le p\le1).
 \qquad}                                                            \tag{1}
$$
第一式不需要上界 $h$ 的任何单调性。事实上，取共同参考测度，记 $a_i$ 为相应的密度平方根。在 $Q_R$ 中逐点改选根，平移协变及 Cauchy 给
$$
 \begin{aligned}
       |Q_R|\,\mathbb E_{P_0}\sqrt{W_R}
         &=\sum_{x\in Q_R}\int a_x
                   \left(\sum_{i\in x+Q_R}a_i^2\right)^{1/2}\\
         &\le
          \left(\sum_{x,y\in Q_R}h(x-y)\right)^{1/2}
          \left(\sum_{i\in Q_{2R}}\int a_i^2\right)^{1/2}
         \le\sqrt{|Q_R| X_{2R}|Q_{2R}|}.
 \end{aligned}
$$
也可把 $\sum_{i\in Q_{2R}}a_i^2$ 除以 $|Q_{2R}|$ 视为先均匀选根再忘记根的密度。上式中的 $a_i^2/\sum a_j^2$ 是给定观测后的根概率。另一端 $\mathbb E_{P_0}\sum_{Q_R}\sqrt{w_i}=X_R$。对向量 $(\sqrt{w_i})_{i\in Q_R}$ 在 $\ell^1$ 和 $\ell^2$ 间插值，再对期望用 Hölder，即得 (1) 第二式。

若 $X_R\le CR^2$，则几乎每份样本上，对所有 $p\in[1/2,1]$，任何最近邻电导满足
$$
     0<C_{ij}\le C'(w_i^p+w_j^p),\qquad C'<\infty ,
$$
都给出常返网络。这里可让 $C'$ 依赖样本。确实，由第一式与另一端估计，
$$
  \mathbb E_{P_0}\left[
      \frac{\sqrt{W_R}}R+
      \frac1{R^2}\sum_{i\in Q_R}\sqrt{w_i}\right]\le C''.
$$
对二进 $R$ 用 Fatou，几乎处处这两项在同一列 $R\to\infty$ 上都有界。逐点 $w_i^p\le\sqrt{w_i}+w_i$，故该列上 $\sum_{Q_R}w_i^p\le C(\omega)R^2$，常数一致于 $p$。取子列使各半径至少为上一个的四倍。在每个 $Q_R$ 中用内半盒为一、外层为零的分段线性截断，梯度绝对值至多 $C/R$，能量至多为同一个有限常数。各次截断梯度的边支撑不交，前 $k$ 次截断的算术平均在根处为一而能量趋零。由有限盒 Dirichlet 原理即得常返。若 $X_R=o(R^2)$，单盒截断的能量已经依概率趋零。

## 应用于对称净次数

固定 $2\le N<\infty$ 及 $m_*(\beta)=0$，沿用[净次数与平面余量](packet.md)。令 $P$ 为普通记录律，$P_i^+$ 为给 $b$ 加 $\delta_i$ 所得的像概率。取
$$
      P_i=\frac N2 r_i^2 P_i^+ .
$$
这些概率都与 $P_0$ 等价，$h(i)=G_\beta(i)$，见[两点的实现](../record/tolerance.md#两点的实现)。因而 (1) 适用，且由[点态上界](../../../ising-to-o-n/work/continuity/maximal.md)有 $X_R\le C R^2$。上述常返结论在全部零磁化点成立，包括磁化率发散的点。

此处改用平方尤其适合如下变换。对 XY，任取只读有限组净次数的有界函数 $F$，在普通记录 $b$ 上考察
$$
           \mathscr E(F)=\sum_{(i,j)}\mathbb E_P
             |F(b+\delta_i-\delta_j)-F(b)|^2
$$
其中每条最近邻边计两个方向。在加荷记录 $z$ 上写 $g_i(z)=F(z-\delta_i)$。直接换元得到
$$
      \mathscr E(F)=\mathbb E_{P_0}\sum_{\{i,j\}}
                  (w_i+w_j)|g_i-g_j|^2 .                              \tag{2}
$$
对每份 $z$，上式恰用了本页常返的电网。注意同一 $F$ 须同时给出所有记录上的势，故不能逐记录任选常返性提供的小能量截断就断言 (2) 的下确界为零。

作为例子，令 $n$ 在所有有向边上独立取均值 $t>0$ 的 Poisson 变量，取有界柱函数 $H$，写 $F(b)=\mathbb E_n H(b+\operatorname{div}n)$。则
$$
    \sum_{(i,j)} |F(b+\delta_i-\delta_j)-F(b)|^2
       \le \frac1t\operatorname{Var}_n H(b+\operatorname{div}n).
$$
因为每一项的一阶差为 $\mathbb E_n[(n_{ij}/t-1)H]$，用标准化后的单边 Poisson 变量作正交投影即可。若加上这些独立增量后的净次数律仍与其单荷平移互奇，取 $[0,1]$ 内的柱函数在两份律下依次逼近零和一，得到相应 $F$ 在 $P,P_0$ 下分别趋于零和一，且 $\mathscr E(F)\to0$。因此一个足以破坏这种互奇的途径，是排除满足同一函数约束的小能量逼近。单份记录上的电网暂留本来也足够，(1) 说明三维零磁化点上这个更强的条件不成立。

## 同时移动两份或三份记录

若取 $k$ 份独立的 $P_i$，并在所有副本上一同改换位置，亲和度变成 $G_\beta(i)^k$。在 XY 任意 $\beta<\beta_m$ 上，[壳温度预算](../../../ising-to-o-n/work/os/temperature.md#结论)给
$$
       \sum_j 2^j g(2^j)<\infty,\qquad
       G_\beta(x)\le g(|x|_\infty),\qquad g(r)=G_\beta(r e_1).
$$
因此
$$
       \sum_{x\in Q_R}G_\beta(x)^2=o(R),\qquad
       \sum_{x\in\mathbb Z^3}G_\beta(x)^3<\infty .
$$
第一式由二进环上 $C2^j[2^j g(2^j)]^2$ 的几何加权平均，第二式逐环求立方。对两份记录，写 $w_i^{[2]}$ 为两份 $w_i$ 的积，$W_R^{[2]}$ 为其盒和。由 (1)，$W_R^{[2]}/R\to0$ 依概率。于是几乎处处每个 $\epsilon>0$ 的 $\{i:w_i^{[2]}\ge\epsilon\}$ 不含无穷最近邻连通分量。若有这样的分量，沿其中的射线必有 $\liminf_R W_R^{[2]}/R\ge\epsilon$，与依概率收敛矛盾。只要同时考虑可数个有理阈值。

三份时，更有 $\mathbb E\sum_i\sqrt{w_i^{[3]}}<\infty$。故可测地、按平移协变的方式选出一个有限位置，例如取乘积似然比最大的点，有多解就按字典序取第一个。最大值严格正，取到它的点有限多个。平移或改换根时，所有似然比只多同一个严格正因子及同一次平移，故选取相容。以上多份同移的判定没有转成一份记录在提高温度后的可移动性。
