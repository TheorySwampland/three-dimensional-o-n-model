# 在树的单点处挂接多个单圈块

考虑[普通路与匹配](gram-path.md#普通路和无向匹配)的确定性多项式 $\Phi(v,q)$。以下构造允许任意多个独立圈。

* 主图是一棵树，树边只须满足 $|Q_{ij}|\le C_{ij}$。
* 另有若干连通块，每块至多有一个简单圈，圈长任意。每块的所有边都满足 $|Q_{ij}|=C_{ij}$。
* 每块只与主图的一个顶点相交，不同块除了这个可能公共的挂接点外不相交。一个树点可以挂接多块。

则 $\Phi$ 在 $q>|v|^2$ 联合对数凹。多分量时可取乘积。证明将[单圈块的相位](gram-cycle.md)和[树的矩阵表示](gram-forest.md)结合。每个块只需要一个独立的 Clifford 方向，而非在全图中同时选择彼此相容的标量边相位。

先归一为 $c_i=1$，写 $z_i=a_i+v,\ \eta=q-|v|^2$。暂时假设主图每条边 $|Q_{ij}|>0$。最后由连续性处理这些限制。

## 单个根的三个读数

在任意以 $i$ 为根的块 $H$ 中，写 $\Phi_{H-i}$ 表示删去 $i$ 后的多项式。以下导数及展开暂且把 $z_i$ 视为独立变量，固定 $\eta$。定义
$$
 \begin{aligned}
        R_H &=\Phi_H/\Phi_{H-i}
                    =|Z_H|^2+\eta\beta_H,\qquad Z_H=z_i+\alpha_H,\\
        B_H &=\frac1{\Phi_{H-i}}
            \sum_{\gamma:i\to a\ \text{在 }H\text{ 内}}
                        C_\gamma\Phi_{H-V(\gamma)} .
 \end{aligned}                                                         \tag{1}
$$
路的终点 $a$ 任意，含单点路。第一行的表示唯一，因为 $\Phi_H$ 在 $z_i,\bar z_i$ 上分别至多一次，$|z_i|^2$ 的系数为 $\Phi_{H-i}$，且多项式为实数。$\alpha_H,\beta_H,B_H$ 都与 $z_i$ 无关。

若若干 $H_s$ 只有根 $i$ 相交，则合并后
$$
 \begin{aligned}
 Z&=z_i+\sum_s(Z_{H_s}-z_i),\qquad
 B=1+\sum_s(B_{H_s}-1),\\
 \beta&=B^2+\sum_s(\beta_{H_s}-B_{H_s}^2).                              \tag{2}
 \end{aligned}
$$
确实，根的两份无向匹配若各向不同分块用边，就给出 $|Z|^2$ 中相应的交叉项。若一条指定有向路向不同的两块延伸，则给出 $\eta B^2$ 中相应的交叉项。其它情形至多涉及一块的根关联边，由每块本身的式 (1) 补齐。根的单点路与两份匹配都用单点的情况各计一次。第二个式子也可直接按从根出发的路是否非平凡得到。

若 $H$ 是一条从 $i$ 到 $j$ 的树边再接一个以 $j$ 为根的块，后者的量加下标 $j$，则
$$
   Z_H=z_i+\frac{Q_{ij}\bar Z_j}{R_j},\qquad
   B_H=1+\frac{C_{ij}B_j}{R_j},\qquad
   \beta_H=1+\frac{2C_{ij}B_j}{R_j}
                       +\frac{|Q_{ij}|^2\beta_j}{R_j^2}.                \tag{3}
$$
为核对最后一式，在 $R_H$ 中两份匹配都用树边的项给 $|Q_{ij}|^2/R_j$，而在 $|Z_H|^2$ 中相应的项是 $|Q_{ij}|^2 |Z_j|^2/R_j^2$。两者之差正好是 $\eta$ 乘最后一式的末项。只有一份匹配用树边时，用 $\partial_{\bar z_j}\Phi_j/\Phi_j= Z_j/R_j$ 或其共轭。指定路用树边时，计两个方向给 $2\eta C_{ij}B_j/R_j$。

## 单圈块的两种次序

给一个挂接在 $i$ 的块 $H$ 取[单圈表示](gram-cycle.md)的标量矩阵 $A$，写 $D=A+vI$。令
$$
                      M(D)=\begin{pmatrix}\eta I & D^*\\-D&I\end{pmatrix}.
$$
有 $\det M(D)=\Phi_H$，删去 $i$ 的两行两列后也给 $\Phi_{H-i}$，因为所选相位对诱导子图仍可用。消去 $i$ 之外的点后所得二阶 Schur 补写作
$$
                      \begin{pmatrix}\eta p&\bar Z\\-Z&r\end{pmatrix}.  \tag{4}
$$
其中 $p,r$ 实，$Z-z_i,p,r$ 均与 $z_i$ 无关。确实，原矩阵的共轭转置等于用 $\operatorname{diag}(I,-I)$ 从两边相乘，取 Schur 补保留此性质。与 $z_i$ 有关的部分只在保留下来的对角块中。读出行列式便知 $Z=Z_H$，$pr=\beta_H$。

把 $D$ 换成 $D^{\mathsf T}$，(4) 中 $p,r$ 交换，$Z$ 不变。可先用 $\operatorname{diag}(I/\sqrt\eta,I)$ 从两边相乘，令两对角块都成为单位阵。此时对整个矩阵作转置再用 $\begin{pmatrix}0&I\\I&0\end{pmatrix}$ 作正交合同就实现了 $D$ 的转置，取补后再还原缩放即得。

还可读出
$$
                        B_H=(p+r)/2,\qquad
              \beta_H-B_H^2=-((r-p)/2)^2.                             \tag{5}
$$
为此，给 $i$ 另接一片叶，令其 $z$ 值为零，边的 $C$ 与 $Q$ 同取 $\epsilon>0$。这是对固定 $\eta$ 和各单点值的计算。扩图仍只有至多一圈。消去新叶后，(4) 的 $p,r$ 各增加 $\epsilon/\eta$，$Z$ 不变，这可由新叶对角块 $\operatorname{diag}(\eta,1)$ 直接取补。除去新叶的 $\eta$ 因子及 $\Phi_{H-i}$ 后，行列式的一次增量系数为 $p+r$。按指定路展开，该一次项只能来自一条从新叶经 $i$ 延伸的路或反向路。新叶与 $i$ 在两份匹配中同时相接则至少二次。故一次系数正是 $2B_H$，证得 (5)。

## 在主树上传送

取[树的向量表示](gram-forest.md#树距离上的向量)中的 $r_i$，每条主树边使用一个空间坐标。再为每个挂接块 $H$ 追加一个独立的空间规范向量 $e_H$。记实对称型仍为 $[t,t']=t_0 t'_0-t_{\rm sp}\cdot t'_{\rm sp}$。根在 $i$ 的整个后代图包括该点的挂接块，式 (1) 的三个量写为 $R_i,Z_i,B_i$，另有 $\beta_i$。置
$$
 t_i=\left(1+\sum_{H\text{ 挂接于 }i}(B_H-1)\right) r_i
       +\sum_{H\text{ 挂接于 }i}\frac{r_H-p_H}{2}\,e_H
       +\sum_{j\text{ 为子点}}\frac{|Q_{ij}|}{R_j}\,t_j .
$$
这里 $r_H,p_H$ 是 (4) 的标量。则 $[r_i,t_i]=B_i$ 且 $[t_i,t_i]=\beta_i$。事实上，各子树的向量在 $r_i$ 上的投影由
$[r_i,t_j]=(C_{ij}/|Q_{ij}|)[r_j,t_j]$ 给出，两个不同子树的向量内积等于它们在 $r_i$ 上的投影相乘。新添的坐标彼此正交，也与主树向量正交。因此前两个和完全实现 (5)、(2)，最后的和及其交叉项恰实现 (3)、(2)，由叶向根归纳即可。

## 同一个仿射矩阵

采用[树上使用的 Clifford 矩阵](gram-forest.md#clifford-矩阵)，包括全部新添坐标，维数记为 $d$。具体写
$$
   W_\pm(t)=t_0 I_d\pm\sum_\ell t_\ell\Gamma_\ell,\qquad
               W_\pm(t) W_\mp(t)=[t,t]I_d .
$$
给主树点 $i$ 置 $W_i=W_+(r_i)$。对挂接于 $i$ 的块内部的每个点也用同一个 $W_i$。这些正定矩阵的块对角和记为 $W$。

现在构造一个与 $v,q$ 无关的大矩阵 $\mathcal A$。每个顶点的对角块为 $a_i I_d$。主树边使用与[森林表示](gram-forest.md)相同的反对称边块，平方根乘 $I_d$。挂接块 $H$ 的非对角块从该块的标量矩阵 $A$ 取得，先用
$$
       \widetilde A=A\otimes (I_d+\Gamma_H)/2
                  +A^{\mathsf T}\otimes(I_d-\Gamma_H)/2 ,
$$
再将每个 $d$ 阶块 $\widetilde A_{kl}$ 换成
$W_i^{1/2}\widetilde A_{kl}W_i^{-1/2}$。这是对整个块使用同一相似变换，故其对角与已给的值一致。其余边块取零。

令 $\mathcal A_v=\mathcal A+vI$，取
$$
          \mathcal M=\begin{pmatrix}
                    \eta W^{-1}&\mathcal A_v^*\\
                    -\mathcal A_v&W
                   \end{pmatrix}.
$$
先在每个挂接块消去除 $i$ 外的点。在未作相似变换的表示下，把 $\Gamma_H$ 按特征值分开即是 (4) 及其交换 $p,r$ 的版本。相似变换后的表示正是对该块的 $M$ 用
$\operatorname{diag}(W_i^{-1/2},W_i^{1/2})$ 逐点作合同。因每点合同行列式为一，被消去部分的行列式为 $\Phi_{H-i}^d$。又
$$
             W_i^{1/2}\Gamma_H W_i^{1/2}
           = W_i^{-1/2}\Gamma_H W_i^{-1/2}=\Gamma_H,
$$
因为 $\Gamma_H$ 与 $W_i$ 中非标量部分反对易，且把 $W_i$ 共轭为 $W_i^{-1}$。

各挂接块对同一根的修正相加时，每块的 (4) 都要扣掉该根原先的对角块，只保留一份原值。故根的有效非对角读数正按 (2) 相加，对角读数正是 $t_i$ 公式的前两个和代入 $W_\pm$ 的值。再沿主树消元，与[森林的 Schur 补](gram-forest.md#clifford-矩阵)相同。已经消掉后代的子点 $j$ 对父点的非对角读数增加 $Q_{ij}\bar Z_j/R_j$，对角读数中的向量增加 $|Q_{ij}|t_j/R_j$。这样在每个主树点得到
$$
          \begin{pmatrix}
             \eta W_-(t_i)&\bar Z_i I_d\\
                  -Z_i I_d&W_+(t_i)
          \end{pmatrix}
$$
作为其有效块。行列式正是
$(|Z_i|^2+\eta[t_i,t_i])^d=R_i^d$，可逆性由 $R_i>0$ 保证。

把所有消元因子相乘，利用 $R_i$ 的定义，得到
$$
 \begin{aligned}
       \Phi(v,q)^d&=\det\mathcal M\\
        &=\det W\,\det\big(q W^{-1}+\mathcal A^*W^{-1}\mathcal A
                          +v\mathcal A^*W^{-1}+\bar v W^{-1}\mathcal A\big).
 \end{aligned}
$$
最后一行括号内矩阵为
$\eta W^{-1}+\mathcal A_v^*W^{-1}\mathcal A_v$，在域内正定。由对数行列式的凹性即得结论。主树上为零的匹配权与零端点系数用连续性处理。

此构造容许多个圈共享主树上的同一个点。若单个圈在两个不同位置都还连接着其它带圈分量，则未必能安排成上述挂接结构。
