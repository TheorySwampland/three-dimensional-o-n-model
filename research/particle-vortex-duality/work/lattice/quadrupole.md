# 一枚中性点对的二阶球谐检验

**研究定理，推导待复核。** 取[有序点单极的磁通投影](photon.md#结论)及[去相位点场](shifted.md#中心酉元的相位)的任一整数荷 $b\ne0$，平台 $a_b^2>0$。任意固定实齐次质量，可微点或指定单侧真空。在[磁通词判据](witness.md#结论)中，若另允许用**一枚中性点对**为探针，可以将所需的球谐次数固定为二。此时无需热磁真空只由磁通生成，仍须其与 $\mathcal H_0$ 一致。

## 结论

取 $e_0$ 作时间，$e_1$ 为一根空间单位轴。对 $s>0$ 定义
$$
     Y_s=\mathsf m_{-b}(s e_1)\,\mathsf m_b(0),\qquad
     P(\omega)=\omega_0\omega_1,\qquad
     \alpha_b=\frac{b a_b}{c_e^2 w}.
$$
以 $n$ 为任一单位向量，$\partial_0$ 指对 $X$ 的第零分量求导。置
$$
 \begin{aligned}
    C_s(X)&=a_b^{-1}\lim_{L\to\infty}
                  \langle\mathsf m_b(X)\mathsf m_{-b}(L n)Y_s\rangle
                                     -a_b S_b(s),\\
    d_b(s)&=\lim_{R\to\infty}R^3\int_{S^2}P(\omega)
                \big[\partial_0 C_s(R\omega)
                         -\alpha_b \langle J_0(R\omega)Y_s\rangle\big]
                                                         d\omega .
 \end{aligned}                                                       \tag{1}
$$
 球面取面积测度，$J=*F/(2\pi)$。这些极限存在，$d_b$ 在 $(0,\infty)$ 实解析，且
$$
  \boxed{\quad
       \lim_{s\to\infty}\frac{d_b(s)}s
             =-\frac{a_b}{5}\,\sigma_b^\perp(\{0\})
             =-\frac{b^2a_b^3}{5}
                         \left(\Lambda_b-\frac1{c_e^2 w}\right).
           \quad}                                                  \tag{2}
$$
特别下列各项等价。

1. $\Lambda_b=1/(c_e^2 w)$。
2. 对全部 $s>0$ 有 $d_b(s)=0$。
3. 在任一固定非空开区间上 $d_b$ 恒零。也可只要求它在一列不同的、趋于某个严格正有限值的间距上为零。

因此若等号不成立，$d_b(s)$ 除孤立零点外处处非零，并在全部充分大的间距为负。未证明它在某个给定间距取特定值。公式先在每个 $s$ 上送反荷，再送带球谐的观察半径，最后才送 $s$，没有把三种极限合并。

## 质量零部分选出的球谐

以[去相位点标号](shifted.md#中心酉元的相位)读 $Y_s=A_b(s e_1) A_{-b}(0)$。其余中心相位完全相消，$C_s(X)=\langle F_{-b}(X)Y_s\rangle$。用 $Y$ 代 $Y_s$ 时，记
$$
       D_Y(X)=\partial_0\langle F_{-b}(X)Y\rangle
                                  -\alpha_b\langle J_0(X)Y\rangle .
$$
 对 $Y$ 取这些点的任一中心化乘积或其线性组合。在分离外图中可对 $D_Y$ 直接用[球谐和质量零 (5)–(6)](witness.md#球谐平均准确选出质量零)。其输入是任一选定法向下的有界正余量制备、谱锥及各图相合。前两项对上述点词由正时间板给出，相合由[远反荷式 (2)](shifted.md#中心酉元的相位)给出。用任意有限个法向盖住球外区域即可，法向可预先避开与 $e_1$ 正交的方向。记 $D_Y^{(0)}$ 为中间平移谱只留 $H=|P|>0$ 的部分，有
$$
     d(Y):=\lim_{R\to\infty}R^3
                   \int P(\omega)D_Y(R\omega)\,d\omega
        =R_0^3\int P(\omega)D_Y^{(0)}(R_0\omega)\,d\omega            \tag{3}
$$
对每个足够大的固定 $R_0$ 成立。尤其 $d_b(s)=d(Y_s)$。

对任意 $s$ 的小紧邻域，$R_0$、法向和球面分片都可共同取得。各片上把 $s$ 的变化写成正间隙中的时间和横向位移。各点先分出固定余量作有界板，剩下传播在谱锥给定的小复邻域内有界全纯，质量零投影范数至多一。由 (3) 在固定球面积分，即得 $s$ 的实解析性。这一步无需对 $R\to\infty$ 的式子直接求导。

若 $\sigma_b^\perp(\{0\})=0$，则[原时间图中的差向量 (7)](witness.md#为什么检验一份固定开球就够)为零。此处两枚探针可共用平移过的镜面，等时互离用原反射平方连续性即可。所以对每个固定 $s$，$D_{Y_s}^{(0)}$ 在负时间的球外开片恒零。它在整个球外调和，故恒零，证明第一项推出第二项。

## 一对点拉开以后的系数

写 $z=s e_1$，精确分解
$$
    Y_s=a_b^2+a_b F_b(z)+a_b F_{-b}(0)+F_b(z)F_{-b}(0).
                                                                    \tag{4}
$$
常量项没有贡献。$F_{-b}(0)$ 项的 $D$ 是径向标量的第零分量导数减径向向量的第零分量，全由共同旋转得到，它在每个半径都与 $P$ 正交。对 $F_b(z)$ 项则有
$$
 \begin{aligned}
    \langle F_{-b}(X) F_b(z)\rangle
                        &= S_b(|X-z|)-a_b^2,\\
    \langle J_0(X) F_b(z)\rangle
                        &= b a_b\,\partial_0 G_0(X-z),
                        \qquad G_0(Y)=\frac1{4\pi|Y|}.
 \end{aligned}
$$
第二式是[单枚荷 $-b$ 的精确平均磁通](photon.md#一枚磁通与远处的反荷)。由[正交谱余项 (1)](photon.md#结论)，
$$
           D_{F_b(z)}^{(0)}(X)
                        =\sigma_b^\perp(\{0\})\,\partial_0 G_0(X-z).
$$
确实先在严格负时间图对 Laplace 表达求导，它不改质量。其它球外图按相合性延拓。固定 $s$，$R\to\infty$ 时
$$
       \partial_0 G_0(R\omega-z)
         =-\frac{\omega_0}{4\pi R^2}
               \left(1+\frac{3s\omega_1}{R}+O_s(R^{-2})\right).
$$
因 $\int_{S^2}\omega_0^2\omega_1^2\,d\omega=4\pi/15$，得到
$$
                 d(F_b(z))=-\frac{s}{5}\sigma_b^\perp(\{0\}).       \tag{5}
$$

下面检验最后的乘积。令 $R_0=C s$，$C$ 是足够大的固定常数。对每个 $\omega$ 选一法向 $e$ 使
$$
                e\cdot\omega<-1/2,\qquad |e\cdot e_1|>1/4 .
$$
可用有限份开片，法向不依赖 $s$。在该法向，$R_0\omega$ 处单点与另外两点按时间有 $\gtrsim s$ 的空带，另两点也有 $\gtrsim s$ 的时间间隔。镜面可令两端到面的距离都至少 $s$。同一选择在所需球外成立，可先选略小的球外起点以便 (3) 使用 $R_0$。

含 $\partial_0 F_{-b}$ 或 $J_0$ 的一端范数为 $O(s^{-3/2})$，如[导数腿估计](witness.md#反荷送远与任意法向的传播)。含两枚 $F$ 的一端范数由[中心化四点 (4)](shifted.md#任意中心化多点的首项)为 $o(s^{-1/2})$。这些估计在所选有限组片上一致，也适用于插入正交投影以后，故
$$
       \sup_\omega|D_{F_b(z)F_{-b}(0)}^{(0)}(R_0\omega)|=o(s^{-2}).
$$
公式 (3) 遂给 $d(F_b(z)F_{-b}(0))=o(s)$。代入 (4)–(5) 得 (2)。若 $d_b$ 在第三项所给间距上为零，实解析性给处处为零，(2) 强迫余原子消失。这也证明等价判据。
