# 固定稀疏闭面上的四项得分差

**条件定理，研究推导待复核。** 用[窄环估计](collar.md)的三维最近邻零场自由 XY、$\beta_\chi$、W、U 和几何。得分 $T_F=T_{F,e}$ 均为[同一真场上的磁场芽得分](../membrane/germ.md#单档的强极限)，方向 $e$ 固定。对本页的闭面，以下结果把[按运动参数配对](junction.md)加强为在单个基点对实际得分差取范数。

## 结论

固定 $d_0>0$，$k\ge2$，$k^{-d_0}\le b<1/8$。在固定盒 $Q_C$ 内取紧集
$$
              A\subset (1-2b)\overline D,\qquad
              B\subset\big((1+2b)D\big)^c .
$$
$\Sigma=\partial D$ 上取[嵌套计划](collar.md#几何与结论)的 $k$ 份并 $E=E_k$。可另在 $\Sigma$ 上取紧集 $F$，令 $H=E\cup F$。各集可依赖全部选集计划，计划独立于真场。假定对一些固定 $L,\nu>0$ 有
$$
          \big\|| (A\cup B\cup F)^{+u}|\big\|_q
                           \le C_q k^L u^{1+\nu},
                     \qquad 0<u\le1,\quad 1\le q<\infty .          \tag{1}
$$
内层为体积，外层为计划范数。固定的上盒维数小于二的两端及空的 $F$ 是一种情形。

任给 $a>0,\ 1\le p<\infty$，可选足够小的固定 $\theta>0$ 作稀化指数，使
$$
 \boxed{\qquad
       \|T_{A\cup H\cup B}-T_{A\cup H}-T_{H\cup B}+T_H\|_p
                                                  \le C_{p,a} k^{-a}.
          \qquad}                                                    \tag{2}
$$
范数含计划平均。$L,\nu$ 中只需预先给定 $L$，$\nu$ 可在选好 $\theta$ 后取正值。对每个固定的小共形运动，若几何界一致，四个集合共同移动，(2) 仍逐参数一致。这里允许沿用移动前的参数地址及同一份计划。此结论对测试读数没有可测支撑限制，例如可以乘任意环境中有界的真场函数后取期望。它本身没有消去相邻截面之间的得分。

## 报告的起始层

只须考虑 $p\ge2$。选定充分大的 $d>d_0$，取 $r_j=8^{-j}$，首层 $j_0$ 满足
$$
                         k^{-d}\le r_{j_0}<8k^{-d}.
$$
写 $r=r_{j_0}$。以下先取充分大的 $k$。在 $A,H,B$ 分别读[整串白报告](tail.md#观察方式)，各串仅取 $j\ge j_0$。在三串间及各层间，精度计划与加性噪声分别独立。三串都用 $s_j=r_j^{1+\omega}$ 为自然单位，各层振幅为 $s_j^{\Delta-3/2}\sqrt{b_j(\cdot/s_j)}$，其中 $b_j$ 表该串该层的独立计划。两端域为 $A^{+2r_j}, B^{+2r_j}$。中串首层取**完整**的 $\Sigma^{+2r}$，其后各层取 $H^{+2r_j}$。所有层都在同一真场上生成。各串占据的开域分别在 $\mathcal A_b,\mathcal C_h,\mathcal B_b$ 的定义域内，$h=C_*r$ 取足够大的固定倍数，外盒可预先扩大一单位。

对串的非空子族 $I\subset\{A,H,B\}$，用 $S_I^{(j)}$ 表从首层到 $j$ 的全部相应报告的得分。记 $L_*=\max(L,1)$。取
$$
             0<\theta<\min\{1/d,1\},\qquad 0<\omega<\min(\theta,\nu) .
$$
$\theta$ 还须满足[窄环估计 (1)](collar.md#几何与结论)，具体幂次最后选。对任意固定 $q\ge2$，
$$
           \sup_{j\ge j_0}\|S_I^{(j)}\|_q\le C_q k^{L_*/2},
           \qquad S_I^{(j)}\longrightarrow S_I
                                          \quad\text{于 }L^q .      \tag{3}
$$
事实上可在估计总得分时用一串较强的独立白表上盖，域取所需的并，振幅乘固定大常数。把这串向粗端补到 $j=0$，在 $j\le j_0$ 均以整张 $\Sigma$ 代替 $H$。给定计划，按[高斯补噪](../membrane/germ.md#两套选择用同一份强表)可由上盖模拟全部所需的报告，模拟规则不含参数。第 $j$ 档域的体积范数至多为
$$
                              C_q k^{L_*} r_j^{1+\min(\theta,\nu)}.
$$
对 $j\le j_0$ 用 $r_j^{-\theta}\le k$，对后续档用[分枝计数](tail.md#选集与体积)，尺度在相邻两次分枝间至多损失固定倍数。由[加读估计 (4)](tail.md#整串的得分)第一步，上盖的每层增量至多为 $C_q k^{L_*/2}r_j^{(\min(\theta,\nu)-\omega)/2}$，可和。首个粗档只付常数。由投影及前缀得分鞅即得 (3)。此处上盖只用来估计同一前缀的总得分。

## 白报告中四项抵消

记
$$
    V^{(j)}=S_{AHB}^{(j)}-S_{AH}^{(j)}-S_{HB}^{(j)}+S_H^{(j)} .
$$
对每个 $N>0$ 有
$$
     \|V^{(j_0)}\|_p\le C_{p,N}r^N,\qquad
     \|V^{(j+1)}-V^{(j)}\|_p\le C_{p,N}r_j^N.                          \tag{4}
$$

**首层。** 对坐标立方体形的 $D$，这就是[薄壳的四项差 (2)](../membrane/shell.md#只用实际报告的四项差)，在 $s_{j_0}$ 单位下使用。壳宽与 $r/s_{j_0}=r^{-\omega}$ 可比，全部几何直径是此量的固定幂上界。回原单位时得分乘 $s_{j_0}$。

对一般所列 $D$，说明同一证明需要的几何替换。以到 $\Sigma$ 的有号最大范数距离为坐标，外部取正。用光滑截断把运动分为内外两部分，截断从一到零的变化只在 $(-r/2,r/2)$，梯度至多 $C/r$。可从距离的分段线性函数作半径 $r/16$ 的光滑卷积。两部分分别留出不动的带 $(r,3r/2)$ 和 $(-3r/2,-r)$，其余读数按带的两侧作私有处理。在任一不动带中，取有号距离小于带中值的区域，用边长 $\asymp r/100$ 的轴向网格从外覆盖。所得有限盒并的全部边界都离带沿至少 $r/5$，分隔两端。格距充分小后每个网格盒取为原格长方体，边界用一格厚内边界即可。

按任意预定顺序揭露这些边界面片上的硬角，每片直径至多 $r/40$。对每片用内、外半径 $r/32,r/8$ 的四倍环，先前面片中只有有界多个遇环，其余为外端资料。本片及已给的面可以按整个网格面读取，重复处无须删去。按[中面逐片揭露](../membrane/shell.md#中面逐片揭露)，先在原格上以 $O(r^{-3})$ 片的代价给两端任意快降的条件互信息。所用微小实参数取 $r$ 的充分高次幂，变换仍双 Lipschitz，各带及其两侧不交叉。白表传递、实轴二次导数界及[条件独立化后的微分](../membrane/shell.md#在微分前作条件独立化)完全相同。整个论证都不要求真场在该曲面有镜反性质。

**后续层。** 在全部四个前缀中依次加读 $A,H,B$ 的下一层，缺少的串跳过。对一条正在加入的串，先比较本次增量与**只读这一串**时的增量。其新增区域分成直径至多 $r_j/100$ 的网格小片，按同一次序读。每片的 $r_j/2$ 邻域在本串第 $j$ 层的完整区域内。把该片作为[薄壳的四项差 (2)](../membrane/shell.md#只用实际报告的四项差)的内端，把本串以外的全部资料作为远端，固定留本串的前缀。可取半径 $r_j/16$ 至 $r_j/4$ 的立方壳，因三串相互间距均远大于 $r_j$。用第 $j$ 层自己的计划作保护，其它层及刚加过的片与这份计划独立。按 $s_j$ 单位看，其它白表的逐点总精度有固定上界，由 $3-2\Delta>0$ 及几何级数得到。整个几何直径至多为 $r_j/s_j$ 的固定幂。同点报告可正交合并。每片的两份增量之差在 $L^p$ 中任意快降，片数至多 $C r_j^{-3}$，总差仍为 $O_{p,N}(r_j^N)$。

在 $V^{(j+1)}-V^{(j)}$ 中，单串增量因同一份报告而逐样本抵消。对两端各有一正一负，中串有两正两负。故得 (4)。由 (3) 与几何求和，
$$
      \|S_{AHB}-S_{AH}-S_{HB}+S_H\|_p
                                \le C_{p,N}r^N .                    \tag{5}
$$

## 投回真场

以下省写精度和选集计划。对各个子族，令 $\mathcal J_I$ 为所列集合的芽的并所生成的事件域。由[分离紧集之并 (4)](../membrane/germ.md#嵌套分离与线性磁迹)，它等于并集的芽。由[单档投影与共同强表](../membrane/germ.md#单档的强极限)，
$$
                E[S_I\mid\mathcal J_I]=T_{\bigcup I}.              \tag{6}
$$
确实对充分细的档次，各域正是并集的 $2r_j$ 邻域的互离部分，振幅满足共同强表的上下界。$S_I$ 向单档的投影是该档得分。所缺的有限粗前缀及特殊的首层不影响单档极限。

令 $\mathcal K=\mathcal J_H$，有 $\mathcal E\subset\mathcal K\subset\mathcal C_h$。由[窄环估计 (1)](collar.md#几何与结论)，
$$
      I(\mathcal C_h:\mathcal A_b\mid\mathcal K)
        +I(\mathcal C_h:\mathcal B_b\mid\mathcal K)
                 \le \delta,\qquad
      \delta=C_m k^{-m}+C b^{-C_0}h .
$$
由完整开环分隔及链式法则，
$$
 \begin{aligned}
 I(\mathcal A_b,\mathcal C_h:\mathcal J_B
                                  \mid\mathcal J_A,\mathcal K)
   &\le I(\mathcal A_b,\mathcal C_h:\mathcal B_b\mid\mathcal K)
     = I(\mathcal C_h:\mathcal B_b\mid\mathcal K),\\
 I(\mathcal C_h:\mathcal J_A,\mathcal J_B\mid\mathcal K)
   &\le I(\mathcal C_h:\mathcal A_b\mid\mathcal K)
                      +I(\mathcal C_h:\mathcal B_b\mid\mathcal K).
 \end{aligned}                                                       \tag{7}
$$
第二行先增至两侧全部记录，再用
$I(\mathcal C_h:\mathcal B_b\mid\mathcal A_b,\mathcal K)
\le I(\mathcal C_h,\mathcal A_b:\mathcal B_b\mid\mathcal K)$。
第一行另有交换两侧的版本。因为 $S_{AH}$ 只用 $\mathcal A_b,\mathcal C_h$ 和独立噪声，$S_{HB},S_H$ 类似，故由[条件投影差 (3)](../paths/increment.md#真角之间只比较局部量)、(3) 和 (7)，对于 $I=AH,HB,H$ 都有
$$
        \|E[S_I\mid\mathcal J_{AHB}]-E[S_I\mid\mathcal J_I]\|_p
                            \le C_p k^{L_*/2}\delta^{1/(2p)}.        \tag{8}
$$
这里所有子族都用真实联合样本。没有将仅给定稀疏面时的独立核用于生成新样本。

将 (5) 投到 $\mathcal J_{AHB}$，用 (6)–(8)，得到 (2) 左边至多
$$
           C_{p,N}r^N+C_{p,m} k^{L_*/2}
                                 (k^{-m}+k^{d_0 C_0-d})^{1/(2p)}.
$$
先取 $m>2p(a+L_*/2)$ 及 $d>m+d_0 C_0+d_0$，再取 $\theta$ 和 $\omega$，最后令 $N$ 充分大。有限小 $k$ 用 (1) 与上盖的得分界吸收。若同时移动几何，用运动后基点的同一估计即可，因体积和间隙只变固定倍数，移动的参数地址仍有一致双 Lipschitz 界。证毕。
