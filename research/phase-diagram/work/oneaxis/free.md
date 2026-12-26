# 任意小熵律下给定半径后的相位预测

**研究推导，待复核。** 保留[单位四轴坐标](unit.md)的零场图 $\mu$ 及 $a,e$，体积 $n$，固定有限 $N\ge5$，$m_*(\beta)=0$。$A_i,B_i$ 是两个实际复平面坐标，$D$ 含四轴外坐标和 $d_i=|A_i|^2+|B_i|^2$，$x_i=|A_i|^2/d_i$。令
$$
      U_i=\cos(\arg A_i-\arg B_i),\qquad
      W_i=\cos(2\arg A_i-2\arg B_i).
$$
只要求下面的真实概率 $\nu$ 满足
$$
                 \limsup_n n^{-1}D_{\rm KL}(\nu\Vert\mu)\le d,
                         \qquad 0<d\le1.
$$
条件于 $D,x$，其两层角分布可以有任意依赖。置
$$
      p_i=\mathbb E_\nu[U_i\mid D,x],\qquad
      \alpha_l=\frac{(4-l)a+(l-1)e}{3}.
$$
则
$$
  \boxed{\qquad
         \limsup_n \frac1n\mathbb E_\nu\sum_i |p_i|^l
                            \le C_l d^{\alpha_l}\quad(1\le l\le4).
        \qquad}                                                     \tag{1}
$$
特别地，对 $d=O(t^2)$，平方费用允许 $t^{0.50482}$。这里读数是单位相位差，已除掉两份平面的模长。若再给定一份额外随机资料，只要联合熵相对于 $\mu$ 与该资料边缘的乘积仍有上述预算，(1) 对多读这份资料的预测一样成立。

## 不带模长的谐波

$\mu$ 的齐次读数 $U$ 和 $W$ 分别有
$$
  \limsup_n n^{-1}\log\mu\exp\left(v\sum_i U_i\right)
        \le C|v|^{1/(1-a)},\qquad
  \limsup_n n^{-1}\log\mu\exp\left(v\sum_i W_i\right)
        \le C|v|^{1/(1-e)} .                                       \tag{2}
$$
分子 $\Re(A\bar B)$ 是两个分别从每张平面取一根轴的单项式之和。$\Re(A^2\bar B^2)$ 是[四次分解](unit.md#二次与四次读数)中两个单项式之和，每个单项式都在每个平面取两根不同的正交轴。各自在平面内部旋转即可。用 Hölder 分开，只须对这两类单项式分别去掉分母 $|A||B|$ 和 $|A|^2|B|^2$。

对一个单项式的任意多点幂矩，先固定各点所涉坐标的绝对角分量、$|A_i|,|B_i|$ 以及其余坐标的单位方向。各色符号的 Ising 多点非负。改变受测点 $i$ 的两个模长至都大于 $1/3$ 的区域，保留绝对角分量不变。每条受影响符号边的 $\tanh$ 权至多缩小三倍，因为 $\tanh$ 在非负轴凹。在 $\cosh K(1+\sigma_i\sigma_j\tanh K)$ 的展开中，相应多点比值至少是原来的固定正倍数。确实分子只需比较有指定奇度的权和，每条边至多用一次，分母可用有限能量及 $\cosh$ 比值比较。格点度与耦合有固定上界，四种颜色总损失也为固定倍数。目标区域的球面先验概率有固定正下界，给定其它点后的条件概率同样如此。故如[单点分母的去除](unit.md#逐点去掉分母)，若该点幂次为 $k_i\ge1$，在幂矩中补回模长仅损失 $C^{k_i}$。逐点应用后按指数级数求和，再用未归一化单项式的二次、四次谐波幂即可。负号可翻转其中一根轴。

## 用辅助角图选择系数

给定 $D,x$，记普通两层角律为 $\mu_0$。取任意非负的 $D,x$ 可测表 $b_i\le1$，给 $\mu_0$ 乘
$\exp(s\sum_i b_i U_i)$ 归一，$0<s\le1$，另保留 $\nu$ 的 $D,x$ 边缘，所得全图概率记为 $\widehat\nu$。置
$$
          q_i=\mathbb E_{\widehat\nu}[U_i\mid D,x]\ge0.
$$
这是一张两层铁磁圆周图，层间边强为 $s b_i$。由[整数荷弦矩下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，
$$
               q_i^4\le\mathbb E_{\widehat\nu}[W_i\mid D,x].
$$
若 $\widehat\nu$ 的每点相对熵上极限为 $d'$，(2) 和熵变分给出
$$
         \limsup_n n^{-1}\mathbb E\sum_i q_i^l
                        \le C_l (d')^{\alpha_l} .                   \tag{3}
$$
事实上 $l=1,4$ 时分别用 (2) 的两个读数，内部用 Hölder；$d'>1$ 可直接用有界性。

现在置 $b_i=|p_i|^{l-1}$，$l=1$ 时取一。将每点 $b_i$ 乘 $\operatorname{sgn}p_i$ 的角配分至多为全部正号的角配分，这是由按边 Fourier 展开后逐项取绝对值得到。该正号增压非负，且至多为 $s\sum b_i q_i$。在原条件角律 $\nu(\cdot\mid D,x)$ 下用带号系数作熵变分，取回边缘，再对辅助律用链式熵，于是
$$
 \begin{aligned}
      P_n:=n^{-1}\mathbb E\sum_i |p_i|^l
          &\le \frac{D_{\rm KL}(\nu\Vert\mu)}{ns}
                    +n^{-1}\mathbb E\sum_i b_i q_i,\\
      n^{-1}D_{\rm KL}(\widehat\nu\Vert\mu)
          &\le n^{-1}D_{\rm KL}(\nu\Vert\mu)
                     +s\,n^{-1}\mathbb E\sum_i b_i q_i .
 \end{aligned}
$$
取 $s=d^{1-\alpha_l}$。设 $P=\limsup_n P_n$，$Q=\limsup_n n^{-1}\mathbb E\sum q_i^l$。用加权算术几何平均，
$P\le d^{\alpha_l}+(1-1/l)P+Q/l$，故 $P\le l d^{\alpha_l}+Q$。又 $d'\le C_l(d+s Q)$。代入 (3) 给
$$
          Q/d^{\alpha_l}\le C_l(1+Q/d^{\alpha_l})^{\alpha_l} .
$$
因 $\alpha_l<1$，即得 (1)。额外资料情形把它放入给定资料，所有基准角律仍为 $\mu_0$，其余证明不变。

## 直接旋转偏移律

把第一平面偏移后的半径记录用普通条件角律补齐，记所得真实概率为 $\nu_0$。其相对熵至多 $Cnt^2$，见[条件增压界](../center/exchange.md#半径平方的单纯形)。取
$$
      (A,B)\longmapsto(A\cos\theta-B\sin\theta,\
                                  A\sin\theta+B\cos\theta)
$$
作用于全部点，$0\le\theta\le\pi/2$。所得 $\nu_\theta$ 相对于 $\mu$ 的熵不变，且 $D$ 逐样本不动。将 $\nu_\theta$ 投到 $D,x$ 后，其连续性方程的逐点速度为
$$
            v_i=-2\sqrt{x_i(1-x_i)}\,
                           \mathbb E_{\nu_\theta}[U_i\mid D,x].
$$
这只须沿旋转对光滑测试求导。两端分别为两份目标偏移表，(1) 给出
$$
         \limsup_n\ \sup_\theta\ n^{-1}
            \mathbb E_{\nu_\theta}\sum_i
                \frac{|v_i|^l}{[x_i(1-x_i)]^{l/2}}
                      \le C_l t^{2\alpha_l}.
$$
可以逐体积选择最坏的 $\theta$，故上界一致。换成 $\arcsin\sqrt{x_i}$ 后相应速度就是 $-p_i$。本页未控制该速度对记录的导数或在一个时间区间内的逐点上确界。
