# 任意宏观碰撞的单点大荷律

**研究推导，待复核。** 对[分离大磁荷的任意格距极限](../match/pointlaw.md)加上合并、完全抵消和次面积荷。这里需给出在碰撞时仍有效的确定除数。若保留原有的逐点乘子，则还要放回一个完全已知的表因子。

## 结论

沿用齐次 GG 的原共同校准，$t_N\to t$ 为物理质量平方平移，$C=e^2/(4\pi^2)$、$\epsilon=d5^{-N}$、$c_N=C\epsilon$。在每个固定 $N,L$ 先取无偏正方偶周期热力学聚点，再使 $N,L\to\infty$ 任意联动。给有限个标签，个数一致有界，
$$
    q=\sum_i n_i\delta_{p_i},\qquad
    \sum_i n_i=0,\qquad |n_i|\le C_0 L^2,\qquad
    \rho_{N,L}=\sum_i (n_i/L^2)\delta_{x(p_i)/L}
                                      \ \rightharpoonup\ \rho .
$$
$x(p)$ 是对偶格点的物理坐标，要求各 $x(p_i)/L$ 在同一紧集。允许相同细胞、相距有界个格步及宏观位置重合。弱极限 $\rho$ 按同位相加，删去零荷。$Y_L(F)=L^{-3}J_N(F(\cdot/L))$ 取全真面及精确逐对偶边积分。

用无限格 Green 核 $G$ 及[无质量复标量行列式](../lattice/determinant.md#结论)作整表定标，置
$$
 \begin{aligned}
   R_N(q)&=(q,Gq)/(2c_N)+\mathcal D(q),\\
   d\Xi^\#_{N,L}(v)&=e^{R_N(q)}z_N(q)\,d\operatorname{Law}_q(Y_L)(v).
 \end{aligned}
$$
$z_N(q)$ 是所选周期极限中的裸配分比。设 $V_\rho=\sum_{z}g_{\rho(\{z\})}(\cdot-z)$，其中 $g_b(x)=b x/(4\pi|x|^3)$。令 $\lambda=\eta(3/2)/\sqrt{4\pi}$，$J_t(B)=A(t,B)-|B|^2/(2C)$。在 $v=V_\rho+w$、$w\in L^2$、$\operatorname{div}w=0$ 上设
$$
     \boxed{\quad
       \mathcal E^\#_{\rho,t}(v)=
             \frac{\|w\|_2^2}{2C}
                   +\int_{\mathbb R^3}
                     [J_t(V_\rho+w)-\lambda|V_\rho|^{3/2}]\,dx .
      \quad}                                                       \tag{1}
$$
其它分布费用无穷。积分在每个点附近按括号整个读，在无穷远允许为正无穷。$\rho=0$ 时即为无散场的真空费用 $\int A(t,v)$。

在强缓增分布空间，所有实 Schwartz 一形式 $F$、闭集 $K$、开集 $\mathcal O$ 均有
$$
 \boxed{\begin{aligned}
    \lim L^{-3}\log\int e^{L^3 v(F)}\,d\Xi^\#_{N,L}
         &=\max_v\{v(F)-\mathcal E^\#_{\rho,t}(v)\},\\
    \limsup L^{-3}\log\Xi^\#_{N,L}(K)&\le-\inf_K\mathcal E^\#_{\rho,t},\\
    \liminf L^{-3}\log\Xi^\#_{N,L}(\mathcal O)
                                      &\ge-\inf_{\mathcal O}\mathcal E^\#_{\rho,t}.
 \end{aligned}}                                                     \tag{2}
$$
$\mathcal E^\#_{\rho,t}$ 有紧下水平集。按自身或按任一实窗倾斜后归一，率由相应费用减其最小值得出。特别当全部宏观荷抵消时，即使微观表的直径可比于 $L$，整表定标后的总质量在体积阶也是零对数，磁通律有完整真空大偏差。

## 先算宏观分离的表

若每个极限点只有一个标签且各荷除以 $L^2$ 后极限非零，则 (2) 直接由[逐点乘法定标](../determinant/absolute.md#结论)和[格点行列式的绝对式 (2)](../determinant/field.md#结论)给出。写 $\rho=\sum_i b_i\delta_{z_i}$。整表定标比逐点乘子多出的对数除以 $L^3$ 趋于
$$
      \sum_{i<j}\frac{b_i b_j}{4\pi C |z_i-z_j|}
                  +\lambda P(V_\rho)+\sum_i c(b_i).
$$
其中 $P$ 是线性场三半次积分的有限部分，$c$ 是布朗桥的时长改空间常数。将此值从逐点定标的费用中减去。平方项用[截平库仑势的正交](collapse.md#平方项)，因为 $w$ 无散，所有自项和交叉项都消去。余下项的差在点附近按
$$
      J_t(V_\rho+w)-J_t(V_\rho)
             +J_t(V_\rho)-\lambda|V_\rho|^{3/2}
$$
读，前者由[斜率界](growth.md#结论)局部可积，后者由[三半次首项的幂次余量](mesh.md#结论)局部可积。无穷远 $V_\rho=O(|x|^{-3})$，其三半次可积。由此正是 (1)。亦可写成
$$
 \begin{aligned}
   \mathcal E^\#_{\rho,t}(v)&=\mathcal I_{\rho,t}(v)-\mathcal C_\rho,\\
   \mathcal C_\rho&=\sum_{i<j}\frac{b_i b_j}{4\pi C |z_i-z_j|}
     +\sum_i\frac{b_i^2}{8\pi C}
     +\lambda P(V_\rho)-\sum_i j_t(b_i).
 \end{aligned}                                                     \tag{3}
$$
紧性和对偶由[一般单点有限部分](../match/part.md#单点减除)得到。对空表所有常量取零，直接用[共同真空律](../current/large.md)。


## 合并后的代表表

任给共同趋大的子列，再抽使每个标签位置除以 $L$、荷除以 $L^2$ 都收敛。将极限位置相同的标签归为一组，每组取一个实际格点为代表。先把组内各荷沿坐标路移到代表。若某组总荷除以 $L^2$ 趋零，仍将这一整数余荷移到一个固定保留组的代表。当所有组都要删除时，取任意一组为接收点，最终精确中性使该点也消去。所得表记 $q^\circ$，只含分离的非零极限荷，或全空。

组内搬动距离为 $o(L)$，组间只搬动 $o(L^2)$ 荷，故 $q-q^\circ$ 满足[低总长度条件 (1)](filament.md#数据与比较)。以下只比较同一 $N,L$、相同真空、相同测试的两个实验。重要的是在比较以前并不对各枚原荷分别作大荷展开，特别不拆开足以放大取整误差的 $\log(1/\epsilon)$ 项。

## 同一份终点积分

取共同紧支实光滑 $F$，对应带荷积分记
$Z_N(q,F)=z_N(q)\mathbb E_q e^{L^3Y_L(F)}$。用
$$
                 D=e^{R_N(q^\circ)-R_N(q)}z_N(q^\circ)>0
$$
作暂时除数。证明 $z_N(q)\operatorname{Law}_q(Y_L)/D$ 满足[单点大荷律](../match/pointlaw.md#取极限的次序)的三个公式，其中费用为
$\mathcal I_{\rho,t}-D_{\rho,t}$，$D_{\rho,t}=\min\mathcal I_{\rho,t}$。下文省略 $t$。在 $\rho=0$ 时取 $q^\circ=0$，$D_\rho=0$。

选定同一只物理边长为 $O(L)$ 的盒，容纳两表、试场、测试及固定比例余量。对 $q^\circ$ 用原分离点实验的局部纯径向背景 $F^\circ$，对 $q$ 用[窄管修正](filament.md#承载搬动的窄管)的 $F^{q}$。固定停止高度 $h$ 和锐窗、网格原点。对每个实验从原格降到终点，在对数积分中加 $R_N$。此时两份确定提取项的**负**对数合计为
$$
   \|F^q\|_2^2/(2g_N^2)+d_{>h}(F^q)-R_N(q)
                              =\mathcal B_h(q,F^q),
$$
因为 $\|U(q)\|_2^2/(2g_N^2)=(q,Gq)/(2c_N)$。在复制上界，等式按每胞解释，行列式改用实际复制总和，确定格点补偿继续逐胞用无限格值。在单胞下界先送周期后使用此式。

[两表比较 (2)](filament.md#数据与比较)给出以下三个同时的替换。误差都在对数除以 $L^3$ 后计，复制时另除胞数。

* $\mathcal B_h(q,F^q)$ 换成 $\mathcal B_h(q^\circ,F^\circ)$，误差至多 $C\sqrt{a_h}+o_{N,L;h}(1)$。这里不能只比较两份裸能量或两份软钉行列式。
* 在同一真空终点坐标中将带荷作用差从 $q$ 换成 $q^\circ$，逐配置损失 $o_{N,L;h}(1)$。两端使用相同的真空窗、外壁与折叠规则，固定旋转时同步改变标量，体积、窗及磁通读数不变。
* 真面测试补回的确定值换成 $q^\circ$ 的值，误差 $o_{N,L;h}(1)$，对共同紧支且 $C^2$ 有界的窗一致。用于开集时可先取有限个读数的小内邻域，全部误差小时仍在给定开集内。

因此原实验的上、下比较积分均可换成代表表的同一比较积分。以下写清两面的方向，以免把一份真实下界用于另一份真实下界的比较。


**上界。** 在[任意偶周期的棋盘比较 (3)](../failure/tail.md#先解决周期整除)后，按[复制表的终点上界 (1)](../failure/upper.md#结论)取 $\ell_h^2,\ell_h^6$ 窗。先在这里作上述三项替换，随后才对 $q^\circ$ 做[终点平方分离、逐胞切分和内球上界](../match/pointlaw.md#复制实验的上界)。与代表表实验的差只多出所述误差。此顺序使终点换元只需对代表表的互离内球使用，管穿越内球壁也无碍。

**下界。** 在[原偶周期实积分 (1)](../failure/odd.md#原格下界)使用足够大的终点窗常数，按[保留真实磁窗事件](../failure/odd.md#保留真实磁窗事件)保留有限读数。所需真空终点及壁条件同一。作完三项替换，再用代表表的[原实验下界](../match/pointlaw.md#原实验的下界)，允许任何有限费用试场的开邻域。代表表的网格、内球权、截断参数与上一段相同。

具体地，令 $\bar C_i^\circ$ 是[为代表表保留的单点量 (3)](../match/pointlaw.md#先留一份单点常数)对网格平移的算术平均。两面都先在同一网格上做完比较，再取算术平均。于是
$$
   B^\circ_{N,L}=\sum_i\bar C_i^\circ+L^{-3}R_N(q^\circ)
$$
是两端共同的加法常数。按内至外 $N,L\to\infty$ 任意联动、内球逼近参数 $K\to\infty$、$h\to\infty$ 取上、下极限，再优化外盒及试场，得到
$$
 \begin{aligned}
   \lim^+\!\left[L^{-3}(\log Z_N(q,F)+R_N(q))
                                -B^\circ_{N,L}\right]&\le\mathcal L_\rho(F),\\
   \lim^-\!\left[L^{-3}(\log[z_N(q)\Pr_q(Y_L\in\mathcal O)]
                     +R_N(q))-B^\circ_{N,L}\right]
                                         &\ge-\inf_{\mathcal O}\mathcal I_\rho .
 \end{aligned}
$$
若 $\rho=0$，两份替换后就是无荷的终点开盒，上界用[开域 (3)](../wallfield/open.md#开域和结论)，下界用[闭场拼接](../wallfield/patch.md#输入和结论)，不留内球项。外盒送全空间时，$A\ge Q$ 使近极小场在全盒内二阶范数有界，弱极限全空间无散。下界可用[紧支试场](../match/part.md#试场逼近)，空表时无需端部修正。

对代表表自身以零窗作同样估计，所减 $B^\circ_{N,L}$ 相同，右端为 $-D_\rho$。相减后得到暂时除数 $D$ 所称的紧支测试上界及有限窗开集下界。此处没有要求 $B^\circ_{N,L}$ 单独有界。复制上界在任意共同紧支且 $C^2$ 相对紧的窗族上也保持[单胞输入 (1)](../failure/tail.md#单胞输入)，因为代表表在每个固定大盒给同一有界上确界，三项替换误差对窗族和网格原点一致。故由[远窗引理](../failure/tail.md#从有限坐标到好率)和[有限部分对偶](../match/part.md#单点减除)，可取全体 Schwartz 窗及强缓增分布大偏差，正如[去除辅助量](../match/pointlaw.md#去除辅助量)。

最后将该有限测度乘回 $e^{R_N(q^\circ)}z_N(q^\circ)$，由分离表结论及 (3)，其对数除以 $L^3$ 趋于 $-D_\rho+\mathcal C_\rho$。于是得到 (2)。结论只依赖 $\rho$，所以开始抽取的各标签极限和代表点都可消去。

## 与逐点乘子的差别

若仍按每一枚实际整数荷取[逐点乘子](../determinant/absolute.md#结论) $\mathcal Z_{n_i,N}$，所得测度与本页的比值恰为
$$
     \exp\!\left(\sum_i\log\mathcal Z_{n_i,N}-R_N(q)\right).
$$
可在固定格距先将同位的整数荷相加后再按这个公式取乘子。该因子不改变按自身归一的磁通大偏差，但在微观点碰撞时，每体积对数未必有限。这里未将任意间隔的真实格点 Coulomb 交叉项改成连续 $1/r$，也未将合并前后的多个 $b[n]$ 或 $\Delta_n$ 认同。
