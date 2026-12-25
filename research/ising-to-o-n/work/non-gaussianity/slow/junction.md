# 把不同深度与例外槽合计到终止处

**研究推导，待复核。** 在[依间隙升级](../positive/ladder.md)的形状权下，距最早标签较远的槽可以独立使用较粗的估计。把[一枚标号的静态界](translate.md)合计得到[终止条件 (1)](../positive/seam.md#终止条件)。本页处理整条轨迹筛选后的后验。因而还须处理[改律带来的附加噪声](../positive/change.md#新噪声所需的界)在未到达终止条件的那些表上产生的费用。

## 参数

取[混合投影](subspace.md)的球面模型及[实际筛选](../positive/prune.md)。改用 $n$ 表[阶数定义](../positive/ladder.md#权和阶数)中的大参数。$R\ge n$，全部信号位置在预定的 $O(R)$ 盒内，第一坐标总跨度至多 $C R n^{-a}$，$0<a<1$ 固定。面按递增的整数坐标依次读取，允许未启用的未来坐标，$t(s)$ 为当前面的第一坐标。

先给 $0<\delta<1/20$。取 $A$ 足够大，满足[单层结论](fold.md#设定及结论)和[混合投影](subspace.md)所需的下界，并使 $A\delta>1000$。再取
$$
    L=\lceil n^\kappa\rceil,\quad J=\lceil R^{1/(A+1)}\rceil,\quad
             0<\kappa(A+1)\le a,\qquad
             0<\gamma<\kappa/100,\quad u=n^{-\gamma}.
$$
取 $\epsilon,\eta=\rho-1$ 充分小。$n$ 充分大时 $J>L$。令
$$
            q_j=R j^{-A-1},\qquad \ell_j= R j^{-A+2},
                              \qquad L\le j\le J.
$$
在本页 $\ell_j$ 是普通层最大厚度的量级。$q_j>1$ 于 $j<J$，且 $1/2\le q_J\le1$。取
$$
          \mathcal X_j(s)=
        \begin{cases}
             \{x:x\ge t(s)+q_j/2\},&j<J,\\
             \{x:x\ge t(s)\},&j=J .
        \end{cases}
$$
括号中只在预定信号位置上比较第一坐标。

用 $E_s^G$ 表再给出整条路径筛选事件 $G$ 的实际后验。写 $\mathcal W_r^G$ 为[三阶校正](fold.md#设定及结论)在该后验下的 $r$ 次导数，$B_r^G=E_s^G\mathcal W_r^G$。对所有取自 $\mathcal X_j(s)$、支在长至多 $10\ell_j$ 的法向区间内的点集 $S$，作如下低阶假设，
$$
             \|K_b^G|_{S^b}\|_{S_4}\le j^{-200}
                                         \quad(b=2,3).              \tag{1}
$$
它在[带标号的公共停止](../positive/ladder.md#终点和公共停止)下由
$C n^{-d_b}(\ell_j/R)^{\delta/2}$ 的上界保证。确实覆盖该区间只需固定数目的等宽度量级的二进区间，限制其它槽时四阶 Schatten 范数也只减小。这里只需同样的停止范数成立，不假设改律以后仍有原有正关联。

### 两种形状权

将第一坐标写成降序 $x_{(1)}\ge\cdots\ge x_{(j)}$。用以下任一形状权，
$$
 \begin{aligned}
    \rho_j(\mathbf x)
         &=\exp\!\left[-\sum_{k=L}^j k^A
                         \frac{x_{(k)}-x_{(j)}}R\right],\\
    \widehat\rho_j(\mathbf x)
         &=\prod_{k=1}^j
              \left(1+k^A\frac{x_{(k)}-x_{(j)}}R\right)^{-B}.
 \end{aligned}                                                     \tag{2}
$$
第二种的 $B$ 取为依赖固定参数的充分大常数。第一种是原来的权，第二种在两张表合并时只付次数的指数，下文给出比较。此处统一记作 $p_j$。

在每个时刻，给一枚指定槽加上法向区间 $I$ 的截断。用对角算子 $D_{j,I}$ 乘
$$
          \sqrt{p_j(\mathbf x)\mathbf1_{\{x_1\in I\}}}
$$
并限在 $\mathbf x\in\mathcal X_j(s)^j$。下标一是原有标号。可以不截断，此时 $w(I)=1$。$w(I)$ 用[二进区间](../positive/ladder.md#权和阶数)的归一化宽度。

## 终止处的条件结论

假设按[粗格筛选](../positive/prune.md#适用的粗格)能够在每个 $j$ 下同时对多项式于 $j$ 的预定粗格表和短时段实现[该页 (6)](../positive/prune.md#固定在时段末的真面)。具体只需以下各表。开关及早期历史所用的真自旋均在各张指定真面及其后方。

令 $\mathcal D$ 表全部原图，$\mathcal Y_s$ 表实际资料，置
$$
           H_s=\Pr_\nu(G\mid\mathcal D,\mathcal Y_s),\qquad
                          0<\theta\le1
$$
其中 $\theta$ 是任意预定的常数。选择 $G$ 时在粗格筛选中预留至 $C_\theta j$ 阶的标量交叠矩，$C_\theta$ 为充分大常数。若 $G$ 取所有筛选通过的交集，则 $1-\nu(G)\le\exp(-L^\beta)$，某个固定 $\beta>0$。在如下条件下，除 $\nu$ 概率 $O_P(n^{-P})$ 的实际路径外，对任意给定 $P>0$，所有适用的时刻、$j$ 及区间同时有
$$
 \boxed{\quad
   \left\| E_s\!\left[H_s^\theta\,
                (D_{j,I}\mathcal W_j^G)
                (D_{j,I}\mathcal W_j^G)^{\mathsf T}\right]
                \right\|_{S_4}^{1/2}
                  \le j^{0.39j} w(I)^{1/16}.
       \quad}                                                      \tag{3}
$$
只需在满足 (1) 时检验。$E_s$ 表原先验下的实际条件期望。结论还允许在 $D_{j,I}$ 上另乘任意模至多一的对角权。

由[条件筛选 (5)](../positive/prune.md#保留整条轨迹与当前时刻的比较)及 $H_s\le H_s^\theta$，在同一例外之外，
$$
                    \|D_{j,I} B_j^G\|_{\rm HS}
                         \le \sqrt2 j^{0.39j} w(I)^{1/16}.
$$
因为 $n\le j^{1/\kappa}$、$\gamma/\kappa<0.01$、$1/16>\delta$，右边至多为
$$
            n^{-d_4}\sqrt{j!}\,u^j\, j^{-A-10} n^{-h_0/8}
                                                           w(I)^\delta
$$
对任意预先给定的 $d_4,h_0>0$ 都成立。这正是[只用固定未来表的门槛](../positive/seam.md#终止条件)。

## 真面与筛选表

$j<J$ 时，把最小位置 $x_{(j)}$ 按连续 $d=\max(1,\lfloor q_j/32\rfloor)$ 个法向整数一组分成区间。若这一组的最小整数是 $m$，就在
$$
                        \pi=m-\lceil q_j/8\rceil
$$
处取真面。若 $x_{(j)}\ge t(s)+q_j/2$，则 $t(s)\le\pi$。当 $q_j<8$ 时用 $d=1$ 和整数性，较大时由 $d-1+\lceil q_j/8\rceil\le q_j/2$。最小位置到真面距离可比 $q_j$。当 $j=J$，每个最小位置单作一组，$\pi=x_{(j)}$，并且 $R\le j^{A+1}$。

在每组中，把距真面不超过 $2\ell_j$ 的槽归入普通区域 $S$，其它归 $T$。$S$ 只需取从本组最小整数开始的全部候选位置。$j<J$ 时，[标号估计](translate.md#结论)所需的最小间距可取 $g\asymp q_j$。$j=J$ 时，真面本身作粗格，其余取 $g=1$。在两种情形下 $W\asymp\ell_j$，$R/W\asymp j^{A-2}$，$W/g\le C j^3$。
从 $S$ 的最小深度的固定倍数起，用二进层和完整格胞给出[混合投影](subspace.md#结论)所需的粗格 $U$。预留标号所需的法向余量。每个二进深度内，对应格胞选择可以用在所有子点集以前，故只需一份预先确定的表。至多有 $C\log(2j)$ 层，$R/w\le Cj^{A+1}$，各层厚度为 $O(w)$。$j=J$ 时的真面层用厚度一和单点格胞。

真面分组至多 $C j^{A+1}$ 份。对每份把满足 $t(s)\le\pi$ 的先前时段按[短报告段](../positive/prune.md#切得足够短的报告段)分割，至多再乘 $j$ 的一个固定幂。取到某一短段末时，把真实过去扩至 $\pi$，允许实际观察面在它以前。用[末时固定真面](../positive/prune.md#固定在时段末的真面)的证明，这一扩充不改结果。具体地，末端通过的指示 $h_b$ 用给出末观察资料和 $\pi$ 以前全部真自旋的条件期望作判定。该处用到的末端 $N_b,L_b$ 都只作条件 Jensen 或 Markov，未来信号给出真面后的预测不变。在这个版本中只需保留末端的一次判断，短段的实际中心移动条件仍检查全段。

### 幂次小于一的权

在上述短段内取当前时刻 $s$，置
$$
                 h_s^*=\mathbb E_\nu[h_b\mid\mathcal D,\mathcal Y_s].
$$
因为至 $b$ 的报告都在给出的真面及后方，$h_s^*$ 只用这些后方真自旋、开关和当前资料。这里可将初始开关并入 $\mathcal D$。实际后续噪声在给定这些以后不用前方自旋。

因 $\mathbf1_G\le h_b$，有 $H_s^\theta\le(h_s^*)^\theta$。在[混合条件 (1)](subspace.md#结论)用 $h=(h_s^*)^\theta$。若 $V$ 是该式的交叠，给实际资料取两份独立样本，则
$$
        E_s^{\otimes2} h h' |V|^{2r}
            \le \big(E_s^{\otimes2} h_s^*(h_s^*)' |V|^{2r/\theta}
                                                         \big)^\theta
             =  \big(E_s^{\otimes2} h_b h_b' |V|^{2r/\theta}
                                                         \big)^\theta .
$$
后式用到 $m=\mathbb E[U\mid\Pi,\text{后方}]$ 及实际中心在给定原图和实际历史后均已知。将 $r/\theta$ 上取整时用质量不大于一的 Hölder 即可。至 $2j/\theta+1$ 的筛选矩只要求在[筛选证明](../positive/prune.md#适用的粗格)中把原有 $8j$ 的阶数上限放大一个固定倍数，次高斯矩的常数倍可由预留的固定正幂支付。因此得到所需的全部 (1)。

$h$ 可能小于 $\mathbf1_G$，但对给定时刻的每一非负原图函数 $F$ 有
$$
       E_s[\mathbf1_G F]=E_s[H_s F]\le E_s[hF].
$$
反复用条件 Jensen 时只需这条不等式，因而可以代替[未改律比较 (1)](fold.md#设定及结论)的逐点条件。$E_s\mathbf1_G\ge1/2$ 由筛选总概率及 Doob 保证。

## 四阶 Schatten 范数

先固定一组真面和 $t$ 个指定的 $T$ 槽，余下 $j-t$ 槽取 $S$。$x_1$ 限到 $I$，记张量为 $Y=\mathcal W^G_{j;t;I}$。将证
$$
                     \|E_s[H_s^\theta Y Y^\top]\|_{S_4}^{1/2}
                        \le j^{0.36j+0.005j+C_A(t+1)}
                               w(I)^{1/16}.                         \tag{4}
$$
实际上先对 $h$ 证明即可，因为半正定序支配各个特征值。注意[低阶校正的升幂](fold.md#低阶校正的升幂估计)只需算子界，(1) 已经足够。至[标号估计 (1)](translate.md#结论)第三行为止直接取其原来结论。

在[最后的两列公式 (13)](fold.md#乘回当前中心)中，$h$ 正是左边所需的权。各列位置固定时，每个展开项都是一张余表及若干跨列二、三阶累积量块的张量积再排列。行与列分别只在各自内部排列。对 $S_4$，张量积的范数也恰好相乘。余表可以只用 Hilbert–Schmidt 范数。其余块若全在 $S$，直接用 (1) 的 $j^{-200}$。若含 $T$ 槽，把它写成 $D_b+K_b^\mu$，前者有[低阶粗界 (11)](fold.md#逐阶读出)的 Hilbert–Schmidt 界，后者用[零场 (5)](../positive/bulk.md#低阶核)的整盒 $S_4$ 界。若跟踪的一列标号落在某一块上，则同样写成两项，用[低阶核及筛选后的中心](translate.md#低阶核及筛选后的中心)分别给出 $S_4$ 范数的 $j^{C_A}w(I)^{1/8}$ 上界。
特别[该页 (5)](translate.md#低阶核及筛选后的中心)首行的证明直接估计了第四次迹。剩余各项的选择数及开平方步骤都不变，因此得到 (4)。

## 例外槽的合计

若一张表归在上述真面组，则在 $T$ 上的每个位置都满足
$$
                      x-x_{(j)}\ge\ell_j .
$$
写 $h_j=\lceil j^{1-1/A}\rceil$。当 $t\ge h_j$ 且确有 $t$ 枚 $T$ 槽时，必有 $h_j\gg L$。确实 $\ell_j\le C R n^{-a}$ 强制 $j\ge c n^{a/(A-2)}$，而
$$
               \frac{a(1-1/A)}{A-2}>
                     \frac{a}{A+1}\ge\kappa .
$$
故倒数第二半的这些远槽，即名次 $\lceil t/2\rceil,\ldots,t$，均满足 $k\ge L$ 及
$$
            k^A(x_{(k)}-x_{(j)})/R
              \ge (t/2)^A j^{-A+2}
              \ge 2^{-A}j .
$$
取第一种权有 $p_j\le\exp(-c_A jt)$；第二种有 $p_j\le j^{-B t/4}$，均对 $j$ 充分大。令 $B$ 充分大，使 $p_j^{1/2}$ 足以支付 (4) 中的 $j^{C_A t}$。

按真面组及远槽的标号集合将表分开，每一份都是 (4) 中张量逐坐标乘一份对角权。若 $t<h_j$，只用 $p_j\le1$，损失 $j^{C_A h_j}=j^{o(j)}$。
对随机向量 $V$，$\|E_s[H_s^\theta V V^\top]\|_{S_4}^{1/2}$ 是从欧氏空间到条件 $L^2$ 的算子 $z\mapsto H_s^{\theta/2}\langle z,V\rangle$ 的八阶 Schatten 范数。故乘对角权时至多乘其最大模，各份相加时可直接用三角不等式。总选择数至多 $C j^{A+1}2^j$，吸入 $j^{0.39j}$ 即证 (3)。每个 $j$ 可以先把[固定区域的标号估计](translate.md#结论)的例外概率取为任意固定负幂，按 $j\ge L$ 求和。无需给每一枚原始格点或每个标号单独作并界。

### 起始表

若最初的真实资料和磁窗都位于第一枚信号后方，法向空带至少 $c R L^{-A-1}$，则在初始时刻对 $L\le j\le J$ 可直接把 $\mathcal X_j$ 换成全部位置。上面构造中把 $q_j/32,q_j/8$ 相应地乘 $\min(c,1)/4$，使指定真面仍在最初的已用真自旋前方。距离小于一个格点时按整数位置处理。筛选试验可单独包括初始时刻，低阶假设 (1) 保持。于是除同样的例外概率外，
$$
       \left\|\left(\frac{\|D_{j,I}B_j^G(0)\|_{\rm HS}}
                              {n^{-d_4}\sqrt{j!}\,u^j}
                    :L\le j\le J\right)\right\|_{\ell^p}
                           \le n^{-h_0/8} w(I)^\delta
$$
对任意固定 $p\ge1$。由前述估计，甚至在 $\ell^1$ 上也是几何小量。本段不涉及 $j<L$ 时的初始条件。

## 乘积权的比较

$\widehat\rho_j$ 删除任意槽后只增。加入一枚在最小坐标以前 $O(q_j)$ 的标签，旧的降序名次保持，新标签的因子为一，改动最小坐标的损失至多
$$
                   \exp\!\left(\frac{C B q_j}R
                                           \sum_{k\le j} k^A\right)
                       \le C_{A,B}.
$$
判定新标签距离时也可把 $q_j$ 乘一个充分小的常数，以便把此损失取到 $\mathrm e$，前述终止估计的常数随之调整。对 $j\le L$ 和总法向跨度 $O(R n^{-a})$ 的表有
$$
           \widehat\rho_j\ge\exp(-C B L^{A+1} n^{-a})\gtrsim_{A,B}1.
$$
若 $\kappa(A+1)<a$，右边还趋于一。

对两张各 $j$ 枚的表 $\mathbf x,\mathbf y$，若两个最小位置距离至多 $C q_j$，则
$$
               \widehat\rho_{2j}(\mathbf x,\mathbf y)
                    \ge e^{-C_{A,B}j}
                         \widehat\rho_j(\mathbf x)\widehat\rho_j(\mathbf y).
$$
确实先把两个最小位置都按全局较小值计算，损失如前。再按合并后的降序名次重写每个因子，对单枚而言，逆比值至多是新旧名次之比的 $AB$ 次方。全部名次比的乘积恰为 $(2j)!/(j!)^2\le4^j$。这个比较没有给出闭合附加漂移所需的全部估计。
