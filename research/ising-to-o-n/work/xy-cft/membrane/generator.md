# 两面加法公式的无穷小项

**条件定理，研究推导待复核。** 使用[整面预测的有框极限](limit.md)中的三维自由 XY、$\beta_\chi$、W、U，及整面空间 $\mathcal H$、磁词预测 $\mathcal V$ 和 $P_t=e^{-tH}$。$B_s$ 为该文的法向反对称型。本页把完整的磁场共形协变降到**一个与间距无关的反对称双线性型为零**。尚无消去该型的估计。

## 平移光滑的测试

取实线性空间
$$
        \mathcal W=\operatorname{span}
          \left\{f_\rho=\int_0^\infty \rho(u)P_u f\,du:
                   f\in\mathcal V,\quad
                    \rho\in C_c^\infty((0,\infty);\mathbb R)\right\}.
$$
每项是一个单侧磁词整体沿远离边界方向平移后，对平移量作光滑平均。其代表可在距面有正距离处读取。$\mathcal W\subset\mathcal V$，含常数，并在 $\mathcal H$ 稠密。$P_t$ 保持 $\mathcal W$，且 $H f_\rho=f_{\rho'}$。对给定的 $f_\rho$，若 $|v|$ 小于支撑到零的距离，仍可按 $\rho(\cdot-v)$ 定义 $P_v f_\rho$，包括负 $v$。若同一向量有不同代表，由 $P_t$ 的单射性，它们在共同定义域上给同一负时向量。

对 $f,g\in\mathcal W$ 定义
$$
                    D(f,g)=\lim_{s\downarrow0}\frac{B_s(f,g)}s .
$$
则极限存在，有
$$
  \boxed{\begin{aligned}
            D(f,g)&=-D(g,f),\qquad D(f,1)=0,\\
            B_s(f,g)&=\int_0^s D(P_u f,P_{s-u}g)\,du,\quad s>0 .
  \end{aligned}}                                                     \tag{1}
$$
$D$ 不变于两端共同的切向平移和以面上一点为心的同时伸缩。它在固定模板上对两平移测试各为一阶以内的分布，具体界见下式 (2)。并有以下等价关系。
$$
              \boxed{\quad D|_{\mathcal W\times\mathcal W}=0
                           \quad\Longleftrightarrow\quad
                         \text{全部磁矩共形协变}.\quad}             \tag{2a}
$$
这里没有使用 $D$ 在全体二阶单位球上的有界性，也未将它当作自伴或反自伴算子。

## 从正间距求一次项

固定 $f,g\in\mathcal W$，取 $a>0$ 使 $P_{-v}g$ 在 $0\le v\le3a$ 有上述共同代表。取 $\psi\in C_c^\infty((a,2a))$，积分一。由[加法公式 (1)](limit.md#单侧磁词与结论)，对 $0\le h<a/2$，
$$
 \begin{aligned}
 B_h(f,g)
   &=\int_0^\infty \psi(t)
           [ B_{t+h}(f,P_{-t}g)-B_t(P_h f,P_{-t}g)]\,dt\\
   &=\int_0^\infty \left[\psi(v-h) B_v(f,P_{h-v}g)
                           -\psi(v) B_v(P_h f,P_{-v}g)\right]\,dv .
 \end{aligned}
$$
各平移测试在共同紧集内光滑变化，导数仍用有限测度平均表示。正间距 $a/2\le v\le 3a$ 上，$B_v$ 由[极限试验 (3)](limit.md#极限试验)按这些测度的全变差一致有界。故可对 $h$ 连续取任意固定次导数。一次项是
$$
 \boxed{\begin{aligned}
 D(f,g)=\int_0^\infty &\big\{-\psi'(v)B_v(f,P_{-v}g)\\
          &+\psi(v)[B_v(Hf,P_{-v}g)-B_v(f,H P_{-v}g)]\big\}\,dv .
 \end{aligned}}                                                      \tag{2}
$$
右端与 $\psi$ 无关。若 $f=f_{0,\rho},g=g_{0,\sigma}$ 是两份给定模板 $f_0,g_0$ 的平移平均，测试支撑落在固定正紧区间内，则
$$
    |D(f,g)|\le C\big[\|\rho\|_1\|\sigma\|_1
               +\|\rho'\|_1\|\sigma\|_1+\|\rho\|_1\|\sigma'\|_1\big].
$$
常数取决于模板和支撑区间。上式的 $h$ 微分也给 $B_h(f,g)=hD(f,g)+O_{f,g}(h^2)$，对模板再作一段有界的正时间平移时一致。

用加法公式将 $[0,s]$ 等分成步长 $h=s/m$ 的 $m$ 段，有
$$
            B_s(f,g)=\sum_{j=0}^{m-1}
                     B_h(P_{jh}f,P_{s-(j+1)h}g).
$$
代入上述展开，误差至多 $C_{s,f,g}m h^2$。由 (2) 的连续性取 Riemann 极限，得 (1)。其它两个等式由 $B_s$ 相应性质直接传入。

切向平移不变性来自框中心的任意性和生成元移心只差相似速度。对伸缩，记 $U_\lambda f$ 在 $\lambda^\Delta\Phi(\lambda\,\cdot)$ 上按 $f$ 的原定义读取。整面事件域也按同一伸缩变换。则
$$
            P_{\lambda s}U_\lambda=U_\lambda P_s,\qquad
            B_{\lambda s}(U_\lambda f,U_\lambda g)
                                     =\lambda B_s(f,g).
$$
第一式由整面投影给出。第二式在极限试验中扩大所有长度 $\lambda$ 倍，$K_e$ 变分乘 $\lambda$。板宽和白表的自然长度同标准取法只相差固定倍数。该文[共同扩框](limit.md#先扩框再撤旧框)及[补齐另一套分辨率](limit.md#在大框内补齐另一套分辨率)只用倍率有固定上界和下界，故仍取同一极限。除以 $\lambda s$ 便得 $D(U_\lambda f,U_\lambda g)=D(f,g)$。

## 整张磁词的逐缝公式

取任意有限个递增高度 $a_1<\cdots<a_n$，每个高度允许一份单层磁迹多项式 $A_i$，切向窗为光滑紧支，写 $F=\prod_i A_i$。对间隙 $s_i=a_{i+1}-a_i$，把 $\prod_{j\le i}A_j$ 平移至顶层高度为零，取其整面条件期望 $f_i$。把 $\prod_{j>i}A_j$ 平移至底层高度为零，关于零面反射，取相应 $g_i$。两者均属 $\mathcal V$，不必属 $\mathcal W$。则
$$
            \boxed{\qquad
                  L(F)=\sum_{i=1}^{n-1} B_{s_i}(f_i,g_i).
                  \qquad}                                           \tag{3}
$$
$L(F)$ 是全部实际磁迹在法向 $K_e$ 下的期望导数，按[同一变形的二点闭包](../locality/smooth.md#闭包与场权)定义。一个高度时和为空，反射已给 $L(F)=0$。

证明用[有框极限试验](limit.md#极限试验)，在同一份框中给出所有高度的板。记 $S$ 为整组得分，$S_{i,i+1}$ 及 $S_i$ 为相邻两张或单张板带同一个框的得分。板距固定，框半径 $P\to\infty$。由[中面分隔与相邻对分解](plane.md#有框版只剩相邻对)，
$$
          S=\sum_{i=1}^{n-1}S_{i,i+1}
                        -\sum_{i=2}^{n-1}S_i+O_{L^2}(P^{-\infty}).
$$
每份单板得分配 $F$ 都趋零。这里须处理共同框不能同时关于所有高度反射的问题。对所用 $i$，在体积及位置可比的更大盒中取一份关于 $a_i$ 对称的框和一张同厚度、同自然长度的延长板。先用原框保护在外侧加读，再用新框与完整延长板保护撤去原框上不属于板的部分。如[共同扩框](limit.md#先扩框再撤旧框)，单面版 (5)–(6) 使该配对只改变 $o(1)$。对单板，$F$ 给定整面后的预测在反射下保持，故单板版 (5) 与新框的镜奇性给出零极限。若 $F$ 有腿恰在面上，可将这些腿归到下侧或上侧，先外移再作同一估计。每份相邻对的配对由[极限 (3)](limit.md#极限试验)趋于 $B_{s_i}(f_i,g_i)$。

另一方面 $E[S F]\to L(F)$。在各面用厚度 $r$ 的法向平均与白报告的无偏 Wick 探针，同[两面磁迹 (8)](form.md#一个直接的检验)一样，二阶误差至多 $C_F r^{1-\Delta}$，乘 $O(P^{1+\zeta})$ 的得分仍趋零。期望的微分按二点闭包传递。对固定 $n$ 合并即得 (3)。

## 与共形的等价

若 $D=0$，由 (1) 在 $\mathcal W$ 上 $B_s=0$。对任意 $f,g\in\mathcal V$，以支在 $(\epsilon,2\epsilon)$ 的单位质量非负光滑函数分别作平移平均。所得向量在 $\mathcal W$ 内，按强连续性趋于原向量，代表保持共同的窗、位置及总变差界。用[极限的向量连续性](limit.md#连续性与两面的特殊情形)即有所有 $\mathcal V$ 上 $B_s=0$。由 (3) 得全部单层磁词的 $L(F)=0$。于是对互异高度的任意点构形，可用互离小切向窗检测，得到分离核在该构形处的法向 Ward 导数为零。由[分离核光滑性](../../ward/flux/chart.md#结论)扩到所有互离构形，再由[一方向的微分与积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)得到全部磁矩共形协变。

反向，若磁场共形，每个有限盒试验在原点附近的信号律不变，故得分为零。于是 $B_s$ 和 $D$ 皆为零，得到 (2a)。此判据只需在相距中面有正距离并作了共同竖直平移平均的单侧磁词之间检验。它未说明反对称、平移和伸缩不变已经足以消去该型。
