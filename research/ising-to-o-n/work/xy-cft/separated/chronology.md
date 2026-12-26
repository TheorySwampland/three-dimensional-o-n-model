# 双副本开迹两处访问的实际次序

**研究推导，待复核。** 沿用[双副本删圈](erasure.md)的初始零背景、单位振幅、开迹测度 $M_{ab}$。把 $\alpha$ 开迹上的每次配对按其 Dirichlet 份额延长为一个时间区间，位置仍是该配对所在顶点。沿开迹从 $a$ 走到 $b$ 顺序排列各区间，得阶梯路径 $Y_t$。只在这些区间上积分，故在顶点 $i$ 的总时间为 $T_i$。记
$$
       I_{ab}(i,j)=\int dM_{ab}
                    \int_{s<t}\mathbf1_{\{Y_s=i,Y_t=j\}}\,ds\,dt .
$$

## 两个次序的差

任意有限图，记 $C(P)$ 为归一化角荷矩，则
$$
 \boxed{\quad
      4[I_{ab}(i,j)-I_{ab}(j,i)]
       =G_{ij}\left[C(a+j-b-i)-C(a+i-b-j)\right].
       \quad}                                                       \tag{1}
$$
若 $i=j$，两侧均为零。否则在 $i,j$ 各放一对正负标签，使两标记均在开迹上且 $i$ 在前，所计质量为 $I_{ab}(i,j)$。理由是给定各点原有的 $d$ 次配对，每个插入位使权重再除以 $d+1$，正是该处相应份额的期望。两点时间独立，次序只由开迹决定。

按[中段反向计数](../../large-charge/pairedmoment.md#三种四腿配对)，反向从 $i$ 到 $j$ 的 $\alpha$ 段。输出物理源为 $a+j-b-i,j-i$，开迹标签是点 $a$、两枚 $j$ 对点 $b$、两枚 $i$。如果 $a$ 的标签接到一枚 $i$，必恰有一条 $j\to i$。反向这条并接回标记，恰恢复原次序。一共各有两种标签分派，故此类为 $4I_{ab}(i,j)$。其余情形 $a$ 接 $b$，两条 $j\to i$。同时反向后两条，得到交换 $i,j$ 后的同一类。相减便得 (1)。原端点与标记同址时仍按标签区分，允许零步段。

## 有序两标的极限

取[无接触的四点 Wick 子列](stability.md#三维无接触的-wick-子列)及同一有界域 $D_*$。格点集合记作 $D$，定标二点算子为 $\mathcal G$。测试 $f,g,U,V$ 为有界连续实函数，格点读数记作 $f_a=f(a/R)$ 等。则
$$
 \boxed{\quad
   \frac1{R^3 X_R^3}
     \sum_{a,b,i,j\in D} f_a g_b U_i V_j I_{ab}(i,j)
           \longrightarrow
       \tfrac14\langle f,\mathcal G U\mathcal G V\mathcal G g\rangle .
       \quad}                                                       \tag{2}
$$
右端 $U,V$ 作乘算子。这个公式确定两枚时间标记的相对次序，无法只用总占据的 Laplace 变换分出左右两项。

先取端点上的正测度
$$
           \mu_R=\frac1{R^3 X_R}\sum_{a,b\in D} M_{ab},\qquad
                          S=\frac1{X_R}\sum_{i\in D}T_i.
$$
以下说明 $S^2$ 一致可积。置 $r=\lceil\delta R\rceil$，
$$
         Z_\delta=X_R^{-2}
             \sum_{i,j\in D:\,|i-j|_\infty\le r}T_iT_j .
$$
由 $T_i\le\mathbf1_{\{i\in\gamma\}}$ 和[双访](../../ising-i/trace.md#双访)，
$$
      \int Z_\delta\,d\mu_R\le C X_r/X_R .
$$
确实先对 $a,b$ 求和，每个端点付 $C X_R$，再对 $j$ 付 $X_r$。取 $\delta$ 覆盖全域则得二阶矩有界，令 $R\to\infty$ 再令 $\delta\downarrow0$ 则得近对可忽略。

在 $Z_\delta\le S^2/6$ 上，$S^3$ 中三位置两两距离均大于 $r$ 的部分至少占一半，因每一近对的贡献为 $S Z_\delta$。对每一实际次序 $i,j,k$，在三点插入标记，反向 $i\to j$ 及 $k\to b$ 的 $\alpha$ 段，两份物理源成为
$$
                  a-i+j-k,\qquad b-i+j-k.
$$
按编号可恢复，固定这三个点的有序份额至多为两个角荷矩的乘积。由复 Wick 和[坐标压缩](../../infrared/scale.md)，对 $a$ 求和的第一份矩至多 $C_\delta X_R^2/R^3$，对 $b$ 求和同样。三个位置至多 $C R^9$ 种，故
$$
       \int S^3 \mathbf1_{\{Z_\delta\le S^2/6\}}\,d\mu_R
                                                         \le C_\delta.
$$
这在自由盒极限下仍成立，因为上界可全用整格二点。因此
$$
       \limsup_R\int S^2\mathbf1_{\{S>A\}}\,d\mu_R
       \le C\limsup_R X_r/X_R+C_\delta/A .
$$
依次令 $A\to\infty$、$\delta\downarrow0$ 即得所需结论。

对任意非负 $U$，用[衰减核极限](stability.md#三维无接触的-wick-子列)测试 $f,g$，指数中的总时间为 $S_U=X_R^{-1}\sum U_i T_i$。在 $\lambda=0$ 比较
$\lambda^{-2}(1-e^{-\lambda S_U})^2$ 的积分，由一致可积可先取格距极限再令 $\lambda\downarrow0$。极限预解式为
$(I+\lambda\mathcal G U/2)^{-1}\mathcal G$，故
$$
   \frac1{R^3 X_R}\sum_{a,b\in D}f_a g_b\int S_U^2\,dM_{ab}
          \longrightarrow
             \tfrac12\langle f,\mathcal G U\mathcal G U\mathcal G g\rangle .
$$
极化后得到 (2) 两个次序的和。

再取两个次序的差。近对 $|i-j|_\infty\le r$ 在左边用 $Z_\delta$ 处理。其余位置在 (1) 的右边先把两个四点都换为 Wick 和，误差趋零。事实上 $G_{ij}\le C_\delta X_R/R^3$，而四点缺损逐项非负，由固定光滑上盖和四阶收敛，其总和为 $o(R^6 X_R^2)$。两项中的 $G_{ab}G_{ij}$ 在相减时完全消去，故留下
$$
             G_{ai}G_{ij}G_{jb}-G_{aj}G_{ji}G_{ib}.
$$
这两个乘积的近对项也只付 $O(X_r/X_R)$。恢复全域后用初始二点算子的强收敛，得到 (2) 中两次序右侧之差，便完成证明。

## 切口两臂

(2) 也给[切到双臂](../kelvin/palm.md#从单条开迹切到双臂)之后的**一条指定臂**的平均占据。取物理源 $i-a,i-b$，和方向两条路分别以 $a,b$ 为终点，读以 $b$ 为终点的那条路的份额 $T_j^{(b)}$。两份流仍用真空配分的平方归一，记此测度为 $\nu_{i;a,b}$。则
$$
   \frac1{R^3 X_R^3}
    \sum_{a,b,i,j\in D} f_a g_b U_i V_j
                     \int T_j^{(b)}\,d\nu_{i;a,b}
          \longrightarrow
           \tfrac12\langle f,\mathcal G U\mathcal G V\mathcal G g\rangle .
$$
确实 $i\ne j$ 时左侧单项正是 $2 I_{ab}(i,j)$，反向 $a\to i$ 的 $\alpha$ 段以后交换两物理流即可；两枚正腿的编号给因子二。$i=j$ 时粗用 $\nu_{i;a,b}(1)=G_{ia}G_{ib}$ 及 $T_i^{(b)}\le1$，总误差至多 $C/X_R$。这个结论按三枚端点独立作窗平均，未按到达时刻选择切口。
