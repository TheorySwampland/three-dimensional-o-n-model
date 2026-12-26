# 固定盒外数据的正活动积分与边带代价

**研究推导，待复核。** 使用[盒内热插入](interior.md)的 $a,b,H$，高度 $H$ 作为新零层，$N>H$。在高度 $H$ 的格盒 $Q$ 上取[开盒积分 (6)](../diagonal/bulk.md#开边界盒)所用的
$$
          L=d5^{A H},\qquad A\ge21 \text{ 为固定整数}.
$$
$Q$ 物理边长 $L$，半开，含全部内部键。$M$ 取足够大的 $2L/d$ 倍数。相应小场域 $\mathcal U_Q$ 由 $|z_H|\le C_0\ell_H^2$ 及存在键主角不超过 $C_1 g_H\ell_H^2$ 的全盒规范定义。$Q^-$ 为距盒外大于 $r_H$ 的站点。以下在真实正概率空间上只取一个**非负**局部截断，不用整个环面的空结构概率作局部概率下界。

## 盒外作为一枚标记

记 $Q^+$ 为将 $Q$ 沿各面向外各扩 $8d$ 的格盒。以最细格上 $Q^+$ 的补集作[一枚预留标记](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L148-L204)，标记函数为一，另一预留标记不选。其高度 $H$ 投影连通。对 $j=H,\ldots,N-1$ 所有三元表取空，终点不放失败标签。按[移除集递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L140-L162)，这是合法结构，它的最终移除区仍连通。事实上每步只把接触旧区域的铺分胞扩大十一层再投影，标准[铺分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L21-L44)用各轴的连续区间，邻胞相接。也可按[结构双射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrcProof.lean#L875-L882)取相应的族。下文 $R_j,H_j$ 分别为移除集与保留集，后者在高度 $j+1$，不要与停止高度 $H$ 混同。

在高度 $j$，$R_j$ 只会从盒外向内移动至多
$C\sum_{k>j}a_k(r_k+25)\le C a_j(1+\ell_j)$ 的物理宽度，逐步看[三元表为空时的几何](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L32-L75)即可。所以 $H$ 充分大后，所有改变区域距这些集至少 $6d$，且
$$
 \begin{aligned}
     |H_j\setminus R_{j+1}|&\le C L^2 a_{j+1}^{-2}(1+\ell_{j+1}),\\
     |R_H^c\setminus Q^-|&\le C L^2 a_H^{-3}.
 \end{aligned}                                                     \tag{1}
$$
$H_j\setminus R_{j+1}$ 只占实际边带，不能把整个盒外都算进第一式。

## 只保留一份无违反的权重

在[正增广模型](../diagonal/guard.md#闭盒中的读数)的真实积分上，乘入上述结构在各步的 $\mathrm{thZ},\mathrm{thS}$ 与终点 $\mathrm{omW}$。具体见[权的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L51-L84)。因无领元、无迟发元，[结构系数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L74-L88)仅是条件和实窗口的指示积。该乘数记为 $D$，$0\le D\le1$。标记在这里仅指定从哪片区域起停止细格积分，真实作用和观测都没有改变。

对 $Q^+$ 再向外扩 $4d$ 的盒，取其中每个边长 $d$ 的闭小盒都通过[局部守卫](../diagonal/guard.md#结论)，并要求高度 $H$ 在这个大盒有[整盒实小规范](../diagonal/bulk.md#开边界盒)。记这件事为 $G$。则在任一固定质量 $a$，
$$
                 \mathbb P_a(G)\ge1-C_A e^{-c\ell_H^4}.
\tag{2}
$$
取满足支撑的有限个小盒的并集界即可，大盒体积至多指数于 $H$。在 $G$ 上 $D=1$。理由是每一步中接触盒内活动区的阈值、窗口、主值及保留站点外层条件全部满足，见[闭盒读数的局部证明](../diagonal/guard.md#闭盒中的读数)。深区以外需要的邻域向外扩张也至多 $C\sum_{k\ge H} a_k(r_k+25)$。完全在远端深区的条件不出现在 $D$ 中。为使 $G$ 自身只读一个方向，可只保留守卫所给出的正向模长及真粗面条件，不保留另外七套辅助噪声；概率下界仍成立。

设 $y$ 为高度 $H$ 的全体站、键配置，$w$ 为所有保留变量与需另计的面整数。乘入 $D$ 后，原正测度在这些变量的边缘为
$$
        d\mathsf m(y,w)
           = c\,A(y,w)\,\mathcal G_a(y,w)\,d\mathrm{vol}(y)\,dw .
\tag{3}
$$
这里 $c>0$ 是共同常数，$d\mathrm{vol}$ 用复标量 Lebesgue 和归一键 Haar，$\mathcal G_a$ 为[未移心活动积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)。在相应的终点条件满足处，$A$ 是[区域因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L166-L189)的非负乘积，在 $w$ 和 $R_H$ 的固定几何邻域数据给定后不再读 $Q$ 中的任何变量。给定 $(y,w)$，条件于这一正测度的更细活动变量按 $\mathcal G_a$ 的被积函数归一。

为核实 (3) 的适用范围，使用[逐步变量代换](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L22-L50)，保留终点的复标量，随每步只对未保留标签作相对中心平移。分解的积分恒等式直接用[单结构逐点计算 `core_at`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOneStrProof.lean#L22-L100)。它在每个满足终点 $\mathrm{uC}=1$ 的 $y$ 上分出核、保留数据与全部活动积分；逐积分项的式子允许携带换元后读实际变量的任意有界可测因子。整数闭性通过原[最细整数的重编号](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L577-L602)保留。绝对可积性由 $0\le D\le1$，对非负因子也可直接用 Tonelli。本文只在 $\mathrm{omW}=1$ 的域内使用，故每个区域的 $\mathrm{uC}$ 条件自动满足。`OneStr` 最后由小标签推得终点条件的步骤需要额外的真空模长假设，此处直接限制真实终点条件，不用那一步，也没有将 $H$ 当作有隙末层。$A$ 的读数范围由[`HeldOK`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L202-L208)给出。

## 终点的两种读数

称 $(y,w)$ 可用，若 $A>0$，高度 $H$ 在上述扩大盒内有 $|z_H|\le C_0\ell_H^2$ 和键主角至多 $C_1 g_H\ell_H^2$ 的共同实小规范，且 $\mathrm{omW}=1$。它们在 (3) 下的质量至少是 (2) 的右边。这里 (3) 已相对原配分归一。已有条件不强制内部更细标签满足 $G$，它们始终按全窗口积分。

给定可用的 $y,w$，把 $Q$ 内的全部站和内部键改成任一 $\widehat y_Q\in\mathcal U_Q$。选取一份该域允许的规范，阈值可加倍以便用可数有理相位作可测选择。外面保留旧规范。每条跨盒壁的键取新旧两份规范拼接后主角在 $[-g_H,g_H]$ 的任意值，所得配置称 $\widehat y$。$Q$ 外不涉及这些键的变量均不变。每条跨键的 Haar 体积至少 $c g_H$。此时

* $\mathrm{omW}$ 仍成立，因界面上的实角至多 $C g_H\ell_H^2$、标量模长至多 $C\ell_H^2$；站点、协变差、面角均满足[终点条件](../diagonal/cut.md#窗内可容许性)。$A(\widehat y,w)=A(y,w)$。
* 可以在比较两份活动积分时**只对新配置**作一次支在 $Q$ 的站点规范变换，使两者在同一份规范中都有上述小角。对每份给定的 $\widehat y$ 只比较积分值，不在用来计体积的测度中更换依赖配置的变量。该变换保持活动积分及所有最细模长条件读数。事实上将相位向下方每个细块作常量提升，标量标签随块角点旋转，实际相对键角与窗口保持，见[折叠解及中心的协变](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenProof.lean#L843-L898)、[逐步中心的规律](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenProof.lean#L1321-L1339)。每步对被积变量只作固定相位的旋转。所有保留标签都在变换支撑外，故仍用同一 $w$。

对两份终点有[`Adm` 及 `RefU`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L163-L194)。具体地不遇深区的半径 $r_H$ 球都在扩大盒内，将小规范数据在球外置零，临界解的归一上界为 $C g_H\ell_H^2$，由[`MinF1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65)。这同时足以给法向曲率条件，因为解的一阶差在最细单位上另乘 $25^{-(N-H)}$，$C g_H\ell_H^2$ 小于 $K^6 r_H g_H\ell_H^8$。`OKw` 由 `HeldOK` 和 $A>0$ 得到。两份数据在 $R_H$ 的 $4r_H$ 邻域相同。因已在同一份规范里取值，这个论证还适用于只含一个二值开关的参数系统，两值正好为这两份数据。具体取 `swL` 的位置为整个最细环面，速率零、权重 $K$，无分量开关。`SysH` 与 `AdmSys` 在这个常位置系统自动成立；球上原数据的系统范数至多 $C K g_H\ell_H^2$，由两值公共部分与一次差分的分解。常数的这次增加不影响小球和曲率界。故可对两份数据在同一个系统应用下节的 `IndC3`。

## 远离盒壁的有效密度

令 $S_Q^a(y)=\sum_{q\in Q^-}V_H^a(q,y)$。对上述 $y,\widehat y$，
$$
   \boxed{\quad
   \left|
      \log\frac{\mathcal G_a(\widehat y,w)}{\mathcal G_a(y,w)}
                  + S_Q^a(\widehat y)-S_Q^a(y)
   \right|\le C |Q|\delta_H+C a_H^{-6}L^2 ,
   \qquad \delta_H\to0 .
   \quad}                                                         \tag{4}
$$

**证明。** 在[`IndC0`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L200-L219)的两个恒等式中，所有真空乘数相消。对 $q\in Q^-$ 用[`IndC1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L221-L228)，每站至多 $4e^{-\gamma K\ell_H/200}$ 的误差，折叠读数只用 $Q$ 内数据并且局部规范不变。$q\in R_H^c\setminus Q^-$ 的站项绝对值各至多 $K+e^{3\ell_H}$，由 (1) 给出边带费用。不能把所有更细步保留的 $\mathrm{tS}$ 也按最细格的面积粗估。对它们的**差**用[`IndC3` 的第一式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L230-L236)，按上节开关的两个值读取，每站至多
$$
                 2K e^{-(3/2)\gamma\,5^{j+1-H}r_H}.
$$
再用 (1) 求和，
$$
  \sum_{j=H}^{N-1} C L^2 a_{j+1}^{-2}(1+\ell_{j+1})
                           e^{-(3/2)\gamma\,5^{j+1-H}r_H}
                 \le C L^2 a_H^{-2}(1+\ell_H).
$$
这给与细度无关的 (4)。其中 $\delta_H$ 可含 $C a_H^{-3} e^{-\gamma K\ell_H/200}$，窗口常数在最初选取时已保证它趋零。
