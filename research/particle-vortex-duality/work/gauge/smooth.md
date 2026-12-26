# 真实活动积分的局部梯度和 Hessian 误差

**研究推导，待复核。** 使用[活动塔](tower.md#初始条件和记号)的符号及初始条件。取固定 $B$ 的[大正质量 $t=2Be^2/a_h$](../convex/action.md#任意固定的质量增量与锐窗)，或[共同中心上的固定质量紧段](window.md#结论)。先给定所需的幂次 $J>0$，再取充分大的固定窗口常数 $K'$，最后令 $h$ 足够大。以下对 $N>h$、每层足够大的全部容许环面及所列区域族一致。所用真实活动积分不改变锐窗，也不增加位移层数的上限。

## 结论

令 $\mathcal G_h(y)$ 为给定 $\sigma,w$ 的[未移心正活动积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)。记
$$
   V_h^{\rm loc}(y)=
       \sum_{q:\ d_h(q,R_h)\ge r_h}
                  (\mathrm{eLh}+\mathrm{wLh})(h,y,q),\qquad
   \mathcal R_h(y)=-\log\mathcal G_h(y)-V_h^{\rm loc}(y).
$$
$R_h$ 为移除集，空集的距离取无穷大。使用[折叠站项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L197-L202)。取一个或两个坐标 $x,y'$，各自是标量的实部、虚部或一个键的**实际角**。键按起点计。若在变化位置满足[小场和余地条件](tower.md#初始条件和记号)，则
$$
   \boxed{\begin{aligned}
       |\partial_x \mathcal R_h|&\le C_J g_h^J,\\
       |\partial_x\partial_{y'}\mathcal R_h|
                   &\le C_J g_h^J e^{-c\,d_h(x,y')} .
   \end{aligned}}                                                   \tag{1}
$$
$c>0$ 不随总体积和深度改变。允许 $x=y'$。具体地，位置距 $R_h$ 至少 $C_0 r_h$，局部 $C_0r_h$ 邻域内 $|Z|\le C\ell_h^3$、面主角至多 $C g_h\ell_h^3$ 即满足小场要求。真实起始配置需有 `Adm` 和 `RefU`，保留数据固定；在远处未假定空结构。无移除时 $V_h^{\rm loc}$ 没有删项。若存在整张小表，或在包含所需余地的小区域用实小表延零，也可将求导的折叠项换为[无折叠小数据作用](../convex/action.md#局部导数与纯角项)，见末节。此结论用于负对数的梯度和 Hessian，终点的锐截断指示本身不在微分中。

## 开关给值的误差及空间尾

先固定一个高度 $j$ 上的真实背景和保留数据。考虑一枚或两枚数据开关，改变分别在 $D_1,D_2$，这些位置均距 $R_j$ 至少 $10r_j$。开关位置允许是一整块，记 $D$ 为其并。两开关时各坐标只受一枚开关影响。假设每份输入单独满足可容许性，且变化附近各参考球能在**与开关值无关的规范**中同时表示为
$$
               |g_j Z|+|A|\le C_{K'}g_j\ell_j^8 .
\tag{2}
$$
这里只需在每个遇到变化的半径 $r_j$ 球上有共同表示。若两份输入经各自规范变换后已在同一邻域内为 (2) 且在邻域外相同，也适用。这样的规范变换保持保留数据和正积分，见[局部变换](tower.md#逐层小规范)及[GG 的规范协变](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L2763-L2805)。

写 $\Delta_1$ 为值差，$\Delta_{12}$ 为两开关的交替差。则有
$$
 \begin{aligned}
       |\Delta_1\mathcal R_j|
              &\le C_{K'} |D_1| e^{-c_1 K'\ell_j},\\
       |\Delta_{12}\mathcal R_j|
              &\le C_{K'} |D_1|
                              e^{-c_1 K'\ell_j-c_2 d_j(D_1,D_2)} .
 \end{aligned}                                                       \tag{3}
$$
常数 $c_1,c_2>0$ 可先于 $K'$ 确定。给出系统权的细节，以排除体积因子。

* 在[`swL`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L208-L215)用每份 $D_i$ 下方的全体细站为位置，大小 $K'$，速率取 $\gamma/4$，不加分量开关。`AdmSys` 因速率小于 $9\gamma/10$ 而满足。不遇变化处的球只需原单个参考解。遇到变化的球取 (2) 表，外部置零。按[系统范数 `NB`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L23-L51)，把每个数据分成基值和只在其位置改变的开关差，系统上界至多 $C K' C_{K'}g_j\ell_j^8$。没有按开关所含的站数放大，因为每个输入坐标只有一枚开关。由[`MinF1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65)，系统场界小于 $c_R$。对每个单独状态的曲率，用单点数据界 $C C_{K'}g_j\ell_j^8$ 再乘 $25^{-(N-j)}$，小于 $K'^6 r_j g_j\ell_j^8\,25^{-(N-j)}$；单点解与系统解由唯一性相同。故 `A3` 也成立。`A2` 在移除区附近因输入未变而满足，`A4` 逐状态已知。
* 用[`IndC0` 和 `IndC1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L218-L228)展开负对数，常量消去。对 $d_j(q,R_j)\ge r_j$ 站，减去无移除读数后，两份余项的系统界各为 $e^{-\gamma K'\ell_j/200}$。其余 $q\notin R_j$ 站由[铺分距离 (b)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L57)仍可用前两份系统界，至多 $K'+e^{3\ell_j}$。它们离 $D$ 至少 $9r_j$。取[开关混合差分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L81-L88)，每个输出至多再乘四，除以连接此站及所有所读开关位置的网络权。该网络长度在 $j$ 格单位下至少为 $d_j(q,D_1)-C$，两开关时也至少为 $d_j(D_1,D_2)-C$；块内偏移仅损失固定常数。对近移除的站再保留到 $D$ 距离的一部分，足以吸收 $e^{3\ell_j}$ 并得到 $e^{-c_1K'\ell_j}$。以余下的站距指数求和只付 $C|D_1|$。
* 余下各层的 $\mathrm{tS}$ 用[`IndC3` 第一式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L230-L236)。其中减去全部开关为零时的值对所求交替差无影响。开关大小由 $K'$ 除成一，**位置及速率仍保留**。高度 $i+1>j$ 的每站先有 $2K'e^{-(3/2)\gamma\,5^{i+1-j}r_j}$，再有以上网络距离尾。该尾按 $j$ 格步读，故按所有输出求和至多 $C5^{3(i+1-j)}|D_1|$，两开关时另有 $e^{-c_2 d_j(D_1,D_2)}$。沿 $i$ 的和仍给 (3)。

## 逐个深度保留正积分

以 $y_*$ 为高度 $h$ 的起点，$\lambda$ 表一或两枚实坐标的变化量，键角单位先取 $g_h$，标量单位取一，令 $|\lambda_i|\le2$。取[未移心标签](tower.md#初始条件和记号)，从 $h$ 至 $j$ 的构形记为 $Y_i(\lambda)$。定义
$$
       P_{h:j}(\lambda)=
                 \sum_{i=h}^{j-1}\sum_{q\notin R_i}
                   \mathrm{kerX}(Y_i(\lambda),Y_{i+1}(\lambda),q).
$$
以 $\delta$ 表对应值减 $\lambda=0$ 的值。将真实积分在高度 $j$ 断开，前段标签在 $\lambda=0$ 的边缘归一概率记为 $\nu_j$。它的密度正比于
$$
                   e^{-P_{h:j}(0)}\mathcal G_j(Y_j(0))
$$
乘固定的标签域指示及常量，直接用[`GG` 的递推定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)即可。于是
$$
   F(\lambda)=\log\frac{\mathcal G_h(y(\lambda))}
                            {\mathcal G_h(y_*)}
          =\log\mathbb E_{\nu_j}
                \exp[-\delta P_{h:j}+\delta\log\mathcal G_j].
\tag{4}
$$
对 $h\le j<N$ 令
$$
      F_j(\lambda)=\log\mathbb E_{\nu_j}
                 \exp[-\delta P_{h:j}-\delta V_j^{\rm loc}(Y_j)] .
\tag{5}
$$
这里 $\delta$ 作用于整个读数，不用 $\lambda$ 改变 $\nu_j$。故 $F_h=-\delta V_h^{\rm loc}$。在 $j=N$ 定义 $F_N=F$，(5) 中改用[最细层实际作用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L60-L71)。

给定前段的任意标签，按[有限传播及规范对齐](tower.md#逐层小规范)，可把 $Y_j(\lambda),Y_j(0)$ 在传播柱的各个连通外环带内用共同规范配平，在柱内满足 (2)。它们在距 $R_j$ 至少 $10r_j$ 的区域内才有差异，变化的 $j$ 层站数至多
$C r_h^3\,5^{3(j-h)}$。在 (3) 对**两份构形整体用一枚开关**，位置取全部差异区域。两种输入分别可容许，保留数据固定；用于 `A3` 的共同小表在上述规范中直接具备。$V_j^{\rm loc}$ 由折叠定义逐站保持规范不变。故
$$
      \sup_\lambda |F(\lambda)-F_j(\lambda)|
                  \le C_{K'}r_h^3\,5^{3(j-h)}
                                      e^{-c_1K'\ell_j}.
\tag{6}
$$
这是逐路径把 (4) 的实指数换成 (5) 的实指数，取正积分并取对数后仍是同一个误差。没有在整层积分上使用 $O(5^{3N})$ 的绝对误差，也没有对 $\log\mathcal G_j$ 的复零点作假设。

## 导数随深度的增长及插值

对任意固定的 $m$，有
$$
       \|F_j\|_{C^m([-2,2]^d)}
                 \le C_{m,K'} g_h^{-b_m}
                                 \exp(b_m(j-h)),
                    \qquad d=1,2 ,
\tag{7}
$$
这里 $b_m$ 可在取 $K'$ 前确定。对 (5) 的指数逐路径求导，单步导数至多 $C_m$，复合至多 $C_m^{1+j-h}$，每个被读作用或核至多另付 $C_m g_j^{-2}$，见[每步微分](tower.md#每步微分的常数)。按传播柱，每层至多 $C r_h^3\,5^{3(j-h)}$ 个站有变化，包括 $V_j^{\rm loc}$ 的折叠邻域。$g_j^{-2}=5^{j-h}g_h^{-2}$，$r_h$ 的固定幂可用 $C_{m,K'}g_h^{-1}$ 等吸收。对正积分的对数求导，得到倾斜概率下这些导数的有限次累积量，逐项用前述确定上界。零阶界用 $F_j(0)=0$。所有运算在固定有限体积上由平滑的有限维被积函数完成，固定标签域不变，最细层同样适用。这证明 (7)。

取 $m=4$，对相邻两项 $F_{j+1}-F_j$ 在内半盒作实插值。若函数值界为 $A$、四阶界为 $M\ge A$，则至三阶导数至多 $C A^{1/4}M^{3/4}$。沿实方向作三次多项式插值，步长为 $(A/M)^{1/4}$ 的小固定倍数，再用极化即可。由 (6)–(7)，各差的 $C^3$ 范数至多
$$
        C_{K'} g_h^{-b}\,
            \exp\{b(j-h)-c_1 K'\ell_j/4\},
$$
$b$ 与 $K'$ 无关。因 $\ell_j=\ell_h+\tfrac12(j-h)\log5$，取 $K'$ 充分大后可几何求和，得到
$$
       \|F-F_h\|_{C^3([-1,1]^d)}
                          \le C_{K'} e^{-c_3 K'\ell_h} .
\tag{8}
$$
这也给同一坐标二次微分；同理若需任意预定的有限阶数，可将四阶换成大一阶，另取 $K'$ 门槛。

## 两个位置的指数尾

若 $x,y'$ 分处两处，用初始条件下的两枚独立开关，以 $\pm u$ 或 $0,u$ 为两种参数值，$0<u\le1$。在初始高度 (3) 直接给
$$
          |\Delta_{12}\mathcal R_h|
             \le C_{K'}e^{-c_1 K'\ell_h-c_2 d_h(x,y')}.
$$
即使其余真实构形任意，只须在变化处有规定的参考球。由 (8) 中的三阶界，实二阶差商与所需混合导数之差至多 $C_{K'}u$。取
$u=\exp[-(c_1 K'\ell_h+c_2 d_h(x,y'))/3]$，
得混合导数的指数尾。若两坐标同站，可直接用 (8)。最后对实际角的每次微分至多再付 $g_h^{-1}$，由 $K'$ 的预留幂吸收。这证明 (1)。同样的交替差论证给一个位置的导数相对远处另一批**局部小数据**的变动上界 $C_J g_h^J e^{-c d_h(x,D_2)}$，第二批只需做一枚开关且相应输入均成立 (2)，不需对第二批取微分。未要求不同的移除几何共用保留变量。

## 用无折叠表或整个角响应

若给定一张小实表，在变化附近的 $C_0r_h$ 邻域内与原数据规范相连，可用这张表延零的无折叠有效密度总和 $V$ 替代 $V_h^{\rm loc}$ 取导数。对距变化点 $\le r_h/20$ 的站，按[局部规范比较](../diagonal/localize.md#球心的读数)，折叠前后同一站值差至多 $C g_h^{-2}e^{-c r_h}$。共同规范可保持固定后变化，单站高阶导数界由[活动塔的最后一节](tower.md#每步微分的常数)；实插值给对应的单槽和两槽导数误差。远站用两套各自的局部导数尾：无折叠表用[单开关导数](../convex/action.md#局部导数与纯角项)，折叠项的输入若动到距中心 $D$ 的实坐标，涉及它的径向路径和原像的距离至少 $D-O(1)$，所以同样有 $C g_h^{-2}e^{-cD}$ 界，保留固定阶导数时可稍减速率。求和时，二阶导数总可把到较远槽的距离用于保留两槽间距的一份指数；在近站同时用单站差的指数小量。必要时再增大 $K'$ 即得 (1) 的同式。没有全表时，保留折叠站项即可。

特别，若内盒标量盘及所需外部数据满足上述小量与缓冲，内盒上的真实负对数积分与[粗标量作用](../convex/action.md#尺度与结论)在 Hessian 上只差一个指数行尾、算子范数 $O_J(g_h^J)$ 的矩阵。允许直接加入同一软惩罚。对给定 $B$，这比 $\mu^2=B g_h^2$ 小，因而保留标量强凸性。对各内槽都用同一张表求变分时，真实活动积分的规范协变仍由内区换元给出，光滑误差没有破坏梯度相消。
