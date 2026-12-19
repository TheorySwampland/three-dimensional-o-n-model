# 两份圆周场的局部交换与能量重构

本页把[高通方差](../../dimer-hit/highpass.md)改写成两份副本上一个有界算子的谱隙问题。有限图上有精确的条件方差比较。若一列高斯窗口存在且平方泡核紧，则这些窗口给出趋于谱边缘的一列具体二次型。这里没有证明排除这种现象的统一谱隙。

## 条件独立的两个符号

令 $z,z'$ 是独立的两份有限图零场 XY 圆周自旋，$G_{ij}=\mathbb E z_i\bar z_j$。记
$$
 X_i=(z_i+z'_i)/\sqrt2,\qquad Y_i=\mathrm i(z_i-z'_i)/\sqrt2,\qquad
 H_i=z_i z'_i,\qquad u_i=\Re(z_i\bar z'_i).
$$
给定所有 $H_i,u_i$ 所成的 $\sigma$ 代数 $\mathcal F$，则 $X,Y$ 条件独立。事实上任取可测平方根 $w_i^2=H_i$，有
$$
 X_i=\epsilon_i w_i\sqrt{1+u_i},\qquad
 Y_i=\eta_i w_i\sqrt{1-u_i}.
$$
在单点双 Haar 测度下，两个符号条件独立公平。因为独立改变两符号对应同时取负和交换两份原自旋生成的四元群作用，在 $|u_i|<1$ 时纤维恰为其一个自由轨道。两份 Gibbs 能量之和为
$$
 \sum_{ij} J_{ij}\Re(X_i\bar X_j+Y_i\bar Y_j),
$$
故给定 $\mathcal F$ 后两种符号分别按各自 Ising 律取样。耦合均含 $\Re(w_i\bar w_j)$，一般不保证铁磁。加入任意分别作用于 $z,z'$ 的实线性外场仍给出条件独立，下面的显式二点公式则用零外场。

## 精确的方差比较

给定实对称矩阵 $M$，写
$$
 E_M(z)=z^* M z,\quad S_M(z)=z^{\mathsf T}M z,\quad
 \mathcal B(M)=\operatorname{tr}(MGMG).
$$
复随机变量的方差约定为模平方中心矩。条件独立给出
$$
\begin{aligned}
 &\mathbb E\operatorname{Var}(E_M(z)+E_M(z')\mid\mathcal F)\\
 &=\mathbb E\operatorname{Var}(E_M(X)+E_M(Y)\mid\mathcal F)\\
 &=\mathbb E\operatorname{Var}(E_M(X)-E_M(Y)\mid\mathcal F)
 =\mathbb E\operatorname{Var}(2\Re z^*M z'\mid\mathcal F)\le 2\mathcal B(M).
\end{aligned}                                                        \tag{1}
$$
最后一步用全局圆对称性及独立性。另有
$$
\begin{aligned}
 &\mathbb E\operatorname{Var}(S_M(z)+S_M(z')\mid\mathcal F)\\
 &=\mathbb E\operatorname{Var}(S_M(X)-S_M(Y)\mid\mathcal F)\\
 &=\mathbb E\operatorname{Var}(S_M(X)+S_M(Y)\mid\mathcal F)
 =\mathbb E\operatorname{Var}(2z^{\mathsf T}M z'\mid\mathcal F)\le4\mathcal B(M).
\end{aligned}                                                        \tag{2}
$$
若 $M$ 为对角矩阵，最后两个双线性式分别是 $2\sum M_{ii}u_i$ 与 $2\sum M_{ii} H_i$，均为 $\mathcal F$ 可测。因此 (1)、(2) 右端都可以在 $M$ 中减任意对角矩阵后取下确界。两式的条件方差也分别等于 $X,Y$ 对应两项的条件方差之和。

## 单份场上的算子

从给定 $z$ 出发，独立抽取 $z'$，再给定 $\mathcal F$ 重抽两种符号，写 $v,v'$ 为重抽后的自旋对，定义
$$
 (Tf)(z)=\mathbb E[f(v)\mid z].
$$
令 $\mathcal I f=(f(z)+f(z'))/\sqrt2$。$\mathcal I$ 在零均值 $L^2$ 上等距。用 $P$ 表示到 $\mathcal F$ 的条件期望，则
$$
 2T=\mathcal I^*P\mathcal I,\qquad 0\le 2T\le I
$$
在零均值子空间成立。理由是给定 $\mathcal F$ 后原来的两份以及重抽的两份各自交换对称，两对之间条件独立。因此对零均值 $f$，
$$
 \langle f,(I-2T)f\rangle
 =\frac12\mathbb E\operatorname{Var}(f(z)+f(z')\mid\mathcal F).
 \tag{3}
$$
特别地，对 $f=E_M-\mathbb E E_M$，
$$
 \boxed{\displaystyle \langle f,(I-2T)f\rangle
 \le\inf_{D\ \text{实对角}}\operatorname{tr}((M-D)G(M-D)G).}            \tag{4}
$$
$T$ 的整体谱顶 $1/2$ 一定达到。例如取任一单点零均值偶函数 $f(z)=g(z_i)$，$g(-w)=g(w)$，则 $f(z)+f(z')$ 在局部交换和同时取负下不变，故为 $\mathcal F$ 可测。

对于总旋转不变的零均值函数，固定有限图上没有非零的精确 $1/2$ 特征向量。若 (3) 为零，$f(z)+f(z')$ 在每个点单独交换两份时不变。有限图 Gibbs 密度与乘积 Haar 相互绝对连续且上下有界，可在乘积 Haar 空间展开 Fourier 级数。任一至少两个位置频率非零的模式在其中一点交换后变成混合两份的模式，系数只能为零。余下的单点非零频率与总旋转不变矛盾，因此 $f$ 为常数。此论证中的密度比较不统一，不能直接用于体积极限。

## 由低频窗口逼近谱边缘

沿用[高通方差页](../../dimer-hit/highpass.md)的有限窗口 $Q$ 和分块常数投影 $P_s$，分块数为 $s^3$。取 $b=\|G_{QQ}\|_{\rm HS}$，且 $M=P_s/b$，窗外补零。若沿一列有
$$
 \lim_{s\to\infty}\limsup \|G_{QQ}-P_sG_{QQ}P_s\|_{\rm HS}/b=0,          \tag{5}
$$
则在同一迭代极限，(4) 中取 $D=I_Q/b$ 的右端趋零。若每个固定 $s$ 另满足
$$
 \operatorname{Var}(E_{P_s}(z))/b^2-\|P_sG_{QQ}P_s\|_{\rm HS}^2/b^2\to0,
 \tag{6}
$$
则 $\|f\|_2^2$ 在迭代极限趋于一。式 (6) 是归一化块自旋和的高斯四阶矩条件，用[高通方差页](../../dimer-hit/highpass.md)的逐项亏损符号也可从覆盖窗口的归一化四阶亏损趋零推出，须有该页的相应归一化比较。由 $0\le I-2T\le I$ 可得
$$
 \lim_{s\to\infty}\limsup\|(I-2T)f\|_2=0.
$$
因此在这些居中、旋转不变的分块能量上有统一的严格上界 $\langle f,2Tf\rangle\le(1-c)\|f\|_2^2$ 就足够导出矛盾。用算子表示是在寻找局部交换与符号重抽对能量的定量影响，单靠有限图上精确特征向量的分类尚不足够。

在 Ising 情形可取 $X=(z+z')/\sqrt2$、$Y=(z-z')/\sqrt2$ 和 $\mathcal F=\sigma(z_i z'_i)_i$。两套符号在互补子图上条件独立，(1) 的末项改为 $4\mathcal B(M)$，(4) 右端多因子二。对偶零均值函数的精确边缘分类同样用乘积 Walsh 基即可。这个比较不依赖 Ising 的四点下界。
