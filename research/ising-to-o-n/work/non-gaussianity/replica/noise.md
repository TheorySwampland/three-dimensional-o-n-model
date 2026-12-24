# 整盒报告的对数似然矩与任意阶后验张量

**研究推导，待复核。** 三维最近邻零场铁磁球面模型，任意固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的全格态。只在 $1<\rho<3/2$ 的[可积二荷纪录](../polar/moment.md)上工作。这里把 XY 的[整盒熵](../posterior/entropy.md)和[自适应预测](../posterior/prediction.md)迁到全部 $N$ 轴。新输入是对数似然的全阶控制，从而可对所有固定阶后验矩取 Hilbert–Schmidt 范数。这里有反射几何及球面模型的全词估计，和[只用一项亏损的有限图结论](weak.md)的前提不同。

## 结论

在一个固定有界长方体的 $R$ 倍格点盒上，取 $U=(\sqrt2\,s_i/\sqrt{R^3 g_R})_i$ 的全部实坐标，$A=\mathbb E UU^{\mathsf T}$。给出 $Y_t=\sqrt t\,U+Z$，其中 $Z$ 是独立标准高斯，$L_t$ 为其相对标准高斯的密度。任意固定 $T<\infty$ 和 $1\le r<\infty$ 有
$$
                \boxed{\quad
         \sup_{R,\ 0\le t\le T}\mathbb E|\log L_t(Y_t)|^r<\infty .
                \quad}                                              \tag{1}
$$
此式不需要 W。在 W 下，$\mathcal L(Y_t)$ 与 $\mathcal N(0,I+tA)$ 的总变差、从前者到后者的相对熵均趋零，关于 $0\le t\le T$ 一致。

进一步允许任意有限步自适应线性报告
$$
        Y_j=B_j U+Z_j,\qquad \tau=\sum_j B_j^{\mathsf T}B_j\preceq T I .
$$
$Z_j$ 为新的独立标准高斯，$B_j$ 可看此前报告及独立种子，允许提前停止。记 $\mathcal F$ 为最终记录，$\mathbb E_{\rm G}[\ \cdot\mid\mathcal F]$ 表把先验换成 $\mathcal N(0,A)$ 后在同一记录处作回归。若 W 成立，对任意固定正整数 $k$ 和任意固定 $1\le r<\infty$，有
$$
 \boxed{\ \mathbb E
 \left\| \mathbb E[U^{\otimes k}\mid\mathcal F]
         -\mathbb E_{\rm G}[U^{\otimes k}\mid\mathcal F]
 \right\|_{\rm HS}^{\,r}\longrightarrow 0 .\ }                       \tag{2}
$$
这里对所有位置和实色按计数测度取张量二范数，对试验一致。例如读一根轴后，其余实轴的二点矩阵都在该范数及全部固定矩下回到先验。可以用全部报告选择任意范数一的张量来测试。此结论按 $R^3 g_R$ 给精度单位，不包括 $R^3 b_R^2$ 的倒数。

## 薄层的对数似然

先证 (1)。固定足够小的相对层厚 $l$，沿第一坐标每周期 $l$ 删比例 $\delta$ 的间隙，作均匀平移，$0<\delta\le1/2$。保留处的对数似然记作 $\ell_*$，仍以独立标准高斯为参考。下证
$$
             \mathbb E|\ell_*|^r\le C_{T,r}\delta^{-C_r}
                                                                    \tag{3}
$$
关于平移一致，允许 $\delta$ 依赖 $R$。

与[反射薄层](../mirror/layer.md#反射后只消去内部配对)一样，每一保留层取前一保留层的最后格面为反射面，第一层可取盒外较远的面。条件于该面及过去的全部真自旋，以 $P$ 表此条件期望，$D$ 为下一层。将 $P$ 后的平方写成[反射词的期望](../../ising-ii/plane.md)。本页因 $\rho<3/2$，无须另作 Wick 排序。具体地，给定真过去的该层报告对标准高斯的条件密度 $q$ 满足
$$
       \mathbb E\int q^2\,d\gamma
         =\sum_{m\ge0}\frac{t^m}{m!}
                            \mathbb E\|P(U_D^{\otimes m})\|_{\rm HS}^2 .
                                                                    \tag{4}
$$
这是独立高斯似然的 Hermite 展开。每个 $2m$ 腿的实色词由单轴同位置的词上控，因球面配对展开中合并实色仅增添非负项。用[同平面积和式 (1)](../discovery/charge.md#带重数的两端)把单轴展开成平衡复词再配对，至多付 $C_N^m$ 乘全部配对的普通二点乘积之和，颜色求和也吸入此常数。

把每点与其镜像合成单个位置变量，在 $R^{-3}$ 格体积测度下，每条配对边的核由[普通增长](../discovery/tilt/leg.md#普通点的高阶预测和差分)上控为
$$
               C\max(R^{-1},|x-y|_\infty)^{-\rho}
$$
或其跨面版本。跨面时也能用同一上界，且所配点至镜像的相对距离至少 $\delta l$。每变量有两条半边，配对后分成圈。单点圈费用至多 $C_l\delta^{-\rho}$。其余长度 $j\ge2$ 的圈都可按上面的同一个核计费。该核在 $D^2$ 上的 Hilbert–Schmidt 范数至多 $C\sqrt l$，因 $2\rho<3$，固定第一点后平方的积分一致有界，再积第一点付层体积。故一圈至多 $C^j l^{j/2}$。这里先取 $R\ge1/l$，其余有限个尺度由信号有界处理。

有 $a$ 个单点圈、余下 $b=m-a$ 个变量时，配对数至多 $\binom ma 2^b b!$。在 (4) 代入，取 $C_N T\sqrt l$ 充分小，就有
$$
             \mathbb E\int q^2\,d\gamma\le\exp(C_{T,l}\delta^{-\rho}).
$$
只给以往各层的报告时由 Jensen 仍成立。因此各层的条件对数似然在真实律下，右尾有此常数乘 $e^{-x}$ 的上界，左尾至多 $e^{-x}$。按尾积分并用有限层相加即得 (3)。

## 补足间隙时的高阶估计

改用等效的布朗报告，令
$$
         \ell(t)=\log L_t(Y_t),\qquad
         m_t=\mathbb E[U\mid Y_t],\qquad F_r(t)=\mathbb E|\ell(t)|^r .
$$
在这个耦合中 $m_t$ 是向量鞅。由[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)，在真实律下
$$
            \ell(t)=M_t+D_t/2,\qquad
          [M]_t=D_t=\int_0^t\|m_s\|^2\,ds .
$$
可直接对指数似然积分的对数用 Itô 公式。由鞅平方函数不等式，
$$
     \mathbb E D_t^r\le C_r(1+F_r(t)),\qquad
         \mathbb E\|m_t\|^{2r}
              \le C_r h^{-r}(1+F_r(t+h)),\qquad h>0 .               \tag{5}
$$
首式中鞅贡献至多 $C_r\mathbb E D_t^{r/2}$，可吸收。次式在 $[t,t+h]$ 对 $\|m_s\|^2$ 取条件均值再作 Jensen。

对一次固定的平移，记 $S$ 为缺口坐标。先看完其余处，再在 $S$ 上从零到 $t$ 报告，$\ell(t)-\ell_*$ 就是这一段的条件对数似然。仍用上面的鞅表示，二次变差为该段中 $\|\widehat U_S\|^2$ 的积分。用鞅平方函数、时间 Jensen 和末时投影，
$$
          \mathbb E|\ell(t)-\ell_*|^r
                     \le C_{T,r}(1+\mathbb E\|(m_t)_S\|^{2r}) .
$$
全部读完的联合律不依赖平移。对平移平均时，每个坐标落在缺口的概率为 $\delta$，且
$\|(m_t)_S\|^{2r}\le\|m_t\|^{2r-2}\|(m_t)_S\|^2$。由 (3)、(5)，在 $t+h\le T+1$ 有
$$
     F_r(t)\le C\delta^{-C_r}+C\delta h^{-r}(1+F_r(t+h)).
$$
取 $\delta=c h^r$ 使最后系数至多 $1/2$。从任意 $t\le T$ 开始，逐次用步长 $h_j=c_0/(j+1)^2$，令步长总和至多一。各次首项增加至多为固定多项式，乘 $2^{-j}$ 可和。固定 $R$ 时 $[0,T+1]$ 上各矩有限且有界，故末项趋零，证明 (1)。

## 从定阶张量到总变差

以下假设 W。记 $U^{\rm G}\sim\mathcal N(0,A)$。各固定阶有
$$
          \|\mathbb E U^{\otimes k}
                -\mathbb E (U^{\rm G})^{\otimes k}\|_{\rm HS}=o(1).
                                                                    \tag{6}
$$
确实[分离核](../tensor/domain.md#分离核和磁源)有局部一致的解析子列。在所有点分离时 W 识别其极限为 Wick 配对。去对角用 (4) 所用的配对上界，每个普通标签只入一个因子，$(2+\epsilon)\rho<3$ 时各配对乘积在格体积下有一致的 $2+\epsilon$ 阶界。因而平方一致可积。这也是[固定阶收敛](../saturation/newton/match.md#固定阶系数的二阶收敛)无根时的情形。相同论证给 $\|A\|_{\rm HS}=O(1)$。

取 $T'>T$，记 $P$ 为 $Y_{T'}$ 的律，$Q=\mathcal N(0,I+T'A)$。由 (1)，$P$ 关于标准高斯一致绝对连续，即参考概率趋零的事件在 $P$ 下的概率也趋零。标准高斯关于 $Q$ 也有此性质，因为其相对熵至多 $C_{T'}\|A\|_{\rm HS}^2$，由逐特征值计算。故 $P$ 关于 $Q$ 一致绝对连续。

对任意固定次数 $m$ 的多项式 $J$，有一致的
$$
          |\mathbb E_P J-\mathbb E_Q J|
                          \le o_m(1)\|J\|_{L^2(Q)}.                 \tag{7}
$$
事实上按 $Q$ 白化后的 Hermite 次数展开。未白化的生成函数对 $P-Q$ 取平均是
$$
   e^{-T'a^{\mathsf T}A a/2}
       \big(\mathbb E e^{\sqrt{T'}\,a\cdot U}
               -\mathbb E e^{\sqrt{T'}\,a\cdot U^{\rm G}}\big).
$$
每个固定次数的系数张量由 (6) 与 $\|A\|_{\rm HS}=O(1)$ 趋零，白化为压缩。对各阶用 Cauchy 即得。

从强精度 $T'$ 降到 $T$，对任意模至多一的测试 $\phi$，记
$$
     J_*(y)=\mathbb E_Z\phi\left(\sqrt{T/T'}\,y
                                  +\sqrt{1-T/T'}\,Z\right).
$$
在 $Q$ 下按 Hermite 展开截到 $m$ 阶，记为 $J$。有 $\|J\|_{L^2(Q)}\le1$ 和 $\|J_*-J\|_{L^2(Q)}\le q^{m+1}$，其中 $q<1$ 一致。确实在 $A$ 的特征基上，输入与输出分别白化后逐坐标为独立高斯对，相关系数平方为
$$
               (T/T')(1+T'\lambda)/(1+T\lambda)
$$
且 $0\le\lambda\le\|A\|_{\rm op}=O(1)$。阶数为 $j$ 的 Hermite 项至多乘 $q^j$。由 (7) 用于 $J^2$，有 $\mathbb E_P J^2\le1+o_m(1)$，这里用高斯多项式的定阶超收缩控制 $Q$ 下的四阶矩。$|J_*-J|$ 超过固定小数的概率在 $Q$ 下随 $m$ 一致趋零，故在 $P$ 下也如此。由二阶界作 Cauchy，先送 $R$ 再送 $m$，得两律下的截断误差均在一阶矩趋零。再用 (7) 比较 $J$，即得 $T$ 处的总变差结论。

真报告相对匹配高斯的对数似然在真实律下二阶矩一致有界。确实相对纯噪声的部分用 (1)，匹配高斯相对纯噪声的对数在纯噪声下由 $\|A\|_{\rm HS}=O(1)$ 有一致指数尾，按下节移到真实律即得。总变差趋零迫使对数似然比在真实律下依概率趋零，故熵也趋零。两项都可再降精度，给出一致性。

## 多取一份独立报告

把全盒 $T I$ 的报告和另一份独立噪声、精度 $I$ 的报告同时给出。它们合起来等价于全盒 $(T+1)I$ 报告加一份独立标准噪声。在第一份上用[逐步模拟](../posterior/prediction.md#一个强观测可以模拟整个试验)得到任意所述自适应记录 $\mathcal F$。此模拟对真实先验和高斯先验用同一个核，对纯噪声输入亦然。

有一条统一的移测度估计。若读数 $J$ 在纯噪声下有 $C e^{-c x^\alpha}$ 的尾，则在真实律下的全部固定阶矩一致有界。确实阈值 $x$ 的尾至多为
$$
         \Pr_{\rm true}\{\log L_{T+1}>c x^\alpha/2\}
                                  + C e^{-c x^\alpha/2},
$$
由 (1) 可取任意多项式衰减。匹配高斯也有同样的结论，因为相对纯噪声的对数似然在匹配高斯下亦有一致指数尾，仍用 $\|A\|_{\rm HS}=O(1)$。

令 $D$ 是由 $\mathcal F$ 选定的范数至多一的对称 $k$ 张量，第二份报告记为 $W$。用 $H_k$ 表标准高斯 Hermite 张量，即 $e^{a\cdot W-|a|^2/2}$ 的 $k$ 阶导数在零处的值。则
$$
       \mathbb E[\langle D,H_k(W)\rangle\mid\mathcal F]
                =\langle D,\mathbb E[U^{\otimes k}\mid\mathcal F]\rangle .
$$
在纯噪声下给定 $\mathcal F$ 后，左侧读数在取条件均值前的二阶矩至多 $k!$，由高斯超收缩有 $C_k e^{-c_k x^{2/k}}$ 的尾，故可用上述移测度估计。取 $D$ 为真实后验矩张量的单位方向，由 Jensen 得后验矩的范数在真实律下有全部固定阶矩界。

高斯后验均值为
$$
        m^{\rm G}=H\sum B_j^{\mathsf T}Y_j,\qquad
                     H=(I+A\tau)^{-1}A,\qquad 0\preceq H\preceq A.
$$
在纯噪声下 $\|m^{\rm G}\|$ 有一致高斯尾。确实
$m^{\rm G}=(I-H\tau)A\sum B_j^{\mathsf T} Z_j$，前因子有界，后项每个坐标是条件高斯鞅和，第 $i$ 个的累计条件方差至多 $T(A^2)_{ii}$。故其任意 $q\ge2$ 阶范数至多 $C\sqrt{qT(A^2)_{ii}}$，按平方和相加即可。用 Wick 公式及 $\|H\|_{\rm HS}\le\|A\|_{\rm HS}$，高斯后验张量的范数在纯噪声下也有伸展指数尾。

最后取 $D$ 为两份后验张量之差的单位方向，零处取零。真实律下两者距离的一阶矩就是
$$
    \mathbb E\big\langle D,\ H_k(W)
                         -\mathbb E_{\rm G}[U^{\otimes k}\mid\mathcal F]
                                      \big\rangle .
$$
匹配高斯报告下此式为零。被积量在两律下均有全部固定阶矩界，联合报告总变差趋零，故上式趋零。用已得的范数矩界插值即得 (2)。
