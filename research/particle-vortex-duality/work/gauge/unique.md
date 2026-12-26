# 压强可微点的热场与磁通联合律唯一性

**研究推导，待复核。** 固定 $\kappa>0$、$d>0$ 充分小，及满足[共同处方](../diagonal/unique.md#结论)的固定小物理电荷 $e>0$。保持[原闭 Villain 权重、面心和时间约定](source.md#参数和测试)，$\epsilon=d5^{-N}$。原格在[每层冻结中心](../diagonal/period.md#结论)上增加 $t_N\epsilon^2$，允许 $t_N\to t$。热场按[共同中心](thermal.md#结论)读取，磁通为 $J=c_eY$。取偶正方环面，**先逐层送体积，再去格距**。也允许每层在热力学极限前加趋零的常量质量误差。$P$ 为[全实质量轴上唯一的压强](../diagonal/bulk.md#结论)，已扣除在中心处的仿射切线。

## 结论

若 $P$ 在 $b$ 可微，则
$$
 \boxed{\quad
      (T,J)_{t_N}\ \Longrightarrow\ \mathbb P_b
                         \quad(t_N\to b),\qquad
      \mathbb P_{a\to b}=\mathbb P_b
           \quad(a\in\mathbb R).
 \quad}                                                            \tag{1}
$$
左边每层可任取热力学聚点，右边 $\mathbb P_{a\to b}$ 从**任一**质量 $a$ 的周期联合聚点出发，按[局部质量耗尽](exhaustion.md#极限及复合)定义。两份联合律在所有重叠窗上一致，包括全部固定次矩及有限组源的整函数。测试取有界紧支标量窗和平方可和磁通窗，按[阶梯逼近](thermal.md#结论)解释。特别 $\mathbb P_b$ 全正交协变、平移不变，且在所有平面反射正。允许的规则化和配平处方固定，没有更换为任意边界或任意截断。

即便 $P$ 在 $b$ 不可微，仍有两份唯一的联合单侧律 $\mathbb P_{b-},\mathbb P_{b+}$，且
$$
                \mathbb P_{a\to b}=
                  \begin{cases}
                   \mathbb P_{b-},&a<b,\\
                   \mathbb P_{b+},&a>b.
                  \end{cases}                                     \tag{2}
$$
任一周期聚点的热场均值若为 $-2eP'_-(b)$ 或 $-2eP'_+(b)$，则它的**全部联合律**为对应的单侧律。可能的折点至多可数，不排除折点处有其它实均值与相应的聚点。这些结论都没有假定一般目标质量有谱隙。

## 可微点的比较

任取一条给出质量 $a$ 的联合聚点的层列。按[共同抽取](thermal.md#逐点单调的联合源)同时取质量 $b$ 的周期聚点，记为 $\mathbb P$。若原来的质量带 $o(1)$ 误差，可在同一环面上对所有质量参数加同一个误差。反过来，若给定的是 $b_N\to b$ 的周期候选，则取该共同误差为 $b_N-b$，从它出发补抽任一基线。在整个证明中加法中心不随误差或基线改变。

令 $\mathbb Q=\mathbb P_{a\to b}$。若 $a<b$，先取有限域 $\Lambda$，两份真实质量表分别为
$$
             a+(b-a)\mathbf1_\Lambda,\qquad b .
$$
第一份逐站不超过第二份。若 $a>b$ 则逐站反向。共同质量误差保留该序。因此先取两次格点极限，再令 $\Lambda$ 耗尽，$\mathbb P,\mathbb Q$ 满足[不同质量的两个正核](pair.md#两个核)，下标一总给较大的质量。任取固定的额外实有界紧支表 $v$，在左、右质量表**同时**加上 $v$，该序仍成立。由[真实改权密度](thermal.md#结论)，两份极限恰为 $\mathcal L_v\mathbb P,\mathcal L_v\mathbb Q$。这里对固定 $v$ 先耗尽，局部指数矩由改权区域外内两个参数加减 $\|v\|_\infty$ 的齐次端点统一控制。

当 $P$ 在 $b$ 可微时，[热场边缘的等式](limit.md#热场的全律)给 $\mathbb P,\mathbb Q$ 相同的 $T$ 律。两边继续作 $\mathcal L_v$ 后仍然如此。故按[常函数为零向量的恒等式](pair.md#热场相同时的精确恒等式)，对任意实磁通窗 $h$，
$$
   \frac{\mathbb E_{\mathcal L_v\mathbb P}e^{iY(h)}}
        {\mathbb E_{\mathcal L_v\mathbb Q}e^{iY(h)}}
       =\frac{\mathbb E_{\mathbb P}e^{iY(h)}}
              {\mathbb E_{\mathbb Q}e^{iY(h)}} .
\tag{3}
$$
两方向中每个分母都至少为 $\exp(-\|P_T h\|_2^2/2)$，因为任意站点质量表都有[横向 Maxwell 特征下界](../lattice/maxwell.md#定理二分出-coulomb-自能)，恒等式只读实磁通特征函数。这个下界与 $v$ 的支撑体积无关。

## 同时改回一份唯一的有隙真空

取任一已控制的质量 $c$，例如 $c=0$。令 $Q_R$ 为递增大盒，
$$
                    v_R=(c-b)\mathbf1_{Q_R}.
$$
先在 (3) 中逐个使用这些有界域变化。由[联合回归](return.md#结论)，$\mathcal L_{v_R}\mathbb P\to\mathbb P_c$。

对另一边，$\mathcal L_{v_R}\mathbb Q$ 在固定 $R$ 时是从 $a$ 出发、先送 $\Lambda\uparrow\mathbb R^3$ 的极限。在 $\Lambda\supset Q_R$ 时，实际质量在 $Q_R$ 内为 $c$，在 $\Lambda\setminus Q_R$ 为 $b$，其余为 $a$。逐站夹在
$$
   m+(c-m)\mathbf1_{Q_R},\qquad
   M+(c-M)\mathbf1_{Q_R},
        \qquad m=\min(a,b),\ \ M=\max(a,b)
$$
之间。两边按共同列取得相应有限域改权律。对任一联合正源，由[逐站单调性](thermal.md#逐点单调的联合源)，即使先送 $\Lambda$，仍夹在这两份读数之间。再送 $R$ 时，二者从 $m,M$ 各自返回同一个 $\mathbb P_c$，故中间的磁通特征函数也收敛到这一值。没有使用相反方向的耗尽可以形式约消的假设。

现在 (3) 的左边趋一，故在 $v=0$ 时两边磁通相同。事实上对所有 $v$ 也相同，乘回共同的热场指数归一因子即得全部联合源相同。于是
$$
                          \mathbb P=\mathbb Q .
$$
令 $a=0$，基线由[有隙联合唯一性](../diagonal/reconstruct.md#结论)唯一确定。从这同一份律作有界域改权并耗尽，本来就无需子列。这证明每个指定周期候选都等于同一个 $\mathbb P_b$。对于一般 $a$ 和任一给定的质量 $a$ 周期聚点，再用同一比较即可。$a=b$ 时由周期唯一性直接成立。相对紧性和共同矩界把聚点结论转成 (1) 的收敛。还可从 $a=0$ 及[耗尽的对称性](exhaustion.md#协变性与反射正性)得到完整旋转和反射正性。

## 两份单侧律与折点

在可微点集合上，联合正源随质量不增，保持局部指数界。于任意 $b$ 从两侧分别沿可微点趋近，得到唯一的 $\mathbb P_{b-},\mathbb P_{b+}$。有
$$
  \mathbb P_{b+}\preceq\mathbb P\preceq\mathbb P_{b-},\qquad
     \mathbb E_{b\pm}T(f)=-2e P'_\pm(b)\int f ,
\tag{4}
$$
$\mathbb P$ 为 $t_N\to b$ 的任意周期聚点。第一式用相邻可微点在同一环面上夹住，再分别过极限；这里的序是[联合正源序](exhaustion.md#测试与序)。相同夹逼也适用于在其它质量点任选的周期律，故真正从单侧趋到 $b$ 的极限与只用可微点取得的值相同。它没有要求在变化的质量序列上同时去格距并选择某一侧的收敛速度。

固定 $a<b$。对 $b$ 的一个足够小邻域中所有 $u>a$，每个耗尽联合正源是关于 $u$ 的一族连续函数
$$
              \mathbb E_{\mathcal L_{(u-a)\mathbf1_{Q_R}}\mathbb P_a}
                                   e^{T(f)+iY(h)},\qquad f\ge0
$$
的下确界，故上半连续。又随 $u$ 不增，故左连续。用 (1) 从左侧的可微点趋近即得 $\mathbb P_{a\to b}=\mathbb P_{b-}$。$a>b$ 时改为上确界、下半连续、右连续即得另一侧。这证明 (2)。特别可微点 $b$ 两份单侧律一致，而且等于 (1) 中的真空。

最后，若 (4) 中 $\mathbb P$ 的热场均值达到某一侧端值，按[径向 FKG 序](limit.md#热场的全律)，它与该侧的 $T(f)$ 在每个非负实窗上有序且同均值，故整份热场边缘相同。取该侧的一个基线 $a$，由 (2) 它耗尽到相应端点律。对这份耗尽律与 $\mathbb P$ 重复 (3) 及同时返回 $c$ 的证明，得到整份联合律相同。此处可微性已由端值假设替代。
