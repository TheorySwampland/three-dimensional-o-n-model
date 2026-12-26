# 由保留变量重建真实粗面曲率

**研究推导，待复核。** 对[末层标记](terminal.md)，还可在同一次推导中保留逐层取主值时丢掉的差额。这样在固定的深 Higgs 参数下就能比较齐次卷积余项与同族 GG 真空，去掉[弱耦合比较](weak.md)中的 $\epsilon_\ell$。本页不在细格插入任意多个去除盒，不改变 GG 的去除算法。真正需要接续的地方是无细格标记结构积分中一个可测因子的换元，以及末层气体的标记价格。这是纸面推论，不是 GG 已形式化的命题。

## 陈述

沿用[末层标记的参数和同一次选数](terminal.md#末层标记与抽象气体)，在选 $c_R,\eta$ 时另取下文小角条件。在每份足够大的原 GG 有限环面上，用 $\mathfrak f=F/g$ 记真实细格曲率，$g=E_0 5^{-N/2}$，$E_0=e^{-\ell}$。记
$$
       T_p=5^{-N/2}(\mathcal Q_N \mathfrak f)_p
$$
为粗面 $p$ 上的实数。若 $U_i$ 是若干 $T_p$ 的任意有界可测函数，每个函数所读粗面全部角点属于一个大小至多 $v$ 的粗点集 $S_i$，各 $S_i$ 不交，则
$$
   |\operatorname{cum}_{\rm G}(U_1,\ldots,U_k)|
      \le C_v^k\prod_i\|U_i\|_\infty
                       \sum_{\rm tree}\prod_{ij} e^{-m d(S_i,S_j)}
                   \qquad(k\ge2).                                  \tag{1}
$$
$m,C_v$ 不依赖 $M,N,\ell,k$。特别地，[末层浓度 (4)](terminal.md#真曲率的同时越窗概率) 对真曲率可取 $\epsilon_\ell=0$。下文不需关于原格标记价格的任何推广。

**在齐次卷积上的推论。** 固定 $\kappa,d$ 后取每个充分大的 $\ell$，$e=E_0/\sqrt d$，按 GG 的共同参数族，$\beta_N\in[\beta_0,\beta_\chi]$。先取同一环面热力学子列，再取同一格距连续子列。则在每个共同聚点上，
$$
          \boxed{\quad (Y_*(H))_H\ \overset{\rm law}=\,
                                     (J_{\rm G}(H))_H .\quad}         \tag{2}
$$
$H$ 可取全部实 $L^2$ 测试，先在光滑紧支测试取极限，再均方延拓。$Y_*$ 是[卷积](convolution.md)真空中 $Y=X-I$ 的连续余项，$J_{\rm G}$ 是**未改面权**的 GG 单位磁通真空。也可以舍入磁通恢复 $Y$。这里没有对原 GG 的非零外荷作连续识别，更没有把余项认成 XY 因子。

## 各层主值角的差额

粗层编号为 $0$，最细层为 $N$。第 $j$ 层的点格边长为 $5^j M$。写 $Q_j$ 为把 $j+1$ 层面表送至 $j$ 层的 [qav](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L123)，$\mathcal Q_j=Q_0\cdots Q_{j-1}$，$\mathcal Q_0=1$。对一步 $Q_j$，若 $p$ 的四个角组成 $C(p)$，取
$$
         L_j(p)=\{x:\mathrm{bl}(x)\in C(p)\}.
$$
这是四个五格块，最大范数直径至多九。计算 $(Q_j A)_p$ 只需所有角都在 $L_j(p)$ 中的细面。由逐层应用，这个向下的支持性质也适用于 $\mathcal Q_j$。

令 $u_j$ 为各层紧链变量，$A_j(p)=\operatorname{Arg} U_p(u_j)$ 为面相位主值角。在一步变量变换后的场族中，$u_j=\mathrm{avuC}(u_{j+1})$，由 [AvP.avuC_fib](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAvProof.lean#L463-L466) 得到。写 $g\mathfrak f=A_N+2\pi l$，$l$ 是**相对主值面角**的整数，不是相对未约化链角差的 $m$。置
$$
          B_j(p)=(Q_j A_{j+1})_p-A_j(p).
$$
逐层相减的恒等式是
$$
         E_0 T_p=A_0(p)+\sum_{j=0}^{N-1}(\mathcal Q_j B_j)_p
                              +2\pi(\mathcal Q_N l)_p .              \tag{3}
$$
不需要假定 $B_j$ 是整周的倍数。

## 何时差额可由保留变量计算

以下固定一个有效结构，所有细格观测盒标记均为空。用 $\sigma$ 表示其分量族，$H_j(b)=\mathrm{HO}(\{b\},j)$ 为分量 $b$ 在 $j+1$ 层保留的点，$H_j$ 为并。$R_j(b)=\mathrm{RR}(\{b\},j)$ 为第 $j$ 层的去除点。这里的保留指作为分量积分变量留到末层，与当步随普通区一起积分掉的自由标签区分。先在所有步骤的实积分中，且固定结构的权重非零处推导。

**几何。** 由 [PavM](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L20-L29) 和 [Good 的几何条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L56-L84)，距离至多九的两点在同一铺砌块或相邻铺砌块，因 $\mathrm{rh}(j+1)\ge25$。由 [HO 的分量并及分离](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGeoProof.lean#L222-L235)，不同分量的 $H_j(b)$ 相距严格大于 $5^{j+1}r$，$r\ge25$。于是只有下列两种情况。

1. $L_j(p)$ 含一个 $H_j$ 外的点。其余每个点所在的铺砌块要么也在外面，要么是 $H_j$ 的最外层块，因为它邻接刚才那个外部块。
2. $L_j(p)$ 全包含在唯一一个 $H_j(b)$。由 [RR_image](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGeoProof.lean#L182-L187)，此时四角都在 $R_j(b)$。

**第一种情况给 $B_j(p)=0$。** 由每一步 [Edge 的最外层和外部窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L101-L115) 和 [numS、thS、thZ](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L44-L84)，$L_j(p)$ 上每个点均满足 $\mathrm{winL}$，取阈值 $K^2\mathrm{pk}(j+1)$。最外层实际为更小的 $K\mathrm{pk}(j+1)$，放宽即可。此处是每个单项的非零支撑性质，不依赖把有符号的各次检测求和后的消去。

对于任一所有角都在 $L_j(p)$ 内的细面，角点的整个五格块也在其中。用 [TsP.plaq_win](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L158-L180) 给
$$
       |A_{j+1}|\le 4 c_7+
             24\big(C_c c_7+ e_{j+1} K^2 \mathrm{pk}(j+1)\big)
                                      \le 1/100.                    \tag{4}
$$
这里 $e_i=E_0 5^{-i/2}$，$\mathrm{pk}(i)=(-\log e_i)^8$。说明最后一个常数的选择。沿 [GG 原先证较宽小角界的选数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L969-L1025)，中心估计 $|\mathrm{tc}|\le C_c c_7$ 在所有步骤同一常数成立，见 [lawB](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L680-L681)。$C_c$ 先于 $K,c_R$；取 $K$ 后将 $c_R$ 上界与 $10^{-4}/(K(1+C_c))$ 取最小，使 $c_7=K c_R$ 及 $C_c c_7$ 均至多 $10^{-4}$。随后将 $\eta$ 上界与 $10^{-4}/K^2$ 取最小。由同一 $e_i\mathrm{pk}(i)\le\eta$ 的估计，第三项也至多 $10^{-4}$。这同时保证小角引理前提中的 $1/50$。这些常数均在 $d$ 的上界和 $\ell$ 的下界之前选定。已有的 $\mathrm{plaq\_win}$ 陈述保留了右边的数值式，不能只用其在闭合性证明中采用的粗界一。

按 [det_step](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L35-L59) 取细面表为其**主值角**、该步的比例常数为一，得到 $A_j(p)=(Q_j A_{j+1})_p$。这一步不要求此前的粗化已无差额，(3) 已逐次记录全部差额。

**第二种情况给出实际读法。** 在 [fldV 的重建](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L52-L58) 中，$u_{j+1}$ 在 $H_j(b)$ 内、$u_j$ 在 $R_j(b)$ 内的链都等于单独分量场 [fldC](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L147-L156) 的对应链，见 [fld_RR、fld_HO](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFactProof.lean#L465-L472)。两端点都在所述区域内。用该分量的这些链直接计算 $B_j(p)$。结果只读 $b$ 的保留变量和 $R_0(b)$ 内的末层配置。事实上在两份末层配置只要求 $R_0(b)$ 内一致即可。由 [ag_step](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L718-L731) 从层零依次往上归纳，得到 $H_j(b)$ 内一致，再由 $R_{j+1}(b)\subset H_j(b)$ 得下一步归纳假设。故可把末层其它配置取固定值以定义本分量的可测读数。

**最细的整数。** 最初 [thZ 的最后一项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L76-L84) 强制 $l$ 在未违反的普通面上为零。无细格标记时最细层没有原先去除点。因此 $l$ 只在各分量的 [Pfc](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L125-L142) 上可非零，它就是 $\mathrm{HV}$ 中逐面保留的整数。确切地，原整数场为 $m=l-\mathrm{kk}$，见 [mm、Fm](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L360-L395)。这些面的角在对应的保留区域。

## 带读数的固定结构积分

对任一分量 $b$，令 $B_j^b(p)$ 在 $L_j(p)\subset H_j(b)$ 时用上述单分量读数，其余取零。$l^b$ 是该分量整数补零到全最细格。记
$$
         D^b=\sum_{j=0}^{N-1}\mathcal Q_j B_j^b
                                          +2\pi\mathcal Q_N l^b .
$$
末层实标签和各分量变量重建出 $A_0$。取
$$
                T^\sigma_p=E_0^{-1}\left(A_0(p)+
                                        \sum_{b\in\sigma}D^b(p)\right).
                                                                    \tag{5}
$$
若 $D^b(p)$ 可以不为零，则 $C(p)\cap R_0(b)\ne\varnothing$。因为每个相关细点向粗格的逐层像必落在 $C(p)$，保留点的像又在对应 $R_0(b)$ 中。后者逐用 $\mathrm{RR\_image}$ 和 $R_{j+1}(b)\subset H_j(b)$ 即得。故每个 $U_i(T^\sigma)$ 只读 $S_i$ 上的末层标签及与 $S_i$ 相交的分量变量。$R_0(b)$ 上的末层标签原本即在该分量的去除实变量中，见 [RN](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L168-L171) 与 [labF](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L49-L60)。

要用 (5)，需要在普通变量积分**之前**把它带进固定结构。写 $d_\sigma$ 为[原无标记末层密度](../gauge/coarse.md#末层的输入)。对任意有界可测的真实粗面表函数 $U$ 有
$$
             E_{\rm G} U(T)=
             \frac{\sum_\sigma\int d_\sigma\, U(T^\sigma)}
                  {\sum_\sigma\int d_\sigma}.                        \tag{6}
$$
说明这个加权等式的每个步骤。以下不是从仅对末层链变量陈述的 $\mathrm{IntUAt}$ 直接代入真实粗面。

1. 在 [SuP.sum_at](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSumProof.lean#L356-L370) 取 $X_b(\mathfrak f)=U(5^{-N/2}\mathcal Q_N\mathfrak f)$ 和标记集空。这一中间命题的 $X_b$ 与标记集独立，只需有界可测。无效结构消失，[sum_valid](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSumProof.lean#L455-L475) 将其余项分组。变换下使用的是实际曲率，规范换元不改变 $X_b$。
2. 固定结构，先按 [oneStr 中的逐步换元](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOneStrProof.lean#L24-L99) 展开为每一步的保留和普通实变量及最细整数和。该处的 $\mathrm{th}$、$\mathrm{Th}$ 的可测性、规范不变性及可积性只用 $X_b$ 有界可测，绝对积分也可由无标记绝对积分乘 $\|U\|_\infty$ 界定。最细整数和按 [TsP.sums 的逐项双射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L940-L968) 对**无标记权**操作，保留 $l$ 作求和指标。双射在每个普通变量值上保持原来的非零项。将其它各层因子也相乘，若有一项为零无需判断插入值；否则在同一条场族上由 (3)–(5) 将插入换成 $U(T^\sigma)$。
3. 在该文 $\mathrm{core\_at}$ 的积分记法里，原被积函数 是常数乘 $Z(q,l) B(q,v)$，其中 $q$ 为各步保留实变量，$v$ 为普通变量，末层完整标签 $y$ 固定。现在将 $Z(q,l)$ 换成 $Z(q,l)U(T^\sigma(y,q,l))$，$B(q,v)$ 不变。先积 $v$ 的 $\mathrm{GG}$ 因子完全不变。无须让 $U$ 穿过任何复变量移位。因全体保留整数仍在 $Z$ 一侧，不要求 $U$ 在分量之间可乘分解。
4. 最后依 [fam_intU 中的换元与逐点密度恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtB.lean#L44-L130)，末层完整标签及所有 $\mathrm{HV}$ 的联合作用只是一一重排。该处的 $\mathrm{hlab}$ 和 $\mathrm{hheld}$ 分别保持这两类数据，$\mathrm{hD}$ 是二者固定时的密度等式。把有界可测因子保留在这两组变量的联合积分内，等式仍成立。无标记各分量能量和普通区指数原样使用。这给 (6)。

## 合入末层气体及辨认余项

在 (6) 取 $U$ 为任意子集的 $U_i$ 之积。沿[末层标记的簇函数和价格证明](terminal.md#末层标记与抽象气体) 使用 $S_i$ 作标记支撑。相交的分量与相应标记必在同一簇，单分量的 $D^b$ 又不读取其它分量或普通积分变量。因此每簇内从本簇数据即可读出对应的 $U_i(T^\sigma)$。对绝对值价格，仍是在分量积分内舍去模长至多一的各个标记。虽然每个 $D^b$ 可能含极大的实数或很多层的整数，这一步的费用依然只有一。由此得 (1)。再用[末层浓度 (2) 的分拆](terminal.md#末层面相位的浓度) 直接处理 $f_i(T_{p_i})$ 即可。

最后，在[齐次余项比较 (4)–(7)](weak.md#将浓度转成单窗的比较) 取 $\epsilon_\ell=0$。在 (5) 先固定 $s,t$ 送热力学和格距极限，再令 $t\downarrow0$。在 (6) 保留 $C s^2$ 的余项后令 $s\downarrow0$。对两种归一磁通的二阶差 $D_*$，于是
$$
                D_*\succeq0,\qquad D_*(h_i,h_i)=0\quad(i=0,1,2).
$$
$h_i$ 为各方向一个粗面对应的帐篷测试。由全平移不变性，$D_*$ 在 Fourier 空间的乘子半正定，三个对角元分别与 $|\widehat h_i|^2$ 的积分为零。三个模平方都在几乎处处严格为正，故乘子为零。由[二阶差控制特征函数](weak.md#从三个方向到任意测试) 得 (2)，矩随高斯界同时相等。

把 (2) 代入[同列分解 (8)](separation.md#实际磁通的连续读数) 和[反射空间分解 (2)](positive.md#反射空间的张量积)，得到齐次改权模型余项的真实 GG 隙和分离四点，前提为采用本文同一次选数以及上述纸面推导。只在带有舍入观测及外单极的扩充读数上主张完整张量积，单由裸磁通生成的空间只自动嵌入其中。此处未消去整数量子磁通的改权。若只需避免接续 GG 固定结构的证明，仍可用[增盒方案](box.md)，其结论不依赖本页。
