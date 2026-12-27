# 伸缩不变概率支集上的共形性与平静轨道的严格单调量

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，$\mathcal P$ 为[归一磁场聚点空间](../normalization.md)，$S_t$ 为[伸缩再归一](../fixed/past.md#整段取等与纯不动场)。用[直臂极限](../selection/contact.md)和[条带率](../comparison/tilted.md)记
$$
   \delta(P)=\alpha(P)-z(P),\qquad
   E=\{P:\delta(S_tP)=0\text{ 对所有 }t\in\mathbb R\}.
$$
以下接收[物理光锥角高度](../fixed/height.md)的标量排序公式，明确从该式到磁场结论所需的传递。无需先假定 W 或把原磁网直接等同于物理网。

## 结论

有一个仅依赖磁二点的连续函数 $D:\mathcal P\to [0,2]$，对 $P\in E$，任意 $s>0$，
$$
  \boxed{\qquad
       D(S_sP)\ge D(P),\qquad
       D(S_sP)=D(P)
           \ \Longrightarrow\,
       \begin{array}{l}
          S_tP=P\quad(t\in\mathbb R),\\
          P\text{ 的全部分离磁矩共形}.
       \end{array}
       \qquad}                                                      \tag{1}
$$
取等场的磁维数为 $(3-D(P))/2$，严格在 $(1/2,3/4)$ 内。于是

* 任一伸缩不变概率的**整个支集**都由这样的取等场组成。其中包括 W 的单点情形。
* [平静极限及任一伸缩轨道两头的聚点](../screening/gap.md#平静列和轨道的两头)都在 $E$ 中，故在其上有[选择所需的严格单调量 (1)](../fixed/order.md#选择定理)。尤其若 $P\in E$ 非不动，沿该轨道的两头聚点各自都是不动且共形的场，且前端的磁维数严格大于后端。未由此排除两个不同磁维数之间的单向过渡。
* 进入 $E$ 不要求回归。只需 $\delta(S_tP)=0$ 在一份稠密时间集成立，或某个全支撑 Borel 概率下该差的积分不大于零。也可只知某列 $a_j,b_j\uparrow\infty$ 上 $\liminf_j\int_{-a_j}^{b_j}\delta(S_tP)\,dt\le0$，积分不除以窗宽。

最后一项用[短词递推给出的非负性](../armmotion/end.md#运动表的全部输入)和[下半连续性](balance.md#结论)，这也说明 $E$ 闭且伸缩不变。对任一不变概率 $\rho$，由[直臂平衡 (1)](balance.md#结论)，$\int \delta\,d\rho=0$，故 $\operatorname{supp}\rho\subset E$。由 (1) 及 $\int[D(S_1P)-D(P)]d\rho=0$，连续性给整个支集取等。对 $P\in E$，每一端 $D(S_tP)$ 有极限，同端所有聚点及其伸缩都取得该值，故对它们又能使用 (1)。这说明第一、二项的后果。以下证明 (1)。

## 一条角上界

固定 $P\in E$ 和同一实现列及超滤的[物理网](../armmotion/boost.md)，记真空空间为 $\mathcal K$，磁空间为 $\mathcal H$。令
$$
  O(a,b)=\{(u,y): |y|<\min(a+u,b-u)\},
           \qquad M_{a,b}=\mathcal F(O(a,b)).
$$
给一枚实光滑第一分量磁窗 $f$，紧支于 $|u|+|y|<R_0$，取 $\xi=\phi^1(f)\Omega\in\mathcal H\subset\mathcal K$。写 $\mathcal E=\langle\xi,H\xi\rangle$，$H$ 为时间平移生成元。对 $a,b>R_0$ 置
$$
   F(a,b)=k_{M_{a,b}}(\xi),\qquad
   k_M(\xi)=-\langle\xi,\log\Delta_M\,\xi\rangle/(2\pi).
$$
这里按模酉 $\Delta_M^{it}$ 定义。对一切 $a,Y>R_0$ 有
$$
     \boxed{\qquad
      \int_Y^\infty F(a,b)
            \frac{\sqrt{a+Y}\,db}{\pi(a+b)\sqrt{b-Y}}
                \le \frac{a+Y}{2}\,\mathcal E .
          \qquad}                                                   \tag{2}
$$

先说明所用域。令 $E_{\rm mag}(O)$ 为 $O$ 内自伴磁词作用真空的实闭包。对双锥有
$$
                E_{\rm mag}(O)
                   \subset\overline{\mathcal F(O)_{\rm sa}\Omega}^{\,\mathbb R}.
                                                                    \tag{3}
$$
事实上由[实时间整向量](../fixed/entire.md#估计与结论)，左端也等于由磁指数群生成的有界代数的实闭包。由[连通开区的压缩 (4)](../fixed/lift.md#连通开区的单次压缩)，$\mathcal F(O)^G$ 在磁空间的限制含原磁网。具体地，紧内小双锥的磁算子属于每一外楔，从而在该压缩中，原磁网由这些小双锥生成。后一步也可对实 Gevrey 窗作有限分割和指数乘积极限，联合整向量保证自伴和的共同核心。取自伴提升，则它同不动子空间的投影对易，作用于 $\Omega$ 得原磁向量。整个论证不要求高阶磁词张成整个 $\mathcal K$。

在实闭空间中的 $\xi$ 满足 $\|\Delta_M^{1/2}\xi\|=\|\xi\|$，故 $k_M(\xi)$ 负部有限，且按 Jensen 非负。沿实闭空间包含，$k$ 由[图投影 (3)](../equality/mean.md#两层正差)不减。正部可由外楔上盖。具体地，实光滑磁窗在全部推进和平移生成元的定义域内，因作用于光滑测试可在真空范数中微分。物理楔模酉限制到磁空间正是磁场的 Lorentz 推进，见[物理群律](../armmotion/boost.md#正确的群律)，故一阶绝对矩有限。因此 $F$ 及全部紧夹在这样的内外区域之间的读数有限。

在过去尖端 $(-a,0)$，用[逆方向剖面](../equality/angle.md#所需的标量表)
$$
          l_{t,p}(\omega)=t-p\cdot\omega,\qquad
             |p|<t,\quad t+|p|<1/(a+R_0).
$$
其双锥的未来尖端是 $(-a,0)+(t,p)/(t^2-|p|^2)$。全部角高度的输入由[圆盘四角式](../armmotion/end.md)、[射线等式 (2)](ray.md#射线与半径)给出。在[角高度的传递 (7)](../fixed/height.md)取上述共同实内部向量。所有平移截锥的一阶绝对矩由[实际磁窗的截锥矩 (1)](../armmotion/moment.md)给出，这一项包括不含该窗的截锥。使用它的以下结论即可。逆剖面逐点增大时标量 $k$ 不增，连续正剖面在共同内区仍有余量时满足
$$
           k(l)+k(h)=k(l\vee h)+k(l\wedge h),
$$
仿射剖面上 $k$ 等于实际双锥读数。非仿射剖面只作有限次排序，不必对应预先指定的一个冯诺依曼代数。各局部表在逼近的仿射值上可用同一右侧的双锥。若用外正则化，轴向单调函数的跳点在最后积分中是零集。

当 $p=r n$，整只双锥含于楔
$$
        u+n\cdot y>-a,\qquad
           u-n\cdot y< 1/(t+r)-a .
$$
故所需[角上界 (1)](../equality/angle.md#所需的标量表)是真实物理楔模上界。将 $n$ 取均匀角平均，推进生成元项均值为零，两根光向平移生成元的均值各为 $H/2$。由[有限排序及均值传到切楔 (3)–(4)](../equality/angle.md#从有空隙到任意有限次排序)，
$$
 \frac1\pi\int_0^\pi
         F(a,1/(t+r\cos\theta)-a)\,d\theta
      \le\frac{\mathcal E}{2(t+r)}
$$
对 $0<r<t$ 且 $t+r<1/(a+R_0)$ 成立。这里局部排序的各中间剖面与原仿射剖面的统一距离至多跳幅，保留严格内部余量。取 $r=1/(2(a+Y))$，$t\downarrow r$，再用 $b=2(a+Y)/(1+\cos\theta)-a$ 换元得 (2)。各 $a,Y$ 固定后才送近切极限，未对大双锥的模生成元取统一导数。

## 从实际双锥到所有轴窗

由 (3) 和图投影单调性，(2) 对 $k_{E_{\rm mag}(O(a,b))}$ 也成立。取任一实紧支光滑时间窗 $g$，支在 $(-r_0,r_0)$，记 $\xi_g=\phi^1(g\otimes\delta_0)\Omega$。按[轴谱](../fixed/axis.md#只读时间轴的试验)，这根向量及其能量半幂可用空间近似单位核在范数中逼近。正频谱支在闭未来锥，且时间轴谱累积量至多多项式增长，故 $|\widehat g(E)|^2(1+E)$ 可作共同支配。对任意 $a,Y>r_0$，先选 $r_0<R_0<\min(a,Y)$，再选空间厚度足够小，以上 (2) 适用于整个序列。

对每个 $b>Y$，这些向量和极限向量均在同一个磁实空间。模对数形式在其中下半连续，因为负部的谱尾由向量的模半幂平方一致控制，正部用截断。对一般实图也可用[图预解积分](../equality/mean.md#两层正差)在该实空间上取非负形式。由 Fatou 得
$$
       \int_Y^\infty k_{E_{\rm mag}(O(a,b))}(\xi_g)
            \frac{\sqrt{a+Y}\,db}{\pi(a+b)\sqrt{b-Y}}
               \le\frac{a+Y}{2}\,\mathcal E_g .                     \tag{4}
$$
时间区间 $(-a,b)$ 内实窗的轴一次空间 $A(a,b)$ 由同一空间涂抹逼近，含于 (3) 左端。故 (4) 对 $k_{A(a,b)}$ 同样成立。

## 二点的严格性及高阶磁词

在[轴窗判据 (2)](../fixed/axis.md#只读时间轴的试验)选一枚实偶光滑窗 $g$ 使 $\widehat g$ 处处正，$\gamma$ 取反正弦分布。取任意伸缩 $g_s$，令 $Y_s=e^sY$、$a=e^s m$，$b=(a+Y_s)/c-a$。对 $0<c<1$，(4) 的积分权变为 $d\gamma(c)$。其中
$$
        \frac{a+Y_s}{2}
             -\int \frac{ab}{a+b}\,d\gamma(c)
                =\frac{Y_s^2}{2(a+Y_s)}\longrightarrow0 .
$$
除以固定 $s$ 的轴窗平方范数，再让 $m\to\infty$，就是轴窗判据所需的逐倍率上界。

取[同一连续标量](../fixed/axis.md#连续的标量)
$$
              D(P)=\frac{\int K(u)L_P'(u)\,du}{\int K(u)\,du},
$$
其中 $K$ 由该角权固定，$L_P$ 为该页 (7) 的轴二点正量的对数。故 $D$ 在整个 $\mathcal P$ 上连续，且在 $E$ 的每条伸缩轨道上不减。若一个正时间步取等，由该判据，只有纯白噪声或无接触的纯幂二点。由[全尺度增长和同盒亏损 (1)](../aperture/drift.md#结论)、[聚点二点幂界 (2)](../fixed/continuous.md#轴谱的统一控制)，前者不可能，后者必为 $C\delta_{ij}|x-y|^{-2\Delta}$，$1\le2\Delta<3/2$，$D=3-2\Delta$。若 $2\Delta=1$，由[调和性与可去性](../../os/vector/infrared.md#二调和性迫使任一极限高斯)必高斯，也被同盒亏损排除。

最后 (4) 对全磁词的实空间正是[一窗全词判据 (1)](../fixed/word.md#结论)，误差为零。于是全部磁矩共形，且场律伸缩协变。也可以回到 (2)、(3)，对所有实光滑一次窗直接用[纯幂二点的角均值判据 (1)–(2)](../equality/mean.md#读数和一条充分条件)。方差归一后伸缩即不动，这完成 (1)。该论证只接入平静轨道的严格单调性，未检验原格角势的不同访问端点。
