# 保留完整塔能量后的弱电荷平方反比下界

**研究推导，待复核。** 使用[深 Higgs 窗的共同参数](winding.md#结论)和[确定性粗化估计](coercive.md#离散陈述)。先在零增量写 $E=e\sqrt d=e^{-\ell}$。此前按[有符号结构中移除站的数量](winding.md#有符号展开中被移除的末层站点)估计相位缺陷，给出对数幂的代价。现在在原证明对钉扎质量作上界**以前**，还保留一部分确定性塔能量。只改变估计，不变动实际 Gibbs 权、窗口与反项。

## 结论

在正增广律的末层，用标量的非负实规范记模长为 $R_x$、键主角为 $a_l$。有 $c,C>0$，在充分小的物理电荷下，对每个 $N\ge1$ 的所有充分大共同容许环面，
$$
     \boxed{\qquad
       \mathbb E\exp\left\{ c\left(
              \sum_x(R_x-d/E)^2+\frac1{E^2}\sum_l a_l^2
                        \right)\right\}\le e^{C M^3} .
     \qquad}                                                       \tag{1}
$$
这里期望中是**实际**末层数据，$M$ 为最粗边长。另要求 $M$ 为一个固定偶数的倍数，则任取一组末层键，或一组末层站点，在 (1) 中只求所选项，右端可以换成 $\exp(C\,\#\text{所选项})$，允许缩小 $c$。因此原模型全部绕数 $K$ 有
$$
  \boxed{\quad
      \mathbb E\left[
           e^{cM\|K\|_1/E^2}\mathbf1_{\{K\ne0\}}\right]
                                        \le e^{-cM/E^2}.
  \quad}                                                           \tag{2}
$$
常数不随 $\ell,N$ 增大而改变。按[常源反射与物理单位](tension.md#消掉短距的定标损失)，对每个 $t_+<4\kappa$，$e$ 取充分小，所有 $t\le t_+$ 的连续定标点极限满足
$$
   \boxed{\quad
       m_b(t)\ge \frac{c\,\lambda(t)^2}{e^2}|b|,
        \qquad
       c'\lambda(t)\le m_J(t)\le C'\lambda(t),
       \qquad\lambda(t)=\sqrt{1-t/(4\kappa)}.
   \quad}                                                          \tag{3}
$$
原格物理率在[相应高度](winding.md#更换末层物理单位)也有第一条下界。$c,c',C'$ 可依赖 $\kappa,d,t_+$。本页未给出等阶上界或最优系数。

## 保留塔的能量

沿用[无标记族及末层输入](../gauge/coarse.md#末层的输入)和[实际末层的插入](../diagonal/witness.md#正律上的径向读数)。对每个非空分离族 $\sigma$，令 $W=\mathrm{WW}(\sigma)$，$I=\operatorname{lab} W$，$I_0=\mathrm{HH}(\sigma)$。$x$ 为未移除的末层标签，$I_0$ 位置填零，$w$ 含所有移除标签和各层保留变量。记
$$
       z=\mathrm{labF}(x,w),\qquad
        R_q=d/E+z_q,\quad \exp(i a_l)=\exp(i E z_l).
$$
在各族非零处 $z$ 在[末层标签的取值范围](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L52-L60)内，$R_q>0$，$E z_l$ 是键主角，切口端点不影响平方。$z=x$ 在 $I_0$ 外，$I_0$ 内用 $w$ 的移除坐标。故 (1) 的插入恰为 $\exp(c\|z\|^2)$。

用 $H$ 表末层 Hessian，$Q=((H^{-1})_{I,I})^{-1}$。对 $x_I$ 取[点态证明用的能量极小延拓](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1227-L1265) $y$，满足
$$
           y_I=x_I,\qquad (y,Hy)=(x_I,Qx_I).
$$
该证明给出了用于局部条件的指数衰减和标签上界。将 $y,w$ 放入其[塔的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L26-L39)，取该处 $\mathrm{tow}$ 的确定配置。每步的角平均准确，见[逐级键平均的等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEnlProof.lean#L310-L329)。其最细真实面角取该塔的 $\mathrm{Fg}$ 乘 $g_N$，在自由整数面加相应的整数提升，其余取主值。只用它是面环量的实提升。以 $\mathcal E_\sigma$ 表这份塔上[式 (1) 的完整能量](coercive.md#离散陈述)，与真实场历史的能量区分。

具体核对它正是[原总指数估计中允许作下界的量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L517-L541)，
$$
      \mathcal E_\sigma
       =\mathrm{Etw}+\mathrm{KerI}
              +\tfrac12\sum_{c\in\sigma}\sum_{p\in\mathrm{PB}_c}
                   (\mathrm{ftr}_p^2-\mathrm{fpr}_p^2).             \tag{4}
$$
这里 $\mathrm{KerI}$ 添回每步被移除站点的软钉项。无标记使 $\mathrm{RR}(\sigma,N)=\varnothing$，故最细全部站点都计入。最后一项把最细主角平方补成该塔的实提升平方，按[塔总和与最细能量的相等](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEnlProof.lean#L380-L400)、[最细密度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEnlProof.lean#L66-L76)可直接读出 (4)。正的四次势完整保留。$\mu_0$ 控制的反项及提取项在其它因子中。

由[无移除限制的能量界 (2)](coercive.md#离散陈述)，
$$
                   \|z_I\|^2\le C\,\mathcal E_\sigma .              \tag{5}
$$
因为外部标签虽换成了 $y$，$I$ 上的全部实际标签，包括从 $w$ 读入的部分，仍然相同。无需把确定性塔识别成真实的活跃变量样本。

记
$$
 \begin{aligned}
        D&=\mathrm{costF}(\sigma),\\
        G&=\sum_{j=1}^N
               \mathrm{lamLo}\,(15/56000)\ell_j^{16}
                                  \mathrm{nor}(\sigma,j-1)
             +\frac{\mathrm{lamLo}\,d^2}{600}
                               \ell^8\,|\mathrm{flF}(\sigma)|.
 \end{aligned}
$$
由[已有塔能量下界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L91-L99)及[代价定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L67-L81)，
$$
        \mathcal E_\sigma\ge 2\mathrm{gainF}(y)
                        -d^2\ell^8|R_\sigma|\ge 2G-C D .           \tag{6}
$$
此处 $R_\sigma$ 是被移除的站集，$D$ 中正含有 $\ell^8|R_\sigma|$。

[原证明的逐点引理 $\mathrm{PtP.core}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L751-L766)允许用 (4) 的**任何**下界，其贡献是该下界乘 $-1/2$。在[最后合并](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1315-L1346)时，仍用相同的延拓、对数比较、相互作用和所有非能量项的估计，但下界直接取 (4) 自身。由 $\mathrm{Phi}$ 和 $\mathrm{gS}$ 的局部依赖以及 $\mathrm{kep\_xy}$，得到
$$
      \prod_{c'\in\sigma}|\Phi_{c'}(x,w)|\,e^{-g_{c'}(x,w)}
          \le \exp\left\{\tfrac12(x_I,Qx_I)
                           -\tfrac12\mathcal E_\sigma+C D\right\}
                                  \mathrm{kepF}(x_I,w).            \tag{7}
$$
这一步在平方能量外还完整留下了 $\mathrm{kepF}$。没有把已经只含 $-\mathrm{gainF}$ 的最终气体界重新解释为 (7)。

## 钉扎积分

将 (7) 放回[末层密度](../gauge/coarse.md#末层的输入)。除了 $\Phi,g_{c'}$、窗口及实高斯以外，余项的绝对值在指数中至多 $C M^3$。指定 $x_I$ 后，外部高斯精确配方为
$$
               (x,Hx)=(x_I,Qx_I)+(x-y,H(x-y)).
$$
左边的 $\tfrac12(x_I,Qx_I)$ 代价刚好支付 (7) 的正二次项。在 (1) 取 $c$ 充分小，由 $H$ 的固定正下界，
$$
  c\|z\|^2\le c\|z_I\|^2+2c\|y\|^2+2c\|x-y\|^2
               \le \tfrac14\mathcal E_\sigma
                                  +\tfrac14(x-y,H(x-y)).
$$
确实 $\|y\|^2\le C\|x_I\|^2\le C\|z_I\|^2$，再用 (5)。对外部标签放宽窗口作高斯积分，付 $e^{CM^3}$；对剩余的 $-\mathcal E_\sigma/4$ 用 (6)。相对未截尾参考高斯配分 $Z_{\rm G}$，单族积分至多
$$
      \exp\{CM^3-G/2+C D\}
       \int_{\rm range} \mathrm{kepF}(x_I,w)\,dx_{I\setminus I_0}\,dw .
                                                                    \tag{8}
$$
完整高斯行列式被上下谱常数控制，已包括在 $e^{CM^3}$ 中。$\mathrm{range}$ 保留所有移除标签的原范围、$I\setminus I_0$ 的原标签窗口，$I_0$ 处的实 $x$ 标签固定零。未移除的标签在分量内也有窗口，见[分量的 $\mathrm{Phi\_win}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L107-L118)。

为估计最后的积分，先固定全部未移除标签及移除标签中不在 $\mathrm{dpS}$ 上的部分。积分所有保留变量和深处的移除标签，按[原 $\mathrm{KepInt}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L110-L122)至多 $\exp(CD)$。未移除实标签的区间长度至多 $2\ell^4$。余下每个移除角标签的范围长度至多 $2\pi/E$，移除模长若不在深处则由 $\mathrm{OKz}$ 限制在长度 $C_d\ell_1^8$ 的区间，见[非深处的径向范围](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPinD.lean#L109-L131)。这一范围可在应用 $\mathrm{KepInt}$ 前先限制，对每个剩余积分变量的所有取值都成立。因此这些普通体积至多 $e^{C\ell |W|}$，无需再用原来允许改变高斯尺度的精细积分界。

由[数据计数 (4)](winding.md#有符号展开中被移除的末层站点)，
$$
        C D+C\ell |W|
                \le C'\ell\left(\sum_j\ell_j^{11}u_j+\ell^4 v\right)
                \le G/4
$$
在 $\ell$ 充分大时成立。按同一数据集求和，余下 $e^{-G/4}$ 的总和至多 $e^{CM^3}$。空族只有窗口、实高斯和空族余项，直接用 $c\|x\|^2\le (x,Hx)/4$。由[真分母下界](../gauge/coarse.md#分母)即得 (1)。

## 回到真实整数流

用[同向格网的棋盘](winding.md#真实增广律的大角键)。对每个指定键，在对应胞字母插入 $e^{c a_l^2/E^2}$。全复制的积分按镜像方向至多八类作 Hölder。每一类的支撑依同一方向铺在原格上，可以将其余未读的平方项添入，因均非负。用 (1) 时反射回原方向，噪声先按胞独立积分。故将 $c$ 缩小八倍，每字母的代价只有固定常数。对任意一组指定键先按有限多个网格位置及方向分组，使同组读数各自内置在相异胞，再用一次 Hölder。得到所述仅按键数计费的版本。站点模长同理，先截断再单调收敛。

因而[大角键估计 (7)](winding.md#真实增广律的大角键)中的 $\ell^{13}$ 改为 $E^{-2}$。在[闭整数流的支撑及指数估计 (8)–(10)](winding.md#真实粗曲率的整数部分)，理想键和实际键失配原本就有 $e^{-c/E^2}$ 的逐盒代价。故对任意面集 $A$，$n_0$ 同时非零的概率至多 $e^{-c |A|/E^2}$。取 $u=\eta/E^2$，则 (10) 证明中的正指数为
$$
               \log2+4u+C E^2 u^2
                        =\log2+(4\eta+C\eta^2)/E^2 .
$$
固定足够小 $\eta>0$ 即可吸收，余下按连通分量求和给 (2)。这一步确定周期仍用真实最细场的提升，未将确定性塔的整数周期与真实历史的周期等同。

按[更换末层物理单位](winding.md#更换末层物理单位)，$t\le t_+$ 时将 $d,E,M$ 分别换为末层的真空参数 $\lambda d_i$、$E_i=e\sqrt{d_i}$、$5^iM$。前两节使用的常数在[正紧真空参数](../diagonal/uniform.md#要用的结论)内一致。于是 (2) 的指数系数按原物理长度为 $c/(d_i E_i^2)=c/(e^2 d_i^2)$。又 $\lambda d_i$ 在固定正紧段，代回 [时间常源反射](tension.md#只需一条方向的绕数尾)和[单流隙的界](tension.md#消掉短距的定标损失)得到 (3)。特别
$$
      \frac{m_J(t)}{\inf_{b\ne0}m_b(t)}
                                \le C\,e^2/\lambda(t).
$$
恒源压强在 $|H|_\infty\le c\lambda(t)^2/e^2$ 为零。只需在共同容许环面上取 (2)，再用[全体积的恒源压强](../diagonal/bias.md#同一周期表的平移拼接)。
