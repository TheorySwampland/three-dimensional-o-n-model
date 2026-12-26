# 整锥模偏移的低谱概率

**研究推导，待复核。** 取[高相位上的整锥偏移](offset.md)的三维零场自由 XY、W 和全部记号。这里不假定 $B_\infty=D+K_\infty$ 有任何矩，直接用有界谱投影
$$
           P(a)=s\,\mathbf1_{(-\infty,a]}(B_\infty).
$$
在非标准部分约定偏移为正无穷。记 $z=(p,\sqrt{Q_0},P_{f_1},\ldots,P_{f_m})$，其中 $f_j$ 为实光滑紧支读数。

## 结论

若不共形，则对任一有界开盒 $O$，只要 $\mathbf1_O(z)\ne0$ 且 $p$ 的闭段在正轴内，就存在 $c_O>0$，对所有充分大的 $\lambda$ 有一枚单位向量 $\xi_\lambda$ 满足
$$
 \boxed{\quad
  \mathbf1_O(z)\xi_\lambda=\xi_\lambda,\qquad
       H_0/\lambda\ \xrightarrow{\ \mathrm{prob}\ }\ 1,\qquad
               \|P(c_O\sqrt\lambda)\xi_\lambda\|\to0 .
       \quad}                                                       \tag{1}
$$
中间指在这些向量的谱律下依概率收敛，容许与前后两张表不交换。因而，找出任一上述开盒和任一列 $\lambda\to\infty$，使盒内能量集中的单位输入对偏移 $o(\sqrt\lambda)$ 以下的谱段保留一致正概率，就足以证明全阶磁共形。更强但不用能量定位的充分条件为
$$
         \|(1-P(a))\mathbf1_O(z)\|<1\qquad
                                     \text{对某个有限 }a .
$$
下文以[总光向动量的推进复制](../copy/fiber.md)证明。尚未取得所需正概率。没有把 $B_\infty$ 或 $s$ 直接当作可复制的算子。

## 两个可复制的读数

固定 $b>0$，令
$$
          K'_b=e^{ibH_0}K_b e^{-ibH_0}
                     =e^{-iQ_0/b}K e^{iQ_0/b},\qquad
          \Theta_b=e^{ibH_0}D e^{-ibH_0}.
$$
在标准部分另记 $C_b=e^{ibH_0}K_\infty e^{-ibH_0}$。$C_b$ 与 $\Theta_b$ 强交换，且
$$
                         C_b+\Theta_b=B_\infty
$$
因偏移与平移强交换。$s$ 约化 $\Theta_b$。对每个实数 $a$，令 $l_a(x)=(1+e^{-2\pi(x-a)})^{-1}$，则
$$
                  l_a(K'_b)\le 1-s+s\,l_a(C_b).                    \tag{2}
$$
这是[整锥图的预解式序](offset.md#高相位与整锥偏移)在 $\sigma=e^{-2\pi a}$ 时乘 $\sigma$，再共同作平移。其用途是把 $K'_b$ 的大正读数传到 $C_b$ 加退化部。

$K'_b$ 和 $\Theta_b$ 的有界连续测试均可用[总推进的交织](../copy/fiber.md#在重数空间中作复制)。对 $K'_b$ 只需总推进与光面相位。对 $\Theta_b$ 用 $D=G-K$，$G,K$ 强交换。具体地，$e^{irD}$ 的交织由 $e^{irG}e^{-irK}$ 给出，故 $\Theta_b$ 的特征函数在两边相同。对固定输入的代表列用联合谱弱收敛或一维连续性定理，得到任意有界连续测试的矩阵元交织。此处允许在单份的辅助槽上作恒等放大。

## 从一份开盒内的正均值起步

若不共形，在盒中存在单位向量 $w$，有 $\operatorname{Dom}H_0,\operatorname{Dom}K,\operatorname{Dom}D$ 三份域、支在紧内盒，且
$$
                          G[w]-L[w]>0 .
$$
否则用 $J$ 变号、推进平滑和[盒内一次项消去](offset.md#一片开盒上的条件)的复制证明就给共形。可先把原盒缩为仍有非零投影的紧内盒的开邻域。取 $t$ 足够大，令 $v=e^{-itQ_0}w$，满足
$$
       a=K[w],\qquad c=\Theta_{1/t}[v]
                   =D[w]-L[w]-H_0[w]/t,\qquad a+c>0 .             \tag{3}
$$
这里 $\Theta_{1/t}[v]$ 是 $D[A_{1/t}w]$，绝对一阶矩及公式由[高相位计算](offset.md#高相位与整锥偏移)。$K'_{1/t}$ 在 $v$ 上也有绝对一阶矩。$v$ 的 $H_0$ 形式值 $h$ 有限且非零，因 $p>0$ 上 $k$ 为 Lebesgue 因子。它的光面读数与 $w$ 相同。

## 总量集中而光面读数留在原盒

令 $n$ 为最靠近 $\sqrt{\lambda/h}$ 的正整数，$b=1/(nt)$。用推进将 $v$ 改为 $v_{1/n}$，使 $p,Q_0,P_{f_j}$ 同乘 $1/n$，$H_0$ 乘 $n$，$D,K$ 不变。在 $n$ 份中取
$$
                           \zeta_n=v_{1/n}^{\otimes n}.
$$
光面统计量取和，$\sqrt{Q_0}$ 在求和后取平方根。各统计量仍在原紧内盒，因为这就是各份原始统计量的算术平均，平方根坐标用平方平均。按各自的谱律，在这些向量上
$$
       H_0^{\rm sum}/\lambda\longrightarrow1,\qquad
           (K'_b)^{\rm sum}/n\longrightarrow a,\qquad
           \Theta_b^{\rm sum}/n\longrightarrow c
                                    \quad\text{依概率}.
$$
确实撤去推进后，每份 $K'_b$ 和 $\Theta_b$ 恰是参数 $1/t$ 的两算子。$H_0$ 则为 $nH_0$。故三式分别是绝对一阶矩下的独立大数律，不必三者联合可测。

把三式各自的误差用有界连续函数 $\min(1,|x-x_0|)$ 读，再加上光面读数支在紧内盒附近的截断误差。四个非负有界读数之和在乘积输入上趋零。由上文交织，每个有限 $n$ 都能在单份放大上以任意精度逼近此和的期望。将辅助槽按正交基展开，至少有一个非零分量归一后不超过平均值加任意小量。故在单份可同时达到上述三项集中及原开盒外质量趋零。再投影至原开盒归一，原空间的向量改变量趋零，故各项依概率的收敛保持。记所得向量 $\xi_\lambda$。

## 将集中移给整锥

取 $0<\epsilon<(a+c)/4$。对上述单份输入，$l_{n(a-\epsilon)}(K'_b)$ 的期望趋于一。由 (2)，在标准部分上 $C_b\le n(a-2\epsilon)$ 的概率趋零，因在该段右侧相应函数至多为 $e^{-2\pi n\epsilon}$。又 $\Theta_b\le n(c-\epsilon)$ 的概率也趋零。因这两者在标准部分强交换，得
$$
                \|P(n(a+c-3\epsilon))\xi_\lambda\|\to0.
$$
用 $n\sim\sqrt{\lambda/h}$ 即得 (1)。整个步骤只在最后一层单份测试时使用整锥，避免了向量列极限与截面趋于无穷的交换。
