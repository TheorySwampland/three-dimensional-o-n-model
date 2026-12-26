# 真盒信息由一次磁窗和稀有的外壁读取支付

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)与[标准柱曲率一致有界 H](../../os/vector/twist.md)。写
$$
        q=2\Delta,\qquad e=D_2-\Delta,\qquad
                   1<q<D_2<2e<2 .
$$
这里用[严格端点](../endpoint/coincidence.md)。在[给定三字母的替换](../replica/entropy.md)中，校正字母还读取了内壁真角。下面改用**只读单个磁窗**的实验，并对整盒的任意报告成立。两种比较都是对外部终端的信息，不给出观测值之间的逐样本模拟。

## 试验

记 $A$ 为 $Q_s$ 内全部真角，$Z$ 为 $\partial Q_R$ 上的全部真角，$N=R/s$。取固定 $0<\lambda<1$ 和 $\sigma>0$，设
$$
                    N\ge R^\sigma,\qquad
                    l=\lfloor s N^\lambda\rfloor .
$$
允许 $s=1$。所有结论都在 $R$ 足够大时成立。终端 $T$ 和已有资料 $D$ 的联合生成只读 $Z$ 和外面的自旋，可用私有随机数。$a_l^2$ 是零场全格在轴距 $l$ 处的点积二点。

在 $Q_l\setminus Q_{\lfloor l/4\rfloor}$ 内选一只边长 $\lfloor l/8\rfloor$ 的格盒 $J$，中心取最接近 $le_1/2$ 的允许位置。只读一个磁窗
$$
      V_j=\frac1{|J|a_l}\sum_{x\in J}s_x^j,\qquad j=1,2 .
$$
取固定充分小的 $t>0$。令 $U$ 先在两个坐标中等概率选 $j$，再给一个条件均值为 $\frac12\sin(tV_j)$ 的符号，公开 $j$ 和符号。也可直接给 $V$ 加标准双色高斯噪声。选择和噪声均与其它随机数独立。

任给 $0<\epsilon<\min(\lambda q,2(1-\lambda)e)$ 及 $K>0$，有
$$
 \boxed{\begin{aligned}
    I(A:T\mid D)&\le p\,I(U:T\mid D)
                       +w\,I(Z:T\mid D)+C_K N^{-K},\\
             p&=N^{-\lambda q+\epsilon},\qquad
             w=N^{-2(1-\lambda)e+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $\sigma,\lambda,\epsilon,t$，与终端和历史无关。左边也可换成给出 $D$ 后只用 $A$ 的任意私有报告。

两项主项就是以下一次观测的条件互信息。按独立于任何样本的公开选择，以概率 $p$ 读 $U$，以概率 $w$ 读 $Z$，否则只给空字母。特别地，取
$$
       0<\lambda<\frac{D_2-2\Delta}{2(D_2-\Delta)}
$$
并取足够小的 $\epsilon$，则 $w$ 的衰减指数严格超过 $D_2$，还可任意接近 $2e$。

## 外壁的一阶响应

令 $C$ 为 $Q_l$ 的真角。记 $k_z$ 为 $C$ 在 $Z=z$ 下相对真边缘的条件密度。使用[整表首荷的 Hellinger 估计 (4)](../replica/entropy.md#先保留完整首荷再对字母取条件)及[逐外模板的主积](../replica/block.md#逐外表控制首荷主积)。存在二维实函数 $g(z)$，$|g|\le1$，使
$$
  r_z=1+2 h_l\cdot g(z),\qquad
  \left\|\int(\sqrt{k_z}-\sqrt{r_z})^2\,d\mu_C\right\|_{L^v(\mu_Z)}
              \le N^{-2(1-\lambda)e+o(1)}
                         \qquad(1\le v<\infty).                    \tag{2}
$$
这是该估计中取字母以前的一步，只用 $R/l$ 至少为 $R$ 的固定正幂。$h_l$ 是将 $Z$ 接成一个自由方向后，负一荷向真内表边缘所给的复密度，以实虚两坐标表示。共轭的符号计入 $g$。尤其
$$
 E[h_l\mid A]=h_s,\quad Eh_s=0,\qquad
       \|h_s\|_\infty\le N^{-\Delta+o(1)},\qquad
       \|h_l\|_\infty\le N^{-(1-\lambda)\Delta+o(1)}.                \tag{3}
$$
这里在较大盒取一次主积再投到小盒，避免在两只盒选取不同的外端向量。式中 $o(1)$ 来自[两种谐波的原格单位](../channel/mesoscopic.md#接线的二次谐波)及正规变化，$s$ 有界时也成立。

称 (2) 的内积分至多
$\epsilon_0^2=N^{-2(1-\lambda)e+\epsilon/2}$
的 $z$ 为好。对任何固定 $K'$，坏输入概率 $O_{K'}(N^{-K'})$，只需将 $v$ 取足够大。把两个条件律都投到 $A$，平方 Hellinger 距离不增，第二份在 $A$ 上的密度是 $1+2 h_s\cdot g(z)$。于是[平方响应比较](compare.md#条件)的 $b=2h_s$，$B=4E[h_s h_s^\mathsf T]$。

## 一只小窗就能支付主项

给 $U$ 的回答 $(j,\zeta)$ 赋向量 $u=\zeta e_j$。在密度 $r_z$ 下，
$$
      E_{r_z}u=M g(z),\qquad
       M=\tfrac12 E\big[(\sin(tV_j))_{j=1,2}\,h_l^\mathsf T\big],
        \qquad
       \|M^{-1}\|_{\rm op}\le C_t a_l/a_R .
$$
最后一式为[正常磁窗 (5)](../replica/block.md#一枚正常的磁窗)。因 $u$ 的模为一，在好输入上按真核取条件均值只差 $2\epsilon_0$，由 (2) 和 Cauchy。故[比较式 (2)](compare.md#条件)可取 $m=0$ 及
$$
    \|B^{1/2} M^{-1}\|_{\rm op}
        \le N^{-\lambda\Delta+o(1)},\qquad
                    \epsilon_1\le 2\epsilon_0 N^{-\lambda\Delta+o(1)} .
$$
对 (3) 的小端取固定的 $\delta=1/16$ 即够。坏输入上由有限边强，给定 $Z$ 后 $A$ 相对独立 Haar 的密度至多 $e^{C s^3}$，故坏输入通道容量至多 $Cs^3$。因为 $s\le R\le N^{1/\sigma}$，[坏集代价 (5)](compare.md#任意输入先验和坏集)小于任一预定负幂。这就证明 (1)。

给定 $V$ 加标准高斯的报告 $Y$ 后，也可先选 $j$，按均值
$e^{t^2/2}\sin(tY_j)/2$ 抽符号。取 $t$ 足够小该模不超过一，对高斯积分恰给 $U$。故 (1) 对高斯读法亦成立。更一般地，若只给 $cV$ 加标准高斯，$0<c\le1$，可用 $u_j=\sin(t Y_j)/\sqrt2$。对噪声积分后，矩阵改用 $tc$ 及一个固定因子，仍有 $\|M^{-1}\|\le C c^{-1}a_l/a_R$，因上述正弦估计的主项线性、余项三次。在 $p/c^2\le1$ 时，(1) 只须将 $p$ 换成 $p/c^2$，$w$ 不变。

## 主项的精确概率

对四种输出使用的三角函数通道还能双向比较。令
$$
 b_A=2h_s,\qquad b_U=2E[h_l\mid U],\qquad
      v_F^2=\tfrac12 E|b_F|^2\quad(F=A,U),\qquad
      p_*=\frac{v_A^2}{v_U^2}.
$$
给定任意小的固定 $\epsilon>0$，存在 $\xi>0$ 使
$$
 \boxed{\begin{aligned}
    p_*&=N^{-\lambda q+o(1)},\\
    |I(A:T\mid D)-p_*I(U:T\mid D)|
      &\le N^{-\xi}p_* I(U:T\mid D)
            +N^{-2(1-\lambda)e+\epsilon} I(Z:T\mid D)+C_K N^{-K}.
 \end{aligned}}                                                     \tag{4}
$$
$p_*$ 只用无外部历史时的两份边缘表，各只接一次外壁。换成内盒任一固定私有报告时可对 $b_A$ 作相应条件平均，若保持内部直角转动对称且新的 $v_A$ 仍与原有量同阶，则按新系数仍有 (4)。

确实，两个二阶矩阵 $E b_F b_F^\mathsf T$ 都与直角转动交换，故均为 $v_F^2 I$。对 $U$，因每个回答的概率是 $1/4$，有
$b_U(j,\zeta)=\zeta E[h_l\sin(tV_j)]$。由 $M$ 的最小奇异值下界得 $v_U\gtrsim a_R/a_l$。对 $A$ 取 $Q_s$ 上的归一一次磁窗 $F_s=\sum_{x\in Q_s}z_x/(a_s|Q_s|)$，$z_x$ 为复自旋。$E|F_s|^2\le C$。按接线定义与全正边界的一荷下界，
$$
               |E[F_s h_s]|\ge c a_R/a_s ,
$$
此式将 $h_s$ 写回复密度。下界还可把全正外壁先移到以各点为心的两倍半径，再给定 $Z$ 由极值比较取得。故 $v_A\gtrsim a_R/a_s$。相应上界由 (3) 只损 $N^{o(1)}$，证得第一行。

在 (2) 中取好输入阈值 $\epsilon_0^2=N^{-2(1-\lambda)e+\epsilon/4}$。投到 $A,U$ 后，两个近似密度都是 $1+b_F\cdot g$。取固定 $0<\alpha<(1-\lambda)\Delta$，由 (3) 可以在[双向式 (7)](compare.md#两侧近似)中取 $\delta=N^{-\alpha}$。写 $I_F=I(F:T\mid D)$，$J_0=E|E[g\mid T,D]-E[g\mid D]|^2/2$。同时有
$$
      |\sqrt{I_F}-v_F\sqrt{J_0}|
       \le C N^{-\alpha} v_F\sqrt{J_0}
                    +C\epsilon_0\sqrt{I_Z}+O_K(N^{-K}).
$$
由于 $p_*<1$，由 $U$ 一式解出 $v_U\sqrt{J_0}$ 再代入 $A$ 一式，得到
$$
   |\sqrt{I_A}-\sqrt{p_* I_U}|
       \le C N^{-\alpha}\sqrt{p_* I_U}
                    + C\epsilon_0\sqrt{I_Z}+O_K(N^{-K}).
$$
乘两平方根之和，再以 $N^{-\min(\alpha,\epsilon/4)}$ 拆交叉项，缩小 $\xi$ 即得 (4)。

## 同时更换

对一组互相分离的格盒，要求每只 $Q_R$ 在其它同级 $Q_R$ 外，终端及初始历史只用所有盒外的资料。将每份内报告依次换成 (1) 的公开随机选择，并用独立的私有噪声。按互信息链式法则，更换一份时可将全部其它现有报告作为 $D$ 的一部分。因而整组新报告对终端的信息至少为原信息减去盒数乘 $C_K N^{-K}$，此处取相同参数。

(4) 给出的双向关系仍要计入 $I_Z$。而且即使外壁读取的总概率很小，磁窗的总量仍可能随格距增加。在缓冲区中另给资料会改变 (2) 的核。仅由此还没有将[高剂量屏蔽](../fractal/screen.md)换成固定剂量的屏蔽。
