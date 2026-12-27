# 三分量弱桥在锥壳上的两侧时间偏差

**研究推导，待复核。** 取[真空的绝对上界](mixed.md)的三维最近邻零场三分量球面、偶周期磁化率端点原温度周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂 $1+\delta>1$、旧路后有效尺度及合格图 $q$。保留[弱首行](../overlap/total.md#物理矩)、[两份颜色](../fock/bicolor.md#混合的逐阶公式)及[真空正半径](../fock/majorant.md#结论)用到的检验。下述推导不要求二荷可积，也不要求 $q$ 的混合真空高阶矩已有 Wick 值。在未动开侧，允许在看到旧路后指定非负弱端 $W$。

## 结论

$V_q(W,f)=1$，$\nu=\mu^q_{W,f}$，真实终点 $B$、占时 $L$、非负光滑终点权 $\chi$ 及测量紧区按[四分量避锥](../frame/lamp.md#结论)。给定 $0<c<1$，取固定充分大的 $j_0$，定义
$$
    S_{k,e}=\sum_{j=j_0}^{j_0+k-1}
         \frac{X_s}{X_{\lfloor us\rfloor}}
            L\{x:u<|x-B|<2u,\ e\cdot(x-B)>cu\},\qquad u=2^{-j}.
$$
$X_l$ 是普通磁盒和。则有 $b,\epsilon>0$ 和 $C<\infty$ 与 $k$ 无关，使
$$
 \boxed{\qquad
     \limsup_s\nu\!\left[\chi(B)
                  \mathbf1_{\{\inf_{|e|=1}S_{k,e}\le bk\}}\right]
                      \le C e^{-\epsilon k}.
       \qquad}                                                      \tag{1}
$$
特别对任一固定 $V>0$，在这个极限顺序下，$\chi(B)\sup_e e^{-V S_{k,e}}$ 的均值也有指数下降，另付 $\|\chi\|_\infty e^{-Vbk}$ 即可。得到的是[可积情形 (6)](../frame/propagate.md#以真实终点为中心的锥势)所需类型的某个正幂，未取到其中的平方根指数。

更精确地，在格距极限后，对于任一固定较窄开锥内的[试验壳和 $v=\sum_{i=1}^n w_i$](../frame/ring.md#小剂量锥壳的首铃概率和迹的费用)，$n\ge c_0 k-C_0$，以 $\ell=L(v(\cdot-B))$，$\mathbb E_\chi$ 表在联合聚点上乘 $\chi(B)$ 积分。有
$$
     \boxed{\qquad
        \mathbb E_\chi e^{t(\ell-n)}\le C e^{C n t^2}
                                 \quad(|t|\le t_0)
            \qquad}                                                 \tag{2}
$$
其中 $t_0>0$ 固定。这允许在不放大剂量的情形下直接检验时间小于正常总量的任一固定比例。

## 参考开链的两侧

固定足够小的原点邻域，使它与 $\chi$ 的支撑作和以后紧含于 $D\Subset\{f>0\}$。取 $E$ 为终点的内紧区，包含 $\chi$ 的支撑，仍有同一性质。按[两侧输入](mixed.md#需要的两个界)写 $R_b(z)$，记
$$
        R_\chi(z)=\int_E \chi(b) f(b) R_b(z)\,db,\qquad
        H(y)=\int(\chi f)(x-y)h(x)\,dx .
$$
对光滑 $\chi$，$\|H\|_{\rm Lip}$ 有统一界，因 $f$ 在测量紧区有正底且 $\int h f\le1$。取 $E$ 的指示时还保留 $H$ 的上确界。令 $U=\alpha G$，$G$ 为分离极限磁核，$\alpha=1/\sqrt2$。按由内到外的顺序编号合格壳。

对 $0<t<t_0$，有
$$
 \begin{aligned}
        R_\chi(t)&\le C\|H\|_\infty \exp[(t+Ct^2)n],\\
        |R_\chi(-t)|&\le C\|H\|_{\rm Lip} \exp[(-t+Ct^2)n].
 \end{aligned}                                                       \tag{3}
$$
先证正侧的绝对级数估计。将参考开链从终点反读，首枚在第 $i$ 壳的积分为 $\int U w_i=1$。若已在第 $j$ 壳，上一步位置定住，去第 $i$ 壳的费用至多
$$
                   M_{ji}=\mathbf1_{\{i>j\}}+C2^{-|i-j|}
$$
由[逐壳比较 (4)](../frame/ring.md#以首铃所在的壳计数)。取 $a=1+t+C_1t^2$，$P_j=(1+C_2t)a^{n-j}$。则
$$
        t\sum_i M_{ji}P_i
          \le \frac{t}{a-1}(P_j-1-C_2t)+C_3t P_j\le P_j-1 .
$$
取 $t$ 充分小使 $a\le3/2$，固定 $C_1>2C_3$、$C_2\ge C_1$ 即可。每条有限截断的尾链总量受 $P_j$ 支配，故总级数至多 $\|H\|_\infty(1+t\sum_i P_i)$。这给首行，也包括终点指示所需的[正轴界 (1)](mixed.md#需要的两个界)。

在负侧将反读的积分写成势核 $U$ 的参考过程按 $tv$ 首次响铃的期望，含死亡项。正侧绝对级数已可求和，故如[首次响铃](../growth/cone.md#常数项与首个时间标记)，恰为
$$
                    H(0)-\mathbb E_0[H(Z_\tau);\ \tau<\partial].
$$
由[小剂量首铃界 (1)](../frame/ring.md#小剂量锥壳的首铃概率和迹的费用)给出次行。上述两段仅用参考过程，没有把弱桥本身预设为 Markov 过程。

## 末图和初图的两种真空

这批壳和在每个终点都满足[扣去二点的绝对级数 (2)](mixed.md#需要的两个界)，用[壳上的绝对估计 (1)](../fock/shellsum.md#壳势和结论)。该处右侧甚至为 $\exp(C n t^3)$。各处矩阵只从 $\{T,\bar T\}$ 选取，$2^k$ 种号表可用固定倍数缩小收敛半径支付。平移终点不改变该处的距离和同壳尺度界。

以下取 $D_\pm=\pm\operatorname{diag}(2,-1,-1)$，沿用[两种真空公式 (3)](mixed.md#结论)。有
$$
 \begin{aligned}
    \mathbb E_\chi\exp(\pm 2t\ell+t^2\Delta-Ct^3M)
       &\le C e^{Cn t^2} R_\chi(\pm2t)
        \le C \exp[(\pm 2t+Ct^2)n],\\
    \mathbb E_\chi e^{c_1(M+|\Delta|)}&\le C e^{C n}.
 \end{aligned}                                                       \tag{4}
$$
负号用该页 (4)，正号也用同一证明，$R_b(2t)$ 按级数非负。具体地，初图上的真空乘子正且至多 $C e^{Cn t^2}$。末图的单圈 $w_{D_\pm}(t x)$ 至少为一，小圈扣二次项后其对数至少为 $-Ct^3x^3$。$\Delta$ 是小圈跨区二次项的中心化余量，由[两侧指数矩](stripe.md#结论)的证明及[替换真空输入](mixed.md#用分离的二点收缩换掉行列式)支付。特别是这一步没有直接用负参数的三次单位根圈因子作非负函数。

将首行的剂量取为 $u=t/(2(1-\theta))$，$\theta=A t^2$，$A$ 固定充分大，再缩小 $t_0$。用 Hölder，记
$$
          J_\pm=\exp(\pm 2u\ell+u^2\Delta-Cu^3 M).
$$
则
$$
    \mathbb E_\chi e^{\pm t\ell}
       \le (\mathbb E_\chi J_\pm)^{1-\theta}
            (\mathbb E_\chi e^{c_1(M+|\Delta|)})^\theta
       \le C \exp[(\pm t+Ct^2)n].
$$
第一步只需 $(1-\theta)(u^2+Cu^3)\le c_1\theta$。得到 (2)。

## 方向可以后选

取有限个方向及每个方向一份开锥壳上平滑函数，使得对任一 $e$，其中至少一份的全部测试支撑以固定间隙落在 $e$ 的开锥中。按[合格壳的盒和比较](../frame/narrow.md#壳的归一与二阶计算)，沿共同磁核极限，在每个固定 $k$ 的格距充分小时有
$$
                       \ell\le C S_{k,e}
$$
对被包含的那一份势成立。确实 $X_{\lfloor us\rfloor}/X_s\asymp u^3 U(u)$，而第 $u$ 壳的势至多 $C/(u^3 U(u))$。测量势可在取得共同子列以后按极限磁核选取。

若下确界至多 $bk$，则存在方向使 $S_{k,e}<2bk$。因此格点上用这有限份 $\exp(-t\ell)$ 的和乘 $\exp(2Ctbk)$ 支付指示函数。每份都是时间及终点的有界连续测试，故可沿联合聚点应用 (2)。取固定小 $t$ 和充分小的 $b>0$，由 $n\ge c_0 k-C_0$ 即得 (1)。所有几何及幂次比较在所给纪录条件下统一。
