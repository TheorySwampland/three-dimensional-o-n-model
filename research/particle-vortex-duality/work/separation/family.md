# 真二荷定温的整格非高斯族与两流下界

**研究推导，待复核。** 取[共同复返列](quadrupole.md)和[升温窗](warm.md)的三维自由 XY。以下 $\Gamma_R=(R^3Y_R)^{1/2}$ 只用临界数据，$Y_R=\sum_{Q_R}K$。在原列的每一项都用真实齐次温度
$$
                 B_R(\lambda)=\beta_\chi-\lambda/\Gamma_R .
$$
对每个紧剂量段 $0\le\lambda\le L<\infty$ 只取充分大的 $R$。$Z_R,U_R$ 分别按临界 $\sqrt{g_R}, b_R$ 定标，不随温度重新配平。本文的 $N_{R,\lambda},V_{R,\lambda}$ 是该温度的真实法向带负号及切向角流二点，$m(B)$ 是原格磁轴质量。

## 一列上的全部剂量

可沿该临界列共同再取一次，有以下同时结论。

* 一荷与真二荷的全部混合磁矩沿原温度表逐窗收敛，在紧剂量段一致。允许任意碰撞的 Schwartz 窗，亦有分离点的局部一致极限与全位置局部强 $L^{1+\delta}$ 收敛，$\delta>0$ 固定。一荷二点还局部强 $L^2$ 收敛。两种极限二点及真二荷配两枚普通端的三点在一切分离位置都严格正。每个剂量都有一套联合局域 Wightman 场和实现这些欧氏矩的随机温和分布。只对一荷断言欧氏律由矩确定。
* 每个有限剂量的一荷场均非高斯。固定 $\lambda$，记 $G_\lambda(r),K_\lambda(r)$ 为两种极限二点。用[复返列 (1)](quadrupole.md#结论)中的同一对 $1<q<y<3/2$，有
  $$
           G_\lambda(r)=r^{-q+o(1)},\qquad K_\lambda(r)=r^{-2y+o(1)}
                                        \qquad(r\downarrow0).
                                                                     \tag{1}
  $$
  向内返回临界根场的二进倍率同时给出全部热态**磁矩**向同一临界磁矩返回。以上对紧剂量段一致。
* 每个移动剂量 $\lambda_R\to\lambda$ 可再取一次流测度，按实际温度作逐键积分。重叠磁窗也有[一、二荷 Ward 公式 (6)](quadrupole.md#一次流的共同测度)及[一次流转角](rotation.md)所列范围的 $O(3)$ 协变。对每个 $L$ 存在 $t_0>0$，对每个 $\zeta>0$ 有 $c_{\zeta,L}>0$，使
  $$
    \boxed{\quad
       \liminf_R\inf_{0\le\lambda\le L}
       (tR)^4\min\{N_{R,\lambda}(\lfloor tR\rfloor),
                    V_{R,\lambda}(\lfloor tR\rfloor)\}
                        \ \ge\ c_{\zeta,L} t^\zeta
                                    \qquad(0<t\le t_0).
         \quad}                                                     \tag{2}
  $$
  在一串 $t\downarrow0$ 上右边可用同一正常数。故任一这样的热列上，即使只匹配严格分离的两流，[有界电荷尺度](../current/atom.md)仍被排除，同时[规范质量](../current/band.md#同一条磁列上的读法)有 $M_l L_l=O(1)$。若两流在每个固定正距还有缩放上界，则每个正距紧区间都有共同正下界。
* 固定剂量再看格距上极限，并令剂量本身趋零或无穷。对每个 $\zeta>0$，写 $P_a(\lambda)=\max(\lambda^\zeta,\lambda^{-\zeta})\lambda^a$。若 $0<\lambda<\infty$，
  $$
    \begin{aligned}
        \limsup_R Rm(B_R(\lambda))
           &\lesssim_\zeta P_{1/(3-y)}(\lambda),\\
        \liminf_R \frac{\chi_1(B_R(\lambda))}{X_R}
           &\gtrsim_\zeta P_{(3-q)/(3-y)}(\lambda)^{-1},\\
        \liminf_R \frac{\chi_2(B_R(\lambda))}{Y_R}
           &\gtrsim_\zeta P_{(3-2y)/(3-y)}(\lambda)^{-1}.
    \end{aligned}                                                    \tag{3}
  $$
  $\chi_1,\chi_2$ 分别是一荷、二荷二点的全格和。这里准许用趋于 $\lambda$ 的实际剂量，不交换两次极限。尚未给第一项的下界。

## 逐窗收敛与严格正值

[升温窗 (1)](warm.md#全部半径的窗口)给每个固定阶紧盒内磁矩的剂量连续模 $C_\alpha |\lambda-\lambda'|^\alpha$，可取任意 $0<\alpha<1/2$，无二荷时可取 $1/2$。复窗用绝对值表。指示窗也允许。所有零场磁角色矩的上界均可按 Ginibre 使用临界的[最近点界 (5)](quadrupole.md#磁矩不需删掉接触)，故任取紧剂量段都可用高矩、平移分盒和 Schwartz 截断。由稠密选择取共同一致极限。分离点的核在实位置上一致局部解析紧，按[分离解析图](../../../ising-to-o-n/work/embedding/association/harmonic-array.md#解析图)每次复制所需的反射范数都用临界上界。对任意 $\lambda_R\to\lambda$ 取极限，已知的磁窗积分唯一确定其核，故在位置与剂量紧集上一致。最近点可积支配照旧给强收敛。联合随机场的存在只需二阶紧性和逐阶一致可积。

临界的固定小盒中互离两窗或真二荷与两枚普通端的三窗有正下界，故由[逐轨迹保正 (2)](warm.md#全部半径的窗口)，任一热态仍有同样的正下界，常数允许依赖 $L$。二点由坐标压缩，在任意紧的固定倍率范围，均与临界的一荷或真二荷轴值可比。三点先取分离三窗中达到平均下界的位置，然后平移二荷到目标位置，用[移动一枚普通端 (2)](../../../ising-to-o-n/work/embedding/association/harmonic-move.md#结论)依次移动两枚普通腿。其证明需要的分离核、空带和复盘上界均可用临界上盖，普通轴值下界与行和条件已对本剂量验证，有限图开迹代数完全不变。

为避免把固定临界温度的定理直接用于变温，说明[联合局域场](../../../ising-to-o-n/work/embedding/association/harmonic-complete.md)所需的输入。[排序磁行](../../../ising-to-o-n/work/embedding/association/harmonic-row.md)的上界对任意格距、任意多的角色乘积均由 Ginibre 在临界取得，复标签换实部、虚部后取绝对系数和即可。分离聚簇沿用[反射预测](../../../ising-to-o-n/work/embedding/association/harmonic-limit.md)，每个真实齐次自由态混合，谱锥与预测常数由格子几何固定，有限点词的镜像范数有统一上界。其余联合论证只在极限反射空间进行。一次流测度用实际齐次温度的[逐面不等式](../current/port.md)，在[旋转论证](rotation.md)内实磁乘积及稀有事件所需的高矩均仍由临界支配。第三轴的流谱上界、镜面转移和磁谱锥一致，故每个聚点都继承同一旋转范围。未在此无条件选出全剂量同时连续的一次流。

## 以同一批过去标志读热态

写 $I_j$ 为[临界复返表](quadrupole.md#同时读两种增长与返回)中的标志，$I_0=1$。对任意固定 $j\in\mathbb Z$，记 $r=2^j$，在同一格距列上
$$
    \frac{\Gamma_{rR}}{\Gamma_R}\ \longrightarrow\ D_j,\qquad
    D_j^2=r^3\lim_R\frac{Y_{rR}}{Y_R}.
$$
$D_j>0$ 且 $D_{j+1}\ge 2^{3/2} D_j$。由遍历极限，两个方向都有
$$
      D_j=r^{3-y+o(1)},\quad
      \lim_R\frac{X_{rR}}{X_R}=r^{3-q+o(1)},\quad
      \lim_R\frac{Y_{rR}}{Y_R}=r^{3-2y+o(1)} .
$$
固定的 $I_j=1$ 在真实列上充分大后也为一。在 $rR$ 的临界单位下，原温度对应的剂量趋于 $\lambda D_j$。特别当 $j\to-\infty$ 时临界与热态在这些单位下的所有磁矩之差趋零，在紧剂量段一致。取原来向内的返回列就有磁矩返回。固定大负标志上，临界有同一非高斯亏损和正的同盒二点，故同一亏损的一半在热态仍成立。在全部足够负的标志上，普通和真二荷两点在单位距离有共同上下界，证明同上。两侧最近标志离任意远指标的距离为 $o(|j|)$，故按轴值递减插值得 (1)。

只要 $\lambda D_j\le1$ 且 $I_j=1$，就有
$$
  \chi_1(B_R(\lambda))\gtrsim X_{rR},\quad
  \chi_2(B_R(\lambda))\gtrsim Y_{rR},\quad
               m(B_R(\lambda))\,rR\lesssim 1 .
$$
常数在这些选择上共同，格距阈值可依赖 $j$。最后一项取普通轴二点在半距与全距的比，用轴向正转移。令 $j$ 是满足这两个条件的最后标志，得 $\log(2^j)=-(1/(3-y)+o(1))\log\lambda$ 于 $\lambda\downarrow0$ 与 $\lambda\to\infty$，由标志相对间距趋零。这给 (3)。相同的标志上，实际温度的 $X_{rR}^{\rm actual}$ 至多等于临界值，又 $G_{\rm actual}(rRe_1)\gtrsim a_{rR}$，所以[一次磁增长的两流带](../current/band.md#一步结论)给共同 $d,c>0$，在 $t=dr$ 处 (2) 左边至少为 $c$。对足够小的 $t$ 用上方最近标志及轴单调，即得 (2)。

## 全温度轴上的二荷磁化率

另有不选子列的结论。对充分小的 $\tau>0$，
$$
                   \boxed{\quad
                 \chi_2(\beta_\chi-\tau)\gtrsim\tau^{-\delta}
                         \quad\text{有固定 }\delta>0 .
                    \quad}                                         \tag{4}
$$
事实上在任意 $R$，按[盒方差单位](warm.md)取 $f=\mathbf1_{Q_R}$，临界 $\langle|U_R(f)|^2\rangle$ 有绝对正下界，此处必须把 $b_R$ 换成 $h_R$。故 $\tau\Gamma_R\le1$ 时由保正得 $\chi_2(\beta_\chi-\tau)\gtrsim Y_R$。又 $K\le 2G^2$ 和临界红外给 $\Gamma_R\lesssim R^2$，取 $R$ 为 $\tau^{-1/2}$ 的足够小固定倍，用[全盒正幂](../../../ising-to-o-n/work/xy-cft/endpoint/power.md)即得。用[末端版](terminal.md)还可把条件换成 $\tau A_R\le1$。若 $X_R\lesssim R^{2-\sigma}$ 且 $A_R\lesssim X_R R^{-\sigma'}$，$Y_R\gtrsim R^\eta$，可取 $\delta=\eta/(2-\sigma-\sigma')$，指数可事先缩小。
