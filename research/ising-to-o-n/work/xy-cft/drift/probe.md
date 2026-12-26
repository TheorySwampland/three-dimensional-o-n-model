# 同一点时间标记下多层余图探针的同时抑制

**研究推导，待复核。** 采用[单臂占据](occupation.md)的三维最近邻自由 XY、$\beta_\chi$ 与联合纪录集 $\mathcal E$，$A_s,B_s,\Theta_s$ 取自[真实荷比 (1)](../virial/ratio.md)。特别，$\Theta_s\asymp a_s/b_s$ 在 $s=2^j,\ j\in\mathcal E$ 时成立，且在任意两枚纪录之间
$$
           \Theta_s/\Theta_t\lesssim(s/t)^\eta\quad (s\le t)
$$
有固定 $\eta>0$，见[联合纪录 (1)](../virial/slope.md)。

取任意有限自由图、逐边任意削弱，$q\in[0,1]^V$ 为初始平方振幅，磁点和边端均乘相应半径。$\mu_{ff}^q$ 为非负有限端窗 $f$ 的普通桥，按复二点作总质量。保留全部绝对时间表 $T$。$G^{q-T}$ 是读完整条桥后的二点，外腿也带半径。以下估计也适用于全格自由极限及有限处预先改边。

## 结论

任取 $0<c_0<1<C_0$ 和 $\delta>0$。所有半径
$$
        d_1<r_1<d_2<r_2<\cdots<d_k<r_k<R
$$
均为联合纪录，相邻倍率至少为充分大的固定 $L$，只需依赖上面的常数及模型。取点 $x$，假设
$$
 \begin{aligned}
    |a-x|_\infty&\ge c_0R &&(a\in\operatorname{supp} f),\\
    c_0d_i\le |w_i-x|_\infty&\le C_0d_i,\qquad
    c_0r_i\le |y_i-x|_\infty\le C_0r_i &&(1\le i\le k).
 \end{aligned}
$$
则
$$
 \boxed{\quad
    \int T_x\prod_{i=1}^k
          \mathbf1_{\{G^{q-T}(w_i,y_i)\ge\delta a_{r_i}\}}\,
                  d\mu^q_{ff}
       \le C_\delta^{1+k}\,\|f\|_1^2 a_R b_R
                        \prod_{i=1}^k\frac{\Theta_{d_i}}{\Theta_{r_i}} .
       \quad}                                                        \tag{1}
$$
$C_\delta$ 可依赖 $c_0,C_0$，不依赖 $k$ 或在门槛以上的 $L$。特别，增大 $L$ 可给任意预定的每层指数衰减。位置可按任意预定概率表共同平均。

## 负腿分级

先在全格真空求上界。用 $C(P)$ 表单位半径整数荷矩，$-2f$ 表插入 $\bar Z_f^2$。有
$$
 C\left(2x+\sum_i(w_i-y_i)-2f\right)
    \le C^{1+k}\,\|f\|_1^2 a_R b_R
                       \prod_i\frac{a_{r_i}\Theta_{d_i}}{\Theta_{r_i}} .
                                                                    \tag{2}
$$
设 $\|f\|_1=1$，取 $y_*=x+R e_1$，记 $f_*=\delta_{y_*}+f$，$r_{k+1}=R$。置
$$
       \beta_j=2^{k+1-j},\qquad
       t_j=\frac{\beta_j\Theta_{r_j}}{a_{r_j}\Theta_R},\qquad
       \omega=\sum_{j=1}^k t_j\delta_{y_j}+\frac{f_*}{a_R}.
$$
赋号 $k+1$ 表示 $f_*$，权重正好 $t_{k+1}=1/a_R$。对负标签 $u,v$ 分别在第 $j,l$ 层，$j\le l$，有
$$
 \begin{aligned}
 C(2x-u-v)&\lesssim a_{r_j} a_{r_l}/\Theta_{r_j},\\
 C(x+w_i-u-v)&\lesssim a_{r_j} a_{r_l}
                \begin{cases}
                   1,& j<i,\\
                   \Theta_{d_i}/\Theta_{r_j},&j\ge i .
                \end{cases}
 \end{aligned}                                                      \tag{3}
$$
第一式及涉及 $w_i$ 替代 $x$ 的同点版本由[单远端上界 (1)](../../embedding/association/residence-power.md#结论)及 $B_s\lesssim(s'/s)B_{s'}$、$a_s\lesssim(s'/s)a_{s'}$ 于 $s\ge s'$ 得出，此处同点替代只在 $j\ge i$ 使用。第二式的 $j<i$ 情形用普通 Wick，因为任一 $w_i$ 与第 $j$ 层的距离至少为 $c d_i$，且它与任一其它负层也按较大半径分离。

当 $j\ge i$ 时，应用[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)。取其尺度为 $d_i$ 的充分大固定倍数，所有固定倍率处的合格性仍成立。若 $j\le k$ 就用 $y_j$ 作锚点。两枚正点附近每个普通二点均可比于 $a_{r_j}$，无限臂的一访至多 $C b_{r_j}$，后者由[合格壳 (3)](../../embedding/association/residence-power.md#结论)。故一访与二点之比至多 $C/\Theta_{r_j}$，相对 $1/\Theta_{d_i}$ 可随 $L$ 增大统一取小。由裂腿单段得
$$
      C(x+w_i-u-v)\lesssim\Theta_{d_i}
                     [C(2x-u-v)+C(2w_i-u-v)] .
$$
若 $j=l=k+1$，用[单锚点三角 (3)](../pole/split.md#裂腿三角和短段)，
$$
 G_{xy_*} C(x+w_i-u-v)\le
     G_{xu} C(x+w_i-y_*-v)+G_{xv} C(x+w_i-u-y_*).
$$
于是换入 $y_*$ 作锚点，其余实际远端不要求轴值可比。(3) 得证。

令 $u_j=\beta_j\Theta_{r_j}/\Theta_R$。取 $L$ 充分大，$\sum u_j\lesssim 1$，且 $\sum_{j<i}u_j\lesssim\beta_i\Theta_{d_i}/\Theta_R$。由 (3)，
$$
 \begin{aligned}
   C(x-\omega)&\gtrsim1,\\
   C(2x-\omega^2)&\lesssim 2^k/\Theta_R,\\
   C(x+w_i-\omega^2)&\lesssim \beta_i\Theta_{d_i}/\Theta_R .
 \end{aligned}
$$
首式用人工锚点。其余两式在 $j\le l$ 的和中先对 $l$ 求 $\sum_{l\ge j}u_l\lesssim1$。对剩下的 $j$，同点只须求 $\sum \beta_j$；末式中 $j<i$ 求 $u_j$，$j\ge i$ 求 $\beta_j$。正是源权中的几何因子保证不必每次付 $k$。

以 $c(S)=C(\sum_{p\in S}p-\omega^{|S|})/|S|!$ 表有标号正荷的系数。由[同号稳定性](../virial/forest.md#对每条树边使用一次同号比较)，每次添加 $w_i$ 时，用已在表内的一枚 $x$ 给
$c(S+w_i)/c(S)\le c(x,w_i)/c(x)$。所以
$$
      c(x,x,w_1,\ldots,w_k)
                \le \frac{C^{1+k}}{\Theta_R}
                                  \prod_i\frac{\beta_i\Theta_{d_i}}{\Theta_R}.
$$
保留每枚 $y_i$ 一次及 $f$ 两次。左端因此至少为 (2) 左侧乘 $(2a_R^2)^{-1}\prod_i t_i$，多项式展开抵消了阶乘。代入 $t_i$，用 $a_R/\Theta_R\asymp b_R$ 即得 (2)。

## 余图上同向保留所有偶极

取任意平方振幅 $p\le1$，边从初图再乘端点半径，外腿也乘实际半径。记 $F(P)$ 为此图荷矩，
$P_i=w_i-y_i,\ W_i=F(P_i)$。若每个 $W_i\ge\delta a_{r_i}$，则
$$
          F\left(\sum_i P_i\right)\ge 2^{-k}\prod_i W_i .           \tag{4}
$$
这里显式的负标签比本层的正标签离 $x$ 远。因而必须分别处理反转最后一层前后的跨层匹配。

对每个子表 $I$ 证明，对每个 $i\in I$ 增加这一枚时有
$$
         F(P_I)\ge F(P_{I\setminus i}) W_i/2,\qquad
                   P_I=\sum_{j\in I}P_j .                          \tag{5}
$$
为此先估计任意定向下的一个长度至少二的有向圈 $\mathcal C$。写各层指定正负腿为 $x_j',y_j'$，其中一枚为 $w_j$，一枚为 $y_j$。则
$$
       \prod_{j\to l\in\mathcal C} F(x_j'-y_l')
       \le (C_\delta)^{|\mathcal C|}
               L^{-\frac12\sum_{j\to l}|j-l|}
                      \prod_{j\in\mathcal C} W_j .                 \tag{6}
$$

确实，每条跨层边的二点由半径较大的那个端点的 $a$ 支付，常数由 Ginibre 和位置单调性给出。在第 $j$ 层令 $n_j$ 为两个邻点中层号较低的数目，二环按两次计。若 $n_j=0,1,2$，分别至多付常数乘 $1,\ a_{d_j},\ a_{d_j}a_{r_j}$。因此除掉 $\prod W_j$ 后，除常数的圈长次幂外，只剩
$$
          \frac{\prod_{n_j\ge1}a_{d_j}}{\prod_{n_i\le1}a_{r_i}} .
$$
在任意层号截止处，下方已出现的分母项数减分子项数恰为跨过该处的圈边数的一半。实际上差为 $\sum_{j\text{ 在下方}}(1-n_j)$，每条完全在下方的边减一次。这说明分母项都能配到严格更高的分子项，按从低到高逐一匹配即可；首层及末层之间的每道截面至少有两根跨边。所配层号差之和为 $\sum_{j\to l}|j-l|/2$。每对 $i<j$ 的比值由[滑动红外](../../infrared/scale.md)至多 $C r_i/d_j\le C L^{-(j-i)}$，得到 (6)。

在 (5) 按表长归纳。为估计 $F(P_{I\setminus i}-P_i)$，将 $i$ 层反向，用[差方向开迹交换](../../large-charge/dipole.md#输入和交换)依次从第 $i$ 枚正腿抽出一个普通匹配；若匹配到另一层的负腿，下次就从那一层的正腿抽，直至回到第 $i$ 层的负腿。只保留这一圈，余表不再展开。于是首项至多为 $F(P_{I\setminus i})W_i$。对每个较长的圈，先用归纳假设得
$$
        \frac{F(P_{I\setminus\mathcal C})}{F(P_{I\setminus i})}
                     \le \prod_{j\in\mathcal C\setminus i}\frac2{W_j}.
$$
再用 (6)。除首项上界以后，全部较长圈的费用之和至多为
$$
           \sum_{n\ge2}
             \left(2C_\delta\sum_{j\in\mathbb Z\setminus\{0\}}
                           L^{-|j|/2}\right)^n .
$$
取 $L$ 充分大使此和小于 $1/2$。由 Ginibre
$F(P_I)+F(P_{I\setminus i}-P_i)\ge 2 W_i F(P_{I\setminus i})$
得 (5)。重复得 (4)。以上每一匹配消去一正一负，若有重合的中性标签仍保留外腿振幅，零振幅可按连续性处理。

## 读完标记桥

对 $p=q-T$，在 (1) 左侧的事件上由 (4)
$$
      C_{q-T}\left(\sum_i(w_i-y_i)\right)
                   \ge (\delta/2)^k\prod_i a_{r_i}.
$$
按[时间切口](triangle.md#两处时间切口)在 $x$ 处切开原桥，反转前段；在余图读取所加荷表，得
$$
  \int T_x C_{q-T}\left(\sum_i(w_i-y_i)\right) d\mu^q_{ff}
       \le C_q\left(2x+\sum_i(w_i-y_i)-2f\right).
$$
确实左侧只要求两枚 $x$ 腿按指定配对分别接到两个磁端，其余标签配对放开。有限图上按 Ginibre 将右侧放大至全格真空，再用 (2) 并除回，即得 (1)。全格固定有限步列与实际时间的余图只作有限改动。可先将左侧写成带非负磁矩的积分，按固定步列取自由极限，再用 Fatou。
