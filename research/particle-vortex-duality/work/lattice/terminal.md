# 只标记 GG 末层的浓度估计

研究推导，待复核。采用[共同反项](../gauge/family.md)及[末层的输入](../gauge/coarse.md#末层的输入)。本页只在已到达末层的表示里加观测，不改细格去除规则。由此得到齐次改权模型[弱耦合下的余项识别](weak.md)，无需[原格多标记](mark.md)。若再把[真实粗面的逐层差额](branch.md)带入固定结构积分，最后的浓度界可去掉越窗项。以下是纸面论证，末层多标记本身未另作 Lean 形式化。

## 末层标记与抽象气体

固定 $\kappa>0$ 和充分小的 $d=\delta_0>0$，取充分大的 $\ell$。设 $E_0=e^{-\ell}$，物理电荷 $e=E_0/\sqrt d$，$a=d5^{-N}$，$g=E_0 5^{-N/2}$，$c=g^2/(4\pi^2)$。粗环面边长 $M$，细环面边长 $5^N M$，反项同 [GG 的选择](../gauge/family.md#选择一次反项)。在挑选 $\ell$ 的下界之前，将实际使用的 [Expo.Bounds](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L211-L241) 的小量 $\tau$ 再与下文抽象气体所需的固定小量取最小值，按[同一次选数](../gauge/coarse.md#末层的输入)处理。常数允许依赖 $\kappa,d$，不依赖 $M,N,\ell$。

令各 $U_i$ 为有界可测、规范不变的粗键函数，按 GG 的 $N$ 次粗化读在末层。第 $i$ 项所读键的起点均属于粗格点集 $T_i$，$1\le |T_i|\le v$，各 $T_i$ 两两不交。对任意项数 $k\ge2$ 有
$$
   |\operatorname{cum}_{\rm G}(U_1,\ldots,U_k)|
       \le C_v^k\prod_i\|U_i\|_\infty
                 \sum_{\rm tree}\prod_{ij} e^{-m d(T_i,T_j)},          \tag{1}
$$
$d(T_i,T_j)$ 为粗周期最大范数距离。以下按 $\|U_i\|_\infty\le1$ 处理。

**同一个无标记展开。** 由 [IntUAt](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtG.lean#L27-L37)，任取这些函数的子积都可在同一份无细格标记的分量族展开中读取。复值时拆成实虚部。只用 [Comps.fam](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L26-L76) 中标记并为空的族，故可以删掉原有标记与带原标记的分量。原展开的标签 $x$ 在每个粗点有四个实数，分量 $b$ 的去除标签 $H_b$ 均在 $W_b$ 上。合法族中不同 $W_b$ 不交。按 [labF 和 cfgF](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L49-L60)，在去除标签上读该分量积分变量 $w_b$ 内对应的值，在其它标签上读 $x$。故 $U_i$ 只读 $T_i$ 上未去除的标签和与之相交的分量。

**气体的簇函数。** 使用 [Theorem B 的四类 pieces](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L137-L201)，另加任意 $k$ 个支撑为 $T_i$、不去除标签的新标记。对任一簇，先忽略新标记作原合法性检查，若不合法则函数为零。若合法，在原式 (7.2) 的 $w$ 积分内乘上本簇标记的 $U_i$ 之积。这里不将 $T_i$ 添入原式的主体集合，也不改缺损因子。分量支撑包含 $W_b$，所以与 $T_i$ 相交的分量一定在同一簇。由此簇函数只读自身支撑上未去除的实标签。原来因相交而须处于同一簇的两项在加标记后仍在一起。将每一项的残差与连接指数写为一加增量，主体外的窗口写为一加缺损，故对每个标记子集 $B$，新的气体积分恰为
$$
        Z_B=Z_\varnothing E_{\rm G}\prod_{i\in B} U_i .
$$
这个等式不把分量族的复权当作概率。

**价格。** 取新标记价格为一。需要注意，新标记能把原来不在一起的簇合并。所用 [phi_le](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodOfBounds.lean#L1068-L1111) 对任意合法 piece 集成立，没有要求该集合在旧几何下是一个簇。其右边由残差价格、连接项价格、缺损标签越窗指示函数以及 $\prod_b F_b(x)$ 组成，$F_b=\int |\Phi_b|e^{-g_b}\,dw_b$。证明先在 $w$ 积分内取绝对值，因而乘入 $U_i$ 后同样成立。此步骤没有用新簇函数的模被旧簇函数的模点态支配。

在增大协方差且钉住去除标签的高斯价格中，再使用 [price_legal](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodOfBounds.lean#L1314-L1360)。其证明中的高斯估计只要求积分标签区域包含原来 $W$ 上的标签和缺损标签，费用也只由后两项计数。新增 $T_i$ 带来的其它标签在上述绝对值上界中已不再出现，积分掉即得原边缘高斯，原钉零密度不变。故价格仍为 **原 piece 价格之积**。空 piece 集时直接以一控制。相同上界与各 $F_b$ 有界给出簇函数有界性，可测性由有界可测插入及原积分支配给出。缩放标签按原式 $\phi_R$，去除标签行列式不变。每点价格的小量、支撑的连接图及长度没有因新标记而改变。

这就逐项给出 [ShipGas.Good](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L1350-L1376) 的假设。取 [GoodOfBounds](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodOfBounds.lean#L1538-L1666) 所需的 $\tau$，此处抽象气体几何和小量先由与 $\ell$ 无关的固定参数选定。由[任意阶 logCoeff_plain 及归一](mark.md#抽象气体层已有任意阶)，得到 (1)。每个标记只需常数乘 $\exp(4\alpha v)$，没有细化层数的损失。

## 末层面相位的浓度

同一个方向的粗面 $p_i$ 取间隔至少十个粗格步的平移，记其数目为 $n$。$V_i$ 是末层相应面相位主值角除以 $E_0$。对任意 $|f_i|\le1$ 的实可测函数及 $|t|\le t_0$，
$$
   \log E_{\rm G}\exp\left(t\sum_i f_i(V_i)\right)
           \le t\sum_i E_{\rm G} f_i(V_i)+ C n t^2.                 \tag{2}
$$
确实，令 $U_i=e^{t f_i(V_i)}-1$，则 $\|U_i\|_\infty\le 2|t|$。从 $E\prod(1+U_i)$ 的分拆展开中提出 $\prod(1+EU_i)$，其余对互不相交、大小至少二的子集求积和，每个子集 $B$ 的价格为 $|\operatorname{cum}(U_i:i\in B)|/\prod_{i\in B}(1+EU_i)$。由 (1)、固定根后逐叶求和及树数公式，全部价格和至多
$$
               n\sum_{k\ge2} (C|t|)^k\frac{k^{k-2}}{k!}
                    \le C'n t^2 .
$$
因为任一标记到其它标记的指数距离权和有统一上界。舍去不交条件取指数，单点项再用有界 Taylor 估计得 (2)。

## 真曲率的同时越窗概率

用 [GG 的 qavN](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L143)，对细格实际曲率 $\mathfrak f=F/g$ 置
$$
             T_i=5^{-N/2}(\mathcal Q_N\mathfrak f)_{p_i}.
$$
此处 $T_i$ 改指随机变量。令 $\mathcal B_i$ 为 $p_i$ 的四个角所需的 [Sm 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L25-L68) 失败。则 $V_i=T_i$ 于 $\mathcal B_i^c$，并存在 $b>0$ 使任一标记子集 $A$ 满足
$$
     \Pr_{\rm G}\Big(\bigcap_{i\in A}\mathcal B_i\Big)
                   \le \epsilon_\ell^{|A|},
        \qquad \epsilon_\ell=C e^{-b/E_0^2}.                       \tag{3}
$$
这是在[单个面并集界](../gauge/coarse.md#回到真曲率)的同一组线性窗上改用全高斯矩母函数。

将末层往细方向第 $j$ 层的一个失败条件写成
$$
       |g(\mathcal Q_{N-j}\mathfrak f)_p|>1/100,
                              \qquad 0\le j\le N .
$$
每个标记在这层至多 $C125^j$ 种选择。由[一次平均算子平方范数至多五](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L72-L100)，线性窗的平方范数至多 $g^2 5^{N-j}=E_0^2 5^{-j}$。每个标记上方的窗都落在四个角下的细块内，不同标记所用细窗不交。指定每个 $i\in A$ 的一个失败窗、层 $j_i$ 和符号，把这些带号窗乘任意非负标量后相加。由[高斯支配 (5)](maxwell.md#定理二分出-coulomb-自能)，矩母函数的对数上界是各平方范数乘相应系数平方之和的一半。逐项优化指数 Markov 界，给同时失败概率上界
$$
              \prod_{i\in A}\exp(-5^{j_i}/(20000 E_0^2)).
$$
每点再对符号、位置及层求和，就是 (3)。

最后由 (3) 展开乘积可得 $\log E_{\rm G} e^{u\sum_i\mathbf1_{\mathcal B_i}}\le n\epsilon_\ell(e^u-1)$，$u\ge0$。对真曲率的和用 $|f_i(T_i)-f_i(V_i)|\le 2\mathbf1_{\mathcal B_i}$，Cauchy–Schwarz 分别使用 (2)、(3)，再换回真均值，得到
$$
 \boxed{\quad
    \log E_{\rm G}\exp\left(t\sum_i f_i(T_i)\right)
       \le t\sum_i E_{\rm G} f_i(T_i)
               +C n(t^2+|t|\epsilon_\ell),\qquad |t|\le t_0/2.
 \quad}                                                            \tag{4}
$$
$\epsilon_\ell$ 在固定物理电荷下仍不为零。它来自把真曲率换成末层面相位，不是由细格单极产生的 $e^{-b/c}$。
