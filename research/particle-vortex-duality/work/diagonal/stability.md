# 无移除递推的质量方向稳定性

**研究推导，待复核。** 本页在 [GG 的实际构造](counterterm.md)中保持经典参数和格距不变，只改质量反项。取 $\kappa>0$、充分小的 $\delta_0>0$ 及充分大的 $\ell$，$\epsilon=\delta_0 5^{-N}$，$g=e_f=e\sqrt\epsilon$。下文的正小量和大常数可以在固定 $\kappa,\delta_0$ 后、选充分大的 $\ell$ 以前确定。

## 结论

可在原构造选择中心反项 $d_*(N,n)=2g^2\mu_*$ 及正数 $c_*$。于是对
$$
              \boxed{\quad
            d(N,n;t)=d_*(N,n)+t\epsilon^2,\qquad
                        |t|\le c_* e^2/\delta_0
                     \quad}                                        \tag{1}
$$
的**全部**质量值，同时有原[共同反项的隙与非零四点](../gauge/family.md#共同结论)、[联合局部隙](local.md#结论)、[冻结层极限](freeze.md#结论)、[连续全旋转](rotation.md#结论)以及[短距 Maxwell 极限](maxwell.md#结论)。参数区间、容许倍数、逐层边长下端、连续隙下界和非零见证可以共用。这里的反项改变在裸作用中为
$\frac12 t\epsilon^2\sum_x\rho_x^2$，是物理质量平方的改变。该区间在 $e\to0$ 时缩小。它没有断言越过临界点。

中心的额外选取是让**末层提取系数为零**。在同一环面、同一套小场数据及给定一致局部界的轨道中，该零点唯一。偏离中心时保留其余的逐层界，末层提取系数一般不再为零。以下给出定量估计，同时记录用于[物理密度](pressure.md)的二阶误差。

## 变量和局部界

采用[从细到粗的编号](window.md#结论)。$L_j=5^j$，第 $j$ 步由 $j-1$ 到 $j$，对应源码的 $h=N-j$。令
$$
   r_j=g\sqrt{L_{j-1}},\quad P_j=K^2(-\log r_j)^8,\quad
          \lambda_j=r_j P_j\qquad (1\le j\le N).
$$
$K$ 为窗口大常数。固定阈值后，
$$
           \Lambda_\ell:=\sum_{j=1}^N\lambda_j
                    \le C e^{-\ell}(1+\ell)^8 .
$$
这里 $\lambda_j$ 只表示此步小量。写 $\mu=d/(2g^2)$，用
$$
 W_j=\mathrm{WW}(\mu,N-j),\qquad
 A_j=L_j^{-2}\mathrm{mm}(\mu,N-j),\qquad
 S_j(W)=\mathrm{SS}_{N-j}(W).
$$
递推见[具体定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L108-L125)。记 $\|\cdot\|_j$ 为在指定正速率和正小域上 [Loc 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L28-L43)中界的下确界。仅对满足其余局部类条件的实相互作用使用此记法，允许为半范数。局部类对加法、实数乘法和真空取值封闭，见[逐项证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L161-L201)。

取两条轨道之差记 $\Delta$，初值差为 $b$。对三条等距轨道，写 $\Delta^2 U=U(\mu+b)-2U(\mu)+U(\mu-b)$。只要输入轨道在各步前均处于固定的界内，就有
$$
\begin{aligned}
 \|\Delta W_j\|_j+|\Delta A_j|
                      &\le C L_j |b|,\\
 \left|\Delta A_j-\frac{L_j b}{D_j^2}\right|
                      &\le C\Lambda_\ell L_j |b|,\qquad
 D_j=1-\frac{4\kappa L_j^2 x_0^2}{\mathrm{pin}(j)},\quad D_0=1,\\
 \|\Delta^2 W_j\|_j+|\Delta^2 A_j|
                      &\le C L_j^2 b^2 \lambda_j^2,\qquad j\ge1 .   \tag{2}
\end{aligned}
$$
$x_0=\epsilon$，$9/10\le D_j\le1$，见[常量解的导数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L445-L464)。在第一、二行取 $\Delta U=U(\mu+b)-U(\mu)$。下文还说明如何由中心轨道直接保证该界内条件。

## 一步对相互作用的微分

对固定大小球内的 $W$ 及实局部方向 $V$，有
$$
              \|D^k S_j(W)[V,\ldots,V]\|_j
                   \le C_k(\lambda_j\|V\|_{j-1})^k,\qquad k=1,2.     \tag{3}
$$
方向导数先在每个可容许场上取值。以下只用导数的系统界及实差分的 Loc 性质。

为证明 (3)，在[一步局部性证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L1291-L1305)中保留 $\mathrm{core}$ 的结论。其输入 $W_f$ 的条件是标签级数和系数的系统界。取 $\|V\|_{j-1}\le1$，用[同一个标签展开](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTay.lean#L26-L40)分别展开 $W$ 与 $V$。在 $W+zV$ 上给系数取线性组合，系统界的常数用 $B=C_W+|z|$。这里 $z$ 允许复数，实际背景和此前产生的 $W,V$ 均不改。这个调用不把非实相互作用直接交给要求实性的 Loc 结论。核心估计只用
$$
              ((3P_j/5)^3+B(3P_j/5)) r_j\le\eta_1 .
$$
原锐窗半径 $P_j$ 满足[步窗口假设](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L205-L230)，所用 $\mathrm{IsWin}$ 半径就是 $3P_j/5$。故 $|z|\le c/\lambda_j$ 时，所有局部系统上的逐站密度界统一成立。积分中的指数对 $z$ 仿射，密度全纯性由[步积分定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L102)给出，亦可对固定的任一系统值另取以 $z$ 为唯一参数、权恒为一的系统来应用核心估计。按 $125$ 个子站求和并从步前位置移回步后块内任一点只花固定常数，见[系统权的移动](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L65-L70)。

对系统范数使用 Cauchy 公式是合法的。由[系统范数的具体分解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L40-L49)，界为 $C$ 的集合对逐点收敛封闭。指标子集有限，分解的每项值及上界在紧圆盘或紧区间中，用所有系统点的乘积紧性取子网，读数范围、加和与权之和条件均保持。故复圆周积分可先用 Riemann 和、再逐点传给极限。应用 Cauchy 得 (3)，球内两个实端点之间的差分还具有原 Loc 的全纯、规范、平移、共轭及实性条件。一般方向先归一。若半范数为零，可让归一上界趋零。

## 线性部分和余项的传递

设 $Z_j(q)=\mathrm{dat}'_j(q)\mathrm{dat}_j(q)$，写 $\mathcal B$ 为把当前站点下的 $125$ 个子站相加。GG 的二阶提取记为 $\mathrm a_j$，扣去常数及提取的二阶项记为 $\mathrm{irr}_j$。这些运算均为线性。由[常模递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L869-L875)及[原相互作用的显式形式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L647-L704)，
$$
\begin{aligned}
 A_j&=5(D_{j-1}/D_j)^2 A_{j-1}
                    +L_j^{-2}\mathrm a_j S_j(W_{j-1}),\\
 T_j&=S_j(W_{j-1})+ L_{j-1}^2 A_{j-1}\mathcal B Z_{j-1},\\
 W_j&=L_j^2 A_j(Z_j-x_0^2)+
       \sum_{l=1}^j\mathcal B^{\,j-l}
             \big(\mathrm{irr}_l T_l-(\mathrm{irr}_l T_l)_{\rm vac}\big).
\end{aligned}                                                       \tag{4}
$$
对未预设落在中心射击区间的 $\mu$ 也可用首式，因为它只依赖提取的线性及[常量二次项的提取](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L480-L522)。后两式本身是代数恒等式。

使用[提取和余项衰减](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L90-L108)及[系统求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L736-L789)。有
$$
 \|L_j^2(Z_j-x_0^2)\|_j+\|L_{j-1}^2\mathcal B Z_{j-1}\|_j\le C,\qquad
 L_j^{-2}|\mathrm a_j f|\le C\|f\|_j .
$$
把 $l$ 层的余项在 $j$ 层场上读取有 $5^{-4(j-l)}$，按块求和的体积是 $125^{j-l}$。要把每站的局部界搬到 $j$ 块内任意一点，系统速率用第 $j$ 层的速率，一次搬运只付固定倍数。等价地按[原递推界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L761-L779)每步支付 $375/625=3/5$ 也足够。故对任意线性组合 $\delta$，置 $U_j=\|\delta W_j\|_j+|\delta A_j|$，$E_j=\|\delta S_j(W_{j-1})\|_j$，有
$$
 \begin{aligned}
 |\delta A_j-L_j\delta\mu/D_j^2|&\le C L_j\sum_{l=1}^j E_l/L_l ,\\
 U_j&\le C|\delta A_j|+
       C\sum_{l=1}^j (3/5)^{j-l}(E_l+|\delta A_{l-1}|) .
 \end{aligned}                                                       \tag{5}
$$
这里的局部范数还需各代数项的结构性质，它们由[重排的局部性证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L812-L829)得到。证明中原有的数值上界仅用于得到特定常数。各项为有限局部类成员的结论只需有限界。

取一阶差，(3) 给 $E_j\le C\lambda_j U_{j-1}$。置 $B_j=\max_{l\le j}U_l/L_l$，则 (5) 给 $B_j\le C(|b|+\Lambda_\ell B_j)$。选 $\ell$ 足够大吸收右端，便得 (2) 前两行。对二阶差，把两个端点分别在中心作一次带二阶余项的 Taylor 展开，得
$$
      E_j\le C\lambda_j U_{j-1}
                   + C\lambda_j^2 L_{j-1}^2 b^2,\qquad U_0=0 .
$$
$\lambda_j$ 随 $j$ 不减，因各 $r_j$ 均可取在 $r(-\log r)^8$ 递增的区间。把 (5) 除以 $L_j^2\lambda_j^2$，用 $\sum_{l\le j}L_l/L_j\le5/4$，对 $\max_{1\le l\le j} U_l/(L_l^2\lambda_l^2)$ 作同样吸收，得末行。这里两处 $\delta$ 分别为一阶、二阶差。

## 留出固定质量区间

说明选参数时的余量。先沿[原小场解与递推的构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L996-L1076)定一个正域、正速率及固定上界 $C_W\ge1$。必要时减小速率和域，保留 (3) 与 (4) 的各常数。原局部类的界在较小域、较小速率仍成立。给后续 GG 的基准参数用 $2C_W$。原 [FlowA](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopG.lean#L18-L20) 的存在性当然保留，且中心可特意取在原 $C_W$ 界内。此时才按[后续统一选数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L39-L106)取 $K,c_R,\delta_0$ 和其余常数，最后取 $\ell$ 达到以上使用的门槛。若需缩小 $\delta_0$ 的范围，在取它之前完成。此过程保留所有原条件。

在[生成具体环面数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L205-L230)时，保留从 FlowA 取得而源码丢弃的 $\mathrm{mm}(\mu_*,0)=0$。在相同环面与同一小场参数下，有界轨道若同样在末层有零提取，则由 (2) 第二行和 $C\Lambda_\ell<1/2$ 得 $\mu=\mu_*$。原选择时的[铺分和几何构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L279-L351)与改变 $\mu$ 无关。这里的零点条件没有被当作普通 [Good](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L55-L83) 的组成部分。

从最细层开始，设此前各层都在 $2C_W$ 界内。用 (2) 前两行控制下一层差值至多 $C L_j|b|$。一步的 Loc 结构和有限界先由实端点的[一步定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSer.lean#L41-L50)及原有代数运算得到，再用差分界压到 $2C_W$。只要 $L_N|b|\le c_*/2$，常数 $c_*$ 取足够小，这个归纳就保持全部 $2C_W$ 界。对 (1) 有
$$
                     L_N |b|
                  =5^N\frac{|t|\epsilon^2}{2g^2}
                  =\frac{\delta_0 |t|}{2e^2}.
$$
故实际变动后的参数仍满足 Good，所有先在 Good 上量化的气体、非零读数及后续结论均同样成立。每个固定 $N$ 沿中心反项的任一聚值子列，质量扰动后的聚值只增加 $t\epsilon^2$，因此可同时采用[冻结系数](freeze.md)。这一步未对不同质量的连续聚点作唯一性要求。
