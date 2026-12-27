# XY 只用一张任意外壁，反复钉上同向的内部格子

**研究推导，待复核。** 在三维最近邻 XY 的整个 $0<\beta\le\beta_c$ 上改进[两端的格组选择](pin.md)。内侧不再给任意角表，只在原图及删去内盒的图之间比较。外壁也只用同一张实际表 $y$，参照为统一的全零角 $+$。所有中间操作只将某些预定格子的自旋钉在 $+$。所得结论仍是任意 Gibbs 态非唯一的必要条件。

## 一次删盒的代价

写 $I=Q_r,\ B=\partial Q_{4r}$。令 $D$ 为删去 $I$ 全部穿壁边的操作，在 $I$ 内保留独立自由盒。$b_r$ 按[内孔](hole.md)归一。对任意 Gibbs 态 $\eta$，由 DLR，
$$
                 E_\eta \pi(b_r\mid s_B)=L_\eta(Q_r).
$$
因此存在一张 $B$ 上的角表 $y$ 使
$$
          \log\frac{\pi(b_r\mid s_B=y)}{\pi(b_r\mid s_B=+)}
                                      \ge\log L_\eta(Q_r).          \tag{1}
$$
分母不超过一，因为在补回所有穿壁边时，每一点积的条件均值都在外壁全正时达到最大，由[全角比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)沿增边积分。若 $\eta\ne\pi$，由[普通二点幂的删盒下界](../radial/growth.md#由反射进一步提高指数)，对充分大 $r$，
$$
           \log L_\eta(Q_r)\ge 2p\log r-O_\eta(1),\qquad p>1 .
$$
在 $\beta_\chi$ 可改为 $c_\eta(\log r)^{5/2}$。该点若取纯 $\eta\ne\pi$，还可直接取 $\eta$ 几乎每份样本上的 $y=s_B$，对所有充分大 $r$ 有 (1) 左侧至少为同阶正下界，用[内孔 (1)](hole.md#单次预测)。这一逐样本版本不要求 (1) 对同一个 $y$ 仍比 $\log L_\eta(Q_r)$ 大。

## 同一个格组中的全部再钉扎

在 $r<|x|_\infty<4r$ 按[格组选择](pin.md#一圈内的检验)分成 $m$ 格。令 $H$ 为保留格族，未保留格全部硬钉到 $+$。记 $Z_H^0(\xi),Z_H^1(\xi)$ 为 $B$ 角表 $\xi$ 下的原图、删盒图配分，两图在 $H$ 以外的钉扎完全相同。令
$$
   \Lambda_H=
         \log\frac{Z_H^1(y)}{Z_H^0(y)}
              -\log\frac{Z_H^1(+)}{Z_H^0(+)}\ge0 ,
$$
其中非负性沿用 (1) 的全角比较，钉住的格在两次计算中都取 $+$。以 $H_0$ 表全部格，$\Lambda_{H_0}$ 恰为 (1) 左侧。对 $U\subseteq H$ 记
$$
      d_H^i(U)=\log\frac{p_H^i(U=+\mid B=+)}
                          {p_H^i(U=+\mid B=y)}\ge0,\qquad i=0,1 .
$$
这里概率均表示相对于乘积 Haar 的密度。上式非负可将 $U$ 各点的同向场送到无穷，每步用全角比较。则有一份同一的 $H$，满足
$$
 \boxed{\begin{aligned}
      \Lambda_H&\ge 2^{-m}\Lambda_{H_0},\\
    (1-2^{-|U|})\Lambda_H
       &\le d_H^1(U)-d_H^0(U)\le\Lambda_H
                           &&(\varnothing\ne U\subseteq H),\\
      |d_{H-V}^1(U)-d_{H-V}^0(U)|
       &\le 2^{-|V|}\Lambda_H &&(U\subseteq H-V).
 \end{aligned}}                                                   \tag{2}
$$
这里 $|U|,|V|$ 数的是格子。实际可对任何固定 $\kappa>1$ 将全部的 $2$ 换为 $\kappa$。当 $\Lambda_{H_0}>0$，至少有一条保留格链从 $I$ 的外邻一直到 $B$ 的内邻。

确实选 $H$ 最大化 $\kappa^{-|H|}\Lambda_H$。对任何 $U\subseteq H$ 有
$$
      0\le\Lambda_{H-U}\le\kappa^{-|U|}\Lambda_H,\qquad
            d_H^1(U)-d_H^0(U)=\Lambda_H-\Lambda_{H-U}.
$$
第二式对 $H-V$ 再用一次即得 (2)。保留格若有一支不碰 $I$，该支与内盒及触及内盒的其它支只有通过固定角表的接触，故这支在 $\Lambda_H$ 中精确相消，可再钉住而不降 $\Lambda$。同理若全部保留格都不碰 $B$ 则 $\Lambda_H=0$。**需注意**接触内盒的不同支在原图中可经 $I$ 内部相互作用，不能由对数可加性推得所有保留格在外环内自身连通。准确的连通结论是所有支都触及 $I$，且至少一支同时触及 $B$。因而把 $I$ 加上才保证全体连通。

特别取 $\kappa=4$。任意两个不同保留格 $U,V$ 都有
$$
 \boxed{\qquad
     [d_H^1(U)-d_{H-V}^1(U)]-
      [d_H^0(U)-d_{H-V}^0(U)]\ge \tfrac12\Lambda_H .
       \qquad}                                                     \tag{3}
$$
故有一张从内侧到外侧的格链，每个单格的全正密度亏损在删盒图上比原图至少多 $3\Lambda_H/4$。钉上任意另一个保留格，就使这项差的绝对值降至 $\Lambda_H/4$ 以内，且可同时对所有其他格使用。格宽取 $C_\epsilon r/(\log\log r)^{1/3}$，$C_\epsilon$ 充分大，在 $\beta_\chi$ 及其余温度分别仍有 $\Lambda_H\gtrsim(\log r)^{5/2-\epsilon}$、$\Lambda_H\gtrsim(\log r)^{1-\epsilon}$。

## 只用给定外壁下的两项

在 $\beta_\chi$，对两只正离的保留格，若它们的距离至少为格宽的固定倍数，则
$$
     0\le\log
        \frac{p_H^i(U=+,V=+\mid B=+)}
             {p_H^i(U=+\mid B=+)p_H^i(V=+\mid B=+)}
                 \le C,\qquad i=0,1 .
$$
这是[正背景的混合压强](../../../ising-to-o-n/work/xy-cft/risk/background.md#移动一个端分别看另两组)及横向核随背景递减，随后在无背景图上用[柱曲率](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)。可先把所有硬钉改作正软场，撤去背景时包括 $B$ 和全部已钉格。设 $M_H^i(U,V;y)$ 为同一个对数交比在 $B=y$ 时的值。由 (3)，
$$
                M_H^1(U,V;y)-M_H^0(U,V;y)
                           \ge \tfrac12\Lambda_H-C .
$$
确实 $d_H^i(U)-d_{H-V}^i(U)=M_H^i(U,V;y)-M_H^i(U,V;+)$，代入 (3) 得 $M_H^1(U,V;y)-M_H^0(U,V;y)\ge\tfrac12\Lambda_H-C$。这里没有要求任意壁上的 $M$ 自身非负。

## 任选两道层，只用这两层的钉扎

若不要求所有格对共用同一张背景，还可大幅减小格子。固定两层 $S_1,S_2$，半径在 $[3r/2,7r/2]$、相距至少 $r/4$，各自将内盒同外壁分开。在每层取任一有限分割，分别有 $m_1,m_2$ 片。不用前文的三维网格，仍按同样方式计算各次 $\Lambda$。则可只在这两层内预钉若干片，使另有两片 $U\subset S_1,\ V\subset S_2$ 在留下的图 $H$ 上满足
$$
   \boxed{\quad
    [d_H^1(U)-d_{H-V}^1(U)]-[d_H^0(U)-d_{H-V}^0(U)]
                            \ge \Lambda_{H_0}/(m_1m_2).
           \quad}                                                  \tag{4}
$$
两层各自的顺序都能事先固定。事实上以 $A_{ij}$ 记前一层的前 $i$ 片、后一层的前 $j$ 片都钉为 $+$ 时的 $\Lambda$。只要 $i=m_1$ 或 $j=m_2$，已有完整钉层，故 $A_{ij}=0$。对
$$
                A_{ij}-A_{i+1,j}-A_{i,j+1}+A_{i+1,j+1}
$$
两向求和即得 $A_{00}=\Lambda_{H_0}$。取最大项，仍用 (2) 的准确差式即得 (4)。同理任意固定多道分隔层的逐向差可以相加到同一个总量，分母改成片数之积。

在 $\beta_\chi$，若两层各自分成 $O(k^2)$ 片、每片直径至多 $Cr/k$，则
$$
     M_H^1(U,V;y)-M_H^0(U,V;y)
                \ge c\, k^{-4}\Lambda_{H_0}-C' k^{-2\gamma},
                      \qquad \gamma>1/2 .
$$
最后一项用全正对数交比的压强上界及[小接线](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)；两片间有 $r$ 阶余量，分两次由小端到固定比例中间层的[串联](../../../ising-to-o-n/work/lee/series.md#串联与分片)即可。因而任取 $0<\epsilon<5/8$，可以使单片直径至多 $Cr/(\log r)^{5/8-\epsilon}$，仍要求同一张实际外壁下两图上的对数交比相差至少 $c_\epsilon(\log r)^{4\epsilon}$，且除两层局部钉扎和中央删盒外不改变原图。
