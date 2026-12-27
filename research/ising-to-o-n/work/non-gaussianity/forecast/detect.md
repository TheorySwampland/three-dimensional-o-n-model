# 从旧端点可否检出上方根谱之外的亏损

**研究推导，待复核。** 在[打乱后的追加费用](shuffle.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点同温周期热力学极限、W、可积二荷纪录上，把普通桥的两端放在同一个可选的严格正磁窗。以下给两种情形下追加引起的旧表总变差正底。先取热力学极限，格距极限沿[四阶型](four.md#四阶型)的共同子列。$K,v,D$ 指原主特征列单位的协方差、主窗和主窗亏损，$\gamma_j$ 为[主窗的磁根参数](profile.md#修正后的独立桥)。

## 结论

在紧化半轴上先取子列
$$
           \nu_R=\frac1D\sum_j\gamma_j^2\,
                  \delta_{\gamma_j/D^{2/3}}\longrightarrow\nu .
$$
这是概率。考虑两类情形。

1. $\nu(\{\infty\})=0$。特别允许所有倒根都为 $O(D^{2/3})$，甚至 $o(D^{2/3})$。
2. $\nu(\{\infty\})<1$ 且在极限磁核 $G$ 内，有一列小球 $B_r$ 满足[三壳检验 (1)–(2)](contact.md#结论)。这包括[正漂移回归](drift.md#结论)中可积纪录的情形。

取任一类，存在严格正的光滑盒窗 $f$、常数 $c>0$，使得按 $f$ 作全部普通桥的两端，$m=\lfloor c D^{-2/3}\rfloor$ 时，
$$
       \boxed{\quad
         \limsup_R
           \|\Lambda_{m;m}^{f}-\Lambda_{m;0}^{f}\|_{\rm TV}>0 .
        \quad}                                                      \tag{1}
$$
$\Lambda_{m;j}^f$ 是指定 $m+j$ 条共表桥后只保留前 $m$ 条的 $2m$ 枚端点，再全部打乱的概率律。只用一根旧实轴。也可以按起、终两列分别打乱。由[旧表的一次和](shuffle.md#结论)，可进一步取子列使 (1) 的距离有严格正的极限，并由同一端点和检出。第一类情形的 $f$ 甚至可在任一预定严格正光滑盒窗的任意光滑邻域内选取。

特别地，在第二类所用的小球条件下，若所有这些加倍实验的旧表边缘都不变到 $o(1)$，则对每个固定 $C$，
$$
                \sum_{\gamma_j\le C D^{2/3}}\gamma_j^2=o(D).
                                                                    \tag{2}
$$
故此时 $\max_j\gamma_j/D^{2/3}\to\infty$。这还未给出 $\sqrt D$ 级的最近根。这里也未证明真实旧表对加倍一定不敏感。

## 改用一枚固定正盒窗

令 $f_R(i)=f(i/R)/\sqrt n$，为简便通常仍写 $f$。先归一 $K(f,f)=1$，用
$$
        A_i=\sqrt{f_i/(Kf)_i},\qquad
          \widetilde Y=A Y,\quad\widetilde K=A K A,\qquad
                 \widetilde v_i=\sqrt{f_i (Kf)_i}.
$$
$A$ 为正对角阵及其对角元。则 $\widetilde K\widetilde v=\widetilde v$，新主模即 $Y_f$，桥的端点权仍为原图的 $f$。$A$ 有固定正上下界，$\widetilde v_i\asymp v_i$，新亏损 $\widetilde D\asymp D$，用正窗比较。说明[实际端点及位移](profile.md#修正后的独立桥)和[打乱的总变差公式 (3)](shuffle.md#结论)在这个单位仍成立。

* [逐点四阶费用](fourier.md#允许主窗在盒界跳跃)原样适用。该处 $F=J U$ 的 $U$ 取固定光滑延拓，其格点 Fourier 系数绝对和一致有界。大盒光滑包络及格差转移只在原图中操作，得到 $S_R(e_i,f;f,f)\lesssim D/\sqrt n$，最后才乘 $A_i$。故[平方根比较及中心矩](slope.md#全部颜色及中心矩)可用。
* [稀疏窗两种比较](sparse.md#同一个界在算子范数与迹中的用法)中，平移副本仍在原图作，先把第二窗改回 $f$，第一窗改成 $A g$。所有球质量、总质量及 $U_r$ 的正列二次型只差有界倍数，因此仍有该处 (1)–(3)。
* [统一高模与低模谱隙](extent.md#结论)只需替换零场核的比较。新核仍有相同的距离幂上界和 $c\widetilde v_i\widetilde v_j$ 下界，故谱隙仍一致。$A$ 与 $\widetilde v$ 的单步相对差为 $O(1/R)$，由 $f$ 光滑和 $K$ 的[一次差分求和](../harmonic/cell.md#在核的两个变量上同时取差分)。因此该处的胞间双差分仍成立。磁核的平方紧性仍成立，因为按格胞嵌入 $A$ 一致趋于极限连续函数，直接用离对角收敛和对角附近的可积幂控制 $Kf$。内部符号簇无需改变，读数乘 $A$ 即可。

余下的径向幂、余腿数展开、报告及独立表换权只用这些结论，故 (1) 的距离趋零等价于
$$
    D^{-1/3}\|\widetilde w_{2m}-\widetilde w_m\|_2\to0              \tag{3}
$$
对所测试的 $f,c$。这里 $\widetilde w$ 是新单位的[响应方向 (1)](profile.md#修正后的独立桥)。

## 看不见位移时的压力

设在一个严格正光滑窗的开集内，对每个固定的 $f$、每个 $c>0$，(3) 成立。由[单腿导数 (5)](profile.md#主模的径向因子)，取整可撤去，依次在 $c/2,c/4,\ldots,c/2^l$ 使用 (3) 并以 $C_f c\,2^{-l}$ 支付最后一段，再送 $l\to\infty$，有
$$
   \|\widetilde w_{cD^{-2/3}}-\widetilde v\|_2=o(D^{1/3}).
$$
同一导数界允许 $c$ 在格距极限前趋于任一固定正值。

下文测试窗不再事先归一。给定 $u>0$，令 $s=u D^{-2/3}$，定义
$$
       F_R(u,f)=\frac{s K(f,f)
                     -\log\mathbb E e^{\sqrt{2s}Y_f^1}}{s^2 D}.
$$
该式在有界的非负窗上关于窗的一致范数有统一 Lipschitz 界。事实上沿测试 $g$ 的导数为
$$
   \partial_g F_R(u,f)
           =\frac{2}{sD}\left\{K(g,f)
                 -\frac{\mathbb E_{\sqrt{2s}f}Y_g^1}{\sqrt{2s}}\right\}.
                                                                    \tag{4}
$$
对 $g\ge0$，括号在 $0$ 和 $s\,S_R(g,f;f,f)$ 之间，由[单腿根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)。后者以同一有界体窗的四阶亏损控制，再拆正负即可。

写 $V=K(f,f)$。对严格正的固定 $f$，用 $f/\sqrt V$ 作对角变换，取 $y=s V$，则 (4) 的第二项在大括号内恰是
$$
       \sqrt V\,\widetilde a_y
                  \langle A^{-1}g,\widetilde w_y\rangle .
$$
所以若 $G(g,f)=0$，有 $\partial_g F_R(u,f)\to0$。确实以 $\widetilde v$ 换 $\widetilde w_y$ 后仅余 $(1-\widetilde a_y)K(g,f)$，其中 $1-\widetilde a_y=O(s D)$，$K(g,f)=o(1)$。替换误差为 $o(D^{1/3})=o(sD)$。

于是沿任意分段光滑的严格正窗路径，若处处在测试范围内且 $G(f,f)$ 不变，则两端的 $F_R$ 之差趋零。在路径上积分 (4) 即可，使用上面的统一 Lipschitz 界。测试范围允许乘任一正常数，因为 (3) 先把窗按方差归一。任意两个严格正且极限方差相同的窗，可以先线性插值再按 $G$ 归一连接。在只测试邻域的情形，对中心的足够小邻域应用这一论证。

## 四阶费用没有逃逸的情形

对固定严格正光滑窗 $f$，沿 $Y_f^1$ 定义根参数 $\gamma_j(f)$。降序计有
$$
                    \gamma_j(f)\le C_f\gamma_j .
$$
事实上 $f\le C v$，在[实锥的两方向压缩](cone.md#实锥上一根自由指标)中每一个奇异值均不增。沿纯时间方向，正负两侧根合计的第 $2j$ 个倒根模为 $\sqrt{\gamma_j(f)/2}$，固定序号的值由多项式逼近传给极限。若 $f\ge c v$，反向比较也成立。

若 $\nu(\{\infty\})=0$，则对每枚所测窗，令 $u\downarrow0$ 有
$$
            \lim_{u\downarrow0}\limsup_R
              |F_R(u,f)-d(f)/2|=0.
$$
这是因为单根的相对因子为
$\psi(s\gamma_j(f))$，$\psi(x)=(x-\log(1+x))/x^2$，$0\le\psi\le1/2$，$\psi(0)=1/2$。上述逐根比较把各窗 $\gamma_j(f)^2/D$ 在 $\gamma_j(f)/D^{2/3}$ 上的分布统一到无逃逸的尾界。先对有界部分送 $u\downarrow0$ 即得。若 (3) 在某个邻域内处处成立，上一节就迫使 $d(f)/G(f,f)^2$ 在一个小邻域内常数，违反[每个开集的无界比值 (2)](radial.md#结论)。这证明第一类。

## 任意剂量的二次差商

要只保留部分根质量，以下直接控制 $F_R$ 的二阶导数。任意零场铁磁球面图，$f,g$ 非负，记
$$
         M=S_R(f,f;g,g),\quad H_1=S_R(f,f;f,g),\quad
                               H_3=S_R(g,g;f,g).
$$
对 $s>0$ 有
$$
         \boxed{\quad
              |\partial_g^2 F_R(u,f)|
                  \lesssim (M+\sqrt{H_1 H_3})/D .
               \quad}                                               \tag{5}
$$
这里 $s=u D^{-2/3}$，$D$ 仅作正单位。实际上
$\partial_g^2 F_R=2(K(g,g)-C_t(g,g))/(sD)$，$t=\sqrt{2s}$，$C_t$ 是 $tY_f^1$ 下的纵向协方差。

在[纵轴二窗的实对称行列式](first.md#只在纵向用真实方差)中，沿 $f,g$ 的两块记 $D_0,E$，过渡矩阵为 $J$。用
$$
             E_t=E-\mathrm i t J(I+\mathrm i t D_0)^{-1}J^\top ,
                \qquad C_t(g,g)=\lim\Re\operatorname{tr} E_t^2 .
$$
减去零场后取实部，线性交叉项除以 $t^2$ 的绝对值至多
$$
  2|\operatorname{tr}EJ D_0(I+t^2 D_0^2)^{-1}J^\top|
                   \le2\|EJ\|_{\rm HS}\|J D_0\|_{\rm HS},
$$
平方项除以 $t^2$ 至多 $\|J\|_{\mathfrak S_4}^4$。由[三同一异的迹公式](../duplicate/third.md#过渡矩阵的另一项求和)，上述两范数的平方分别趋于 $H_3/2,H_1/2$。又
$$
      2\|J\|_{\mathfrak S_4}^4+
               4\operatorname{tr}(D_0 J^\top E J)
                     \longrightarrow M+2 S_R(f,g;f,g)
$$
用[同轴的三种配对](../summable/average.md#两对变量的正性)。末项的混排式至多为 $\sqrt{H_1H_3}$，迹的交叉项再用同一 Cauchy。合并即证 (5)。

## 有近场消失时的部分根质量

假设 (3) 对所有严格正光滑盒窗和 $c>0$ 成立。取常数正窗 $f_*$，使 $G(f_*,f_*)=1$。在紧化半轴上令 $D^{-1}\sum_j \gamma_j(f_*)^2\delta_{\gamma_j(f_*)/D^{2/3}}$ 沿进一步子列收敛到 $\widetilde\nu$。因 $\nu(\{\infty\})<1$，逐根双向比较给 $\widetilde\nu([0,\infty))>0$。固定 $u>0$，由上面的等方差路径，对每一枚非负光滑窗 $f$ 都有
$$
 \begin{aligned}
       \lim_R F_R(u,f)&=H(G(f,f)),\\
       H(a)&=\int a^2\psi(uax)\,d\widetilde\nu(x),\qquad
        H'(a)=\int\frac{a}{1+uax}\,d\widetilde\nu(x)>0
                                            \quad(a>0).
 \end{aligned}                                                       \tag{6}
$$
第一式先对严格正窗与 $\sqrt{G(f,f)} f_*$ 比较，再用 Lipschitz 界去掉严格正性。无穷远处被积函数取零。$H''(a)\ge0$ 也由积分立即可见。

取严格内支非负光滑 $f$，其在一小球邻域严格为正，$G(f,f)=1$。在该邻域取[内尺度的方差一小丘](radial.md#任意多枚磁窗的合并) $g=g_r$，沿本节的小球列。对于每个固定 $r$，在 $f+z g$ 的非负小区间上用 (5)。以零点的对称二阶差商取格距极限，再送差商步长趋零，右侧由归一四阶多项式的系数收敛给出。因此
$$
      2H'(1)\le
        \left.\partial_z^2 H(G(f+z g,f+z g))\right|_{z=0}
          \lesssim M_r+\sqrt{L_{1,r}L_{3,r}},
$$
其中 $M_r,L_{1,r},L_{3,r}$ 分别是 $M,H_1,H_3$ 除 $D$ 后的极限。

由[三壳检验 (3)](contact.md#结论)有 $M_r=o(1)$。写 $p(r)=\int_{B_r}G$，$q(r)=r^3/p(r)$。由[光滑大窗的单腿密度](four.md#一条光滑大窗)，$L_{1,r}\lesssim\int g_r\lesssim\sqrt{q(r)}$。另用[两次报告 (1)](four.md#结论)，$L_{3,r}\lesssim\|G g_r\|_\infty M_r\lesssim M_r/\sqrt{q(r)}$。故整个右端趋零，与 (6) 矛盾。这证明第二类。若 (2) 对某个 $C$ 不成立，取其有正质量的子列，再取紧化极限便适用第二类，所以亦得 (2)。
