# 极小质量时全部类时开窗的局域准备

**研究推导，待复核。** 三维最近邻零场自由 XY。给定 $0<\rho<1/20$，先取
$$
            R m_{\rm ax}(b_R)\le R^{-3\rho},\qquad
           E_0>\sqrt{p_{0,x}^2+p_{0,y}^2}.
$$
给目标 $(E_0,p_{0,x},p_{0,y})$ 的任意开邻域 $O$，取任意 $k\ge2$ 枚单位荷，符号任定。中性时还可指定内部角共轭的任一奇偶。取[好尺度](rapidity.md) $S$，$n=S/R$ 在 $R^\rho$ 与 $R^{2\rho}$ 之间。不要求临界柱曲率。

**联合谱权。** 存在 $C$，对充分大 $R$ 可在时间零选一份上述类型的单项式 $U_R$，即确定位置的 $k$ 枚磁腿之积，必要时取指定的内部投影，使
$$
 \boxed{\begin{aligned}
       &\|P_O U_R\Omega\|\ge e^{-C n},\\
       &x_j=jD S,\quad D\in[1,C]\cap\mathbb N,\qquad
                          |y_j|\le C S n^2 .
 \end{aligned}}                                                     \tag{1}
$$
$P_O$ 以 $R H,R P_x,R P_y$ 为物理单位。可预先将 $D$ 的下界取为任意固定大常数。下文先把 $O$ 缩成包含目标、有界且与零能量隔开的盒。

## 运动学

取
$$
      \kappa_0=\sqrt{E_0^2-p_{0,x}^2}>|p_{0,y}|,\qquad
                 (E_0,p_{0,x})=\kappa_0(\cosh b_0,\sinh b_0).
$$
选各自非零的 $a_j^0$，$\sum|a_j^0|=\kappa_0,\ \sum a_j^0=p_{0,y}$。只需把 $(\kappa_0\pm p_{0,y})/2$ 的两个正数分成总计 $k$ 个正部，再给第二组负号。$a_j^0$ 的符号与内部荷号没有关联。令 $\mathbf a$ 在中心为 $\mathbf a^0$ 的一个小闭盒内独立变化，写 $\kappa=\sum|a_j|,\ p_*=\sum a_j$。还取 $0<a<1<b$ 贴近一，$s\in[a,b]$。

在物理能量和动量上记 $D_c(E,p)=E\cosh c-p_x\sinh c$。可取 $\delta,\eta>0$，有限个实快度 $c_1,\ldots,c_J$ 和 $b_0$ 的固定小复邻域 $N$，使在充分小原格能量截止下，
$$
      \left.
      \begin{aligned}
          &|p_y-s p_*|\le\delta,\qquad D_{c_j}\ge s\kappa-\delta
                                                     \quad(1\le j\le J),\\
          &(E,\mathbf p)\notin O
      \end{aligned}
      \right\}
       \ \Longrightarrow\quad
             \Re D_\zeta(E,p)\ge s(\kappa+3\eta)
                                         \qquad(\zeta\in N).        \tag{2}
$$
证明只用紧性。按[低能锥](cone.md)，在 $N$ 内有 $\Re D_\zeta\ge c E$，故只看有界能量。原中心参数下，若 $D_c\ge\kappa_0$ 对所有实 $c$ 成立，且 $p_y=p_{0,y}$，则 $D_{b_0}=\kappa_0$ 强迫 $\partial_c D_{b_0}=0$，即目标点本身。紧集上取有限多个约束并保留严格余量，最后缩小盒、实段和 $N$，得到 (2)。

## 由长距离的代价排除低处

在[多列读数 (1)](column.md)上，取 $u=s n$。以下各列的间距是 $DS$，$D$ 为足够大的整数。有限个指标 $\mathbf l$ 稍后用[权函数](ray.md)中的多项式展开来定。令 $K$ 为充分大的预定常数。由[逐列频率代价 (3)](column.md)，对一个充分大的固定整数 $L$，
$$
    \nu_{\mathbf l}\{H\le b_*,\ D_{c_j}(R H,R\mathbf P)<s\kappa-\delta\}
          \le C g(S)^k
                     \exp[-L n(\delta-s\epsilon)]\le C e^{-K n}.     \tag{3}
$$
先用 $\epsilon<\delta/(2b)$，再取 $L>2K/\delta$。同时由该页 (4)，$|R P_y-s p_*|>\delta$ 的权也至多 $C e^{-Kn}$。这里使用任意固定长的辅助传播，允许 $W$ 和 $D$ 的下界随 $K$ 增大。最终检验的时间距离仍为 $S$。

设反面情形，所有这些 $V_{\mathbf l}$ 在 $O$ 上的谱权均至多 $e^{-K n}$。假设只在给定 $u,\mathbf a,D$ 使用，后文再取一段共同参数。在 $L=1$ 的复快度图上，由 (2)、(3)，
$$
        |G_{\mathbf l,1}(\zeta)|
             \le C g(S)^{-k}
                  [e^{-s n(\kappa+3\eta)}+e^{-K n}]
                      +C e^{-cS}
             \le C e^{-(\kappa+2\eta)u}
                                  \quad(\zeta\in N).                \tag{4}
$$
这里先使 $K>b\max(\kappa+3\eta)+2$，$g(S)^{-k}$ 只是固定幂，$n\ge R^\rho$。在大盘上用有界性及三圆定理，以 $b_0$ 为心传到零，得到
$$
             \frac{\langle V_{\mathbf l},T^S V_{\mathbf l}\rangle}
                       {g(S)^k}
                          \le C e^{-(\kappa+\eta)u}.                 \tag{5}
$$
恢复高能项只损失 $O(e^{-cS})$。这是另一次大盘传播，所用半径可以在选 $D$ 和 $b_*$ 以前固定。若 $b_0=0$ 直接用 (4)。

## 短段强化不可能

取[共同频率求和 (1)](ray.md)及[分组几何](pairing.md#逐组取远距)，使用上述内部类型。展开 $\Phi$ 的多项式部分，所得正是有限多个
$$
               \frac{\langle V_{\mathbf l'},T^S V_{\mathbf l}\rangle}
                               {g(S)^k}
$$
的固定线性组合。内积用 Cauchy 控制。于整个 $1\le u\le D_1 n+1$，用[多列基线 (3)](column.md)的 $L=1,b=0$ 给这些组合 $C e^{-(\kappa-\epsilon_1)u}$ 上界，其中 $\epsilon_1$ 可任意小，$D_1$ 可任意大，均须预先固定。在 $an\le u\le bn$，如果同段的所有目标谱权均如反面假设，则 (5) 给 $C e^{-(\kappa+\eta)u}$。由[右半平面传播 (6)–(7)](ray.md#加强一段频率的衰减率)，取 $D_1$ 充分大、$\epsilon_1$ 充分小，可对每个固定 $u>1$ 推出
$$
                  \limsup_R |f_S(u)|
                    \le C(1+u)^B e^{-(\kappa+\delta_*)u}             \tag{6}
$$
其中 $\delta_*>0$，所有常数对 $\mathbf a$ 的闭盒及足够大的 $D$ 一致。各常数依次可取。先由 (2) 定 $\delta,\eta$ 及实段，再由半平面传播定 $D_1,\epsilon_1$，由 (3) 定 $K,L$ 和另一次基线的精度。最后选 $W$、全部快度盘与共同截止及 $D$ 的下界。多项式的次数从[好尺度 (2)](rapidity.md)的幂次即可事先固定，与 $W$ 无关。

若不存在 (1) 的任何常数，按逐增的常数选取一条反例列，使沿该列对于每个固定 $D$ 和每个固定 $C_2$，全部 $|y_j|\le C_2 S n^2$ 的所述原词在 $O$ 上的范数最终小于 $e^{-2K n}$。用于 $V_{\mathbf l}$ 时，尾部 $|h|>C_2 S n^2$ 的系数和至多 $C e^{-c\sqrt{C_2}n}$。固定 $C_2$ 充分大，由三角不等式同时得到所需的全部反面假设。于是 (6) 在每个固定且充分大的 $D$ 上成立。可以先沿[好尺度二点](rapidity.md)再取一次子列，再按[逐组极限 (3)](pairing.md#逐组取远距)令 $D\to\infty$。所得就是[共同频率下界](pairing.md)所排除的 (2)。矛盾证明 (1)。

论证只要求从每个固定开窗找到一包位置。没有让 $D$ 随格距无界，也没有假设磁场在原物理尺度上已有非退化极限。
