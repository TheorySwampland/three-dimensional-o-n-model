# 有限截面到整锥的二次运输界

**研究推导，待复核。** 取[圆周能量](circle.md)的三维自由 XY、W 及[外整锥图序](offset.md)，记 $H_0=P_u,\ p=P_v,\ Q_0=P_{y^2}$，$K_L$ 为锥尖固定、截面在 $u=-L$ 的外截锥模生成元，$K_\infty$ 只在标准部分 $s\mathcal H$ 定义。对非真空输入 $\xi$ 要求
$$
     0<p[\xi]<\infty,\qquad
       H_0[\xi]+Q_0[\xi]+|K|[\xi]<\infty,
$$
$K$ 为右楔推进。定义两份实轴方向概率
$$
 \begin{aligned}
       \mu_L(h)&=p[\xi]^{-1} P_{h(y/L)}[e^{iLH_0}\xi],\\
       \mu_\infty(h)&=p[\xi]^{-1}
                      \mathsf E\!\left(h(z)/(1+z^2)\right)[\xi]
                         \qquad(\xi\in s\mathcal H).
 \end{aligned}
$$
有限方向的实变量是 $z=y/L$。$W_2$ 记二次 Wasserstein 距离，平方为两边缘概率的所有耦合中 $|z-z'|^2$ 平均的下确界。

## 结论

对 $0<L<L'<\infty$，
$$
       \boxed{\qquad
       W_2^2(\mu_L,\mu_{L'})
          \le (L^{-1}-(L')^{-1})
                  \frac{K_{L'}[\xi]-K_L[\xi]}{p[\xi]} .
                  \qquad}                                          \tag{1}
$$
若 $\xi\in s\mathcal H$ 且 $|K_\infty|[\xi]<\infty$，可取 $L'=\infty$，故
$$
                W_2^2(\mu_L,\mu_\infty)=o_\xi(L^{-1}).              \tag{2}
$$
对 $L$ 有限，$K_L[\xi]$ 有绝对一阶矩由[截面公式 (4)](offset.md#高相位与整锥偏移)。二阶矩也有限，分别是 $Q_0[e^{iLH_0}\xi]/(L^2p[\xi])$ 和 $H_0[\xi]/p[\xi]$，后者用[无固定方向原子](circle.md#由区域协变读回探测器)。

假设外整锥的[一次模偏移首矩](../modulus/sumrule.md#结论) $\gamma_o<\infty$，包括一次磁空间全在标准部分。取一枚磁点热输入
$$
             \xi=\xi(a,V,y_0)=e^{-a H_0-V p+i k y_0}\phi(0)\Omega ,
                         \qquad a,V>0 .
$$
按[点磁制备](probe.md#点磁制备的精确系数)读。这时
$$
           d\mu_\infty(z)=\frac{2 (V/a)^{3/2}}{\pi(z^2+V/a)^2}\,dz .
                                                                    \tag{3}
$$
特别取任意 $h\in C_c(\mathbb R\setminus\{0\})$，对 $L\to\infty$ 及任一同时趋无穷的 $R=O(L)$，
$$
 \boxed{\quad
      \frac{R^3}{p[\xi]}\,P_{h(y/(LR))}[e^{iLH_0}\xi]
          \longrightarrow
             \frac{2(V/a)^{3/2}}{\pi}\int h(z)|z|^{-4}dz .
           \quad}                                                   \tag{4}
$$
所以实平移为 $L$ 时，远端光面窗可取在横坐标 $L^2$ 量级。该推论要求有限首矩，未由 W 证明它。

## 从区域包含到凸代价

给 $c=(1/L-1/L')^{-1}$。对有界 Lipschitz 实函数 $h$，记
$$
               h^{[c]}(z)=\sup_w\{h(w)-c(z-w)^2\} .
$$
它也有界 Lipschitz。写
$$
      N_{L,g}=T_u(-L)\mathcal A_{y^2/L+g(y/L)} T_u(L).
$$
有限的两个截面满足
$$
                      N_{L,h^{[c]}}\subset N_{L',h}.                \tag{5}
$$
确实在[抛物线剖面的传递](../modular/drift.md#逐步传递剖面)中平移 $L'-L$，配方后得到
$$
  \frac{y^2}{L'}+
       \inf_z\{h^{[c]}(z)+c(z-y/L')^2\}
                                \ge\frac{y^2}{L'}+h(y/L').
$$
用剖面单调性即得 (5)。此处未用整个外网区域等式，只需光面切口的共同群。

按[有限截面的模群差](../atlas/detector.md#有界读数)，$N_{L,g}$ 的模生成元在该输入上读作
$$
                   K_L[\xi]-p[\xi]\mu_L(g).
$$
为核对域，$|P_{g(y/L)}|\le\|g\|_\infty p$，模群的差因子是该算子的酉，参数 $1-e^{-t}$。按[绝对一阶矩和酉乘积](offset.md#高相位与整锥偏移)，可从两个因子的形式矩求导，乘积交叉误差为 $o(|t|)$，绝对一阶矩也保留。由实空间包含的图预解式序及其对数积分，(5) 给出
$$
        \mu_{L'}(h)-\mu_L(h^{[c]})
                     \le (K_{L'}[\xi]-K_L[\xi])/p[\xi] .
$$

左边对有界 Lipschitz $h$ 的上确界为 $cW_2^2$。给出一维证明以说明无界坐标的处理。任意耦合下，$h(w)-h^{[c]}(z)\le c(z-w)^2$。对两个边缘分布都截在 $[-M,M]$ 时，取同一个均匀分位参数的单调耦合。其图包含于凸函数 $F$ 的次梯度图，取斜率为非降的分位匹配，并在每个原子处保留对应整段次梯度。令 $h(w)=c w^2-2c F^*(w)$ 于 $[-M,M]$，其中 $F$ 的定义域限制为 $[-M,M]$。$F^*$ 为凸共轭。将 $h$ 在两端按端点值作常延拓。这时 $h^{[c]}(z)=2cF(z)-cz^2$ 于 $[-M,M]$，因为在该段取上确界已足够，且所需次梯度可取在该段。沿单调耦合有 $h(w)-h^{[c]}(z)=c(z-w)^2$。两函数的 Lipschitz 常数至多 $4cM$，撤去截断的两个读数差至多 $4c$ 乘边缘二阶矩尾和，趋于零。耦合代价由平方可积及支配收敛取极限，即得 (1)。

在整锥标准部分，固定 $h$ 的 $\mu_{L'}(h)$ 收敛到 $\mu_\infty(h)$，由[探测器强收敛](../atlas/detector.md#结论)先在 $p$ 的有界谱段读，再用 $p$ 的可积尾。二阶矩有界给弱收敛。由运输代价的下半连续性及 $K_{L'}[\xi]\uparrow K_\infty[\xi]$ 取得 (1) 的无穷端版本。再令 $L\to\infty$ 即有 (2)。

## 静止磁窗的极限方向

$\xi(a,V,y_0)$ 的 $p,H_0,K,D$ 所需矩均有限，由动量函数
$$
                      e^{-a(k^2+m^2)/(4p)-Vp+ik y_0}
$$
及伸缩微分直接可得。$Q_0$ 用一次谱序和横向 Gaussian，$|K_\infty|$ 用 $K_\infty=B_\infty-D$ 与[偏移的标量压缩](../atlas/spectrum.md#两个切面的归一)。横移不改 $\mu_\infty$。在 $a=V$、$y_0=0$ 时，输入在实际空间旋转下不变。由[全 Lorentz 协变](circle.md#几何切口)，它的圆周能量均值为均匀测度，故方向概率是 $2dz/(\pi(1+z^2)^2)$。一般 $a,V$ 只须从 $\sqrt{aV}$ 的等参数输入作物理推进，方向实坐标复合 $\sqrt{V/a}$ 倍伸缩，即得 (3)。

取 (2) 中代价为 $o(L^{-1})$ 的耦合 $(Z_L,Z_\infty)$。由 (3)，离零正距离的紧段 $K$ 满足
$\mathbb P(Z_\infty/R\in K)=O_K(R^{-3})$。固定 $\epsilon>0$，有
$$
             \mathbb P(|Z_L-Z_\infty|>\epsilon R)
                                 =o_\epsilon(1/(LR^2))=o_\epsilon(R^{-3}).
$$
在余下事件，若两份 $h$ 任一非零，$Z_\infty/R$ 必落在支撑的 $\epsilon$ 邻域，对于充分小的 $\epsilon$ 仍与零有隙。以连续模控制两值之差，先送 $L\to\infty$ 再送 $\epsilon\downarrow0$，(3) 给出 (4)。事实上可放宽成 $R(K_\infty[\xi]-K_L[\xi])/L\to0$。
