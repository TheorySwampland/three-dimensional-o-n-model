# 允许有序背景的两场分散路径

研究推导，待复核。三维三、四分量，取[两块作用](cut.md)，$\gamma\ge\kappa>0$ 在正紧区间，$u,h\ge0$ 在固定紧区间。记 $a_i=|P_i|^2$。另加齐次活动场 $tX$，$0<t\le1/2$。在边长 $L$ 的偶周期记
$$
 M=E_t X_0,\qquad D=(E_t-E_0)a_0,\qquad
             b^2=E_0\left|L^{-3}\sum_i P_i\right|^2 .
$$
$E_0$ 仅撤去活动场。对任意整数 $k\ge2$，令
$$
 W=\begin{cases}
       (D+e^{-ck})\log(2k),& N=3,\\
       D,& N=4 .
     \end{cases}
$$
则有
$$
       \boxed{\qquad
           (M^2-b^2)_+\le C/L+C W^{1/4} M^{1/2}.
                    \qquad}                                        \tag{1}
$$
这里 $b$ 允许有固定正底。右边也给出正场磁化和零场全局均值模的差。各常数只用上述紧范围。

## 起点和每个终点

记 $F(x),G(x)$ 为 $E_t,E_0$ 下 $P_0\cdot P_x$ 的均值。波浪号表示去掉 $x$ 处的半径，$U(x)=\widetilde G(x)/\widetilde F(x)$。两场表有序，较强表能与较弱表耦合使每处改动概率至多 $C D$，由[有序最大耦合](../enhancement/band.md)。定表后圆周余弦差的均值随半径及非负场非降。这些比较与[真两场 Gram 式](../stream/modulus.md#两场比较在另一轴有场时的用法)均允许这里的两种单点项。故
$$
 \begin{aligned}
   0&\le U\le1,\qquad M^2\le F\le\widetilde F\le C F,\\
   0&\le F(x)-G(x)\le
              \widetilde F(x)(1-U(x))+C D .
 \end{aligned}                                                       \tag{2}
$$
末式在耦合下把较强表的去半径读数减去较弱者，乘回至多一的半径，另付 $x$ 处改动费。

对近邻 $e$，有
$$
                1-U(e)\le C D^{1/3}.                               \tag{3}
$$
事实上 $T=P_0\cdot P_e$ 满足 $|(E_t-E_0)[(1-a_0)T]|\le C D$，这是[四分量 (2)](../enhancement/cross.md#只保留端点的权)或[三分量 (2)](../loading/minimum.md#两场之间的局部差)及其边缘比较。改用较强表的 $1-a_0$ 乘两条件读数之差，耦合的改动费仍至多 $C D$。由差非负，在 $1-a_0\ge\epsilon$ 花费 $C D/\epsilon$，另侧概率至多 $C\sqrt\epsilon$。取 $\epsilon=D^{2/3}$ 得 $F(e)-G(e)\le C D^{1/3}$。为了直接保留去半径读数，可在同一估计内同时截掉 $r_e=\sqrt{a_e}$ 近零。更准确地说，记 $\Delta\ge0$ 为两表上去半径条件读数之差，则
$$
              E[(1-a_0)r_e\Delta]\le C D,\qquad
              \Pr\{(1-a_0)r_e<\epsilon\}\le C\sqrt\epsilon.
$$
后式由两点的边缘密度相对乘积 Beta 律有界，及 $E_{\rm prior}r_e^{-1/2}<\infty$。前式只多出恢复 $r_e$ 的改动。这样 $\widetilde F(e)-\widetilde G(e)\le C D^{1/3}$，又 $G(e)\ge c$，得 (3)。零差时送截断至零。

## 终点按盒子平均

对 $2\le R\le L/20$，照[分散路径](../enhancement/flow.md#一束分散的路径)从 $e_1$ 出发，终点步数在 $[R,2R]$ 内均匀。记终点为 $Z$，路径平均用 $\mathbf E$，经过 $x\to x+e_j$ 的概率为 $\tau_j(x)$。终点概率至多 $C/R^3$，$\tau(x)=\sum_j\tau_j(x)\le C/(1+|x|)^2$。非零模的反射高斯支配和 Parseval 给
$$
  \sum_{|x|_\infty\le l}G(x)\le C(l^2+b^2 l^3)
                              \quad(1\le l\le L/2).
$$
对 $l$ 接近 $L/2$ 也可直接用全图行和 $L^3 b^2$。按[两场的壳求和](../stream/modulus.md#不需要点值红外界)保留常数项，得
$$
           \sum_{x,y}\tau(x)\tau(y)G(x-y)\le C(R+b^2R^2).
$$
对每一格方向合用一条真边的向量，三、四分量分别用[较小余量 (1)](../loading/minimum.md#结论)与[四分量 (1)](../enhancement/cross.md#结论)。按引文的 $U$ 望远镜，对任意此类路径，
$$
           \mathbf E[1-U(Z)]
             \le C D^{1/3}+C W^{1/2} M^{-2}\sqrt{R+b^2R^2}.          \tag{4}
$$
确实每个向量系数为 $\tau_j(x)/[\widetilde F(x)\widetilde F(x+e_j)]$，内积上盖中两枚 $F$ 约去，余二枚各付 $M^{-2}$，再对近边向量取 Cauchy。

为保持 $b^2$ 本身的系数为一，另用两盒差作终点。取 $R$ 大于绝对常数。记 $B$ 为 $x=e_1+z$ 且 $z$ 各分量在 $[R/2,3R/5]$ 的格点。由各层的均匀分布，该盒上原终点概率有下界 $c/R^3$。将两个边长 $\lfloor R/100\rfloor$ 的盒相移至所有差都在 $B$，取独立均匀两点的差为终点，记新均值为 $\mathbf E'$。新终点概率至多为旧概率的固定倍，故仍有 (4)，而用两盒非零频率 Cauchy 立即得
$$
              \mathbf E' G(Z)\le b^2+C/R .                          \tag{5}
$$

## 选择距离

若 $b\ge M$ 无需估计。否则在 (2) 第二行使用 $\widetilde F\le C F$，得到
$$
          G(x)\ge M^2[1-C(1-U(x))]-C D .
$$
确实括号非负时可将 $F$ 换成 $M^2$，否则用 $G\ge0$。合 (4)、(5) 得
$$
   M^2-b^2\le C[1/R+ D+M^2 D^{1/3}
                                + W^{1/2}(\sqrt R+M R)] .            \tag{6}
$$
若 $W\ge M^6$，(1) 直接成立。否则令 $R$ 与 $W^{-1/4}M^{-1/2}$ 同阶，在 $L/20$ 截止。未截断的值至少为 $M^{-2}$，故 (6) 最后一项至多 $C W^{1/4}M^{1/2}$，其余项也有同一上界加 $C/L$。$R$ 太小可直接增大常数，$W=0$ 时取最大允许距离。得 (1)。
