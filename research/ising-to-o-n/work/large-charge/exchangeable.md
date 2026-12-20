# 不交开路的双标读数与独立抽样

取有限平衡二分图，左右点按同一指标集编号，非负边权矩阵对称，完美匹配配分函数为正。两侧用同一非负洞权 $f$，按[匹配表示](../sector/matching.md)记
$$
 G_{ij}=Z_{-i^+,-j^-}/Z,\qquad
 U=G_{ff}=1,\qquad u=Gf,\qquad
 J_{ij}=J(ij;ff)=u_i u_j-F_{ij;ff}/2,\qquad
 d=J(ff;ff)=f^{\mathsf T}J f.
$$
这里 $F$ 的删洞有标签，同一侧同一匹配中重复删点取零。若 $U>0$ 可先将 $f$ 除以 $\sqrt U$。末节说明 XY 克隆极限。

记 $e_i=(i^+,i^-)$ 为权 $w_i>0$ 的默认边。允许有平行边，选定其中一条。用[无重复谱抽样](../dimer-color/spectrum.md)的未归一测度 $\Pi_n$，即两匹配叠加，一色缺 $n$ 对洞，一色完美，给 $n$ 条异侧开路排序。$\Pi_1=\mu$ 为概率，$\Pi_2$ 的质量为 $1-d$。另取各缺一对洞、同侧洞之间相连的双匹配测度 $\nu_J$，总质量 $d$，两条同侧开路记作 $\gamma_+,\gamma_-$。同侧重合洞视作零长路。每套双匹配都除以 $Z^2$。

任取非负 $h_i$，置
$$
 Y(\gamma)=\sum_i h_i I_i(\gamma),\quad I_i=1_{\{e_i\in\gamma\}},
 \quad A=\sum_i h_i w_i u_i^2=\mathbb E_\mu Y,\quad
 B=\sum_{i,j}h_i h_j w_iw_j G_{ij}^2 ,\quad b=A+\sqrt B+\max_i h_i .
$$
用 $Y_1,Y_2$ 表示两路各自的读数。以下 $c,C$ 均为数值常数。

## 结论

定义
$$
 \mathcal D(h)=A^2-\int Y_1Y_2\,d\Pi_2 .
$$
则
$$
 \boxed{\qquad 0\le \mathcal D(h)\le C d^{3/8} b^2 .\qquad}                 \tag{1}
$$
更精细地写 $q_i=h_i w_i u_i$，有
$$
 \boxed{\quad q^{\mathsf T}J q\le\mathcal D(h)
 \le 2q^{\mathsf T}J q+C d\log^2(e/d)b^2.\quad}                          \tag{2}
$$
所以 $q_i\le K f_i$ 时上界可换成 $2K^2d+C d\log^2(e/d)b^2$。式 (1) 不要求 $h$ 在 $f$ 的支撑内。

按[双标计数](../dimer-hit/cubic/mark.md)式 (3)，
$$
 \mathcal D(h)=
 \sum_{ij} h_i h_j w_i w_j (2u_i u_jJ_{ij}-J_{ij}^2)
 +\tfrac12\int Y_1Y_2\,d\nu_J .                                     \tag{3}
$$
同标也成立，因为两路不交而 $J_{ii}=u_i^2$。$0\le J_{ij}\le u_i u_j$，故差额逐标对非负。这样 $\mathcal D(h)$ 实际控制的是两路各取一个标记时，整个有序点对质量相对于独立抽样的 $\ell^1$ 距离。

## 切开整组标记的指数矩

对 $\sigma=\mu,\Pi_2,\nu_J$，令 $S$ 为其一条或两条开路的 $Y$ 之和。若 $b>0$，则
$$
 \int\exp(c S/b)\,d\sigma\le C .                             \tag{4}
$$

只需 $b=1$。同时切开 $k\ge1$ 条不同的被开路访问的默认边。每个切口给两个异色洞，外端洞也允许改色。确实，沿每条开路将被切边按其先后次序交替指定成红正洞、蓝负洞及蓝正洞、红负洞两类。两个相继切口之间的段就能交替着色，因为一段两端若同侧应缺异色，若异侧应缺同色。首尾两段以各自切口确定颜色。若有空段，两个同侧标签分给异色。未切开的路和圈保持原来的着色。洞数平衡是重新着色后两匹配各自覆盖相同数目左右点的结果。

给定标边集合、重新着色的两匹配与洞标签，可补回无色的标记边，再从外端走出各原始开路。原始端头缺色已定，故原路颜色也确定，圈从未改变。保留至多常数种外腿顺序即可，**不必另记被切边的先后顺序**。同点多个洞标签按各自所属颜色识别。平行边各自带区别。于是删去连接要求，每项由两份带有这些洞的删洞比之积乘 $\prod w_i$ 控制。每个切口至多两种改色选择，外端再给常数种选择。

对每色的删洞比使用带标签 Wick 上界。有限二分匹配上，将一份带洞和一份完美叠加，指定一个正洞，沿它所接负洞的路换色。去掉新的连通限制即得一条二点腿乘其余删洞比，按所有可能负伙伴求和再归纳即可。两色一共 $k+l$ 对洞，其中 $l=1,2$ 为原有开路数，故所有 Wick 项的数目至多 $(k+l)!$。

把 $\exp(c S)$ 写为各标边因子 $1+(e^{ch_i}-1)1_{\{\text{开路访问}\}}$ 的积。因 $h_i\le1$，$0<c\le1$ 时括号中的系数至多 $2c h_i$。按无序标边集求和时可用有序的互异 $k$ 元组和除以 $k!$，再于 Wick 上界中丢掉互异限制。每一标号连着两条不同颜色的二点腿，绝不直接自配，因为两个洞异色。故求和分解成圈长至少二的圈和两端为外腿的链。

具体地，令 $W=\operatorname{diag}(h_iw_i)$，$K=W^{1/2}GW^{1/2}$。长 $r\ge2$ 的圈贡献 $\operatorname{tr}K^r\le\|K\|_{\mathrm{HS}}^r=B^{r/2}$。有 $r\ge1$ 个标记的链贡献
$$
 (W^{1/2}u)^{\mathsf T}K^{r-1}(W^{1/2}u)\le A B^{(r-1)/2},
$$
无标记的链给 $U=1$。这只用了对称性。因 $b=1$，所有乘积至多一。最后对 $k$ 求和由 $C\sum_{k\ge0}(4c)^k(k+2)!/k!$ 控制，证得 (4)。由 $\nu_J$ 总质量 $d$ 和 (4)，
$$
 \int Y_1Y_2\,d\nu_J\le C b^2 d\log^2(e/d)
$$
可将 $S^2$ 的尾积分在 $Cb\log(e/d)$ 处分段即得。结合 (3) 得 (2)。

## 用多条路的可交换性比较两个标记

令 $\lambda_j$ 是[无重复谱抽样](../dimer-color/spectrum.md)的谱项，故 $\sum\lambda_j=1$，$\sum\lambda_j^2=d$，$D_n=\Pi_n(1)=n!e_n(\lambda)$。若 $n\ge2$ 且 $n^2d\le1/2$，则 $D_n\ge1-\binom n2 d\ge3/4$。对 $p=1,2$，记 $R_p$ 是概率 $\Pi_n/D_n$ 的前 $p$ 路边缘相对于 $\Pi_p$ 的密度。则
$$
 \|R_p-1\|_{L^2(\Pi_p)}\le C n d^{3/4}.                               \tag{5}
$$

事实上令 $m=n-p$，由路径权直接相除得 $R_p=D_m^{H_\Gamma}/D_n$，$H_\Gamma$ 表示删去这 $p$ 条路的图。在删去 $n$ 条路后能完美匹配时，补回后 $m$ 条路的奇数位置边，删去前 $p$ 路后也能完美匹配。由[谱二次矩公式 (2)](../dimer-color/spectrum.md#删去谱项后的二次矩)，
$$
 \int (D_m^{H_\Gamma}-D_n)^2 d\Pi_p
 \le D_p\,\mathbb E_I (D_m^{\neg I}-D_n)^2,
$$
其中 $I$ 为按 $\lambda$ 独立抽 $p$ 次、条件于编号互异后得到的集合，$D_m^{\neg I}=m!e_m((\lambda_j)_{j\notin I})$。余图零配分时一次矩无遗漏，二次矩只可能少计。用并集界，
$$
 0\le D_m-D_m^{\neg I}\le m\sum_{j\in I}\lambda_j,\qquad
 0\le D_m-D_n\le pn d,\qquad
 \mathbb E_I\Big(\sum_{j\in I}\lambda_j\Big)^2
 \le \frac{p^2}{D_p}\sum_j\lambda_j^3\le C d^{3/2}.
$$
第二式只需考虑至少涉及新增 $p$ 次抽样的一次碰撞。除以 $D_n^2$ 得 (5)。

记 $\mathbb E_n$ 对 $\Pi_n/D_n$ 求期望。由 (4)、(5) 及 Cauchy–Schwarz，
$$
 |\mathbb E_n Y_1-A|\le C n d^{3/4} b,\quad
 \mathbb E_n Y_1^2\le C b^2,\quad
 \left|\mathbb E_n Y_1Y_2-\int Y_1Y_2\,d\Pi_2\right|
 \le C n d^{3/4} b^2.
$$
由 $n$ 路可交换及 $\operatorname{Var}_n(\sum_{j=1}^nY_j)\ge0$，
$$
 \mathbb E_n Y_1Y_2\ge(\mathbb E_n Y_1)^2-
 \frac{\operatorname{Var}_n(Y_1)}{n-1}.
$$
结合即得 $\mathcal D(h)\le C(n^{-1}+n d^{3/4})b^2$。当 $d$ 充分小时，取 $n=\lfloor d^{-3/8}\rfloor$ 可满足所需限制。其余 $d$ 用 $0\le\mathcal D(h)\le A^2$，证得 (1)。

## 真实 XY 上的单位

在任意固定有限零场 XY 图上，以[匹配表示](../sector/matching.md)取 Bessel 克隆。原图点积核记为 $G^0$，令 $f$ 在每点的所有克隆上取相同值，每个原点只标第一条默认边，权 $w=1/c_1$。每次截断用其两点读数归一化 $f$，令物理极限 $f^{\mathsf T}G^0 f=1$。取 $B_0=\sum h_xh_y(G^0_{xy})^2$。则
$$
 \limsup b\le (1+2w)\sqrt{B_0}.
$$
确实 $\max h_x\le\sqrt{B_0}$，第一克隆删洞比受克隆求和控制，故 $\limsup B\le w^2 B_0$，并且
$$
 \limsup A\le w\sum_x h_x(G^0 f)_x^2\le w\sqrt{B_0}.
$$
最后一步用 $G^0$ 半正定与 $\|(G^0)^{1/2}\operatorname{diag}(h)(G^0)^{1/2}\|_{\mathrm{HS}}=\sqrt{B_0}$。有限图先送克隆截断到无穷，固定窗口后沿自由盒取热力学极限，再看窗口序列。只需在固定窗口上取有限个标记指示的共同子列。此时 $d=1-\langle|z_f|^4\rangle/2$。

特别地，临界自由态的 $R$ 盒上取常值正窗定标到方差一，标记其中央半盒，$h_x=1/X_R$，$X_R=\sum_{Q_R} G^0(0,x)$。由[一访比较](../sector/matching.md#从克隆回到原格点)和[粗倍增](../infrared/scale.md)，$A\asymp1$，$q_i\le C f_i$，$B_0\lesssim R^3\sum_{Q_R} G^0(0,x)^2/X_R^2$。若右边有界，且 $d\to0$，则双标质量在 $\ell^1$ 中趋近于独立标记的质量，误差至多 $C d\log^2(e/d)$。常数可依赖固定耦合，与窗口半径、自由盒和克隆数无关。

这控制了一路一个标记的全部联合读数。它仍允许两条不交路在微观位置上避开彼此，同标的独立质量本身就可能趋零。单泡下界还需要从多标记或路径几何中提取一种无法被该不交律复现的读数。

## 物理极限中窗外标记的加强

在真实 XY 图上，无需限制 $h$ 的支撑，(1) 可以加强为
$$
 \limsup\mathcal D(h)\le C\sqrt d\,B_0 .
$$
这里左边先取克隆极限。事实上每个 $J_{ij}$ 非负，先把每个物理点第一对克隆上的 $q_i$ 放大到 $w h_x u_x^0$，并在该点全部克隆上取这一系数。此处 $u^0=G^0 f$，截断时相应地使用该截断的求和核及其归一化 $f$。这样 (2) 上界中的第一项可直接通过克隆极限，其上界为 $2w^2 J^0(vv;ff)$，其中 $v_x=h_x u_x^0$，$J^0(vv;ff)=(v^{\mathsf T}G^0 f)^2-\langle z_v^2\bar z_f^2\rangle/2$。由[单侧源谱估计](../embedding/pencil.md)式 (4) 以及 $-\kappa_4(\operatorname{Re} z_f)=3d/4$，
$$
 J^0(vv;ff)\le 2\sqrt d\,v^{\mathsf T}G^0v
 \le 2\sqrt d\, B_0 .
$$
后一式是 $v^{\mathsf T}G^0v\le\| (G^0)^{1/2}\operatorname{diag}(h)(G^0)^{1/2}\|_{\rm op}^2$。再用 $d\log^2(e/d)\lesssim\sqrt d$ 即可。这一步依赖物理圆自旋的正场比较，前面的可交换性估计对一般对称非负匹配图成立。
