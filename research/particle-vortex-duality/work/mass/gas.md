# 保留任意大比例的经典能量作周期倾斜

**研究推导，待复核。** 使用[真实周期在分量上的分解](period.md#结论)及 GG 的[末层展开和气体输入](../gauge/coarse.md#末层的输入)。以下在 $t=0$ 的深 Higgs 窗，固定 $\kappa,d$，原窗口和配平反项不变。以 $e$ 表物理电荷，$\epsilon=d5^{-N}$，$\ell=-\log(e\sqrt d)$。各高度先在满足所需整除的充分大环面使用，$n=5^N M$。

## 结论

给 $0<\alpha<1$，$e$ 取充分小，门槛允许依赖 $\alpha,\kappa,d$，不依赖 $N$。设 $v:\mathbb Z\to[0,\infty)$ 满足
$$
                   v(0)=0,\qquad v(k)\le I_{\epsilon,n}(k)
                                  \quad(k\in\mathbb Z).
$$
给每个非零整数以独立复变量 $s_k$，先只让有限个不为零，令 $s_0=1$。在[每个无标记分量](period.md#单分量及延拓)上作替换
$$
          \Phi_c\longmapsto\Phi_c\,s_{k_c}.
$$
在所有带标记分量上直接置零。保持全部 $g_c,g_R,g_T$ 不变。用 $\mathcal Z(\mathbf s)$ 表新的无标记族积分和。则
$$
        \boxed{\qquad
          |s_k|\le \exp\{\alpha n\epsilon\,v(k)/e^2\}
            \quad\Longrightarrow\quad
                         \mathcal Z(\mathbf s)\ne0 .
         \qquad}                                                   \tag{1}
$$
这个多项式总次数至多 $M^3$。各分量的支撑 $W_c$ 非空且在一族中不交。按贡献的周期数分类，对有限个非零变量取积分即得多项式。无须给任何未截断的大正倾斜先证积分存在。

关键在保留任意大比例的塔能量，并且对**单分量**用它自己的周期。若只控制整族周期的绝对值，正负周期抵消可能掩盖两份很大的因子。最后用相应的[周期系数估计](value.md)把 (1) 传给实际正概率。

## 单分量的完整指数

固定一枚无标记分量，记 $W=\mathrm{WW}(c)$、$I=\operatorname{lab}W$、$I_0=\mathrm{HH}(\{c\})$、$R_j=\mathrm{RR}(\{c\},j)$、$H_j=\mathrm{HO}(\{c\},j-1)$。$R_N=\varnothing$。以 $x$ 表 $I$ 上的实标签，$I_0$ 处取零，$w$ 为全部分量变量。记末层 Hessian 为 $H$，$Q=((H^{-1})_{I,I})^{-1}$。如[塔能量的保留](rigid.md#保留塔的能量)，使用极小延拓 $y$，在 $I$ 等于 $x$，$(y,Hy)=(x,Qx)$。用 $\mathcal E$ 表由 $(y,w)$ 给出的确定性塔的含软钉经典能量，$Z_j$ 为该塔标量。设 $D=\mathrm{costF}(\{c\})$。在非零处先不把任何负指数留给积分，有
$$
 \begin{aligned}
      |\Phi_c|e^{-g_c}
      &\le
          \prod_{x'\in\mathrm{RN}(c)}
                    \frac{|Z_0(x')|}{\rho}
          \exp\left[\tfrac12(x,Qx)-\mathcal E+C D
                   +K g_N^2\sum_{x'\in H_N}|Z_N(x')|^2\right],
              \qquad \rho=\sqrt d/e .                             \tag{2}
 \end{aligned}
$$
$K$ 在这里为原窗口常数，$g_j=e\sqrt{d5^{-j}}$。

具体地，在[指数比较 $\mathrm{gS\_exp}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L727-L749)中，$\mathrm{Etw}$ 的系数为负一，保留最细站上反项的绝对值给 (2) 最后一项，因 $|\mu_0|\le K$。其中全部延拓、相互作用和连接项前提已在[实际调用处](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1265-L1331)满足。对[分量因子的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L82-L90)直接用[原区域因子 K2–K6](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L162-L196)，其余步骤的带符号因子绝对值至多一，保留全部 K4 的软钉负指数和 K2 的真实面平方差。按[总能量恒等 (4)](rigid.md#保留塔的能量)恰把 $\mathrm{Etw}$ 补成 $\mathcal E$。核常数、提取常数和 $\mathrm{Ch}$ 的倒数按同一证明的 $\mathrm{chB}$ 等由 $CD$ 支付。此处**没有**使用已经把一半能量划给 $\mathrm{kepF}$ 的最终界。原真空标量在 $\mathrm{RN}$ 上的 Jacobian 正是 (2) 的乘积。

## 付完源的积分

写 $\delta=1-\alpha>0$。由[周期与横截面下界 (2)](period.md#结论)，$|s_{k_c}|\le e^{(1-\delta)\mathcal E}$。对于 $1\le L\le1+4\eta$，用 $p_{L Q^{-1}}$ 表该协方差的归一高斯密度。设
$$
    \mathcal P_c(L)=\int_{x_{I_0}=0}p_{L Q^{-1}}(x)
            \left(\int|\Phi_c|\,|s_{k_c}| e^{-g_c}\,dw\right)
                     dx_{I\setminus I_0}.
$$
高斯指数与 (2) 的正二次项相加，余量至多 $2\eta(x,Qx)$。由[末层正谱及上界](../gauge/coarse.md#末层的输入)、[确定性粗化](coercive.md#离散陈述)，
$$
       (x,Qx)\le C\|x\|^2\le C'\mathcal E .
$$
先定 $\eta>0$ 足够小，使该余量至多 $\delta\mathcal E/8$。高斯行列式只付 $e^{C|W|}$。取 $\delta\mathcal E/4$ 用[原得益下界 (6)](rigid.md#保留塔的能量)，得到
$$
          \exp\{-c_{\kappa,d,\delta}
                   (\sum_{j=1}^N \ell_j^{16}u_j(c)+\ell^8 u_0(c))
                          + C D\}.
$$
$u_j$ 分别为步数据数及 $u_0$ 为末层失败标签数，$\ell_j=-\log g_j$。以下直接说明余量中的 $\delta\mathcal E/2$ 足以控制全部积分。

* 再对[确定性粗化平方和](coercive.md#离散陈述)付一小份。其给 $Z_0$ 的径向偏差一个高斯尾，故 $\mathrm{RN}$ 中所有径向 Jacobian 均可吸收且留一半径向尾。实移除角域长 $2\pi/g_0$，按 $C(1+\ell)$ 计其对数。未移除实坐标域长至多 $2\ell^4$，见[窗口条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L112-L118)。
* 保留变量依[原测度 $\mathrm{mHV}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L128-L145)，各自由键的角测度是概率。对自由整数面由 $\mathcal E$ 留 $c_\delta g_N^{-2}F_p^2$，$F_p$ 是主角加该整数乘 $2\pi$，其整数和有统一上界。其数目至多 $3|H_N|$。这只用整数指标的绝对值，完全可先舍闭性。
* 在 $H_j\setminus R_j$，$1\le j<N$，由[保留站条件 $\mathrm{OKw}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L136-L146)，此站非深处，站元素有[条件 $\mathrm{cndX}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L24-L33)。故 $|Z_j|\le C g_j^{-1}(1+\ell_j^8)$，其 Lebesgue 体积只付 $C(1+\ell_j)$ 对数。$R_j\subset H_j$ 处保留 $c_\delta |Z_j-\mathrm{avz}_{j+1}|^2$。这里 $\mathrm{avz}_{j+1}$ 只读保留的下一层子站，块树已为一，故不依赖 $Z_j$。参见[保留软钉的因子分解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepG.lean#L61-L89)。由粗至细将这些保留站的复积分逐个作完，只付每站 $C_\delta$。
* 最细 $H_N$ 上的每个复标量 $z$ 留有
  $$
   \exp\left(-c_\delta\kappa g_N^2(|z|^2-\epsilon/e^2)^2
                                  +K g_N^2|z|^2\right) .
  $$
  以 $v=g_N(|z|^2-\epsilon/e^2)$ 积分，上界 $C_{\kappa,K,\delta}/g_N$，因 $g_N^2\epsilon/e^2=\epsilon^2$。

上述各项相乘至多 $e^{C_\delta(D+\ell|W|)}$。由[形状前的逐数据计数 (4)](winding.md#有符号展开中被移除的末层站点)，对充分大的 $\ell$，正项由得益的一半支付，故
$$
               \mathcal P_c(L)\le
            \exp\{-c_\delta(\sum_{j=1}^N\ell_j^{16}u_j(c)
                                           +\ell^8u_0(c))\}.       \tag{3}
$$
此处 $c_\delta$ 仍可依赖 $\kappa,d$ 和选定的 GG 常数。没有让 $\eta$ 或 $\delta$ 随格距变小。

## 分量族的共同协方差

设 $\sigma$ 为分离族，$I=\bigcup I_c$，$\mathcal C=H^{-1}$，记 $C$ 为 $\mathcal C_{I,I}$，$C_0=\bigoplus_c\mathcal C_{I_c,I_c}$。由[分离距离和指数核界](../gauge/coarse.md#末层的输入)，
$$
             (1-\beta)C_0\le C\le(1+\beta)C_0,\qquad
                           \beta\le C_1 e^{-c\ell}.
$$
确实 $C-C_0$ 在每行只读距本点至少 $g.r>\ell-1$ 的位置，且 $C_0$ 有统一正下界。取 $\ell$ 充分大使 $(1+2\eta)(1+\beta)\le1+4\eta$。于是对 $1\le L\le1+2\eta$，
$$
          p_{LC}(x)\le e^{C_2|I|}
                     \prod_{c\in\sigma}p_{(1+\beta)L\mathcal C_{I_c,I_c}}(x_{I_c}).
$$
此为全部标签点上的比较，故在所需坐标钉零时同样成立。右侧积分分离，由 (3) 得全部族的 $\mathrm{pinMass}$ 上界为各分量价格的乘积。每个价格可取 (3) 右边将 $c_\delta$ 再减半，行列式因子仍被得益吸收。带标记项价格取零。

## 形状求和及无零性

核实[气体条件 $\mathrm{Bounds}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L211-L246)最后的局部求和。对无标记分量的 $m\ge1$ 枚数据，各取相应步位置的末层投影或失败标签位置为中心。[步数据的足迹上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L125-L139)和[末层标签的足迹上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L210-L224)都在半径 $C\ell$ 内。$g.r=\mathrm{rh}(1)\asymp\ell$，扩为[实际支撑 $S_c$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriceProof.lean#L82-L92)仍有同一量级。各足迹在距离 $g.r$ 下连通且数据集决定整个分量，见[分量的连通性和单射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDatProof.lean#L477-L534)。取一张数据生成树，各点另连至相应足迹中的一个代表，则 $|W_c|+|S_c|+\mathrm{len}(c)\le C\ell^4m$。带标记的分量只需任选连接树，价格已为零。

指定 $z\in S_c$，以一枚含 $z$ 的扩大足迹为根。按有根有序树计数，每个 $m$ 至多 $4^m$ 种形状。每一中心距父中心或根距 $z$ 至多 $C\ell$，指定中心后第 $j$ 级数据至多 $17\cdot125^j$ 种，末层至多四种。由此带 $\mathrm{len}$、$|S_c|$ 和 $|W_c|$ 指数权的局部价格和至多
$$
       \sum_{m\ge1}
         \left[C\ell^3 e^{C\ell^4}
                \left(e^{-c'_\delta\ell^8}
                    +\sum_{j\ge1}125^j e^{-c'_\delta\ell_j^{16}}\right)\right]^m
                           =o(1).
$$
所有参数类常数都先于 $\ell$ 固定。这里 $g.r$ 是 GG 结构的分离参数，不是物理电荷。

按[实际末层数据](../gauge/coarse.md#末层的输入)保持 Hessian 和残余、连接项的原界；分量因子的读取范围和可测性由[周期的单分量表示](period.md#单分量及延拓)保证，添加的零点只减小需要控制连接项的集合。有限个非零 $s_k$ 在每个有限环面上有界，原[可积性条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L184-L188)照样适用。只需把原气体类中的 $\eta$ 减小至上述固定值，[类条件与 $\mathrm{UnitBulk}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L49-L67)允许。相应的正门槛 $\tau$ 固定后，取 $\ell$ 足够大即可同时满足上述价格求和、原小参数、分离距离和标签窗口要求。后二者及原 $\theta=O(\ell^4 e^{-\ell/3})$ 都不需改动配平选择。$\mathrm{UnitBulk}$ 遂给 (1)。
