# 反对称响应的符号类与中层代表

**研究推导，待复核。** 取[同点耦合双柱](../charge/difference.md)的两份自旋 $s=(X,Y),s'=(X',Y')$、两端纵场 $u,v\ge0$、中段 $D$ 和竖边强度 $\lambda$。记 $h=u+v$，$m_i=\langle X_i\rangle=\langle X'_i\rangle$。本页给出反对称贯穿的正测度，估计中段能直接读出的两类符号质量。特别地，一个贯穿在每层都有由若干个符号相乘得到的代表。这个代表可以必须分散在不同格点上。

## 四个符号的线性约束

在每个点记
$$
    A=(X+X')/2,\quad C=(Y+Y')/2,\quad
    B=(Y-Y')/2,\quad E=-(X-X')/2 .
$$
有 $AE=BC$。给定四个绝对值，先验符号在乘积为一的八个四元组上均匀，见[一次折叠](../../ising-iii/vector.md#一次折叠的正性)。格边 $ij$ 的指数是 $2J_{ij}\sum_{F=A,B,C,E} F_i F_j$，场为 $2h_i A_i$，竖边作用只看绝对值。以下去掉绝对值为零的零测集。

令每个符号写成 $(-1)^p$，$p\in\mathbb F_2$。对每个非负符号耦合 $k$，用
$$
     e^{k(-1)^{p+q}}=e^{-k}\big[1+(e^{2k}-1)\mathbf1_{p=q}\big].
$$
第二项称为开边。对场令 $q=0$，称为钉扎。取绝对值及全部开闭边的真实边缘。给定它们，符号在如下线性方程的解空间 $L$ 上均匀。

* 每点四个符号位之和为零。
* 每个同色开边的两位相等，钉扎的 $A$ 位为零。

以 $[F_i]\in L^*$ 表示第 $F$ 位在 $L$ 上的限制。乘积的特征标以加法记，例如 $[A_iB_i]=[A_i]+[B_i]$。条件下两符号乘积均值恰为两特征标相等的指示函数。整体同时翻转 $B,E$ 保持方程，故 $[B_i]$ 非零。场只钉 $A$，不影响此性质。

对每个 $\gamma\in L^*$ 置
$$
 b_{i\gamma}=|B_i|\mathbf1_{[B_i]=\gamma},\qquad
 p_{i\gamma}=|A_i B_i|\mathbf1_{[A_i B_i]=\gamma},\qquad
 L_\gamma=\sum_i u_i b_{i\gamma},\quad
 R_\gamma=\sum_i v_i b_{i\gamma}.
$$
设 $K^-_{ij}=2\langle B_i B_j\rangle$，$T^-=u^{\mathsf T}K^-v$，则有
$$
 \boxed{\qquad
 K^-_{ij}=2\mathbb E\sum_\gamma b_{i\gamma} b_{j\gamma},\qquad
 T^-=2\mathbb E\sum_\gamma L_\gamma R_\gamma .
       \qquad}                                                      \tag{1}
$$
与两套物理 Ising 符号的[逐振幅接线](../channel/sign.md)不同，四个符号有逐点约束。这里的类是线性函数相同的位，未必是某种颜色的连通簇。

## 两种代表的质量

有以下逐点界，常数不依赖图，
$$
 \begin{aligned}
 \mathbb E\sum_\gamma b_{i\gamma}(L_\gamma+R_\gamma)
    &\le m_i/2,\\
 \mathbb E\sum_\gamma p_{i\gamma}(L_\gamma+R_\gamma)
    &\le m_i^2/2.
 \end{aligned}                                                      \tag{2}
$$
首式由 (1) 及双柱 Ward 等式 $(K^{11}+K^{12})h=m$，因为 $K^-=K^{11}-K^{12}$，$K^{ab}_{ij}$ 为物理副本 $a,b$ 间的横向关联，均非负。

次式左侧是 $\sum_j h_j\langle A_i B_i B_j\rangle$。在整个双层图上，以 $a,b,c$ 表示含副本编号的点。非负纵场下
$$
       0\le\langle X_a Y_bY_c\rangle
          \le\langle X_a\rangle\langle Y_bY_c\rangle .
$$
给定各点 $|X|$，纵向、横向符号独立。纵向条件均值非负且沿 $|X|$ 递增，横向两点非负且递减，均由 Ising Griffiths 不等式。振幅密度仍满足 [FKG 格条件](../../ising-ii/mixing.md#两次使用单调回归)，因纵向非负场亦可看成接到共同固定符号。故得到上述两式。展开
$$
  \langle A_i B_i B_j\rangle
    =\tfrac18\langle (X_i+X'_i)(Y_i-Y'_i)(Y_j-Y'_j)\rangle
    \le \tfrac12 m_i K^{11}_{ij}.
$$
再求和即得 (2)。这里 $[A_iB_i]=[C_i E_i]$，同点的另一种二次读数已包括在内。

对任意实权 $f$ 支撑于 $D$，由[差场高斯支配](../charge/difference.md#差场的高斯支配)及 (1)，
$$
      \mathbb E\sum_\gamma\Big(\sum_i f_i b_{i\gamma}\Big)^2
                  \le \frac1{4\lambda}\sum_i f_i^2 .                \tag{3}
$$
还有对任意 $t\in\mathbb R$ 的
$$
 \mathbb E\sum_\gamma
    \left[\cosh\Big(t\sum_i f_i b_{i\gamma}\Big)-1\right]
         \le \exp\Big(\frac{t^2}{8\lambda}\sum_i f_i^2\Big)-1
                   \qquad(f_i\ge0).
$$
确实，在条件符号下展开 $\cosh(t\sum f_i B_i)$，各单词条件积分非负，保留所有同一类内的非常数项即可。此论证没有把不同非零特征标视为联合独立。

## 每个截面的代表

取分隔两端的一张格点截面 $M$。若 $L_\gamma R_\gamma>0$，则 $\gamma$ 属于 $M$ 上四个符号位所张成的子空间。事实上在全部符号位置的自由对偶空间中，取左右各一个 $B$ 位，其和可写成约束行之和。将这些行分成左右两组，因无一条边从截面严格左侧连到严格右侧，各组只支在本侧和截面。把左位加到左组之和，恰等于右位加到右组之和。所得向量支在 $M$，在 $L$ 上限制即为 $\gamma$。

若代表单词的支撑缩到同一点 $i$，则它只能是 $[B_i]$ 或 $[A_iB_i]$。因为共同翻转 $B,E$ 时代表须反号，翻转 $C,E$ 时代表须不变，再用每点四位之和为零即可。一般不能把这个单点结论倒过来用于每个贯穿。取左右各一端点 $x,y$，三条内部顶点互异的路分别只开 $A,C,E$ 一色，路间只在 $x,y$ 相会，其余所有边及钉扎均闭。三种对应位在 $x,y$ 分别相等，故 $[B_x]=[B_y]$。在每个中间顶点至多一个位被路约束，可以在该点单独翻转 $B$ 和 $C,E$ 中未被约束的一位。于是此处两种单点代表均不存在。此例在三维柱上可实现，有限正耦合下有严格正概率。

## 局部单词的合并

在无场的中段平面上取含 $i$ 的连通格块 $P$，设大小为 $n$。在标准柱中 $J=\beta_\chi$，假定 $\lambda$ 有界。记 $H_{i,0}(\gamma),H_{i,1}(\gamma)$ 为两类事件。它们分别表示在 $P$ 上有一个代表 $\gamma$ 的单词，把其中各色位全部移到 $i$ 后，模本点四位之和等于 $B$ 或 $A+B$。允许一类同时有两种代表。则
$$
   \mathbb E\sum_\gamma H_{i,j}(\gamma)(L_\gamma+R_\gamma)
          \le C^n m_i^{1+j},\qquad j=0,1.                            \tag{4}
$$
这里以事件字母兼记指示函数。

固定格块外的振幅及不接触格块的全部开闭状态。在条件边缘中，让格块内每点四个绝对值均至少固定小常数，只强制格块**内部**的各色边全开，接触格块而不在内部的边保留原开闭状态。具体地，在每种原开闭表上逐点将内部先验积分换到上述正测度的振幅区。边外端若幅度为 $a$，原开边因子至多 $Ca$，改后至少 $ca$，故可逐条比较，包含 $a$ 任意小的情形。内部开边及所有闭边的权损失最多 $C^n$，新增约束至多 $Cn$ 条，解空间大小至多缩小 $2^{Cn}$ 倍。合并可能重复的开闭表也至多付 $C^n$，区内竖边权有同样的比较。这样所得符号解空间为原空间的子空间。

原来由 $P$ 上单词表示的端位在新空间上仍由该词表示。由于内部四种开边均连通，所有位可逐色移到点 $i$，且新幅度 $|B_i|,|A_i B_i|$ 均有正常数下界。把 $L_\gamma+R_\gamma$ 按端位展开，每个端位只属于一类，不因新空间中两类合并而重复。于是原式左侧被 $C^n$ 倍的 (2) 相应左侧控制，得 (4)。

## 无界曲率纪录的推论

在[双柱假设与记号](../charge/difference.md#结论)下，沿 $T\to\infty$ 的纪录取 $\lambda=c_2/X_r$。按 (1) 定义贯穿抽样
$$
      \mathbb E_{\rm cr} F=\frac2{T^-}\mathbb E
                         \sum_\gamma L_\gamma R_\gamma F(\gamma).
$$
给 $D$ 每个点选一个如上至多 $n$ 点的同层格块。把本类在 $D$ 上的代表总数记为 $N_j=\sum_{i\in D}H_{i,j}(\gamma)$。由几何平均不超过算术平均、(4) 及双柱的一臂上界，
$$
 \boxed{\quad
 \mathbb E_{\rm cr}\frac{N_j}{\sqrt{L_\gamma R_\gamma}}
      \le C^n |D| a_r^{1+j} T^{-1+(1+j)\theta},
          \qquad j=0,1 .
          \quad}                                                    \tag{5}
$$
对 $j=1$，$|D|\le CR^3$，故右侧至多为 $C^n X_r T^{-\delta+3\eta}$，相对于 $X_r$ 有严格幂次节省。这里 $\delta=1-2\theta>3\eta$，$n$ 可取不超过充分小常数倍的 $\log T$。对 $j=0$，由 $a_r/a_R\le C(R/r)^{\Delta+\epsilon}$，同样相对于 $R^3a_R$ 得严格幂次节省。

若能在该抽样中证明 $N_0/\sqrt{L_\gamma R_\gamma}$ 的均值至少为 $cR^3a_R$，或 $N_1/\sqrt{L_\gamma R_\gamma}$ 的均值至少为 $cX_r$，即可排除无界纪录。当前只知每层有某个代表，缺少它的空间集中和质量下界。式 (3) 控制第一类代表的总二阶矩，不提供这样的下界。
