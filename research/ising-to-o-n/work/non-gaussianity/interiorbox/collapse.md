# 删一根远腿使整个内盒到同一远窗的响应同时消失

**研究推导，待复核。** 用[完整内盒及远腿二荷比 (1)](protection.md)的有限图 $J$、远端权 $f\ge0$，以下以 $\sigma_x=e^{\mathrm i\theta_x}$ 记自旋，即 $M=\sum_z f_z\sigma_z$。记
$$
        H_y=\langle \sigma_y\bar M\rangle,\qquad
        U_{yz}=\langle \sigma_y\sigma_z\bar M^2\rangle,\qquad
        G_{yz}=G^J_{yz}.
$$
这些都是有限图实际读数。缩小固定的正指数 $\kappa,\delta$ 后，$D=Q_{\lfloor R^\kappa\rfloor}$ 有
$$
         H_y\ge R^{1+\delta},\qquad
             U_{yz}\le R^{-\delta}H_y H_z\qquad(y,z\in D).          \tag{1}
$$
$\kappa$ 可取使 $6\kappa<\delta$。

## 分开两枚内端

对每一对远端 $u,v$，在[双份乘积下界](../../infrared/charged.md#证明)取
$A=y-z,\ B=y+z-u-v$，得
$$
      G_{yz}^2\, C_J(y+z-u-v)^2
                    \le C_J(2y-u-v) C_J(2z-u-v).
$$
所以 $G_{yz} U_{yz}\le\sqrt{U_{yy}U_{zz}}$。由[内盒内二点](../speed/arm.md#在入盒后作三角)，在缩小的 $D$ 中 $G_{yz}\gtrsim R^{-2\kappa}$，故[同点小量](protection.md)给 (1)。

对任意 $l\ge1$ 和任意 $y_1,\ldots,y_l\in D$，重复位置也允许，
$$
       \left\langle\prod_{j=1}^l\sigma_{y_j}\,\bar M^l\right\rangle
           \le l!\, R^{-\delta\lfloor l/2\rfloor}
                                     \prod_{j=1}^l H_{y_j}.         \tag{2}
$$
把固定符号的 $l$ 条开链按标签分配，远端按 $f$ 求和后每个配对的总质量相同。将它们两条一组依次读，仍用同一份真空。在给定此前步列及实际时间后，下一组两条链的总质量是剩余图上带半径的 $U_{yz}$ 的一半，至多为原值的一半。余下单链用原来的一点到远窗的 $H_y$。将因子二舍去即得 (2)。因此这里的固定阶数也可随尺度变大，只需直接保留写出的阶乘。

## 两种方向上的响应损失

在图中按 $f$ 取从 $y$ 到远处的一条普通链 $\gamma$，记其未归一测度为 $\mu_{yf}$，总质量 $H_y$。删除它后 $F^\gamma_{ij}$ 为含端点半径的剩余二点，$H^\gamma_z=F^\gamma_{zf}$。有
$$
        \int H^\gamma_z\,d\mu_{yf}(\gamma)=\tfrac12 U_{yz}.
$$
这正是上述两条同号链的读取公式。故对每个 $y\in D$，甚至不需要在 $y$ 上平均，就有
$$
 \boxed{\quad
   \frac{\mu_{yf}}{H_y}\left\{
      \max_{z\in D}\frac{H^\gamma_z}{H_z}>R^{-\delta/2}\right\}
               \le \tfrac12 |D| R^{-\delta/2}=o(1).
 \quad}                                                              \tag{3}
$$
左边使用的是真实一根普通链，并非一组根据 $z$ 各自抽取的链。

反过来，若删除一条两端都按 $f$ 的普通链 $\eta$，则
$$
       0\le
        \int(G_{yz}-F^\eta_{yz})\,d\mu_{ff}(\eta)
                        \le \tfrac12 U_{yz}
                        \le \tfrac12 R^{-\delta} H_y H_z .          \tag{4}
$$
事实上 Ginibre 给
$\langle\sigma_y\bar\sigma_z |M|^2\rangle\ge G_{yz}\langle |M|^2\rangle$
（远窗两端可交换）。四点的两种连法分别给
$\int F^\eta_{yz}\,d\mu_{ff}$ 及 $U_{yz}/2$。后一项用[同图多链](../../large-charge/rejoining.md#只披露首链)的时间密度，把其中一条链反向即可。与[任意图的两条链比较 (2)](../interior/adaptive.md#一个有限图不等式)相比，在两枚远端同窗的情形可保留 (1) 额外给出的负幂。

## 很短的终点初段不足以造成整体下降

还可在 $D$ 中选择一个起点 $y_*$，使 (3) 中的下降必须由离开一个更小盒以后所读的部分参与。令 $r=\lfloor R^\kappa\rfloor$，$t=\lfloor r^{1/5}\rfloor$。选 $y_*\in Q_{\lfloor r/4\rfloor}$ 使
$$
           \sum_{v\in y_*+Q_t} H_v\lesssim (t/r)^3
                                      \sum_{v\in D}H_v .
$$
这种点由空间平均存在。取 $z\in D$ 且 $|z-y_*|\ge r/2$。仅在 $y_*+Q_t$ 中任意削弱半径，不论削弱如何选出，至 $f$ 的响应下降至多为
$$
        \mu_{zf}\{\gamma\cap (y_*+Q_t)\ne\varnothing\}
        \le \sum_{v\in y_*+Q_t} G_{zv} H_v
        \lesssim g_{\lfloor r/4\rfloor} t^3 H_z=o(H_z).
$$
第一步只保留从未触盒的路，因未用边削弱使配分比不减。第二步在首达切开，第三步用[内盒平均值下界](../interior/trial.md#一条相反方向的平均值不等式)对每个远端求和，最后用 $g_{\lfloor r/4\rfloor}\lesssim r^{-1}$。因此若反读从 $y_*$ 出发至离开 $y_*+Q_t$ 以前的这一段，即使知道全部轨迹再任意选择如何删掉这一小盒，仍保留上述点的 $1-o(1)$ 响应。与 (3) 合看，响应消失不能单独归因于两条臂恰在同一根部出发。尚未排除这样一根外臂在更远处几乎耗尽全部内点到 $f$ 的响应。

## 两条独立普通臂必须有许多互异交点

取 $y,z\in D$，分别按 $\mu_{yf}/H_y,\ \mu_{zf}/H_z$ **独立**抽普通开迹 $\gamma,\xi$。令 $N$ 计共同访问的不同顶点数，允许 $y=z$。则对所有整数 $k\ge1$，
$$
        \boxed{\quad
         \Pr\{N\le k\}
             \ \le\ C\exp[-c(\log R)/k]+R^{-\delta/2}.
         \quad}                                                     \tag{5}
$$
特别 $k=o(\log R)$ 时右侧趋零。可以选 $|y-z|\ge r/2$，把 (5) 改成只计离 $y,z$ 均超过 $r^{1/5}$ 的共同点，右边再加 $C r^{-2/5}$。这里的两条桥没有任何共同配分或共同削弱。

确实以 $n_v,n'_v$ 记两步列各自的访问数，令
$$
                 I=\sum_v\log\binom{n_v+n'_v}{n_v} .
$$
[同一真空合并两迹 (5)](../../large-charge/twotrail.md#真空比的乘性下界)对出发点不同的指定匹配也成立。远端权相同，故指定匹配质量恰为 $U_{yz}/2$。于是
$$
       \mathbb E e^{-I}\le U_{yz}/(2H_y H_z)
                       \le \tfrac12 R^{-\delta},\qquad
       \Pr\{I\le(\delta/2)\log R\}\le\tfrac12 R^{-\delta/2}.
$$

说明从二项式代价到互异交点的换算。给定第一条完整步列，将其访问集记为 $A$。从第二条步列的起点出发，依首次遇见的次序接纳 $A$ 中至多 $k$ 个互异点，满额就不再接纳。令 $L'$ 计第二条步列在已接纳点上的访问数，包含它们首次接纳的那次访问。对于任意到达时的历史，尚未计入的未来访问数（可含当前次）的条件期望至多为 $C_0 k$，$C_0$ 与图及 $k$ 无关。

事实上在任一这类历史后，未读步列为当前图的普通桥，远端带非负剩余权，见[到达步的换端](../clock/active.md#截止到任一前缀)。对已接纳点逐个用[有源重数的一致界](../../large-charge/twotrail.md#单点次数与访问概率)，每点的剩余访问期望有界。对将来新接纳的第 $j$ 点，在它实际到达且尚未读此次终止选择时用同一估计，再取条件期望。新位置可以未知，共至多 $k$ 个序号。这与[逐次接纳的估计](../../large-charge/bridgegain.md)相同。

因此从任意历史起，再计满 $\lceil 2C_0 k\rceil$ 次的条件概率至多为一半。可在每次满额的下一到达步重启，若已终止则没有余项。迭代得
$\Pr\{L'\ge t\}\le C\exp(-ct/k)$。
交换两条开迹得到 $L$ 的同一上界，两个变量不必独立。在 $N\le k$ 上所有交点均被两边接纳，故
$$
                   I\le(\log 2)(L+L').
$$
这证明 (5)。最后在 $D$ 的两个相隔 $r/2$ 的固定比例内胞，分别用前节的空间平均选一个局部响应和小的点。前节同一命中上界使任一条路径进入对方的 $Q_t$ 的概率至多 $C r^{-2/5}$，这里取 $t=\lceil r^{1/5}\rceil$。去掉这两个事件即得远离根部的版本。
