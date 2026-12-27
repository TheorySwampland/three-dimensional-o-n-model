# 单色的真应力和双盘的独立磁投影

**研究推导，待复核。** 固定三维最近邻自由 XY 在 $\beta_\chi$ 的一份共形不动磁聚点及其[完整物理网](../fixed/group.md)。沿用[两盘的第一色投影](../hitting/separate.md)的记号。物理空间为 $\mathcal K$，磁空间 $\mathcal H=\mathcal K^G$，只用第一实色的空间为 $\mathcal H_X$。$\mathcal R(D)$ 是一只开盘 $D$ 的物理代数，$\mathcal A(D)$ 是其中的第一色代数，$E$ 为到第一色的保真空期望。记 $\mathcal M(D)=\mathcal R(D)^G$，$F_G$ 为 $G$ 平均。由[连通区的提升](../fixed/lift.md#连通开区的单次压缩)和[磁外网等于原网](../fixed/equal.md)，$\mathcal M(D)$ 限制到 $\mathcal H$ 为到原磁双锥代数的忠实正规同构。以下把磁局部有界算子和这个提升同记。

对固定两盘 $D_1,D_2$，沿单位空间向量 $e$ 把第二盘平移 $R e$。用[两盘分裂同构及期望](../hitting/separate.md#远移及乘积真空)
$$
       \pi_R(A\otimes B)=A\alpha_R(B),\qquad T_R=\pi_R^{-1}E\pi_R .
$$
这里 $\alpha_b$ 是沿 $e$ 平移 $b$，$\tau_\theta$ 表实时间平移。则
$$
 \boxed{\quad
 T_R^0(A,B):=(F_G\bar\otimes F_G)T_R(A\otimes B)
          \ \text{对充分大的 }R\text{ 恒定},\qquad
       A\in\mathcal M(D_1),\ B\in\mathcal M(D_2).
 \quad}                                                             \tag{1}
$$
所需下界只依赖两盘及移动方向。也可在两个磁代数的空间张量积上按正规性延拓。此处两侧**分别**作紧群平均，单用总荷为零不够。未要求物理径向能量 $\Delta$ 的重数已知。

## 两枚第一色磁腿读出的应力

在[六对面对角模板 (1)](../stress/diagonal.md#模板和四磁腿量)中，将 $\Phi(x)\cdot\Phi(y)/2$ 换为 $X(x)X(y)$，其径向强极限仍为同一个 $W(A)$。事实上该模板是反足点对的线性组合，方向权的和为零。对单色同样没有自旋零或一，内部半周转动偶层在三以下没有更高自旋。在能量三可能的自旋二后裔只来自能量二的矢量，任一矢量初级与相同两腿的配对因交换对称为零，升元可移到磁腿侧，后裔亦然。故[该模板的谱极限 (3)](../stress/diagonal.md#不用紧谱的分离极限)在单色下只读能量三自旋二初级。由[磁词空间的全部守恒初级 (1)](../oddgain/conserved.md#先去掉两磁点可见部分)只有真应力，内部单态，故单色与双色平均的投影相同。由[逐不动场定标 (1)](../oddgain/fixed.md)，
$$
                    T=-\frac{3\Delta}{8\pi B}W,\qquad B>0 .
$$
这一步用的是整个磁词空间中的筛选。只知道中性自旋二重数为一，尚不能排除单色中另有荷二分量。

在磁空间中，以 $H$ 表物理时间生成元的限制，$\mathcal D_\infty=\bigcap_n\operatorname{Dom}H^n$。有
$$
      T_{\mu\nu}(f)\Omega\in\mathcal H_X,\qquad
      T_{\mu\nu}(f)(\mathcal D_\infty\cap\mathcal H_X)
                         \subset\mathcal D_\infty\cap\mathcal H_X
                                      \quad(f\in C_c^\infty).        \tag{2}
$$
先将单色模板放在欧氏正时间半空间的一只紧内小球中。对固定外磁词趋向同一应力插入，单色模板与自身的反射配对也趋向该插入的反射配对。确实两球互离，分别在两球内取上述径向强极限即可，见[两端配对](../stress/radial.md#两个任意径向态的分离配对)。因此欧氏正时间点应力的向量是纯 $X$ 词的强极限。由[球图](../fixed/cayley.md#映射)及[第一色空间的认同](../hitting/separate.md)，它在 $\mathcal H_X$ 中。亦可先取两磁腿时间互异的方向，再令方向趋向所需者，反射平方中各点均互离。对时间边值作光滑涂抹，由[板的三次界 (3)](shear.md#结论)按能量块求和就得第一式，分量相位不影响包含。

取一只与 $\operatorname{supp}f$ 严格类空的小双锥。用其中第一色有界算子作充分短的光滑时间平均，记所得算子为 $V$。则 $V$ 保持 $\mathcal D_\infty$，由[同区从属 (2)](shear.md#结论)及[固定场的迹消失](orbit.md#迹的单个正数)，
$$
                    T_{\mu\nu}(f)V\Omega=V T_{\mu\nu}(f)\Omega
                                         \in\mathcal H_X .
$$
这些 $V\Omega$ 在 $\mathcal D_\infty\cap\mathcal H_X$ 图稠密。先由[单色局部循环](../hitting/separate.md#先在一只盘及其整个外部取期望)在较小双锥取得 Hilbert 逼近，再在固定宽度下作时间平均从而在每个图范数中逼近，最后让平均宽度趋零。由涂抹应力在共同图域的连续性得 (2)。此处只用了局域交换及一次真空向量，未把真空向量的等同直接当作无界算子的等同。

## 单色代数内的搬运

以 $D_r$ 为半径 $r$ 的同心开盘。给定 $r>0$，有 $r'>r$ 和 $b_0,\delta>0$，使 $0\le b<b_0$ 时存在一族收缩
$$
 \boxed{\begin{aligned}
    &S_\theta(b)=\tau_\theta(S_0(b))\in\mathcal A(D_{r'}),
       \qquad |\theta|<\delta,\qquad
                   \omega(S_0(b))\ne0,\\
    &S_\theta(b)Z=\alpha_b(Z) S_\theta(b)
                               \quad(Z\in\mathcal M(D_r)).
 \end{aligned}}                                                     \tag{3}
$$
平移中心后同样成立。这里只要有非零真空系数的收缩。

先在磁空间中作。按尺度取 $r=1$，取实光滑 $\chi$ 在 $|y|\le2$ 恒一，支于 $|y|<3$，$g_*$ 支于 $(-1/16,1/16)$、积分一，置
$$
           Q_*=\int g_*(t)\chi(y)T_{0e}(t,y)\,dt\,d^2y,\qquad
           B_*=i[H,Q_*].
$$
对任何严在 $|t|+|y|<3/2$ 的双色磁窗 $\Phi^a(f)$，有
$$
       i[\tau_v(Q_*),\Phi^a(f)]=(\partial_e\Phi^a)(f),\qquad
                [\tau_v(B_*),\Phi^a(f)]=0\quad(|v|<1/4).           \tag{4}
$$
第一式用[局部平移的两面证明 (1)](charge.md)。在此只需活动槽是磁腿。所用欧氏刚性式是[真应力的平移 Ward](../pulse/contact.md)，时间区间及空间截断的导数与磁点分离，近磁点速度恒定。两面间的侧项有严格类空的实时间开段，由同区从属及三次板界作共同解析延拓。故该证明可直接用于这一不动场，无须 W。第二式由第一式对 $v$ 求导。注意 $Y$ 和 $X$ 在第一式右端有相同的平移速度。

取[耗散搬运 (2)–(9)](damping.md#能量估计的抽象形式)中的 $a=1/16$，用那里给出的窗 $g,h$，令
$$
       L=i\int g(s)\tau_s(Q_*)\,ds-\int h(s)\tau_s(B_*)^2\,ds .
$$
由 (2) 及 $\mathcal H_X$ 对 $H$ 约化，$L$ 保持 $\mathcal D_\infty\cap\mathcal H_X$。因此用 $H$ 的能量截断构造的收缩半群 $S_0(b)$ 也保持 $\mathcal H_X$。令 $S_\theta(b)=\tau_\theta(S_0(b))$，$|\theta|<1/16$。取 $b_0<1/16$ 充分小，由强连续性 $\omega(S_0(b))\ne0$。

按[环带交换 (11)–(12)](damping.md#选取环带)，对磁指数的有限积作短时光滑平均，在 $0\le u\le b$ 中将其水平搬动 $u e$，仍在 (4) 的余量内。由 (4) 和耗散半群的交织式得到 (3) 第二行。具体地，磁指数上用联合整级数在有限能量外端逐项应用 (4)，荷留在外向量上，平移导数可移到共同的光滑平移平均核。这里可同时作空间、时间的平均以保证在图域中可微，再同时撤去。由强闭性得到所有 $Z$。对 $M(\operatorname{dev}D_4)'$ 中的算子也作短时光滑平均，此时两项交换子均为零，因为所有平移后的应力涂抹仍在 $\operatorname{dev}D_4$ 的严格内部。交织式给 $S_\theta(b)$ 与这些算子交换，撤去平均得 $S_\theta(b)\in M(\operatorname{dev}D_4)$。

将这个有界算子提升到 $\mathcal M(D_4)$。提升与所用短时平移一致，由更大盘上限制忠实即得，(3) 第二行也按同一办法提升。由于 $S_\theta(b)\Omega\in\mathcal H_X$，第一色期望满足 $E(S_\theta(b))\Omega=S_\theta(b)\Omega$，真空分离得两算子相同。遂有 (3) 第一行。放大盘和改变长度单位可用[物理伸缩](../fixed/group.md#表示与局部几何)。

## 两次独立平均

固定包含 $\overline D_2$ 的内盘及 (3) 的外盘，$R$ 充分大使外盘平移 $R e$ 后仍与第一盘正离。将第二槽的 $S_\theta(b)$ 记为 $S$。由 $E$ 的两侧模性质和 (3)，
$$
 \begin{aligned}
  \alpha_R(S)\, E(A\alpha_R(B))
     &=E\big(A\alpha_R(S B)\big)\\
     &= E\big(A\alpha_{R+b}(B)\big)\,\alpha_R(S).
 \end{aligned}
$$
在第一盘与扩大后的第二盘用 $\pi_R^{-1}$，再用 $F_G\bar\otimes F_G$。两步都容许 $1\otimes S$ 移出，且 $G$ 与平移对易。故
$$
      (1\otimes S) T_R^0(A,B)=
         (\operatorname{id}\otimes\alpha_b)T_{R+b}^0(A,B)
                                                    (1\otimes S).
$$
由 (3) 对第二槽的整个不动代数成立，左侧也等于
$(\operatorname{id}\otimes\alpha_b)T_R^0(A,B)(1\otimes S)$。这里用到了[两盘支撑 (2)](../hitting/separate.md#两盘的补集)，从而 $T_R^0(A,B)$ 本身仍在所选小盘的磁张量积中。

将两项之差记为 $D=(\operatorname{id}\otimes\alpha_b)(T_R^0-T_{R+b}^0)(A,B)$，则
$$
       D(1\otimes S_\theta(b))=0
                               \qquad (|\theta|<\delta).
$$
作用于乘积真空 $o$，以第二槽正能量将 $\theta$ 延到上半平面，开段零边值迫使恒零。令 $\theta=i t,\ t\to\infty$，第二槽 $S_0(b)\Omega$ 在磁空间，故只需磁真空唯一性，得到 $\omega(S_0(b))D o=0$。乘积真空分离，故 $D=0$。对每个充分大的 $R$ 均有同一正步长余量 $b_0$，分段即得 (1)。
