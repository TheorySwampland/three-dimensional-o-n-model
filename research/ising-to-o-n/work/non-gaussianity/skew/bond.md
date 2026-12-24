# 最近邻分开两根同号腿的严格缺口

**研究推导，待复核。** 取三维最近邻球面铁磁模型，固定 $3\le N<\infty$，边作用 $\beta s_x\cdot s_y$，$z=s^1+\mathrm i s^2$。设 $\beta>0$ 处有唯一平移不变 Gibbs 态，例如[偶周期端点](../../continuity/endpoint.md)。以下先在有限大环面工作，热力学极限先于尺度极限。

给任意非负外窗 $F$，记
$$
 H_{ij}=\langle z_i z_j\bar z_F^2\rangle,\qquad C_e=s_u\cdot s_v\quad(e=uv).
$$
设 $D$ 是与窗相隔宏观正距离的开集，有 $d_R>0$ 使 $H_{ii}/d_R$ 在 $i/R\in D$ 的紧集上一致趋向连续严格正函数。对任意 $0\le v\in C_c(D)$ 非零，$v_i=v(i/R)$，$v_e=(v_i+v_j)/2$，有
$$
 \boxed{\displaystyle
 \liminf_R\frac{\sum_{e=ij}v_e H_{ij}}
                  {\sum_{e=ij}v_e (H_{ii}+H_{jj})/2}>1 .}           \tag{1}
$$
在 W 假设的[磁链极限](../tensor/apply.md)上，写 $n=R^3$，$F_i=f(i/R)/(n\sqrt{g_R})$，$f$ 是非负非零光滑紧支窗。可取 $d_R=b_R$，极限函数为 $2\alpha(G*f)^2$，$\alpha=1/\sqrt2$。两磁腿彼此相近的截断和窗的平移按[一点源的证明](../symmetric/root.md)中 (3) 的第二式，直接除以 $b_R$，不要求 $b_R/g_R$ 有正下界。

## 一条很短的旁路

下面使用带任意四根外腿 $z_i z_j\bar z_k\bar z_l$ 的未归一积分 $\mathcal Z$。它对铁磁边权的幂级数系数非负。确实，逐点作球面配对，每个闭圈的颜色和为 $N$，同号开链给零，异号给二。整个证明可逐项对 $k,l$ 的非负权求和。

假设各边权介于零与常数之间、度数有界，边 $e=uv$ 的端点由长度有界、各权有正下界的路相连。此路可以是 $e$ 本身。则
$$
             0\le\partial_{J_e}\mathcal Z\le C\mathcal Z .          \tag{2}
$$
为证明上界，给定前两轴半径 $r_x$ 和其余坐标的方向。前两轴的角积分是边权 $J_{ab}r_a r_b$ 的圆周模型未归一 Fourier 系数，非负，且按各半径递增。外腿另给非负半径因子。余轴的实指数权中涉及上述路的边数有界，故这一部分在常数倍内可去掉再恢复。微分来自余轴的部分由原积分界住。来自角作用的部分给出 $r_u r_v/2$ 乘以各加一份 $\pm(u-v)$ 荷的两项。每项均非负。先把路上的半径全限制为至少 $1/2$，只损失常倍。这是因为去掉涉及路的余轴作用后，按独立半径先验积分的各项均对路上半径递增，而这些半径同时至少 $1/2$ 的先验概率有固定正下界。在此限制下沿路逐条应用[圆周的有界电荷换位](../../embedding/energy.md#有界电荷的局部换位)，每步正电荷总量有界，且所走边的角作用强度均有正下界。恢复余轴作用即得 (2)。

一个推论适用于边长 $L\ge2$ 的立方体 $\Lambda$，所有外腿在外面，体内边权 $\beta e^t$，其余边权 $\beta$，$|t|\le1$。以 $Z_\Lambda$ 记自由盒真空配分。则
$$
 \log\frac{\mathcal Z(t)}{\mathcal Z(0)}
   =\log\frac{Z_\Lambda(\beta e^t)}{Z_\Lambda(\beta)}+O(L^2),       \tag{3}
$$
误差与外腿和外部体积无关。依次删除穿过边界的边，使每次除最后一次外有另一条邻近的穿越边尚存。同面相邻穿越边可用一个方格绕行，异面共内端的两条穿越边可沿外部两步连接外端。用这些邻接关系组成的连通图取一棵生成树，按去叶次序即可。每次由 (2) 控制代价。只剩最后一条穿越边时，先积分内盒，其接点方向为均匀球面，故该边只给与 $t$ 无关的乘数。相除即得 (3)。

## 等号传播与一次微分

矩阵 $H$ 至多一个正特征值，且各项非负。确实，用[两荷源稳定逼近](../../continuity/cone-source.md)，将正荷源取 $-\mathrm i u$、负荷源取 $\mathrm i F/w$，$u$ 的各分量与 $w$ 都在上半平面。零窗分量以极限处理。由次数平衡，乘以足够高的 $w^m$ 后是实齐次稳定多项式。抽取 $w^{m-2}$ 的系数得到稳定二次式，取逼近极限后正比于 $u^\mathsf T H u$。沿任意正方向 $a$，代 $u=x+t a$ 的根全实，故在 $a^\mathsf TH x=0$ 上二次式非正。令 $a$ 趋向任何对角项为正的单位坐标亦然。特别
$$
 H_{ij}\ge\sqrt{H_{ii}H_{jj}},\qquad
 \left|H_{ik}-\frac{H_{ij}H_{jk}}{H_{jj}}\right|^2
 \le\left(\frac{H_{ij}^2}{H_{jj}}-H_{ii}\right)
     \left(\frac{H_{jk}^2}{H_{jj}}-H_{kk}\right).                 \tag{4}
$$

若 (1) 不成立，沿子列相邻项减几何均值的非负差在 $v$ 正下界的某小开盒上，除 $d_R$ 后平均趋零。对盒心附近作平均及对角选择，可取新原点 $o_R$，使移到该原点后对任意固定邻点 $i,j$，$H_{ij}/H_{00}\to1$。此后都用移后的坐标。由 (4) 沿有限路传递，任意固定 $i,j$ 都有同一极限。

固定任意边 $e$。记
$$
 A_{ij;e}=\lim_R\frac{\langle C_e z_i z_j\bar z_F^2\rangle}{H_{00}},
 \qquad a_e^{(i)}=A_{ii;e}.
$$
由 (2) 和对角选择可使所有极限同时存在且一致有界。把该边强度改成 $\beta+s$，以原真空配分归一，再除以未扰动的 $H_{00}$。所得矩阵仍满足 (4)，在 $|s|\le\beta/4$ 的二阶导数一致有界，因 Taylor 系数在非负边权处均非负，且增到 $3\beta/2$ 时有 (2) 的积分上界。于是 $H_{ij}^2-H_{ii}H_{jj}$ 在此归一下于零处的值趋零且两边均非负，导数必趋零。因此
$$
                        2 A_{ij;e}=a_e^{(i)}+a_e^{(j)} .             \tag{5}
$$

## 体内与星上的能量

固定 $i$ 处没有外窗。对其用球面分部积分，$j\ne i$ 时用一次球谐函数，对角处用二次球谐函数，分别得
$$
\begin{aligned}
 (N-1)H_{ij}&=\beta\sum_{u\sim i}
   \big[H_{uj}-\langle C_{iu} z_i z_j\bar z_F^2\rangle\big],\\
 NH_{ii}&=\beta\sum_{u\sim i}
   \big[H_{ui}-\langle C_{iu} z_i^2\bar z_F^2\rangle\big].
\end{aligned}
$$
除以 $H_{00}$，用 (5) 后得到
$$
 \sum_{e\ni i}a_e^{(j)}
  =\begin{cases}
    6-N/\beta,&i=j,\\
    6-(N-2)/\beta,&i\ne j .
   \end{cases}                                                      \tag{6}
$$

第二行必等于 $6c_\beta$，$c_\beta=\langle C_e\rangle$ 是无外腿的平移不变能量。为此固定 $j=0$，在移后的坐标选不含零的边长 $L$ 立方体。先固定 $L$ 再送 $R\to\infty$，使所有外腿均在盒外。对插入 $z_0^2\bar z_F^2$ 的未归一配分用 (3)。左侧为 $t$ 的凸函数，由幂级数系数非负可知。在零处导数趋向
$$
           \beta\sum_{e\subset\Lambda}a_e^{(0)}
      =\tfrac12[6\beta-(N-2)]|\Lambda|+O(L^2),
$$
最后一步使用 (6) 及 (2)。用正负差商夹住导数，除以体积送 $L\to\infty$ 再令 $t\to0$，得到 $3\beta c_\beta$。这里自由盒压强在 $\beta$ 可微。直接地，对任意趋向 $\beta$ 的温度参数和趋于全空间的自由盒，均匀根平移的局部聚点满足 Gibbs 方程及平移不变性，故每单位体积的平均能量趋于 $3c_\beta$。这也可直接用于上述差商。

于是只把 $j=0$ 的六条相邻边同时改成 $\beta e^t$ 时，真正归一化的对角关联满足
$$
 \left.\partial_t\log H_{00}(t)\right|_{t=0}
   \longrightarrow\beta[6-N/\beta-6c_\beta]=-2 .                    \tag{7}
$$

## 钉住星心

由[钉点恒等式 (2)](../reconnect/pin.md#钉点后的同号源)，$\kappa=N/2$，删去零点并记 $B=\beta\sum_{u\sim0}s_u^1$，则
$$
   H_{00}(t)=\frac2{\kappa(\kappa+1)}
        \frac{\langle\bar z_F^2 e^{e^t B}\rangle_{\rm del}}
             {\langle e^{e^t B}\rangle_{\rm del}} .
$$
应用[两次同号插入的交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)。任意 $N$ 的逼近用[两荷源稳定性](../../continuity/cone-source.md)，两次偏导均沿非负窗 $F$ 方向。具体地在有限逼近上置 $x=e^t$，分子与分母的多项式分别正比于
$$
 x^2\prod_l(1+\mu_l x^2),\qquad\prod_l(1+\lambda_l x^2),
 \qquad \lambda_l\ge\mu_l\ge\lambda_{l+2}\ge0 .
$$
分子在原点的首项非零，因为删点图连通，且外窗非零。允许先正则化零场系数再取极限。分母一次根参数之和趋于 $\langle B^2\rangle_{\rm del}/2\le18\beta^2$。对数导数因而满足
$$
 \left.\partial_t\log H_{00}(t)\right|_{t=0}
 \ge 2-2\limsup\sum_{l=1}^2\frac{\lambda_l}{1+\lambda_l}
 \ge -2+\frac4{1+18\beta^2} .
$$
这与 (7) 矛盾，证明 (1)。论证只给加权平均缺口，尚未给定量最佳常数或逐个边方向的同样结论。
