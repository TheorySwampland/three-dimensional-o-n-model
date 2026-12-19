# 三个触面标记与点源同尺度命中

在[触面局部时间](fold-moment.md)的点镜面折叠中，写 $x'=\vartheta x$，$x,y,z$ 均为左内点。取 $0<B\le1$ 及固定 $0<c\le C$。假定

$$
cB\le U=G_{xx'},\quad
G_{ij'}\le CB\quad (i,j\in\{x,y,z\}),\qquad
G_{xy},G_{xz}\le CB .
\tag{1}
$$

不要求 $g=G_{yz}$ 小。则

$$
\boxed{\mathbb E[\Lambda_x\Lambda_y\Lambda_z]
\ \lesssim\ B^3+B^2G_{yz}.}
\tag{2}
$$

常数只依赖 $c,C$。直接对三余弦积用六点 Wick 会产生 $BG_{yz}^2$。消去这项需要保留哪条开放迹通面，与[平滑源双访](source.md)中扣掉一条直连迹的做法相近。以下给出直接推导，尚待复核。

## 一个带源的披露

先假设 $x,y,z$ 两两不同。对 $\alpha$ 插入 $x$ 处的两条正外腿，$\eta$ 不加外腿。总质量为 $U$。两条 $x$ 端都必须到镜面。其余途经镜面的迹不变。把所有触面迹连同从 $x$ 到面的两段叫作活动迹。按[折叠矩的标号插入](fold-moment.md)，这是原真空按 $\Lambda_x$ 偏置、在所选段切开标记并翻转一端方向的无归一化测度。在 $y,z$ 处再分别放一枚红标记。$\mathbb E[\Lambda_x\Lambda_y\Lambda_z]$ 正好是两枚标记都落在活动迹上的质量。先切开 $x$ 再标 $y,z$ 不改变这两个点的局部时间分配。两处各有一对异号 $\alpha$ 端，$\eta$ 的合计插入为零。

以下各次翻转只作用于 $\alpha$ 迹。端头的 $\eta$ 总荷在每点不变。若标记落在两条不同活动迹上，剪开后每个 $y,z$ 端都通向镜面或某条 $x$ 正外腿。任何正端必通面，翻转其至镜面的段，即可使 $y,z$ 都取两个负端。此时物理读数为

$$
F_{x\, y'\, z';x'\, y\, z}.
\tag{3}
$$

若标记落在同一活动迹上，切开后恰有一条 $y,z$ 之间的直连，其余两端或者均通面，或者一端接一条 $x$ 正腿、另一端通面。将 $y$ 处的两个 $\alpha$ 端取同号，$z$ 处取相反号。若有一端接 $x$，让这一端取负号，其余情况任选可用的符号。按需要翻转直连或通面段即可完成变换。原来一条直连仍保留，故所得质量可由下列两项中去掉两条 $y,z$ 直连后的余量控制，

$$
F_{x\,y\, z';x'\, y'\, z},\qquad F_{x\,z\, y';x'\, z'\, y}.
\tag{4}
$$

变换时保留每条外腿标签与经过的无向边副本。对目标读数固定所用的符号后，端点可由标签识别，翻回原来指定的符号方向，至多有常数个原像。也可逐个固定是哪个标号直连、哪个通面后分别做双射。另一层的定向约束只用到每点外荷总和，闭圈取向和局部阶乘始终不变。特别地，若两枚标记同时在原来含 $x$ 标记的触面迹上，切开 $x$ 后它们可能已经分处不同活动迹，此时归入 (3)。

## 扣掉两条直连

在 $x$ 处 $\alpha$ 两正外腿的展开中，披露全部活动迹及其 $\eta$ 定向，如[镜面折叠的式 (4)、(5)](../fold.md)拆开配对阶乘。因为 $\alpha$ 无其他外端，所有余下的边都在内区，披露后的 $\eta$ 散度在内部为偶数，写为 $2q$。记余耦合为 $K$，披露测度为 $\rho$，包含归一化分母而不包含余配分函数。置

$$
Z_0=Z_K(q),\quad X=Z_K(q+y-z),\quad Y=Z_K(q-y+z),\quad
P=\sqrt{t_y t_z}.
$$

以下内积在 $L^2(\rho)$ 中取，不除以 $Z_0$。特别是

$$
\|Z_0\|^2=U,\qquad
\|X\|^2=F_{x\,y\,y';x'\,z\,z'},\qquad
\|Y\|^2=F_{x\,z\,z';x'\,y\,y'}.
\tag{5}
$$

后两式只在 $\eta$ 增加 $\pm2(y-z)$，$\alpha$ 外端仍只有 $x$ 处的两正腿，故无需对余部再加 $P$。而 (4) 是只在 $\alpha$ 加 $\pm2(y-z)$。若所加的四端全在两条直连段上，余图红、蓝两层的电荷分别为 $q\pm(y-z),q\mp(y-z)$，四条外腿再给 $t_y t_z$。故 (4) 的两个读数各自应扣去

$$
\langle PX,PY\rangle .
\tag{6}
$$

要下界 (6)，先同时在 $\eta$ 和 $\alpha$ 加 $y-z$，即物理量 $F_{xy;x'z}$。所加的 $\alpha$ 两端若直连，质量为 $\langle PX,Z_0\rangle$。若不直连，$y$ 正端不能接同号的两条 $x$ 外腿，必到面。翻转该段后总 $\alpha$ 荷为 $2x-y-z$，$\eta$ 仍为 $y-z$，故非直连项至多为 $F_{x\,y';x'\,z}$。互换 $y,z$ 得

$$
\langle PX,Z_0\rangle\ge F_{xy;x'z}-F_{x\,y';x'\,z},
\qquad
\langle PY,Z_0\rangle\ge F_{xz;x'y}-F_{x\,z';x'\,y}.
$$

由 Ginibre 不等式 $\tfrac12(F_{xy;x'z}+F_{xz;x'y})\ge U g$。两个减项按 Wick 比较均为 $O(B^2)$，故

$$
\left\langle P(X+Y)/2,Z_0\right\rangle\ge U g-O(B^2).
$$

在 (5) 的六腿比较中，含两个 $g$ 的配对恰为 $x$ 接 $x'$、$y$ 接 $z$、$y'$ 接 $z'$，或互换 $y,z$。它的系数是 $U$。其他项至多一个 $g$，其余两个因子由 (1) 控制。因此

$$
\begin{aligned}
\langle PX,PY\rangle
&=2\|P(X+Y)/2\|^2-\tfrac12(\|PX\|^2+\|PY\|^2)\\
&\ge 2(Ug-C_1B^2)_+^2/U-Ug^2-O(B^2 g+B^3)\\
&\ge Ug^2-O(B^2 g+B^3).
\end{aligned}
$$

(4) 的每一读数按 Wick 上界也是 $Ug^2+O(B^2 g+B^3)$，因而扣除后满足 (2)。在 (3) 中 $y,z$ 位于同一荷号，两个镜点亦然，没有 $g$ 因子，整项至多 $O(B^3)$。至此已证三点互异时的结论。$y=z$ 时用 $\Lambda_y^2\le\Lambda_y$ 及[二点上界](fold-moment.md)即可。若 $x=y$ 或 $x=z$，则由 (1) 有 $CB\ge1$，用 $\Lambda\le1$ 即可。

## 点源的标记命中

取 $W\subset L$ 及其上的概率权 $\lambda$。假定 (1) 对所有 $y,z\in W$ 成立，并且 $G_{yy'}\gtrsim B$。若

$$
\sum_{y,z\in W}\lambda_y\lambda_z G_{yz}\lesssim B ,
\tag{7}
$$

则

$$
\boxed{\quad
\mathbb E\big[\Lambda_x\,\mathbf1_{\{\sum_{y\in W}\lambda_y\Lambda_y>0\}}\big]
\gtrsim U .\quad}
\tag{8}
$$

事实上，由[四外腿换向](../../switch/identity.md)的 Cauchy–Schwarz 形式，

$$
U^2 G_{yy'}^2
\le F_{xy;x'y'} F_{x\,y';x'\,y}.
$$

第二因子至多 $UG_{yy'}+G_{xy}^2\lesssim B^2$。因此

$$
\mathbb E\Lambda_x\Lambda_y\ge F_{xy;x'y'}\gtrsim B^2 .
$$

令 $N=\sum_y\lambda_y\Lambda_y$。用 (2)、(7) 有
$\mathbb E\Lambda_x N^2\lesssim B^3$，而 $\mathbb E\Lambda_x N\gtrsim B^2$。在 $\Lambda_x$ 偏置的有限测度上对 $N$ 用 Cauchy–Schwarz 即证 (8)。

若只保留 $W$ 中独立 Bernoulli 抽样的点，取各自概率 $p_y>0$，将 $N$ 换成 $\sum_y\lambda_y\xi_y\Lambda_y/p_y$，则二阶矩多出至多 $C B^2\sum_y\lambda_y^2/p_y$。所以只需 $\sum_y\lambda_y^2/p_y\lesssim B$，便在抽样平均下仍有 (8)。对等权等概率标记，所需平均点数为常数倍 $1/B$。

由[标记生存核](../marked.md)，(8) 使单点 $M_W(x,x)\le(1-c_0)G_{xx'}$。这是同尺度的一层收缩，只要求 (7) 中的一次二点和。若 $G_{xy}$ 比 $G_{xx'}$ 大无界倍，即标记尺度远小于到镜面尺度，(1) 的假设便不再成立。本证明没有得到跨这样尺度的统一收缩。

## 两尺度的损失位置

保留所有镜像读数的 $CB$ 上界，但将 $G_{xy},G_{xz}$ 放宽为 $CA$，其中 $B\le A\le1$。同一计算给出

$$
\mathbb E[\Lambda_x\Lambda_y\Lambda_z]
\lesssim A^2 B+ABg+\min\{Bg^2,A^2 g\}.
\tag{9}
$$

确实，(3) 中每一 Wick 项都至少用一次跨面读数，至多 $O(A^2B)$。(4)、(5) 中除 $Ug^2$ 以外的项至多 $O(A^2B+ABg)$，因为只出现一次 $g$ 时，另两条边中至少一条跨面。扣去 (6) 时，首阶读数中的非直连误差只能直接估为

$$
F_{x\,y';x'\,z}\le U G_{y'z}+G_{xz}G_{xy}=O(A^2),
$$

由此极化误差为 $O(A^2g)$。若完全不扣则用 $Ug^2$，取两者的较小值。若 $y=z$ 则 (9) 也由二点上界 $O(AB)$ 成立，因为 $AB\le\min(B,A^2)$。若 $x=y$ 或 $x=z$，还需注意 $A\gtrsim1$，因 $\Lambda\le1$ 和 $\mathbb E\Lambda_x=U$ 即得。

若 $G_{yy'}\gtrsim B$，上面的单点下界变成 $\mathbb E\Lambda_x\Lambda_y\gtrsim B^4/A^2$。将 (7) 放宽为 $\sum\lambda_y\lambda_z G_{yz}\lesssim A$，则 (9) 的平均至多 $O(A^3)$。从而 (8) 的相对常数可取 $c(B/A)^7$。若再有 $\sum\lambda_y\lambda_z G_{yz}^2\lesssim A^2$ 则平均至多 $O(BA^2)$，相对常数至少 $c(B/A)^6$。这仅是有损估计。最直接的两个缺口分别是单点下界的 $B^4/A^2$ 与非直连误差的 $A^2$。

## 用另一套配对去掉非直连损失

下面把 (9) 加强为

$$
\boxed{\mathbb E\Lambda_x\Lambda_y\Lambda_z\lesssim A^2 B+ABg.}
\tag{10}
$$

高低尺度的假设现为 $G_{xy},G_{xz}\le C A$，所有镜像读数至多 $C B$，且 $U\ge cB$，$0<B\le A\le1$。关键是使用[标记核的换向](../marked.md)，并把总方向的配对一直补到镜面。

### 带一个局部时间标记的比较核

在全图插入 $y$ 正腿和 $z'$ 负腿，$y,z\ne x$。这使 $\alpha$ 外荷为 $y+z$，$\eta$ 外荷为 $y-z$，总质量 $G_{yz'}$。在 $x$ 加一枚红自环标记，按[标记插入](fold-moment.md)理解，以下记两种质量。

* $A_x(y,z)$ 用 $\alpha$ 配对，计标记落在任意活动迹上。活动迹包括两条外腿到镜面的迹与所有面到面的迹。
* $H_x(y,z)$ 改用 $\eta$ 配对，面上也配对，只计标记位于 $y$ 到 $z$ 的唯一开放迹上。

则

$$
\boxed{A_x-H_x\succeq0,\qquad
H_x(y,z)=\tfrac12 F_{yz;xx'},\qquad
A_x(y,y)=\mathbb E\Lambda_x\Lambda_y.}
\tag{11}
$$

$H_x$ 的因子 $1/2$ 来自在 $x$ 暂不配对时，若开放迹访问 $x$，两个外端的段都通到 $x$。将其合为一条指定段，标记自环作为另一条指定段。均匀置换中两段位于同一循环的概率为 $1/2$。再用[源路径单访](source.md)即得。对角式来自 $y$ 处的标记切开，因而访问权为正是 $\Lambda_y$，此时 $x$ 的活动迹权不变。

证明半正定次序时，由于两种总质量相同，只须比较两种配对中标记位于闭迹上的质量。对 $\alpha$，余下事件是标记位于一条不触面的内部闭迹。披露这条闭迹及 $\eta$ 方向，如[标记核证明](../marked.md)用 Beta 积分拆开局部阶乘。空位单独形成的标记圈也在其中。记披露的内部荷为 $2q$，余图角积分在面角固定为 $\tau$ 时为 $Z_K(k;\tau)$。设

$$
b_y=p_y Z_K(q+y;\tau),\qquad d_y=p_y Z_K(-q+y;\tau).
$$

在共同的披露权与面角积分下，内部 $\alpha$ 闭迹的贡献为 $\int b_y\bar d_z$。若披露的是不触面的内部 $\eta$ 闭迹，则交换两套方向后余图两侧荷为相反数，贡献为 $\int b_y\bar b_z$。反转披露部分未配对的另一方向使 $q\mapsto -q$，两者之差即 $\operatorname{Gram}(b-d)/2$。这一步不要求标记所在闭迹是唯一访问 $x$ 的分支。

还剩标记位于一条经过镜面的 $\eta$ 闭迹。披露这整条闭迹及其 $\alpha$ 方向，镜面各点也用同一 Beta 积分。因披露的 $\eta$ 是一整条闭迹，镜面上的 $\eta$ 仍平衡。$\alpha$ 在镜面本来没有平衡要求，所以余图在面上仍只需共用同一角向量。内部两侧余荷仍相反，余图耦合是两侧相同的 $pJp$，从而这部分也是一个 $\int b_y\bar b_z$ 型 Gram 核，具有自己的正披露权。两种贡献相加证明 (11)。

以 (11) 对两项测试用 Cauchy–Schwarz，得

$$
A_x(y,z)\le\tfrac12 F_{yz;xx'}
+\sqrt{\mathbb E\Lambda_x\Lambda_y\ \mathbb E\Lambda_x\Lambda_z}
\lesssim AB.
\tag{12}
$$

这里第一项由两种交叉 Wick 配对控制，第二项由[折叠二点上界](fold-moment.md)控制。

### 回到非直连项

在 (6) 后的首阶比较中，原 $\alpha$ 外荷为 $2x+y-z$，$\eta$ 外荷为 $y-z$。若 $y,z$ 不直接相连，$y$ 正端必到面。$z$ 负端有两种选择。

* 若 $z$ 也到面，反转这条段，所得物理读数至多 $F_{xy;x'z'}\lesssim B^2$。
* 若 $z$ 接到一条 $x$ 正端，则反转这一段，使 $z$ 变正，$x$ 的两端异号。将这两个 $x$ 端合为一个标记，得到恰为 $A_x(y,z)$ 所计的一类配置。标记所在的活动迹从 $z$ 到镜面。两条原 $x$ 标签的选择至多带来因子二。

所以非直连项至多 $F_{xy;x'z'}+2 A_x(y,z)\lesssim AB$，交换 $y,z$ 同理。代回 (6) 的极化，$(Ug-C_1B^2)_+$ 改为 $(Ug-C_2AB)_+$。故 (9) 的最后一项可用 $O(ABg)$，即证 (10)。端点重合的情况仍直接由二点界处理。

一次二点和 $\sum\lambda_y\lambda_z G_{yz}\lesssim A$ 下，现在无须平方泡图就有 $\mathbb E\Lambda_x N^2\lesssim BA^2$，结合先前的一阶下界得到相对命中率至少 $c(B/A)^6$。要使这个相对下界不损失尺度，一个精确的充分条件是 $\mathbb E\Lambda_x N\gtrsim AB$。由[触面局部时间](fold-moment.md)二点上界，它也是相应的一阶自然量级。这里没有证明该下界。
