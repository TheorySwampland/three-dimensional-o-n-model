# 固定平坦表的匹配屏蔽

在[固定盒试验](fixed.md#试验)中只用边长一的规则小格，全部标签相同。不再需要柱曲率有界的尺度占正密度。以下为条件推导，待复核。

取三维 $\beta_\chi$ 自由 XY 的一列格距 $a_j\downarrow0$，假设磁场沿该列收敛到按律标度协变的非零场 $\Phi$，实分量二点为 $\delta_{ik}|x-y|^{-2\Delta}$，$1/2<\Delta<1$。按该列自身的标度归一化作试验。小格取格心 $\mathbb Z^3+\tfrac12\mathbf1$，用[仿射再生平滑窗和独立 Laplace 型噪声](../separated/laplace.md#一张有限的观测表)。固定格块边长 $b\ge64$ 和块半径 $d\ge2$ 为整数。取 $a_j^{-1}$ 为整数以便整块平移。

## 一个普通条件与一个一致条件

沿用 $p_0(Y)$，即在单份模型中读数据后，任意共同的部分整块钉扎下，任意两种外层角型之间中心块条件律总变差的上确界。仍以 $\Omega$ 表半径 $2d$ 个格块的自由盒。任选下列一条，均只要求沿一条子列。

* **普通条件。** 实际样本在 $\Omega$ 上取自由律，$E p_0(Y)\le\epsilon_*(T_*,d)$，且 $\mathcal T_{\lfloor bd/(8a_j)\rfloor}\le T_*$。常数如[分开的局部试验](fixed.md#分开的局部试验)。分片的固定余量允许向下取整。
* **一致条件。** 在 $\Omega$ 外紧贴的一层给定任意完整真角 $\tau$，用该边界下 $\Omega$ 内的 XY 生成实际报告。要求
$$
                  \sup_\tau E_\tau p_0(Y)\le\epsilon_*(d) ,
                                                                \tag{1}
$$
其中 $\epsilon_*(d)>0$ 取得满足[分歧链的平均输入](front.md#平均输入)即可。只在对报告平均后取这一个外部上确界。无柱曲率前提。

两者都推出 $\Phi$ 的开球壳和开立方壳 Markov 分隔，且任何有正隙的内球和整个外部的联合律有关于边缘乘积的可积密度。立方体同样成立。(1) 还给所有这些内外几何的无权二阶预测算子紧。这里没有预置标度极限之外的全格距唯一性。

## 在壳的正中间放一圈格块

以 $\mathcal A,\mathcal B$ 表固定球 $B_r$ 内、$\overline B_R$ 外的磁记录，在 $r<u<v<R$ 的壳 $C=B_v\setminus\overline B_u$ 中，取步长 $h=1/m$ 的上述平坦表，只保留窗支撑紧含于 $C$ 的格。报告记为 $Y_m$。设
$$
       P=\mathcal L(\mathcal A,\mathcal B),\qquad
       P_m=\int\mathcal L(\mathcal A\mid Y_m)
                   \otimes\mathcal L(\mathcal B\mid Y_m)\,dP_{Y_m}.
$$
此式将记录实现为可数磁窗的值，也可在两端先取有限子表。两者边缘相同。证明
$$
 \begin{aligned}
 \|P-P_m\|_{\rm TV}
      &\le C e^{-cm},\\
 \|E[f\mid\mathcal B]-E[E[f\mid Y_m]\mid\mathcal B]\|_\infty
      &\le C e^{-cm}\|f\|_\infty
                  &&\text{在 (1) 下，}f\in L^\infty(\mathcal A).
 \end{aligned}                                                       \tag{2}
$$

固定 $m$，将整张几何放大 $m$ 倍，测试用磁场的真实伸缩权变换。先用格距 $a_j$，两端取所有原格角 $\mathcal A_j,\mathcal B_j$。在放大后的中间壳内，取与中心球面 $|x|=m(u+v)/2$ 相交的格块及其一层邻块，记为 $D$。它有 $O(m^2)$ 块，隔开全部内外通路，包括后验中重叠窗的因子。取容纳 $D$ 的厚度为固定小倍数 $m(v-u)$ 的中间整块环 $\Lambda$，使 $D$ 与 $\Lambda^c$ 相距至少 $c m$ 块。$m$ 充分大时，所有需要的局部试验都在原壳内，见到完整的平坦表。以下不需要在内球中的未观测区作试验。

给定整份数据 $Y_m$ 后，记 $\delta(Y_m)$ 为 $D$ 在 $\Lambda$ 的不同外部角型下的后验总变差直径。在普通条件下，[自由盒分片及分歧链](fixed.md#分开的局部试验)给 $E\delta(Y_m)\le C e^{-cm}$。在 (1) 下，对任一组相距大于 $10d$ 的中心，给定各自试验盒的全部外部，盒内实际样本和当地噪声独立。即使给定整个 $\mathcal B_j$，仍有
$$
            E\left[\prod_{i\in I}p_i(Y_m)\mid\mathcal B_j\right]
                        \le\epsilon_*(d)^{|I|}.
$$
故 $E[\delta(Y_m)\mid\mathcal B_j]\le C e^{-cm}$ 几乎处处。两处都用指数吸收 $|D|$。

在给定全部数据的模型中，再给定 $\mathcal B_j$ 对 $D$ 的边缘改动至多 $\delta(Y_m)$，因为两边都是同一批条件核的混合。$D$ 已经分隔，给定 $D$ 以后更内端的补充核相同。因此对整份 $\mathcal A_j$ 也有相同上界。先乘有界内端读数，再对 $Y_m$ 和 $\mathcal B_j$ 积分，得格点版 (2)。

对两端固定有限个磁窗取连续性分箱。此时格点版 $P_m$ 的各项收敛，因为对有限维 $Y_m$，每一箱与报告的联合密度在每个固定数据点收敛，报告的总密度严格正，紧集外的质量一致小。因而第一式传到任意两端分箱，第二式在乘外端读数 $g$ 后以 $C e^{-cm}\|f\|_\infty E|g|$ 作误差也传到极限。极限中的标度协变将格宽一恢复为 $1/m$。穷尽分箱即得 (2)。以上适用于任一球心，放大后可将格心仍选在同一半整网格。最大范数球的证明相同。

## 从稠密的平坦表到开壳

对每个固定 $m$，$P_m$ 关于边缘积有平方可积密度。事实上记 $X$ 为整张表的无噪磁信号，$p_*(y-X)$ 为噪声密度积。由对数 Lipschitz 性与 Jensen，
$$
    \frac{p_*(y-X)}{E p_*(y-X)}
               \le \exp\left(\sum_i|X_i|+\sum_i E|X_i|\right).
$$
右侧有各固定阶矩，因各窗有次高斯尾。先给定 $\mathcal A$ 对右侧取条件均值，即得 $\mathcal A$ 给定报告的密度相对自身真实边缘的上界，与报告值无关。再对给定 $\mathcal B$ 的报告律积分，仍以同一个函数控制 $P_m$ 的密度。由 (2) 第一行，$P$ 也绝对连续。

写 $\mathcal C$ 为开壳磁记录。对每个 $F\in L^2(\mathcal C)$ 有
$$
                   E[F\mid Y_m]\longrightarrow F\quad(L^2).          \tag{3}
$$
确实，对光滑紧支于 $C$ 的 $f$，令 $z_i$ 为物理格心，则
$$
             h^{3-\Delta}\sum_i f(z_i)(Y_m)_i
                          \longrightarrow \Phi(f)\quad(L^2).
$$
噪声方差为 $O_f(h^{3-2\Delta})$，平滑加权后的测试由单位分解一致趋于 $f$，二点在有界集可积。于是先处理这些窗上的有界 Lipschitz 函数，再用稠密性和最佳平方预测即得 (3)。没有要求各张表的记录域递增。

对有界 $F\in L^\infty(\mathcal A)$，由于 $Y_m$ 是 $\mathcal C$ 的私有通道，(3) 给
$$
       E[F\mid Y_m]=E[E[F\mid\mathcal C]\mid Y_m]
                                  \longrightarrow E[F\mid\mathcal C].
$$
外端同理。要取得给定 $\mathcal C$ 的条件独立，还需插入任意 $H\in L^\infty(\mathcal C)$。在格点推导中直接保留 $Y_m$，有
$$
 E\left|E[FG\mid Y_m]-E[F\mid Y_m]E[G\mid Y_m]\right|
                \le C e^{-cm}\|F\|_\infty\|G\|_\infty               \tag{4}
$$
对有界的内外端 $F,G$ 成立。固定有限分箱时，用上面的密度收敛同样得到连续版 (4)，再以一阶逼近去掉分箱限制。在 (4) 中乘 $E[H\mid Y_m]$ 后积分，由 (3) 得到所需等式。最后让两端分别扩到 $B_u$ 和 $\overline B_v^c$，由单调类去除余隙。这证明开壳分隔。

## 无权二阶紧性

在 (1) 下，写 $T f=E[f\mid\mathcal B]$，$T_m f=E[E[f\mid Y_m]\mid\mathcal B]$。由上文 $T_m$ 的核平方可积。两者在一阶空间均为收缩。由 (2) 的第二行及插值，
$$
                  \|T-T_m\|_{2\to2}\le C e^{-cm/2}.
$$
故 $T$ 是紧算子。普通条件只给出了总变差极限，不能由此直接断言二阶紧性。这个区别正对应[稀有事件的重采概率](../mirror/rare.md)。

若只需[宽环带转移的两个条件](../mirror/transfer.md#两个条件)，一致条件 (1) 已经足够，并且控制了所有内部对称部。没有使用真实格点边界上条件律的收敛或真实密度的二阶一致可积。
