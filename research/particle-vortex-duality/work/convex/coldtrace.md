# 保持左端热密度时的开盒条件方差

**研究引理，推导待复核。** 取[大胞和内盒](rawbox.md)，大胞彼此按格面反射，$Q$ 和相应开盒 $D$ 的边长分别为 $L$ 和约 $R=L+80d$。在每层先取充分大共同偶周期，物理体积 $V$。固定 $t\in\mathbb R$，实际质量为 $t'=t-\Delta$，$\Delta>0$。记 $P$ 为此时的无源周期概率，$P_D$ 是同一质量的开盒概率。对每一份内盒模长 $\rho=\rho|_Q$，用
$$
       C_D(\rho)= E_D[YY^\mathsf T\mid\rho|_Q],
          \qquad Y=(Y_N(e_j\psi_i))_{i,j}
$$
作条件协方差。这里 $\psi_i$ 是每只 $d$ 胞中同一份光滑内支平移窗，关于三张中面对称。$Y_N$ 为动能单位真磁通，按面心采样。开盒中其余模长和全部角照常积分，磁读数的条件均值为零。

## 结论

取 $P$ 的如下改权 $\mathbb R$，
$$
     \frac{d\mathbb R}{dP}
       =\frac{\exp(\sum_{\text{大胞 }A} g_A(\rho|_{Q_A}))}
                      {E_P\exp(\sum_A g_A(\rho|_{Q_A}))}.
$$
每个 $g_A$ 由同一函数作大胞反射复制，逐站关于模长不增，且
$$
                      0\le g_A\le C_h \xi,\qquad
                     \xi=\xi(\Delta)=o(\Delta).
$$
无需 $C_h$ 对 $h$ 一致。以原方向的一枚大胞为例，置
$$
       D_h= E_{\mathbb R} C_D(\rho)- E_P YY^\mathsf T .
$$
则
$$
   \boxed{\quad
      0\preceq D_h\preceq C_\psi I,\qquad
        \limsup_{h\to\infty}\limsup_{\Delta\downarrow0}
          \limsup_N\limsup_n L^{-3}\operatorname{tr}D_h=0 .
       \quad}                                                      \tag{1}
$$
其中 $n$ 指环面边长的格步数，$N$ 是细度。迹结论在 $t$ 为热折点时亦成立。特别，先送 $\Delta$ 到零后，周期参考协方差是**左侧**真空的，而开盒允许在未固定模长的外层自由变化。

## 固定内区模长的开盒序

同时给定各大胞中的 $\rho|_{Q_A}$。对支在各自 $Q_A$ 的实面表 $w_A$，有
$$
    E_P\left[\exp\sum_A(w_A,\mathfrak f)\mid
                                   (\rho|_{Q_A})_A\right]
       \le\prod_A E_{D_A}\big[e^{(w_A,\mathfrak f)}\mid\rho|_{Q_A}\big]
       \le \prod_A e^{\|w_A\|^2/2}.
                                                                    \tag{2}
$$
只给定一个 $\rho|_Q$ 的情形同样成立。每个开盒因子及相应条件方差，都随所定模长逐站不增。所有比较先在有限环面进行。

第一式用[开盒的精度及质量比较](../guard/open.md#从一张环面取得)。在两份副本同时固定相同的那些模长，对应径向差变量为零，不改变和差展开的符号。按同一次序松开各大胞外部，即各开盒以外的全部约束，得到独立开盒。实指数界亦可直接在固定全部模长时取，再对其余模长混合。对全部固定模长，实倾斜的条件角配分比逐站不增，见[余弦比较](domination.md#先比较压力后选取切态)。无偏径向边缘满足[格条件](../diagonal/quadratic.md#两参数的副本比较)，固定部分坐标后其余坐标仍随边界值随机不减，故条件化到只固定内盒时保持同一方向。也可在软化的有限参数上先用这些比较，再取开盒极限。对称性及零点二阶导数给条件协方差的半正定序。于是
$$
         E_{\mathbb R}C_D(\rho)
                \succeq E_P C_D(\rho)\succeq E_P YY^\mathsf T .
$$
第一步是周期真空中的径向 FKG，因整份改权和对任意向量的条件方差都逐站不增。上界用各窗正交和实指数界，得 (1) 的矩阵部分。

## 改权的热斜率与好事件

本节每个 $h$ 固定，先送两重极限，再送 $\Delta\downarrow0$。记 $r_-=P'_-(t)$。有
$$
          \limsup_{\Delta\downarrow0}\limsup_N\limsup_n
                         L^{-3}E_{\mathbb R} R_Q\le r_- .
                                                                    \tag{3}
$$
确实 $\operatorname{Ent}(\mathbb R\mid P)/V\le C'_h\xi$。用整环面的 $R_{\rm all}=-T_N(1)/(2e)$，由熵不等式、精确改温及压力极限，
$$
      \limsup_N\limsup_n V^{-1}E_{\mathbb R}R_{\rm all}
      \le \frac{2 C'_h\xi}{\Delta}
              +\frac{P(t-\Delta/2)-P(t-\Delta)}{\Delta/2}.
$$
此处带实参数的 $P(\cdot)$ 表热压强。右侧趋于 $r_-$。另一方面，径向 FKG 给逐站热斜率在 $\mathbb R$ 下不小于在 $P$ 下的值。后一个期望全格均匀，压强凸差商给其下极限至少 $r_-$，可用 $t-2\Delta$ 到 $t-\Delta$ 的斜率。故去掉各 $Q$ 以外的部分后取内盒体积平均仍有同一上界。各 $Q$ 经反射同分布，得 (3)。

按大胞反射选取[内盒好事件 (2)](rawbox.md#结论) $G$。有
$$
       \limsup_{\Delta\downarrow0}\limsup_N\limsup_n
                             \mathbb R(G^c)\le \varepsilon_h,\qquad
                    \varepsilon_h\to0 .
$$
事实上在原真空对 $m=V/R^3$ 个大胞的坏数 $Z$ 用 (2) 的联合失败上界及乘积展开，有
$$
        \log E_P e^{c_0 \ell_h^3 Z}
                     \le m e^{-c_0\ell_h^3}
$$
取 $c_0>0$ 充分小。对 $\mathbb R$ 用一次熵不等式再用反射对称即得。上面给两份概率加同一批独立增广噪声，按各自网格检查，熵未改变。另有
$$
          \limsup_N\limsup_n E_{\mathbb R}
                      \left[(R_Q^-/L^3)^2\right]\le C .
$$
因为负部平方随模长不减，期望至多为 $P$ 下的值，逐 $d$ 盒用[热场矩界](../gauge/thermal.md#从压强到全部紧支窗)再用 Jensen 即可。故在 (3) 左侧加 $\mathbf1_G$ 至多增加 $C\sqrt{\varepsilon_h}$。这里不需要在坏事件上对热斜率正部作估计。

## 开盒压力的使用

取 $u=e_j\psi$，令 $\bar S_Q(\rho)=E_D[S_Q\mid\rho|_Q]$，$S_Q$ 为[逐胞平方和](rawbox.md#结论)。有 $0\le\bar S_Q\le C L^3$。固定足够小的 $s>0$ 和 $\tau\ge0$。先用只读模长的
$$
            W(\rho)=\exp(s\bar S_Q(\rho)-\tau R_Q).
$$
从 $\mathbb R$ 中去掉当前大胞的改权，密度比至多 $e^{C_h\xi}$，其余因子只读大胞外，故
$$
 \begin{aligned}
     E_{\mathbb R}[\mathbf1_G W]
        &\le e^{C_h\xi+b_h} E_D W\\
        &\le e^{C_h\xi+b_h} E_D e^{sS_Q-\tau R_Q}.
 \end{aligned}                                                       \tag{4}
$$
第一步是[全部模长的比较 (1)](rawbox.md#结论)，第二步在开盒固定 $\rho|_Q$ 后用 Jensen。左侧对 $G$ 条件化后亦用 Jensen 得下界。令 $p=\mathbb R(G)$，由[开盒压力 (5)](rawbox.md#多胞失败及倾斜)，两重极限后
$$
 \begin{aligned}
       \frac{s E_{\mathbb R}[\mathbf1_G\bar S_Q]
                        -\tau E_{\mathbb R}[\mathbf1_G R_Q]}{L^3}
       &\le p\left[\frac{C_h\xi+2b_h-\log p}{L^3}
             +\Pi(t-\Delta-\tau,s)-P(t-\Delta)\right]+o(1),
 \end{aligned}
$$
其中 $o(1)$ 指取两重极限前的上界误差。继而送 $\Delta$ 至零再送 $h$ 至无穷，写 $\mathcal L$ 为依照 (1) 顺序的上极限，就得到
$$
     s\,\mathcal L\,[L^{-3}E_{\mathbb R}\bar S_Q]
                    \le \Pi(t-\tau,s)-P(t)+\tau r_- .               \tag{5}
$$

## 二次源的左端选择

用[周期二次源的端点识别](../diagonal/endpoint.md#结论)，有
$$
     \lim_{b\to\infty}\lim_{s\downarrow0}
           \frac{\Pi(t-b s,s)-P(t)+b s r_-}{s}
                       =d^{-3} E_{t-}Y(u)^2 .                       \tag{6}
$$
确实 $\Pi$ 的局部有限凸性使内极限等于
$$
         \max_{(r,z)\in\partial\Pi(t,0)}[z-b(r-r_-)] .
$$
次梯度紧集上 $r\ge r_-$，且等号可达。所有 $r=r_-$ 的次梯度都有 $z=d^{-3}E_{t-}Y(u)^2$。说明这里可用端点识别的原因。对任意一个次梯度 $\gamma$，将有限格压力减去 $\gamma\cdot y$，再加 $\tfrac12|y-(t,0)|^2$，$y$ 是质量和二次源两个参数。在中心附近的闭球内取极小点。按[压强局部一致收敛](../diagonal/quadratic.md#结论)及先逐层送体积的对角选择，极小点趋于中心，有限体积未作减加的压力梯度趋向 $\gamma$。如要固定层内参数，可先对定层极限作同一极小化，有限体积极小点即趋向该层极小点。压力梯度是每盒热斜率和磁方差除以盒体积，有限层聚点和连续聚点均有相应矩界。因此 $r=r_-$ 时正是[两重极限的端态判据](../diagonal/endpoint.md#边长与压强梯度)所许的趋零扰动，整份聚点是左真空。这证明 (6)。

在 (5) 先取 $\tau=b s$，固定 $b$ 后送 $s\downarrow0$，再送 $b\to\infty$，得到所需左端方差上界。原无源周期律 $P$ 在先送两重极限、再 $\Delta\downarrow0$ 时，任意固定有限组窗的协方差均趋向左真空。由[单侧联合律](../gauge/unique.md#两份单侧律与折点)的质量夹逼及磁次高斯界即得，不要求每个 $t-\Delta$ 都是可微点。故对三个 $j$ 分别作差再相加，(1) 得证。
