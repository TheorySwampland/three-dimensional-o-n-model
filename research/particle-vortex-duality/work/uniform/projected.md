# 积掉小角后的整窗比较

**研究推导，待复核。** 沿用[磁窗的参数与权](magnetic.md)，$M=M(c)\asymp 1/R$。这里把[无实倾斜的整窗半径条件](tilt.md#结论)进一步压到
$$
       \lambda\ge a_0/R,\qquad
           v/(R(\log R)^{3/4})\to\infty .                          \tag{1}
$$
允许四次耦合只有格距的一阶。先在原作用中把选定的紧角积分掉，故差额只读[温度块的涨落](variance.md)，无需把这些角作为联合读数一起比较。

## 结论

设 $q$ 为任意 $2j$ 枚正负单位荷表，$w$ 为[磁窗权](magnetic.md#盒单位与热导数)。纯真空取 $j=0,w=1$。$E$ 的全部端点及 $q$ 支在 $Q_{CR}$。取 $D>0$ 任意固定，令
$$
      L=\lceil A M^{-1}\log(2+R)\rceil,
         \qquad d=L^{3/2}/(v^2\sqrt M),\qquad \eta=1/(M^2v^2),
$$
$A$ 足够大。$X$ 为原格真实磁通，$n=*m$ 为整数面表，$N$ 为全格冻结自由整数流。则
$$
 \boxed{\quad
  \sum w\,\|[q;\operatorname{round}X|_E\in\cdot]_v
                 -[q;N|_E\in\cdot]^{\rm V}_c\|_{\rm TV}
       \le C_j(d+\sqrt\eta)+R^{-D}.
       \quad}                                                      \tag{2}
$$
$\operatorname{round}X$ 可换成原整数表 $n$，纯真空可去掉 $\sqrt\eta$。这里按各自真空配分归一，先送周期，任取聚点。下面还保留局部密度比在典型集上的平方误差，用于传递无界流矩。

## 关掉的角重新积分

取 $J$ 为接触 $Q_L$ 的全部对偶边所穿面的周界链之并，采用[中间盒记号](variance.md#插值)，$Y=n+T'b/(2\pi)$。$Y|_E=n|_E$。给定 $r,n,b_{J^c}$，撇号积分中 $b_J$ 条件独立，链 $l=ij$ 的密度为 $d\mu_{\rho_l}(b_l)\propto e^{\rho_l\cos b_l}db_l$，$\rho_l=r_i r_j$。原格到撇号在其余变量上的密度比按各自真空分母归一后为
$$
     D_J=\mathcal R/E'_0\mathcal R,
       \qquad
     \mathcal R=E_{\mu}\exp\left\{-\sum_{l\in J}s_l b_l-Q(b)\right\},
       \quad s_l=(T_l,Y)/(2\pi c),\quad
       Q=\frac{\|T_J b\|^2}{8\pi^2 c}.
                                                               \tag{3}
$$
此处是原律相对撇号的密度，$T_l=T\mathbf1_l$。式 (3) 对每个 $q$ 都用同一个 $E'_0\mathcal R$。

$I$ 为 $J$ 所接各面。取事件 $\Gamma$ 由以下条件组成，
$$
 \max_{i\text{ 接 }J}|r_i^2-v^2|\le K R,\qquad
 \max_{p\in I}|Y_p|\le K\log(2+R),\qquad
                \sum_{p\in I}Y_p^2\le K L^3 ,
$$
其中 $K$ 为足够大的固定数。在原格、撇号以及[旋度平方倾斜](variance.md)的所有参数上，$\Gamma^c$ 的带荷质量至多 $O_N(R^{-N})$，$N$ 任意，容许再对全部磁窗权求和。

**尾界。** 在各份真空的 Poisson 表示中，固定其他变量及对偶涡线，单点 $r_i^2$ 的密度是中心 $v^2-3/(2\lambda)$、方差 $1/(2\lambda)$ 的截断高斯乘不减的 Bessel 乘积。这里面矩阵不对角也仍有正表示，逐面 Fourier 变换只将高斯核换成矩阵 $A_s$。关列时 $T'$ 仍为整数且闭。由此有负尾界。正部令 $u_i=(r_i^2-v^2)_+$。按[径向分部积分](thermal.md#小角与径向矩)取 $u_i^{p-1}$，在 $m_p=\max_i\|u_i\|_p$ 的最大处得到
$$
          2\lambda m_p^2\le p+C m_p(1+\sqrt{m_p}/v).
$$
这里 $\|r_j/v\|_p\le1+\sqrt{m_p}/v$。故 $m_p\le C(\sqrt{p/\lambda}+1/\lambda+1/(\lambda v)^2)$。取 $p=\lceil R\rceil$，得正尾在 $K R$ 处指数小。非负半径函数的带荷读数由真空上控。面表在各份积分下对任一实 $h$ 的指数矩至多 $e^{C\|h\|^2}$，由[Poisson 模估计](../lattice/maxwell.md#定理二分出-coulomb-自能)或矩阵版直接取模。原格先对 $X$ 使用，再以 $|X_p-Y_p|\le2$ 放大。逐面用高斯尾，平方和用一组独立的实高斯变量写成线性源的平均，给上述结论。所有顶点、面数及 $\sum w$ 在这里均至多为 $R$ 的固定幂。

## 典型集上的对数权

设
$$
       \gamma=1/(8\pi^2 c^2 v^2),\qquad
       C_J=\frac{\operatorname{tr}(T_J^\mathsf T T_J)}
                                  {8\pi^2 c v^2}.
$$
在 $\Gamma$ 上有
$$
       \log\mathcal R= -C_J+\gamma B(Y)+O(d^2).
                                                               \tag{4}
$$
说明这个精度。先按线性源 $-s_l$ 将各链独立倾斜，令 $M_\rho(s)=\int e^{sb}d\mu_\rho(b)$。对 $|s|\le C\log(2+R)$，$|\rho-v^2|\le C R$，有
$$
 \begin{aligned}
    \log M_\rho(s)&=s^2/(2\rho)+O((s^2+s^4)/v^4),\\
    |E_s b|&\le C|s|/v^2,\qquad
    E_s b^2=1/\rho+O((1+s^2)/v^4),\qquad
    E_s b^4\le C/v^4 .
 \end{aligned}
$$
由单链偶矩的高斯界及 $\rho E_0 b^2=1+O(1/\rho)$ 得到。后者把 $b$ 乘 $\sqrt\rho$，在二次高斯指数与余弦指数之间插值，四次余项给 $O(1/\rho)$。按每个局域小面的 $Q_p$ 给所有面有界着色，同色使用不同链。因为 $0\le Q_p\le C$，$E_s Q_p^2\le C/v^4$，按颜色用 Hölder 并逐面展开中心化指数，得
$$
      -E_s Q\le \log E_s e^{-Q}\le -E_s Q+C L^3/v^4.
$$
又 $\sum s_l^2\le C L^3$ 及 $\sum s_l^4\le C L^3\log^2(2+R)$。把各 $1/\rho_l$ 换成 $1/v^2$ 的误差至多 $C R/v^4$ 每链乘 $1+s_l^2$。$Q$ 的非对角项由均值相乘支付。因此总对数误差至多 $C R L^3/v^4\le C'd^2$，得到 (4)。最初的两项都可能发散，不能单独按小量展开。

## 从参考真空消去均值

令 $m_*=E'_0 B$。由[旋度平方倾斜](variance.md#带荷平方差)，
$$
       E'_0\mathcal R=
          e^{-C_J+\gamma m_*}\big(1+O(d^2)+O_N(R^{-N})\big).
                                                               \tag{5}
$$
确实先在 $\Gamma$ 上用 (4)，再在 $s=\gamma$ 的倾斜真空中以超幂精度撤去好集。左端从 $\Gamma$ 恢复全部配分，使用的是**原真空**的坏集概率。因此即使指数主项很大，也只出现相对误差。对于热力学上极限的使用，(4) 对所有周期成立，(5) 的误差可另加先固定本层后随周期趋零的一项。

将 (4)–(5) 代入 (3)，以 (2) 中的磁权和求和，得
$$
   \boxed{\quad
      \sum w\,[q;\mathbf1_\Gamma |D_J-1|^2]'
                       \le C_j(d^2+\eta)+O_N(R^{-N}).
     \quad}                                                        \tag{6}
$$
因为可先以 $e^{\gamma(B-m_*)}$ 代替 $D_J$，它的平方积分及与一的平方差分别由[带荷平方差 (2)](variance.md#插值)控制。纯真空同样去掉 $\eta$。由 Cauchy–Schwarz 和两份坏集的上界，即得 $n|_E$ 在两模型间的比较。

在撇号中恢复全格冻结用[局部整数窗比较](threshold.md#正外权与完整整数窗)，代价至多 $C R^3(1+L)^2e^{-ML/10}$ 乘磁权总和，选 $A$ 足够大即可。在原模型给定其余变量及 $\Gamma$ 时，每条 $b_l$ 的条件密度是 $\mu_{\rho_l}$ 再乘一项倾斜，线性系数至多 $C\log R$，二次系数有界。因而 $\Pr(|b_l|>1/4)\le C e^{-a v^2}$，在 $E$ 上所有 $n_e$ 同时等于 $\operatorname{round}X_e$ 的例外可忽略。证 (2)。

## 源相位与任意固定阶的矩

以同一条件角律估计，任意固定 $p\ge1$ 有
$$
  \sum w\,[q;\mathbf1_\Gamma |(h,X-n)|^p]_v
                       \le C_{p,j}\|T^\mathsf T h\|_1^p/v^p,
                                                               \tag{7}
$$
$h$ 支在 $E$。这是因为 $X-n=Tb/(2\pi)$，所有涉及的链都在 $J$，在好集上 $\|b_l\|_p\le C_p/v$。没有对角求独立性假设。若按原格光滑一形式的线积分测试，$\|T^\mathsf T h\|_1\le C R$。例外部分对任意固定阶单项式仍为超幂小量，由高斯支配、逐面 $|X-n|\le2$ 及坏集概率即可。

特别，给定任意有限组线积分。若冻结侧在这些非负磁权下有全部固定阶流矩的一致界，(6) 可用于任一固定阶整数流单项式。右侧的二阶矩因子由撇号律按 (2) 的证明传回冻结律。这里选 $A$ 随所需阶数增大，使多项式的粗矩界被边界误差吸收，参数条件 (1) 不变。所得固定阶矩在原整数表上有界且与冻结值之差趋零。再按 (7) 和 Hölder 换为真实磁通，任何实相位也可一同保留。若只给两倍所需次数的矩界，可先只对所用单项式作 (6)，从撇号传到原表时用该二阶界，(7) 中的交叉项可用带条件的矩界。这里没有假设一个方差上界自动给出所有高阶矩。
