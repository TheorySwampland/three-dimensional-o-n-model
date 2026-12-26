# 留缝的全正壁与热二点的非退化

**条件推导，待复核。** 三维最近邻零场自由 XY，$\beta_c=\beta_\chi$，假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。取[自由盒热预测](collar.md#结论)的 $h(R)=h_\varepsilon(R)$、$p_R$、$Y_e=(E_e-\bar E)/p_R$，$E_e=\cos(\theta_{e^+}-\theta_{e^-})$，$\bar E=\mathbb E_c E_e$。本页只用 $h(r)\le C p_r$ 以及固定倍率时 $p_r\asymp p_R$。不需要磁报告、全格距极限、磁幂律或整级数收敛。

## 结论

若沿一列 $R\to\infty$ 有[分离热二点消失](reflection.md)即每当 $e^-/R\to x,\ f^-/R\to y,\ x\ne y$ 时 $\mathbb E_c Y_e Y_f\to0$，则对每个固定 $d>0$，$e=(0,e_1)$，
$$
       \boxed{\qquad
       (\mathbb E^+_{Q_{\lfloor dR\rfloor}} E_e-\bar E)/p_R\to0,
                      \qquad h(R)/p_R\to0 .
       \qquad}                                                       \tag{1}
$$
全正边界在最外层。特别若 $h(R)\ge c_* p_R$，则任何进一步取得的分离热极限核均非零。还可只看一组指定的平行键。写
$$
             k(n)^2=\operatorname{Cov}_c
                  (E_{(0,e_1)},E_{(ne_2,ne_2+e_1)}) .
$$
对任意固定 $a>0$，有
$$
             h(R)\ge c_*p_R\quad\Longrightarrow\quad
                     k(\lfloor aR\rfloor)\gtrsim_{a,c_*}p_R        \tag{2}
$$
对充分大 $R$ 成立。上界 $k(\lfloor aR\rfloor)\lesssim_a p_R$ 来自[分盒预测](pair.md#用自由盒一阶范数预测多个标签)。这给出真正的远距热涨落。磁响应非零仍是另一问题。

## 留缝壁之外再加全正壁

在有限自由删边图上，取不交点集 $A,W,H$。在 $W$ 钉零角，记 $P^W_A$ 为 $A$ 的角记录边缘。令 $D$ 为删除 $W$ 全部顶点后的**零场**图。则
$$
              P^{W\cup H}_A\le
               \exp\{2\log(2) T_D(A,H)\}P^W_A ,                   \tag{3}
$$
其中 $T$ 为全固定两端相对角的零角曲率。具体地，先用正纵场逼近所有全钉。增加 $H$ 场时，$A$ 的边缘密度比在 $A$ 全零时最大，沿场强积分[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#增边只需检查对齐的观测)即可。该处对数比等于 $A$ 场趋于无穷时的混合压强 $F(A,H\mid W)$。由[任意背景下的两点界 (14)](../../../ising-to-o-n/work/ising-ii/weak.md#任意背景下的两点界)，在三批有限场时，
$$
            0\le F(A,H\mid W)
                 \le 2\log(2)\,A^{\mathsf T}K_{A+W+H}H ,
$$
式中 $A,W,H$ 也表示相应场向量，$K$ 为垂直于场的正弦二点。先将 $W$ 场送至无穷。在 $D$ 上，$W$ 的邻点因固定条件而各自得到附加非负纵场。去掉这些场按[横向核单调性](../../../ising-to-o-n/work/lee/response.md)只会放大右端。再锁定 $A,H$ 得 (3)。若 $W$ 为空，同一式给出固定一批角后另一批角的密度上界。

取 $n=\lfloor dR/2\rfloor$。$W$ 为 $\partial Q_n$ 的六片，每一片只保留另两坐标绝对值均不超过 $n-\lceil\delta n\rceil$ 的部分，$0<\delta<1/100$ 固定。$H=\partial Q_{\lfloor dR\rfloor}$，$A\subset Q_{\lfloor n/3\rfloor}$ 任意。则
$$
                    T_D(A,H)\le C \delta^{2\gamma-1},              \tag{4}
$$
其中 $\gamma>1/2$ 来自[小接线严格幂](collar.md#结论)，常数与 $\delta$、$A$ 无关。该式对所有充分小的固定 $\delta$ 和充分大的 $R$ 成立，可在 $\beta_c$ 以下任意删弱边。

证明时在 $D$ 上将 $A,H$ **分别接成自由角**。其余缝隙可用 $O(1/\delta)$ 个半径 $C\delta n$ 的盒覆盖，中心到 $A,H$ 皆有固定比例空隙。沿这些盒逐组删去触及缝口的边，由[远端接线后删去小盒 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/strip.md#接线后删去远处小盒)，两枚根角的联合密度每次至多损失因子 $\exp(C\delta^{2\gamma})$。删完后内外断开，两根独立且均匀。由总变差界，原两枚根角的点积至多 $C\delta^{2\gamma-1}$。[接线点积与曲率的比较](../../../ising-to-o-n/work/lee/series.md#串联与分片)给 (4)。这里并未对每个缝口补钉正场，所用平方来自**零场图上**的自由角删边。(3) 是将这个平方用于全正边界的步骤。

## 有号热读数的传递

取 $s=\lfloor n/100\rfloor$，$Z=s|_{\partial Q_{8s}}$ 表示该层自旋记录。令 $G,G'$ 分别为只钉 $W$ 及同时钉 $W,H$ 的模型，$I$ 为 $Q_{4s}$ 的出边，下标 $I$ 表删除这批边，$L=\exp(-\beta_c\sum_{b\in I}E_b)$。记
$$
      v(Z)=\mathbb E_G[L\mid Z]/\mathbb E_G L,\qquad
      g(Z)=\mathbb E_G[Y_e\mid Z]/v(Z).
$$
有 $\|g\|_\infty\le C_d$，常数不依赖缝口宽度。事实上 $g$ 是按 $G_I$ 的 $Z$ 边缘表示 $G$ 的带号权。把 $Y_e$ 先投至 $\partial Q_s$，该层及 $Z$ 的联合边缘在 $G$ 中至多为 $G_I$ 中的常数倍。这里可将 $W$ 接到外部的同一自由根，增边对齐比较时再将该根和全部观测点一同锁定。所有新增远处边都成为常数，切口到内、外观察层各有固定比例距离，故同[远端接线删边](../../../ising-to-o-n/work/xy-cft/smoothing/strip.md#接线后删去远处小盒)的证明只付固定曲率。删后小层独立，付出 $h(s)/p_R\le C_d$。另一等价做法是将 $G$ 在 $Z$ 及更外记录的密度相对未钉模型写出，在条件核中约去外因子，而 $\mathbb E_G L$ 相对未钉均值至多为一，见下文的增边比较。

两种模型在 $Z$ 内条件核相同。由[内切口换元](reflection.md#有限热词及小块删边)，
$$
       \mathbb E_G Y_e=\mathbb E_{G_I} g,\qquad
       \mathbb E_{G'}Y_e=c_1\,\mathbb E_{G'_I} g,\qquad
       c_1=\frac{\mathbb E_{G_I}L^{-1}}{\mathbb E_{G'_I}L^{-1}} .
$$
由 Ginibre 沿新增正场比较，$0<c_1\le1$，因 $L^{-1}$ 具有非负余弦展开。由 (3)–(4) 对 $A$ 取 $Z$ 及切口的全部端点，$G'_I$ 的边缘至多为 $G_I$ 边缘的 $\exp(C\delta^{2\gamma-1})$ 倍。故 $c_1\ge\exp(-C\delta^{2\gamma-1})$ 且两边缘总变差为 $O(\delta^{2\gamma-1})$。因此
$$
       0\le \mathbb E^+_{Q_{\lfloor dR\rfloor}}Y_e
                \le \mathbb E_G Y_e+C_d\delta^{2\gamma-1}.         \tag{5}
$$
左侧全正壁加上内部的 $W$ 只使能量均值增大。可先取大自由图包含两道壁，再送至全格。

## 分离的正壁片

现在固定 $\delta$。证明在热二点消失的列上 $\mathbb E_G Y_e\to0$。整个论证在原全格内进行，采用[相对两片的分离移动](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#沿一次分离移动回传)。对每组片 $D$ 用任意有限非负纵场 $u_D$，写
$$
            b_D=\frac{\exp(\sum_{x\in D}u_D(x)\cos\theta_x)}
                            {\mathbb E_c\exp(\sum_{x\in D}u_D(x)\cos\theta_x)} .
$$
只要组数有界、总直径 $O(R)$、组间距离至少 $cR$，有
$$
           1\le\mathbb E_c\prod b_D\le C,\qquad
                   |\mathbb E_c[F\prod b_D]|\le C ,                \tag{6}
$$
其中 $F$ 为有限个彼此分离且与各组相距至少 $cR$ 的热标签之积。第一式下界由 Ginibre，上界逐次将其余已加入的场一并视为 $H$，用 (3) 的空背景版及固定比例曲率。第二式把各热标签投到各自的小壳，再将小壳联合边缘由同一密度比较压到原自由态，各小壳按[分盒预测](pair.md#用自由盒一阶范数预测多个标签)估计。常数可依赖 $c$、点数与直径倍率，独立于各场强。两个任意互离的有界区域之间的曲率上界只需将一侧分成固定个小块，并将各块对面的另一侧放大到该块的远壳。

更一般地，取 $k$ 根不同坐标轴，每根上有下、上两组场。在该轴投影上，两组分别处于**热词和其余各组共同投影**的下、上方，余隙至少 $cR$。则
$$
                          \mathbb E_c[F\prod b_D]\to0 .             \tag{7}
$$
按 $k$ 归纳。$k=0$ 为[热词消失 (3)](reflection.md#有限热词及小块删边)。取待去的一轴 $y$ 及任一其他轴 $z$，后者允许已有场组。将 $y$ 上组依次沿 $e_y,e_y+e_z,e_z,-e_y+e_z$ 平移约 $LR,4LR,6LR,8LR$ 步，$L$ 远大于总直径倍率。取整按坐标轴双步、对角轴单步，各段末百分之一内任选。各段相对静止组的投影余隙均至少 $c'R$，终端两组都在其余对象的 $y$ 下方。此处取分离 $y$ 面作反射 Cauchy。两组场的反射平方有 (6) 上界。其余热词和场组连同镜像中，热标仍彼此分离，各剩余轴上的投影原封不动，可将每组和自己的镜像合成一组，用 (6) 支付归一。归纳假设使该反射平方趋零。

末段向前逐段用[沿一次分离移动回传](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#沿一次分离移动回传)。每次静止组连同镜像的热标与场组仍按该步法向分离，故反射范数由 (6) 一致控制。由正收缩的全纯幂和正常族唯一性，终端区间消失传回原位置，得 (7)。这条论证对场强随格距任意变化一致，故可逐格距取到全钉的极限。

六张留缝壁恰满足 $k=3$，取 $F=Y_e$，由 (6)–(7) 即得 $\mathbb E_G Y_e\to0$。在 (5) 先送 $R$ 再令 $\delta\downarrow0$，得 (1) 第一式。第二式用[自由盒差 (2)](reflection.md)和
$$
            h(R)\le 2(\mathbb E^+_{Q_R}E_e-\bar E)
                           +\bar E-\mathbb E^{\rm free}_{Q_{4R}}E_e .
$$

## 只读指定距离

若 (2) 下界失败，取子列使所写比例趋于零。由反射正性，平行键沿垂直轴的连通二点为正收缩的谱矩，故所有更大距离的归一谱矩也趋零。即使用双步传播，只需取不短于该距离的同奇偶步。由[分离核紧性](pair.md#用自由盒一阶范数预测多个标签)再取子列，反射 Cauchy 给出带第一枚 $e_1$ 向热键、另任一热键位于 $e_2$ 较远半空间的二点核消失。具体在两键之间选一张坐标镜面，使前者同镜像的距离大于 $(a+1)R$，后者及其镜像也有固定比例距离，前者反射平方趋零，后者一致有界。由实解析唯一性和立方旋转得所有分离二点消失，与 (1) 矛盾。若第一枚反射距离需要指定奇偶，可在点面与键面间选择，最近邻铁磁键面的反射正性来自 $\exp(\beta_c\cos\theta)$ 的非负 Fourier 系数。

特别地，对[幂包络 (7)](unit.md#最小幂包络)，可完全改用全格两点数值构造一个同阶单位。令 $k(1)$ 在下式中另取为一，则
$$
                \max_{1\le s\le R}(s/R)^D k(s)\asymp p_R .        \tag{8}
$$
一侧用 $k(s)\lesssim p_s$。另一侧取原包络在 $s$ 处的极大项，这时 $h(s)=p_s$，大 $s$ 用 (2)，有限个小 $s$ 由首项吸收。(8) 并未证明 $R^D k(R)$ 无界。
