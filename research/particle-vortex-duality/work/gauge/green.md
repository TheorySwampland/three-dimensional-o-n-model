# 软钉标量的无质量格林核与内盒估计

**研究推导，待复核。** 本页是[热场短距读数](wick.md)所用的自由计算，格子为 $\mathbb Z^3$，距离按所在格步计。取 $s=5^k$，$k\ge1$。细格正 Laplace 算子记为 $\mathcal L$，$G=\mathcal L^{-1}$ 用三维零均值无质量 Green 核的 Fourier 积分。$p$ 将细站表在 $sq+\{0,\ldots,s-1\}^3$ 作平均，伴随按两边的计数测度，$P=s^3p^*p$。合并[各层标量软钉](../diagonal/tree.md#合并高斯消元)的强度 $\alpha=2/\sum_{j=0}^{k-1}25^{-j}$，只需它在固定正紧区间内。

## 粗协方差和插值

对一个实分量，细场 $u$、粗值 $Z$ 的二次能量为
$$
             \tfrac12(u,\mathcal L u)
                    +\tfrac12\alpha\|Z-\sqrt s\,p u\|_2^2 .
$$
设
$$
  K=\mathcal L+\alpha s^{-2}P,\quad
  W=\alpha s K^{-1}p^*,\quad
  A=\alpha(I-pW),\quad C=s pG p^*+\alpha^{-1}I .
$$
则粗有效 Hessian 为 $A$，$AC=CA=I$。$WZ$ 是给定粗值后细场的条件均值乘 $\sqrt s$，且
$$
              W C W^*=s(G-K^{-1}).
\tag{1}
$$
先加细质量平方 $\eta>0$ 完成平方，或用分块逆直接计算，再令 $\eta\downarrow0$。以下界也适用于充分小的 $\eta s^2$，故核的卷积均收敛。

写 $q(x)$ 为细点 $x$ 的粗祖先。常数与 $s$ 无关，有
$$
 \begin{aligned}
 |W(x,q)|&\le C_0 e^{-c|q(x)-q|},\qquad \sum_q W(x,q)=1 ,\\
 |A(q,q')|&\le C_0 e^{-c|q-q'|},\qquad \sum_{q'} A(q,q')=0 ,\\
 c\|\nabla f\|_2^2&\le (f,Af)\le C_0\|\nabla f\|_2^2 ,\\
 |\nabla^j C(q)|&\le C_j(1+|q|)^{-1-j},\qquad j=0,1,2,\\
 G(x)&=\frac1{4\pi|x|}+O(|x|^{-2})\qquad (|x|\ge1).
 \end{aligned}                                                       \tag{2}
$$
这里 $A,C$ 皆按粗格平移不变，导数为任意坐标差分。若 $\mathcal L$ 换成 $\mathcal L-\theta s^{-2}I$，$|\theta|\ll1$，$K,W,A$ 仍有同样的核衰减，$W,A$ 的变化至多右侧指数界乘 $C_0|\theta|$。常量和与二次型比较只用于 $\theta=0$。

**衰减估计。** 粗胞上减去平均作 Poincaré，得
$K\ge c(\mathcal L+s^{-2}I)$。以任一坐标线性权 $e^{\pm\delta x_i/s}$ 共轭。对 Laplace 的各键，两个一阶差的乘积中，另加的项至多
$$
 C\delta\big(\|\nabla f\|_2+s^{-1}\|f\|_2\big)
         \big(\|\nabla g\|_2+s^{-1}\|g\|_2\big)
$$
作为双线性型界；块投影的共轭变化算子范数为 $O(\delta)$，因每个块上权比至多 $e^\delta$。同一估计适用于坐标权截在任意两个常值之间。故 $\delta,|\theta|$ 充分小时，共轭后逆的范数至多 $Cs^2$。

对 $K_0=\mathcal L+s^{-2}I$，$K_0^{-1}\delta_x$ 乘权 $e^{\delta |y_i-x_i|/s}$ 后的二阶范数至多 $C\sqrt s$。在 Fourier 积分中向正负两侧平移该坐标 $\pm i\delta/s$，移后分母实部至少为 $c(|p|^2+s^{-2})$，用 Parseval 积分其逆平方即可。现在用
$$
         K^{-1}=K_0^{-1}+K^{-1}(K_0-K)K_0^{-1}
$$
及 $K_0-K$ 的共轭范数 $O(s^{-2})$，得 $K^{-1}\delta_x$ 同样的加权界。可先截权再取极限。$p^*\delta_q$ 支在一个粗胞，范数 $s^{-3/2}$，故 $W$ 中的 $s$ 恰好抵消。换成小 $\theta$ 后再用一次预解式给所述差界。$A$ 的界和常数和直接由定义，$W$ 的常数和由 $K1=\alpha s^{-2}1$。以上也说明大有限环面上的 $W,A$ 正好是周期化，因周期化的核解相同可逆方程。

**剩余各界。** 上侧二次型界由 $A$ 的行和零、对称及指数尾，把每个 $|f(q)-f(q')|^2$ 沿最短路拆开。下侧在能量极小的 $u$ 上用
$\|\nabla(\sqrt s\,p u)\|_2\le C\|\nabla u\|_2$，这是对相邻块差作逐点的 $s$ 键平移，再用块平均与路径 Cauchy–Schwarz。$Z-\sqrt s\,p u$ 的梯度范数至多本身范数的常数倍。由此得到二次型比较。

细 $G$ 的 Fourier 乘子为 $(\sum_i4\sin^2(p_i/2))^{-1}$。在零附近的二进壳 $|p|\asymp b$ 上，作 $j$ 次差分后的每份逆变换至多 $C_n b^{1+j}(1+b|x|)^{-n}$，由重标及分部积分。远离零的部分任意幂衰减。减去原点附近乘平滑切口的 $|p|^{-2}$ 后，每壳另有 $b^2$ 因子。平滑切口的主项由 $1/(4\pi|x|)$ 与积分一的快速衰减核卷积得到，故有 (2) 末式。细差分界按 $s$ 步一阶或二阶累加后块平均，给 $C$ 在 $|q|\ge5$ 的各界。在有限个近点，只需
$\sup_q s^{-3}\sum_{x\prec q}|G(x-y)|\le C/s$，由球壳计数得出。

## 限制盒和条件均值

取粗格立方 $D=[-L,L]^3\cap\mathbb Z^3$，$L\ge10$。$A_D$ 为限制到 $D$ 的主子阵，$C_D=A_D^{-1}$。有
$$
 \begin{gathered}
 \|C_D\|_{2\to2}\le C_0 L^2,\qquad
            0\preceq C_D\preceq C|_{D\times D},\\
    |C_D(q,q')-C(q-q')|\le C_0/L
                       \qquad(q,q'\in\tfrac12D).                   \tag{3}
 \end{gathered}
$$
第一项由 (2) 及 Dirichlet Poincaré。第二项用能量对偶，或在以 $(f,Af)$ 的平方根为范数的紧支函数完备化上，将再生向量 $C(\cdot-q)$ 投影到 $D$ 支撑。确实将 $C(\cdot-q)$ 在半径 $R$ 截断，在过渡壳取梯度 $O(1/R)$，(2) 给能量范数平方误差 $O(1/R)$。因而该向量属于此完备化，配紧支函数就是在 $q$ 的求值。投影的 Gram 阵为 $C_D$。在 $\tfrac12D$ 内取 $R$ 为 $L$ 的小固定倍数，得对角误差 $O(1/L)$，再对差 Gram 用 Cauchy–Schwarz 即得 (3)。

若标量表 $m$ 在 $D$ 满足 $A m=0$，则
$$
          |\nabla m(q)|\le C_0 L^{-1}\|m\|_\infty
                                \qquad(q\in\tfrac14D).              \tag{4}
$$
对随机表，左侧可取任意 $L^p$ 范数，右侧上确界改取 $\sup_y\|m(y)\|_{L^p}$。取平滑截断 $\chi$ 在 $\tfrac12D$ 为一，在 $\tfrac34D$ 以外为零，一二阶差分至多 $C/L,C/L^2$。由 $AC=I$，
$$
       \chi(q)m(q)=\sum_{y,z} C(q-y) A(y-z)
                                   (\chi(z)-\chi(y)) m(z).
$$
对 $q$ 差分。$|y-z|>L/16$ 的部分由指数尾至多 $C e^{-cL}\|m\|_\infty$，因至少一个点在截断支撑。余下有贡献时 $y,z$ 均在距 $q$ 至少 $cL$ 的过渡区。在梯度核内减去 $\nabla C(q-z)$，所得差至多 $C L^{-3}|y-z|$，再乘 $C|y-z|/L$，对过渡区 $O(L^3)$ 个 $z$ 求和给所需上界。补回项用
$\sum_y A(y-z)(\chi(z)-\chi(y))=O(L^{-2})$，由 $A$ 的反演对称消去一阶，乘 $O(L^{-2})$ 的梯度核再求和。补回时可将距离尾恢复，代价仍是指数小量。对随机表逐项用三角不等式即可。

## 插值后的宏观核

将 $\mathcal C_s=W C W^*$ 视为 $s^{-1}\mathbb Z^3$ 上的核。置 $u=(x-y)/s$。由 (2) 中的指数尾与块平均，
$$
  |\mathcal C_s(x,y)|\le\frac{C_0}{1+|u|},\qquad
  \mathcal C_s(x,y)=\frac1{4\pi |u|}+O(|u|^{-2})
                                      \quad (|u|\ge10).             \tag{5}
$$
确实 $C(q-q')$ 在远处等于 $1/(4\pi |q-q'|)+O(|q-q'|^{-2})$，逐点用 (2) 再作两次平均。与两行 $W$ 卷积时，行和保持主项，中心坐标的变更只按两行的一阶绝对矩计费。所有估计对 $s$ 一致，故 (5) 同时处理先固定粗细比或先去细格距的读数。
