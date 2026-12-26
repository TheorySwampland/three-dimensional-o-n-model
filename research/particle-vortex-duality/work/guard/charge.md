# 带荷概率的理想标量与高层真面

**研究推导，待复核。** 取[原格带荷律](../lattice/maxwell.md#有限环面和方向)，三胞约束改成 $dm=q$，$q$ 是任一整数零和表。$\mathbb P_q$ 一律除以本身的配分，真空用下标 $0$。$F=db+2\pi m$ 为最细真面，$g=g_N=e\sqrt\epsilon$，$\mathfrak f=F/g$，$a_j=d5^{-j}$，$\ell_j=-\log g_j$。用[正半轴的粗化](half.md#实面提升与角字符)及同一批圆高斯噪声，
$$
    X_j=5^{-(N-j)/2}\mathcal Q_{N-j}\mathfrak f,
       \qquad F_j=g_jX_j .
$$
$Z_j$ 表真实粗标量。用该页 (3) 的指定局部扫面定义理想键和 $\widetilde Z_j$，无论面和是否在主支都作同一实线性平均。在含荷胞附近不要求理想键的曲率等于 $e^{iF_j}$。

## 结论

1. 允许在带荷律上再乘任意 $e^{(w,\mathfrak f)}$，$w$ 为实表，重新归一为 $\mathbb P_{q,w}$。对任意非负整数 $k_i$、层号、站点及实表 $v$，
    $$
       \boxed{\quad
       \left|\mathbb E_{q,w}\left[
             e^{i(v,\mathfrak f)}\prod_i|\widetilde Z_{j_i}(x_i)|^{2k_i}
                           \right]\right|
        \le \mathbb E_0\left[
             e^{i(v,\mathfrak f)}\prod_i|\widetilde Z_{j_i}(x_i)|^{2k_i}
                            \right].\quad}                         \tag{1}
    $$
    有限环面即成立，允许逐站二次势任意，四次系数正。对[正半轴](half.md#结论) $t(x)\ge -T$，理想标量的[小块联合矩 (10)](sparse.md#用理想读数返回正半轴)与相应的指定盒失效概率上界全部适用，不要求与荷分离。这个结论先固定 $h$ 再任意细化。
2. 对**真实**数据，固定 $\|q\|_1$ 上界及荷的物理直径上界，测量区域与每枚荷至少相距固定的 $\delta>0$。取充分大的容许环面，先逐层送体积。若
    $$
            g_h^2\le C_*g_N,
    \tag{2}
    $$
    则[指定物理盒联合失效界](sparse.md#结论)仍成立。即在任意指定的不同物理盒 $B_i$、$h\le j_i\le N$，
    $$
       \boxed{\qquad \mathbb P_q\left(\bigcap_i E_{B_i,j_i}\right)
         \le \exp\left(-c\sum_i \ell_{j_i}^3\right).\qquad}        \tag{3}
    $$
    这里看实际标量阈值与 $\ell_{j_i}^4$ 格步小块，连同原守卫真面分割。可以加上每盒逐键 $C g_{j_i}\ell_{j_i}^2$ 的共同小规范。测量范围的扩大也须与荷隔开。盒的中心只需有固定正的最小间距。$t(x)\ge -T$，对其上界一致。只检查真实和理想的相合时，(2) 可放宽为 $g_h^4\le c_*g_N$，$c_*$ 足够小。
3. 只用长管界得到 (2)，相当于 $h\ge N/2-O(1)$。对于固定 $h$ 任意细化，后续由[单极两面比较](../convex/upper.md#结论)和[穿过荷的板估计](plate.md#结论)给出固定质量紧段的无此限制版本。

## 带振幅的角字符

记 $A(r)=\prod_x r_x^{d_x}$，$d_x$ 为非负整数，令
$$
            Y=(k,b)+(v',F),\qquad k\text{ 为整数键表},\quad
                                     v'\text{ 为实面表}.
$$
则对任意 $\alpha\in\mathbb R$，
$$
      \mathbb E_{q,w} A(r)\cos(Y+\alpha)
                                   \le\mathbb E_0 A(r)\cos Y .       \tag{4}
$$
在[和差核](../gauge/duplicate.md#和差核)中取第一份荷 $q$、第二份荷零。和差两列的整数面 $m_+,m_-$ 都满足 $dm_\pm=q$ 且同奇偶。固定奇偶表后，两列的 Maxwell 权各自独立且相同。实倾斜恰分成两列相同的实指数，各为 $\exp[(w,dB+\pi m_+)/g]$ 或其 $C,m_-$ 版本。取
$$
      y_1=(k,B)+(v',dB+\pi m_+)+\alpha/2,
             \qquad y_2=(k,C)+(v',dC+\pi m_-)+\alpha/2 .
$$
第一副本的 $Y+\alpha$ 与第二副本的 $Y$ 分别等于 $y_1+y_2,y_1-y_2$ 模 $2\pi$。两边相减在积分中得到
$$
       (A(r)-A(s))\cos y_1\cos y_2
          -(A(r)+A(s))\sin y_1\sin y_2 .
$$
写 $a=(r+s)/2$、$\eta=(r-s)/2$。前一个振幅展开成正系数且 $\eta$ 总次数为奇数的单项式，后一个和为偶次数。在跳跃指数的展开中，每一对正弦给一个负号且恰有一个 $\eta$，每一对余弦给零或两个 $\eta$。径向单点权逐站交换对称。故积分后留下的前一组含奇数个跳跃正弦对，后一组含偶数个。合上显式负号，两组都是非正系数乘两列同一个实角积分的平方。绝对积分仍由四次势及带实倾斜的高斯和控制。(4) 得证。再选 $\alpha$ 即可把左端换成 $|\mathbb E_{q,w} A(r)e^{iY}|$。

按[理想标量的字符展开](half.md#理想模长的乘积序)，键平均始终只给整数键字符及实面字符，逐枚圆高斯积分后各系数非负。另乘 $e^{i(v,\mathfrak f)}$ 只改面字符，逐项用 (4) 得 (1)。取 $v=0$ 并用同页 (5)，再到齐次基线 $-T$ 即可。尤其每盒可选
$$
        P_i=H_{Q_i}(\widetilde Z_{j_i})/S\quad\text{或}\quad
        P_i=|\widetilde Z_{j_i}(x_i)|^2/(\delta_0^2\ell_{j_i}^4).
$$
在同一方向的充分分离盒、$p_i=\lfloor c_0\ell_{j_i}^3\rfloor$ 有
$$
       \mathbb E_{q,w}\prod_i P_i^{p_i}
                    \le\prod_i(1+e^{-c\ell_{j_i}^4}) .            \tag{5}
$$
这里 $H_Q$ 是平方均值，$S$ 足够大，$\delta_0$ 为任意固定正数。由 (5) 对 $P_i>2$ 使用 Markov，再按[原来的着色与求并](sparse.md#用理想读数返回正半轴)即可。也可在 (5) 左端先对未倾斜律乘实指数，右端另乘其带荷母函数。因而一个方向的真面尾与理想标量坏事件可一起作指数估计。

## 正实源的相对界

取到闭二形式的正交投影 $P$，保留常数模。令 $u=-DGq$ 为[对偶格 Coulomb 流](../lattice/maxwell.md#定理二分出-coulomb-自能)，$U=(2\pi/g)*^{-1}u$，$c_N=g^2/(4\pi^2)$，令
$$
 \begin{aligned}
   H_q&=e^{\|u\|_2^2/(2c_N)}\mathcal Z(q)/\mathcal Z(0),
                    & D_q&=-\log H_q,\\
   W_q(v)&=H_q e^{-\|Pv\|_2^2/2}
                       \mathbb E_q e^{(v,\mathfrak f-U)},&
   A(v)&=\|Pv\|_2^2-\mathbb E_0(v,\mathfrak f)^2 .
 \end{aligned}                                                      \tag{6}
$$
由该页 (5)，$0<W_q(v)\le1$，$A$ 为非负二次型。取任意线性空间 $\mathcal V$ 的面表，记
$$
            D_q(\mathcal V)=\log\sup_{v\in\mathcal V}
                                     W_q(v)/H_q\in[0,D_q].
$$
则对 $v\in\mathcal V$，
$$
       \left|\log\frac{W_q(v)}{H_q}\right|
            \le\sqrt{2 D_q(\mathcal V) A(v)}+A(v)/2,               \tag{7}
$$
若去掉左端的绝对值，上界可以去掉末项。因此
$$
       \boxed{\quad
       \log\mathbb E_q e^{(v,\mathfrak f-U)}
           \le \tfrac12\|Pv\|_2^2+
                            \sqrt{2 D_q(\mathcal V) A(v)} .
       \quad}                                                       \tag{8}
$$

事实上 $f(s)=-\log(W_q(sv)/H_q)$ 处处至少 $-D_q(\mathcal V)$，由[实倾斜下的协方差下界](../gauge/duplicate.md#扇区与源)有 $f''(s)\le A(v)$。用任一点的上切抛物线的极小值，
$$
          |f'(s)|^2\le 2 A(v)(f(s)+D_q(\mathcal V)).
$$
若 $A(v)=0$ 则 $f$ 恒定。否则 $\sqrt{f+D_q(\mathcal V)}$ 的 Lipschitz 常数至多 $\sqrt{A(v)/2}$，在根号内先加正数再下降即可。由 $f(0)=0$ 得
$$
 f(1)\ge(\sqrt{D_q(\mathcal V)}-\sqrt{A(v)/2})_+^2-D_q(\mathcal V)
       \ge -\sqrt{2 D_q(\mathcal V) A(v)} .
$$
上切抛物线在零点的界给 (7) 另一侧。

## 真空亏量在小盒上的大小

按每个 $N$ 先送体积。由[全频极化 (2)](../lattice/momentum.md#结论和参数)，
$$
           A(v)\le C g^2 \|v\|_2^{4/3}\|v\|_1^{2/3} .             \tag{9}
$$
对非齐次质量先用[质量序](../gauge/order.md#有限环面)把真空二阶矩降到齐次基线 $-T$。固定 $N$、有限支撑的 $v$，沿任一共同聚点，$P$ 由环面 Fourier 和趋向全格投影。用 $\Gamma$ 给出的乘子界 $C g^2/|\xi(p)|$，在 $|p|\le b$ 内付 $C g^2 b^2\|v\|_1^2$，其余付 $C g^2 b^{-1}\|v\|_2^2$，取 $b=(\|v\|_2/\|v\|_1)^{2/3}$ 即得。

以下 $v$ 是一份归一真面分割或完整粗面的细层系数。取 $s=5^{N-j}$。因 $\|v\|_2\le1$ 且支撑在 $C s^3$ 份细面上，(9) 给 $\sqrt{A(v)}\le C g_j$。在距荷 $\delta$ 之外三维 Green 核的一阶差分为 $O_\delta(\epsilon^2)$，故 $|(v,U)|\le C_\delta g^{-1}\epsilon^2 s^{3/2}\le C_\delta a_j^{3/2}$。

对每个固定物理立方也可用[反射延拓势](sparse.md#盒内的规范与较粗读数)的一行。该行从 $X_j$ 到实势的系数在双倍周期格的距离 $b$ 上为 $O((1+b)^{-2})$。简述 Fourier 证明。把符号 $d^*\Delta_+^{-1}$ 在离零 $\lambda$ 的二进环带上作光滑分割，最小 $\lambda$ 与周期倒数同阶。频率网格步记 $\delta_p$，每次差分给因子 $C\delta_p/\lambda$，原幅度至多 $C/\lambda$，最末环带只用其有限个点。对最大距离的坐标分部求和四次，环带贡献至多 $C\lambda^2(1+\lambda b)^{-4}$，求和即得。全格的一阶差分也由同一估计得到。

在距离 $b\asymp 2^m$ 的每档及最内档 $b\le1$，经折回及归一面平均的系数 $v_m$ 满足
$$
       \|v_m\|_2\le C 2^{-m/2},\qquad
       \|v_m\|_1\le C s^{3/2}2^m .
$$
这是每个粗面最多有八个副本及归一面平均的二阶收缩。档数为 $O(\ell_j)$，用 (9) 及半范数三角不等式得
$$
        \|v\|_2\le C,\qquad
        \sqrt{A(v)}\le C g_j\ell_j,\qquad
        |(v,U)|\le C_\delta a_j^{1/2} .                            \tag{10}
$$

## 从长管到指定盒

对有界个荷、物理直径有界，由[长管下界 (1)](../lattice/tube.md#结论)有 $D_q\le C/g$。先在基线对沿轴单位反荷用该式。一般表分成有界多个这样的表，格步长度 $O(1/\epsilon)$。由[双副本扇区比较](../gauge/duplicate.md#扇区与源)及 Coulomb 平行四边形公式，
$$
        H_{q+r}H_{q-r}\ge H_q^2H_r^2,\qquad H_{q-r}\le1 ,
$$
逐次合并即可。最后按[逐站增加质量的符号](../lattice/pressure.md#两个物质参数的符号)传出基线。

现先考虑充分分离、读数支撑不交的物理盒。各选一份线性读数 $v_i$，含任意符号，阈值 $L_i$。用 $v=\sum_i \tau L_i v_i$ 在 (8) 取 $\mathcal V$ 为全空间，$\tau>0$ 是小常数。平方项由不交性至多 $C\tau^2\sum_iL_i^2$。余下连同 $U$ 的项至多
$$
          \tau\sum_i L_i\left(|(v_i,U)|+\sqrt{2D_q A(v_i)}\right).
$$
原守卫读数和小规范的行取 $L_i\asymp\ell_{j_i}^2$，由 (2)、(9)–(10)，括号至多 $C(1+\ell_{j_i})$。故所有越界的概率至多 $\exp(-c\sum_i\ell_{j_i}^4)$。对 $|F_{j_i}|>1/100$ 取 $L_i=1/(100g_{j_i})$，只要 $g_{j_i}^4\le c_*g$，也同样得到 $\exp(-c\sum_i g_{j_i}^{-2})$。取各盒全部更细层的并，逐盒的 $O(a_j^{-3})$ 个位置和层号都由相应指数吸收。

只要真面在后代内主支相合且 $|F_j|\le1/100$，无荷处的闭性给出[真实与理想键的一致](half.md#实面提升与角字符)，故标量也相同。此处每一层所查的后代都在距荷至少 $\delta/2$ 的区域，在这些坐标盒内可直接用无荷证明。反射势乘 $g_j$ 后与真实键只差站点规范。将 (5) 的理想标量失败与这些线性失败按种类用 Hölder 合并，再对一般位置和方向作有限着色，得到 (3)。指定盒可独立对失效层号求和，得到 $\exp(-ck\ell_h^3)$。

## 固定高度的缺口

这一节记录直接使用绝对代价时缺少的输入。由[反射表的配分比较](plate.md#反射配分的输入)可以避开对绝对代价的一致要求。

由 (8)–(10)，若对远离荷的单盒全部所需方向能把 $D_q(\mathcal V)$ 一致压到常数，同一论证就给先固定 $h$、任意 $N$ 的单盒结论。对于很多盒，只需在这些盒方向的线性张成空间上控制同一量。另有一种直接充分条件。若所读全部面分量严格处在两端之间的一张板上，用[实指数板界](../lattice/slice.md#固定的线性磁通板)，则
$$
      \mathbb E_q e^{(v,\mathfrak f)}
         \le e^{\|v\|_2^2/2}
                \frac{\|U_-\|\,\|U_+\|}{z_q}.
$$
这里 $U_-,U_+$ 是两端的荷词，范数在板壁反射。对沿轴距离 $R$ 的两枚单位反荷，板壁到两端距离分别为 $r_-,r_+$，分式恰为 $\sqrt{z(2r_-)z(2r_+)}/z(R)$。若分式一致有界，便可直接用此式代替 (8)，允许先固定 $h$。这只需相对配分，但已有[固定层长程序](../current/ordered.md#结论)与[带荷谱底上界](../lattice/slice.md#量词和结论)都没有给指定点源的这个比值。单靠本页的绝对长管界也不能据此交换 $h,N$ 顺序。
