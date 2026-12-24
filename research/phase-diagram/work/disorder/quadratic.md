# 无迹二次扰动的行列式上界

研究推导，待复核。有限各向同性球面铁磁图，允许非负同轴场 $h_i X_i$，要有至少三根空轴，即零场 $N\ge3$，有场 $N\ge4$。记
$$
           K(i,j)=\langle Y_iY_j\rangle ,\qquad
           m_i=\langle X_i\rangle=(Kh)_i
$$
其中 $Y$ 是空轴。零场时 $m=0$，不必保留 $X$。本页允许同时改变所有键，也允许单点二次项。与[逐路的树图界](tree.md)不同，这里要算**任意多条**圈和开路同时出现的权。

## 结论

给一批点对 $e=(i,j)$，允许 $i=j$，以及任意实矩阵 $A_e$，满足 $\operatorname{tr} A_e=0$。写
$$
 \begin{aligned}
        Q&=\sum_{e=(i,j)} s_i^{\mathsf T} A_e s_j,\qquad
        w_e=\|A_e\|_{\rm op},\qquad
        f_e=\sqrt{w_e}(\mathbf1_i+\mathbf1_j),\\
        B_{ef}&=K(f_e,f_f),\qquad a_e=\sum_i f_e(i)m_i .
 \end{aligned}
$$
$K$ 对表按双线性延拓。存在只依赖 $N$ 的常数 $C$，当 $u=C|t|$ 且 $u\|B\|_{\rm op}<1$ 时，
$$
 \boxed{\qquad
   \log\langle e^{tQ}\rangle
      \le \sum_{l\ge2}\frac{u^l}{l}\operatorname{tr} B^l
                       +u a^{\mathsf T}(I-uB)^{-1}a .
           \qquad}                                                 \tag{1}
$$
证明还给出矩母函数在原点的 Taylor 级数取逐项绝对值后受右侧的指数控制。特别地**零场**下
$$
 \boxed{\qquad
  \Pr\{|Q|\ge v\}
     \le 2\exp\left[-c_N\min\left\{
           \frac{v^2}{\operatorname{tr} B^2},\,
           \frac{v}{\|B\|_{\rm op}}\right\}\right].
             \qquad}                                               \tag{2}
$$
零测试直接略去。这里方差参数是二点函数的平方和，长度参数是二点核自身的算子范数。有场时 (1) 保留了开路项，没有给出以真实均值为中心的同一尾界。

## 给定组上的全部匹配

取 $k$ 个带标号的组，每组两枚都用表 $f_i\ge0$ 的外腿。按[指定匹配的记号](tree.md#记号及结论)，把所有外腿两两互接，禁止一组的两枚腿彼此相接。将这些匹配的质量相加得到 $D$。记
$$
       A_{ij}=K(f_i,f_j) \quad(i\ne j),\qquad A_{ii}=0 .
$$
有绝对常数 $C_0$ 使
$$
                          D\le C_0^k\operatorname{per} A .           \tag{3}
$$
这里 $\operatorname{per}$ 是积和式。为证明，用[角度的系数上界 (3)](tree.md#角差平方)，取 $m=k$ 及任意 $q_i>0$。各角独立均匀于圆周。在左边只留每组两腿。每一种匹配除去公共的 $2^{-k}\prod q_i^2$ 后，附加因子为每条连线 $ij$ 的 $1-\cos(\theta_i-\theta_j)$ 的乘积。因两端标号不同，对数期望为同一有限常数，故乘积的期望至少 $c^k$，即使各差不独立。右端直接用 $1-\cos\le2$。于是
$$
               D\le C_1^k
                  \frac{(\sum_{ij}q_i q_j A_{ij})^k}
                       {k!\prod_i q_i^2}.
$$

$k=1$ 时两边为零。$k\ge2$ 时在上界中先给非对角元加严格正的小数。取 $\prod q_i=1$ 下的极小点。对 $k=2$ 可取全一；对 $k\ge3$，最大 $q_i$ 趋于无穷时，它乘次大值亦趋于无穷，故极小点存在。按对数变量微分，所有 $q_i(Aq)_i$ 相同，记为 $d$。则 $P=\operatorname{diag}(q) A\operatorname{diag}(q)/d$ 双随机，$\operatorname{per}A=d^k\operatorname{per}P$。

为完整起见，所需 $\operatorname{per}P\ge e^{-k}$ 直接用实稳定性证明。$F(x)=\prod_i (Px)_i$ 齐次实稳定且系数非负，加权算术几何平均给 $F(x)\ge\prod_j x_j$ 于正轴。若 $F\ge b\prod x_j$，给定其余正实变量，以末变量 $t$ 写成 $g(t)$。各根实且非正，故
$$
               g'(0)\ge e^{-1}\inf_{t>0}g(t)/t .
$$
$g(0)=0$ 时直接送 $t\downarrow0$，否则用 $g(t)\le g(0)\exp(t g'(0)/g(0))$。对末变量求导再取零保持实稳定，故可删去该变量而仅将 $b$ 乘 $e^{-1}$。迭代后剩下的正是积和式。由此及 $k^k/k!\le e^k$ 得 (3)，送正扰动到零即可。

## 允许端腿通到真实场

还是 $k$ 个标号组，现允许其中恰好 $2p$ 枚腿各自通到一枚真实场腿，$0\le p\le k$。每条通场路按一种单位色计算。其余外腿仍按两两互接的规则。令 $D_p$ 为这些质量的和，$m_j^*=K(f_j,h)$。则
$$
   D_p\le C_2^k
      \sum_{\pi}\,
        \prod_{i\in\operatorname{dom}\pi} A_{i,\pi(i)}
        \prod_{i\notin\operatorname{dom}\pi}m_i^*
        \prod_{j\notin\operatorname{im}\pi}m_j^* .                    \tag{4}
$$
求和取定义域和值域大小都是 $k-p$ 的所有双射，允许两集合不同。固定点因对角元为零而无贡献。取 $p=0$ 即回到 (3)。

证明时把这 $2p$ 枚场腿作为另外 $p$ 个组，每组两枚外腿均用表 $h$。按实配对中取下场腿的编号规则，每一种原匹配有 $(2p)!$ 种赋标号的方式。注意**新组之间也不许相接**。在 (3) 的证明中给所有新组选择同一角，原组仍各自独立取均匀角，因而新组之间的因子恒为零，其他允许的因子仍有相同的对数期望。由完全相同的缩放论证，
$$
      (2p)! D_p\le C_0^{k+p}
       \operatorname{per}
        \begin{pmatrix}
            A & m^*\mathbf1_p^{\mathsf T}\\
            \mathbf1_p (m^*)^{\mathsf T}&0
        \end{pmatrix}.
$$
右侧积和式中每个原组间的双射 $\pi$ 固定后，余下两份分配各有 $p!$ 种。用 $(p!)^2\le(2p)!$ 即得 (4)。

## 有向链与圈

展开 $Q^k$，每一个乘子选定一条点对，重复出现时仍有不同标号。按球面配对图展开，沿普通边追踪至其它测试腿或真实场腿。每个二次项视为连接本组两腿的矩阵。于是矩阵在每个闭合分支中贡献一个乘积的迹，在两端接场的分支中贡献以 $X$ 方向夹住的矩阵乘积。反向经过时转置。分支上各个因子都是相应 $A_e$，这里 $A_e$ 是结论中的无迹矩阵。闭合在单个标号上的分支严格为零，因为只剩矩阵的迹。其它分支取绝对值，除去各 $w_e$ 后至多付每个闭合分支一个 $N$。所有只含普通边或真实场腿而不经过测试的分支保持原样。

将每组两腿的位置放宽到都用 $f_e$，其中两份平方根已付了 $w_e$。由 (4)，每一阶绝对值至多为 $C^k$ 乘该式中所有部分双射的和，并按有标号的 $e_1,\ldots,e_k$ 求和。部分双射的图恰是一批有向圈与有向链，每个标号刚好出现一次。圈至少含两个标号，链可以只含一个。对各标号的点对求和后，长 $l$ 的圈得到 $\operatorname{tr}B^l$，有向链得到 $a^{\mathsf T}B^{l-1}a$。在 $l$ 个固定标号上两者的排列数分别为 $(l-1)!$ 与 $l!$。因而将这些贡献按 $u^k/k!$ 相加，正是
$$
       \exp\left\{\sum_{l\ge2}\frac{u^l}{l}\operatorname{tr}B^l
                       +\sum_{l\ge1}u^l a^{\mathsf T}B^{l-1}a\right\}.
$$
直接展开右侧指数，按每个分支的大小划分全部标号即可核对。$B$ 半正定且逐项非负，故在 (1) 所给区间绝对收敛，得到 (1)。在零场用 $\operatorname{tr} B^l\le\|B\|_{\rm op}^{l-2}\operatorname{tr}B^2$ 后对两种符号取指数尾界，选 $|t|$ 为 $c_N/\|B\|_{\rm op}$ 和 $c_N v/\operatorname{tr}B^2$ 中较小者，得 (2)。

## 三维周期图

回到正紧温区中的三维最近邻模型。每条普通边及每点各允许一个范数至多一的无迹矩阵。取 $h_i=h$，$0\le h\le1$，记
$$
       s=\sum_j K(0,j),\qquad b_2=\sum_j K(0,j)^2,\qquad M=m_0 .
$$
有限图上 $\|B\|_{\rm op}\le Cs$、$\operatorname{tr}B^2\le C |V| b_2$、$|a|^2\le C|V| M^2$，直接按端点重数求和即可。故
$$
    \frac1{|V|}\log\langle e^{tQ}\rangle
            \le C_N(t^2 b_2+|t|M^2)
                        \qquad(|t|\le c_N/s).                       \tag{5}
$$
若各矩阵还满足 $X^{\mathsf T}A_e X=0$，这里 $X$ 表示单位场方向，则 $\langle Q\rangle=0$，故左端非负。但只有在所有通场的矩阵链都给零时才可直接去掉右侧第二项，例如 $A_e X=A_e^{\mathsf T}X=0$ 对每一条边成立时。

在 $s$ 的体极限有限时，$s,b_2$ 都收敛，故 (5) 右侧可用体极限量，左侧取上极限。此时 $b_2\le C\sqrt{s}$，确实横向点值红外界 $K(0,j)\le C/(1+|j|)$ 下，在距离 $\sqrt{s}$ 以内用其平方求和，外面只对一个因子用此界。零场可和时无磁化，齐次正场也可用同一红外界。特别对每点 $Q$ 取 $X_i^2-1/N$ 之和，零场有限磁化率点有
$$
    0\le p(0,t)-p(0,0)-t/N\le C_N t^2 b_2
                             \qquad (|t|\le c_N/s).
$$
这里 $p(h,t)$ 是叠加 $hX_i+tX_i^2$ 的体压强。该式不需要变形后的模型保持锥管性质，也未由此断言变形后的模型仍无磁化。

## 同时计数任意多条闭圈

相同的证明还能直接用于配对图。令 $E$ 是一批普通边，$l_E(\gamma)$ 为闭圈对这些边的带重数步数。此处取
$$
    f_e=\sqrt{J_e}(\mathbf1_i+\mathbf1_j)\quad (e=ij\in E)
$$
及相同定义的 $B,a$。对 $z\ge0$，令 $u=C_Nz$、$u\|B\|_{\rm op}<1$。有
$$
  \boxed{\quad
    \log\mathbb E
         \prod_{\gamma\text{ 为闭圈}}
           [(1+z)^{l_E(\gamma)}-z l_E(\gamma)]
                \le \sum_{j\ge2}\frac{u^j}j\operatorname{tr}B^j.
         \quad}                                                    \tag{6}
$$
若左端在期望内还乘以 $(1+z)^{\sum_{\eta\text{ 为场开路}} l_E(\eta)}$，则右端可加 $u a^{\mathsf T}(I-u B)^{-1}a$。

确实每条闭圈只允许不标或标至少两步。对全部标记赋不同编号，同一底边的不同副本也按不同步。删掉每份被标副本，留下该边的一对外腿，并乘一个 $J_e$。如[逐路删步](tree.md#逐条开路的长度与局部访问)，副本编号消去阶乘。每条被标闭圈给一个 $N$，且没有单组自配，故直接使用 (3) 及圈计数即可。允许场开路标记时用 (4)。与逐条长度指数矩不同，(6) 控制每一阶里任意多条圈的联合贡献。
