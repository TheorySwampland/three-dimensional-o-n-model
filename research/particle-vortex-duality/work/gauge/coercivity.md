# 活动区内质量增量的标量二次型

**研究推导，待复核。** 使用[细层压强比较](pressure.md#选一个共同的停止高度)的全部选择。停止高度为 $i$，$N>i$，写
$$
      b=a_i,\quad r=g_i=e\sqrt b,\quad l=-\log r,\quad
      L=5^{N-i},\quad s=tb/(2e^2),\quad
                  \mu_t-\mu_*=s/L,\qquad 0\le s\le c_* .
$$
此处的 $r$ 是电荷，几何半径仍写 $r_i$。$i$ 大到满足下述固定下界。常数可依赖固定的 $e,\kappa,d$，与 $N,i$ 和每层充分大的 $M$ 无关。令 $R_i$ 为移除站点集，读一条无标记历史上的实际可容许构形 $y_i$，按[重分解](pressure.md#选一个共同的停止高度)后的同一族及保留数据比较两种输入。$\Delta$ 表示 $t$ 输入减中心输入。

## 结论

在高度 $i$，以 `WS` 表示[带移除区域的相互作用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L126-L139)。有
$$
 \boxed{\quad
       \sum_{q\notin R_i}\Delta\mathrm{WS}_i(q)
                      \ \ge\ -C r^2 V_i-C |R_i| .
 \quad}                                                           \tag{1}
$$
要点是对标量场的一次质量变化在粗格仍给正的二次型。逐站取绝对值会损失一整个 $V_i$。下文先在无移除的平坦数据上求二次型，再回到仅有局部小角的真实构形。

## 无移除的局部函数

在高度 $i$ 的整个环面给定复标量数据 $Z,\overline Z$ 和实键角 $A$。按最细单位将三者都除以 $L$，取小球内的[临界解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L72) $\mathcal F(Z,A)$。写
$$
         D_q(Z,A)=\Delta\mathrm{WW}_i(q,\mathcal F(Z,A)).
$$
这里 `WW` 为[无移除轨道](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L109-L124)。标量两槽可分别复化。对数据上确界所在的固定小球，$D_q$ 有一致界 $Cs$，由[轨道差](../diagonal/stability.md#线性部分和余项的传递)。而且对数据只在一个站或键 $x$ 的改变，差值至多 $Cs e^{-c\,d(q,x)}$ 乘改变量。该式及其在较小盘上的固定次导数版本用[单开关系统](../diagonal/fluctuation.md#内部的-hessian-比较)，对开关外的固定方向取 Cauchy 估计即可。具体地，标记位置给距离权，临界解按 `MinF1` 进入该系统，轨道差按同一 `Loc` 界读取。以下 $d$ 在两个站点间表示粗格距离。

常数项 $D_q(0,0)$ 至多 $Cs b^2$，因为真空数据 $(b,0)$ 上为零，全局相位反号消去标量一次项。令 $K_q(x,y)$ 为 $D_q(Z,0)$ 在零点的标量二次项系数，写成 $\sum\overline Z_x K_q(x,y)Z_y$。这些 Hermite 矩阵平移协变，且
$$
           |K_q(x,y)|\le C s\,e^{-c(d(q,x)+d(q,y))}.
\tag{2}
$$
这是对较远的数据用单开关衰减并把指数率减半。两种同号复标量幂由常相位消去。由相同论证，小球内有
$$
 \left|D_q(Z,A)-D_q(0,A)-\sum_{x,y}\overline Z_x K_q(x,y)Z_y\right|
   \le C s(\|A\|_\infty+\|Z\|_\infty^2)
                          \sum_x e^{-c d(q,x)}|Z_x|^2 .
\tag{3}
$$
确实在实标量射线中取二次 Taylor 余项的积分形式。其逐对系数由 Hessian 给出。与零处之差在角方向付一次小量，在标量方向付两次，后者因当角固定时函数仍关于标量反号偶。对这两条复射线使用固定半径的 Cauchy 界，保留 (2) 的距离衰减，再用 $2|Z_x Z_y|\le|Z_x|^2+|Z_y|^2$。

## 逐步误差的额外小量

按由细到粗编号 $j=1,\ldots,N-i$，令 $L_j=5^j,\ u_j=L_j/L$，这一步输入的耦合 $r_j'=r\sqrt{u_j/5}$，内部步小量
$\lambda_j=C r_j'(1+|\log r_j'|)^8$。此处 $r'_j$ 与几何半径无关。各步的密度差按[一步微分](../diagonal/stability.md#一步对相互作用的微分)有
$$
              \|\Delta\mathrm{SS}_j\|_{\rm Loc}\le C s\,u_j\lambda_j .
$$
在同一个 $\mathcal F(Z,A)$ 上读第 $j$ 步，按该步的归一化其数据至多
$C u_j(\|Z\|_\infty+\|A\|_\infty)$。这是由[逐级临界的传递](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L81-L87)及[小场的归一化界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L152-L176)得到。为看清模长数据的界，在最细单位下临界标量至多 $C(\|Z\|_\infty+\|A\|_\infty)/L$；逐级 `zdn` 的平均复制此界，残差的系数不超过 $1/25$，且实角相位模为一。键角线平均也保持相同的上界。再乘 $L_j$ 即得。第 $j$ 层数据给出的临界解是原解，由小球内唯一性。

$\Delta\mathrm{SS}_j$ 在其本层数据的固定复球上有上述全纯界。全局标量反号和角的电荷共轭使零点的一阶项全消。因此相对于全零数据，每站变化至多
$$
                 C s\,u_j^3\lambda_j(\|Z\|_\infty+\|A\|_\infty)^2 .
\tag{4}
$$
每个高度 $i$ 的站点含 $u_j^{-3}$ 个该层站，且 $\sum_j\lambda_j\le C r(1+l)^8$。

在 $Z=0$ 时，所有细标量和逐层数据的标量均为零。按[逐站递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L112-L124)，将 $D_q(0,A)$ 减 $D_q(0,0)$ 后，所有质量重排项逐个消失，只余各层的密度差。因此
$$
       |D_q(0,A)|\le C s\big(b^2+r(1+l)^8\|A\|_\infty^2\big).
\tag{5}
$$
这里需要 $q$ 逐站的界，不能只用总站点和。

## 平坦角时严格正的全局标量核

令 $K_*=\sum_q K_q$。有 $c_1>0$ 使
$$
                            K_*\succeq c_1s I .                     \tag{6}
$$
按[真空上方的总和恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L126-L130)，在 $(Z,0)$ 的射线上把 $D_q$ 求和后取二次项。初始项为
$$
                       (s/L)\sum_x |(\mathcal H Z)_x|^2 ,
$$
其中 $\mathcal H$ 是临界解的细标量对数据 $Z$ 的一阶映射。其余由各步的 (4) 给出。对格上任一单位幅度平面波，所有余项绝对值之和至多 $C s V_i r(1+l)^8$。此处取实射线上的二次系数，可直接将 (4) 除以射线参数平方再令参数趋零。

按[合并软钉](../diagonal/tree.md#合并高斯消元)，线性化的标量与角解耦，$\psi=\mathcal H Z$ 解
$$
 \big(\mathcal L-4\kappa\epsilon^2+\alpha_L L^{-2}P_L\big)\psi
                     =\alpha_L L^{-3}Z^\uparrow ,
$$
$\mathcal L$ 是细格正 Laplace，$\alpha_L=\mathrm{pin}(N-i)$ 在固定正紧区间，$Z^\uparrow$ 按 $L$ 块续成常量，$P_L$ 为块常量投影。设粗格波数为 $p\in[-\pi,\pi]^3$，同细格波数 $p/L$ 的单位幅度平面波配对。$Z^\uparrow$ 与它在单位体积内的配对模至少 $(2/\pi)^3$，由一维等比和相乘。把左边算子移到该测试上，归一化二阶范数至多 $C L^{-2}$，因为 $P_L$ 是收缩且 $\epsilon L=b$。故
$$
           \|\mathcal H Z\|_2^2\ge c L^{-2} V_N=c L V_i .
$$
对每个平面波已得 (6)，由平移协变即得全矩阵序。此论证保留所有折回模式，只有作下界的测试取主频。

## 回到局部规范与移除区域

将 $R_i$ 的 $10r_i$ 邻域记为 $\mathcal N$，有 $|\mathcal N|\le C|R_i|$。因为 $R_i$ 为 $H_i$ 的五倍块投影，且[保留集的邻域体积界](../diagonal/history.md#保留区与有符号权重的总量)对任意固定扩大倍数成立。对 $R_i$ 的 $r_i$ 邻域以外，按[`IndC1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L221-L228)，带区函数的差与 $D_q$ 在[以 $q$ 为中心的折叠数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L21-L80)上的值相差至多 $C e^{-cK l}$。取 $K$ 预先足够大使该量及下文距离尾均为 $O(r^2)$。对该邻域内未移除站点使用 $2K$ 的粗界，代价 $C|R_i|$。

由[实际窗口的模长与曲率界](../diagonal/history.md#全部窗口内的小参考场)，在上述折叠球上，每个标量的归一化幅度和每个面的主值角分别至多
$$
        U=C(b+\sqrt r\,(1+l)^9),\qquad
        \Omega=C r(1+l)^9 .
$$
沿坐标顺序的径向树把键角改写为围成的面角之和，每个键用至多 $C r_i^2$ 个面；因此折叠后的最大键角至多 $\alpha=C r_i^2\Omega$。折叠只反转或复制原球内的边。故 (5) 至多 $C r^2$，因为 $b=r^2/e^2$。式 (3) 中的系数 $C s(\alpha+U^2)=o(s)$，这里及下文 $o(s)$ 表示界为 $s$ 乘随 $i$ 一致趋零的数。

令 $Z_x=g_i y_i^{\rm scalar}(x)$ 在 $d(x,R_i)>3r_i$ 处取真实值，在其余站点置零。以下把 $K_q$ 中的平坦角配对换为
$\overline Z_x\,U_{xy} Z_y$，$U_{xy}$ 沿 $x$ 到 $y$ 的固定最短坐标路作角的平行移动，取与实标量变换匹配的方向，反向取逆。对所有 $q$ 求和后的总误差至多
$$
                   C|R_i|+C r^2 V_i +o(s)\sum_x |Z_x|^2 .
\tag{7}
$$
为核实这一点，先把 (2)–(3) 所有距 $q$ 大于 $r_i/8$ 的位置去掉，指数尾至多 $C r^2$ 每站。近位置不受折叠影响，若其一的 $Z$ 因置零而改变，或所在 $q$ 没用 (2)–(3)，只涉及 $\mathcal N$ 中的 $q$，按每站常数界支付。其余的标量配对在 $q$ 的径向规范与 $U_{xy}$ 间只差一条短闭路的相位。该闭路在 $r_i$ 球内用 $C r_i^2$ 个面填充，故误差至多 $C\alpha |Z_x Z_y|$。用 (2) 的可和性即得 (7)，同时包括 (3) 的总余项。恢复被去掉的核尾后，主项为
$$
                     \sum_{x,y}\overline Z_x K_*(x,y)U_{xy} Z_y .
$$

最后把这一型限制到边长 $B$ 的每个平移格盒再按 $B^{-3}$ 求和，$B$ 取固定大整数。每对站点与原来同盒的覆盖比例和一相差至多 $C d(x,y)/B$，故由 (2) 产生的误差至多 $C s B^{-1}\sum|Z_x|^2$。含有非零 $Z$ 的盒在 $r_i>B$ 后没有移除点，所有面角至多 $\Omega$。在盒内取一套径向规范，则与平坦配对之差至多 $C_B\Omega s$ 乘盒内平方和。由 (6) 平坦配对至少为 $c_1 s$ 乘同一平方和。先固定 $B$ 足够大，再取 $i$ 足够大，盒平均下界至少为 $(c_1/2)s\sum|Z_x|^2$，足以吸收 (7) 中最后一项。这就证明了 (1)。证明未要求全环面一致存在小角实提升。
