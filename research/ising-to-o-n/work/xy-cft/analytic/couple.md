# 两动点的实际势只留下低层递推及超一次余量

**研究推导，待复核。** 取[两份真实链](mobile.md)的共同窗口 (1)，$-K\le j\le K$，$K=\lceil C_* L\rceil$，必要时在最外端多留两步。以下 $C_*$ 充分大，随后 $\lambda$ 充分小，$\rho\le2$ 充分接近二。以 $\mathcal W_j,\mathcal B_j$ 表[连续局部泛函](../equator/columnpair.md#取一份连续的局部泛函)的 $\mathcal W_{p_j,q_j},\mathcal B_{q_j}$，$\mathcal L_j,\mathcal P_j$ 用[一侧实际链](carrier.md)。$\equiv$ 表相差常数及三个有足够层权的单位平移差，允许原函数很大。真实一步 $\mathcal P_j$ 保持这种差，$\mathcal B_j$ 在第二槽消去它。

## 递推

在 $q_j$ 上取 $V_j=(F_{p_j})^\sharp-F_{q_j}$，两侧都用[实际相邻势](commute.md)。取[低层递推](signal.md)的 $M_{i,l},L_{i,l}$。存在实向量 $a_j\in\mathbb R^{r_*}$，满足
$$
 \boxed{\begin{aligned}
       a_j&=\sum_{i=-K}^{j-1}M_{i,j-i} a_i+r_j',\\
       V_j&\equiv\sum_{i=-K}^{j-1}L_{i,j-i}a_i+W_j',\\
       |r_j'|+\|W_j'\|_{1+\sigma,m;q_j}
                &\le C_m\big(d^{1+c}+d^{-C_1}e^{-c(j+K)}\big).
 \end{aligned}}                                                      \tag{1}
$$
$\sigma,c>0$，$m$ 是所需任意固定层权。$C_1,c$ 不随 $C_*$ 改变。并且
$$
                 |a_j|\le C\big(d e^{\lambda|j|}
                                +d^{-C_2}e^{-c'(j+K)}\big) .        \tag{2}
$$
$c',C_2$ 亦与 $C_*$ 无关。特别扩大 $C_*$ 后在中央半段可以去掉 (1)–(2) 的末项。

## 把每一步误差取到近二次

取[单个输入 (1)](phase.md#第一份分解)所需的 $\epsilon_1>0$。由[两律的熵势比较 (2)](../equator/balance.md#结论)，
$$
                V_{j+1}\equiv\mathcal P_j V_j+Z_{j+1} .
                                                                    \tag{3}
$$
这里没有额外的基准代表误差。两侧的实际势都在真实更新后只差常数和平移差。把 $p$ 侧这些差的原函数按照[好集改读 (5)](../equator/overlap.md#将一份实际变量读在另一份律上)送到 $q$ 上引入的误差都已计入 $Z$。按[有限盒参数 (2)](../equator/overlap.md#实际假设和距离)，对所需 $1<w<\infty$ 均能作同一取法，使
$$
 \|Z_{j+1}\|_{1,q_{j+1}}\le d^{2-\epsilon_1/2},\qquad
 \|Z_{j+1}\|_{w,q_{j+1}}\le C_w(1+L)^{C_w},\qquad
 \|(1-\Pi_{j+1,n})Z_{j+1}\|_w
              \le C_w e^{-c_w n}\quad (n\ge C_w L).
                                                                    \tag{4}
$$
可先减去本层均值。第一式由[共同矩的真实势](absolute.md#结论)，取比较误差幂 $\gamma$ 充分接近二，$s>1$ 充分接近一，输入矩取充分大，最后使 $e^{\gamma\lambda(K+1)}$ 仅占预留幂的一小部分。

明确后一组矩和尾的取法。$Z$ 可定义为 (3) 减去已经给出的平移差以后所剩的**准确函数**。$V$ 及实际势每个固定矩有指数尾，$\mathcal P_j V_j$ 用[真实终端环](../relative/reverse.md#固定输入的空间层尾)及高矩截幅仍有这样的尾。真实更新时已经有的平移差原函数有共同各阶矩及指数尾，两律的 $\sharp$ 只在各项自己的好集上读。另加的[补读平移差 (6)](../equator/balance.md#把第一项移到它自己的位置)只有 $O(L^C)$ 项，每个对数截断只读半宽 $C L$ 的盒，有共同多项式模界，或在每个预选矩有多项式上界。具体地，联合细与私人字母使用同一固定有限通道，正概率串最小值至少是 $\exp(-C(1+L)^3)$。真实条件读数按[前缀预测的范围](../equator/reveal.md#每次补读的范围)给 $n>C_w L$ 后的指数逼近。再按 $C L$ 长度移动及固定群平均，仍得 (4)。不必在 $p$ 和 $q$ 的同一零集上读无限体积的对数。

取 $Z_{-K}$ 为 $V_{-K}$ 去常数，其本身有全部固定矩及指数空间尾。将各 $Z_j$ 先取 $B_{\lfloor L^2\rfloor}$ 柱逼近，再截幅到 $d^{-\epsilon_1}/2$，中心化及群平均。由 (4)，对任意给定 $N$ 和固定矩与层权，先取相应足够高的固定矩，损失可小于 $d^N$。取 $N$ 充分大时，即使各项先传到段的末端也只付 $O(d^3)$。确实
$$
       \mathcal P_{j:i} F=\sum_{v\in J_{b^{j-i}}}
                      E_{q_i}[\tau_v F\mid Y^j] .
$$
每个输入层 $r$，近于终端的 $C(r+1)$ 层只付多项式层权，之后由[终端环](../relative/reverse.md#固定输入的空间层尾)先截幅再插值，损失一个固定的较高矩。总费用至多 $C_m b^{3(j-i)}$ 乘一份固定半范数，$N$ 可以在 $C_*$ 后选择。初端和各层截断仍满足[位移处理](phase.md)的模要求及相应的一阶要求。


## 合并各起点

用每个已截断输入 $Z_i$ 作[第一份分解及高层传递 (5)](phase.md#去掉每层新产生的低项)，把该处的 $W_l,a_l$ 记为 $W_l^{(i)},a_l^{(i)}$。令
$$
              r'_j=\sum_{i\le j} a_{j-i}^{(i)},\qquad
                      W'_j=\sum_{i\le j} W_{j-i}^{(i)}
$$
其中 $-K\le i$，另将前节的截断尾补入 $W'_j$。由[单输入估计 (6)](phase.md#去掉每层新产生的低项)求几何级数即有 (1) 末行。每枚 $Z_i$ 在一次传播时被扣掉的部分，其后应按完整 $\mathcal P$ 继续传播。因此由 (3) 得
$$
        V_j\equiv W'_j+\sum_{i<j}\mathcal P_{j:i} U_i r'_i .
$$
对 $\mathcal P_{j:i} U_i$ 用[低层递推 (1)](signal.md#实际上界和固定长度的极限)的定义，
$$
       \mathcal P_{j:i} U_i
          = L_{i,j-i}+\sum_{i<h<j}\mathcal P_{j:h}U_h M_{i,h-i}.
$$
逐项代入有限次，正好得 (1) 的前两行。原有平移差始终是平移差，因 $\mathcal P$ 中的整块求和可沿各坐标重排，见[按面重排](../trial/flux.md#势的分解)。相应原函数可保留若干高于一阶的层权，因为在每个 $d$ 处只传有限次，总传递可直接用一次终端投影在所需矩上估计。

## 由实际柱控制系数

按[两律的反向一步 (5)](../equator/columnpair.md#结论)，半宽 $r$ 的柱有
$$
  \left|\mathcal W_j(F)-\mathcal W_{j+1}(\mathcal L_j F)
                            -\mathcal B_j(F,V_j)\right|
             \le C(1+r)^C d^{2-\epsilon_1}\|F\|_\infty .
                                                                    \tag{5}
$$
$\epsilon_1$ 是所用小常数。此式只用两份真实联合律的正向一致性。为使用右端 $j=K$ 的观测，可在定义窗口时多留一步。对[观测 (4)](signal.md#观测的行矩阵)的每个固定柱 $F_\beta$，由[局部有号泛函 (2)](../equator/columnpair.md#取一份连续的局部泛函)和完整粗环给出的 $\mathcal L_j F_\beta$ 各阶指数尾，有
$$
                     |\mathcal B_j(F_\beta,V_j)|
                                    \le C d e^{\lambda |j|}.
$$
因此在 (1) 第一行外还有
$$
           \left|\sum_{i<j} O_{i,j-i} a_i\right|
              \le C\big(d e^{\lambda |j|}+d^{-C_1} e^{-c(j+K)}\big).
                                                                    \tag{6}
$$
第二槽的普通平移差及常数在绝对可和的 $\mathcal B_j$ 中恰为零。

用权 $w_j=d e^{\lambda |j|}+d^{-C_2}e^{-c'(j+K)}$，$C_2\ge C_1$，取 $c',\lambda$ 足够小，满足所有固定和移动卷积核的指数求和。序列 $a$ 在 $-K$ 以前补零。把 (1) 第一行及 (6) 左端的卷积核分别换为固定系数 $H,O$。由[固定长度的稳定性](signal.md#有限步观测的稳定性)，对 $-K\le j\le K$，有
$$
                |(H*a)_j|+|(O*a)_j|
                    \le C w_j+o(1)w_j
                         \sup_{-K\le n\le K}|a_n|/w_n .
$$
这里 $w_{j-l}/w_j\le e^{(c'+\lambda)l}$。按[左逆 (4)](signal.md#观测的行矩阵)卷积，所有次数非负，故不会用到右端以外的量。取相同带权上确界，吸收 $o(1)$ 得 (2)。此法没有假定 $a_j$ 本身先有与窗口长度无关的上盖，也没有把固定场的条件核在任意增长盒的原子上一致逼近。
