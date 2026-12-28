# 以真实两点窗定标的磁漂移原函数

**研究推导，待复核。** C189 以 [Ca7](../calibration/common.md#固定坐标) 的坐标 $x$ 及共同延拓 $\widetilde F,\Phi$ 为准，$f$ 是[解析替代](../transport/force.md#解析替代与相对配对)。次数 $N$ 取到大于[主化图](../sixshell/divide.md#输入和结论)的最高总重数加二。在同一实球上用 [C187](basis.md#结论)、[C188](twopoint.md#结论) 的 $\widetilde K,H_0,D_F$。令 $g_0$ 为[实际两点窗 (3)](../extended/shape.md#对称三次层的单位)中的全纯标量函数，$g_0(0)=1$。

## 结论

存在 $C^{N,1}$ 实对称正定矩阵 $\mathcal G$ 及局部 Lipschitz 原函数 $U$，满足
$$
 \begin{aligned}
   \mathcal G
     &=\widetilde K^\mathsf T
                    \operatorname{sym}\big(H_0\,g_0(D_F)^{-1}\big)
                                                 \widetilde K,\qquad
         \mathcal G(0)=\mathcal J^{-\mathsf T}\mathcal J^{-1},\\
   \alpha&=\langle\mathcal G\,\widetilde F,dx\rangle,\qquad
                    |\alpha|+|\mathrm d\alpha|\le C |f|,\\
  \boxed{\qquad
       |U(x)|\le C |f(x)|^{1+\delta},\qquad
       \left|U(x_1)-U(x_0)-\int_\gamma\alpha\right|
                         \le C \int_\gamma |f|^{1+\delta} d s
            \qquad}                                                \tag{1}
 \end{aligned}
$$
$\delta>0$，$\gamma$ 为小球内任一从 $x_0$ 到 $x_1$ 的可求长路，$s$ 为弧长。$\mathcal J=J_0^x$。这里 $\widetilde F$ 用检测柱的**实际中心图**延拓，$f$ 只作大小参照。磁层为空时取 $U=0$。

## 对主化的不同重数同时相除

首行的零次由 C187–188 给出，特别有一致正定性。直接证明
$$
                 |\operatorname{skew}(\mathcal G\,D\widetilde F)|
                                                       \le C|f| .    \tag{2}
$$
在 $S$ 的任一实底点 $z$，对任一有限弧 $x=z+y$，$h(x)=0$，逐次系数代入至 $N-1$ 阶。由 C188，$H_0 g_0(D_F)^{-1}$ 已对称，与 $\exp(-\ell D_F)$ 的乘积亦对称。由 $K_z$ 的交织，$\mathcal G(x)D R_z(y)$ 对称。$D R_z(y)$ 正是 $1+D\widetilde F$ 的有限阶代入。故 (2) 左侧取模前的每一项都在这些弧上消失。

如 $h$ 不恒零，在每一张主化图 $\pi$ 中有 $h\circ\pi=s^\nu b(s)$，$|b|$ 一致离零。让 $\mathscr E$ 为 (2) 中任一待估实分量，$\mathscr E\circ\pi$ 至少 $C^{N-1}$。在坐标面 $s_j=0$，取有限弧 $\pi(s+t e_j)$ 至 $\nu_j-1$ 次，恰知该函数沿 $j$ 向的前 $\nu_j$ 个 Taylor 系数为零。每个面上均有同样结论，次数零只用该点本身。沿各变量依次作[一元积分余项](../sixshell/divide.md#已有延拓时只需最高总次数)，共用 $|\nu|$ 次导数，得 $\mathscr E\circ\pi=s^\nu$ 乘有界函数。有限图覆盖及 $|h|\asymp|f|$ 给出 (2)。若 $h$ 恒零，逐实点用零次式即足够。

最后 $\widetilde F=f+o(|f|)$，$D\mathcal G$ 一致有界，故 (2) 给 $|\mathrm d\alpha|\le C|f|$。应用 [C186 (2)](curl.md#结论) 即得末行。选择 $g_0^{-1}$ 是为使单位距二点和[实际定标窗 (1)](../extended/shape.md#对称三次层的单位)精确对应，任何实全纯的可逆函数在这一步也有同样的反对称上盖。
