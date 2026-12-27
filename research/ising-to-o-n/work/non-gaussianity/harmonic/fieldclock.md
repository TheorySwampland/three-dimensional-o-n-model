# 横场中只给标记所在的小集付费

**研究推导，待复核。** 取[三分量双弱腿](companions.md#单位及结论)的模型、取态、W、宽二荷纪录、向外幂、有效图 $q$、内盒 $D$ 和全部记号。四分量也适用。格胞测度为 $d\ell=s^{-3}\,d\#$。对任意 $E\subset D$ 置 $A_E=\int L_E\,d\mu$，两臂终窗始终为整盒 $F$。以下可先在足够大的周期图检验，分量数 $N=3,4$。

## 全部实参数共用的高矩界

记 $Z=\sqrt2\,s^3_{\rm spin}$ 为第三实色，$P_p(t)=\langle e^{t Z_f}\rangle_p$，场窗 $f\ge0$。在 $\mu,\Pi$ 任一张表上以 $p$ 为读完全部路径的余图，乘权 $P_p(t)/P_q(t)$ 后分别记为 $\mu_t,\Pi_t$。$t$ 可任意大。没有把双臂终窗换成场窗。对充分大的奇数 $k$，
$$
 \boxed{\begin{aligned}
     \int L_E^k\,d\mu_t+\int H_E^k\,d\Pi_t
                &\lesssim_k \ell(E)(M+A_E),\\
     \int H_E^p\,d\Pi_t
                &\lesssim_k M^{1-p/k}[\ell(E)(M+A_E)]^{p/k}
                                         &&(1\le p\le k).
 \end{aligned}}                                                     \tag{1}
$$
对各个 $E$ 的选择，$t$ 和 $f$ 共用同一界。尤其
$$
     \int L_E\,d\mu_t\le A_E,\qquad
        \int L_E^2\,d\mu_t\lesssim M+A_E .
$$

先取 $t=0$。照[子集的三处求和](../rise/subset.md#只改动三处求和)将[低阶表](companions.md#一次取出整张低阶表)中的 $D_-$ 限制到 $E$，改用
$$
             Z_E=M+A_E+\int H_E^2\,d\Pi+\int L_E^3\,d\mu .
$$
此步对整盒终窗 $F$ 使用单侧热源；这里的场窗尚不出现。低阶表证明中关于 $D_-$ 的每次读数都是 $E$ 的实际时间，[直连切口比较 (2)](pricefield.md#直连桥作旧路)中也将两份时间同限于 $E$。因此改动后的表上界为 $C Z_E$。

[共同交换后](companions.md#两根共同交换及分格)，余下的真二荷只在 $E$ 内平均，普通单腿才放宽至 $D$。另一表中的自由根保留一份小集折扣。由同一递推，底格只付 $A_E+\int H_E\,d\Pi$，所以大阶积分至多 $C_k\ell(E)Z_E$。取足够大的 $k$ 后，$Z_E$ 中的二、三次项分别从零、一次起插值吸收，得到 $Z_E\lesssim_k M+A_E$。同样的证明给出[分离项 (5)](companions.md#两根共同交换及分格)，限制点位后右端的 $Z$ 换为 $Z_E$，并有小集折扣。

对一般 $t$，按[带场重读直连](residuefield.md#场中重读直连的时间高矩)的方式，奇数次切口后在第三轴场下放开到整张角表，再由实场与角表的反向比较降至零场全表。此处先付零场已证的 $Z_E$，不必比较不同图上的指定配法。切双臂中任一臂同理，未切的另一臂留在原角表内。非分散递推逐路径成立。底格时直连的一次积分用切口后同一比较即得 $A_E$；双臂用 $\|\Pi_t\|\le M$ 及 $H_E\le |E|/(s^3 b)$ 亦可，但为保留 $s^3b$ 的负幂，直接用单臂一次切口，放宽后为
$$
       \sum_{i\in E}\frac{1}{s^3 b}
        \langle z_U z_P z_F\bar z_F\bar z_i^2\rangle_q
                    \lesssim Z_E
$$
的一部分。得 (1) 首行，其余由插值。

## 按两处位置逐项控制正误差

以下 $0\le f\le C F$。记 $\tau_i=T_i/b$，各路径上用自己的时间。给定 $E$，以 $A_i=\int\tau_i\,d\mu$、$Q_i=\int\tau_i\,d\mu^q_{f,f}$ 记两种密度。写
$$
  W_{ij}^t=\int(\tau_i^1\tau_j^2+\tau_j^1\tau_i^2)\,d\Pi_{f,t},
 \qquad
   B_{ij}=\frac{\langle z_U z_P z_f^2
                       \bar z_i^2\bar z_j^2\rangle_q}{8b^2}.
$$
$\Pi_{f,t}$ 是终窗改为 $f$ 后再乘同一场权的双臂测度。则
$$
 \boxed{\quad
   \int_{E^2}
       \left[B_{ij}-\frac{A_i Q_j+A_j Q_i}{2}
                              -W_{ij}^t\right]_+d\ell^2
      \le \big(C'/t^2+o_t(1)\big)(M+A_E),\qquad t>0 .
           \quad}                                                   \tag{2}
$$
先固定 $t$ 送格距。$C'$ 不读 $t$。这只比较所列方向的正部，$W^t$ 不要求与无场值相近。

确实，令 $B_{ij}^t$ 在分子中加 $e^{tZ_f}$ 且除以 $P_q(t)$。有
$$
                   0\le B_{ij}-B_{ij}^t,\qquad
     \int_{E^2}(B_{ij}-B_{ij}^t)d\ell^2=o_t(M+A_E).
$$
逐项符号为平衡角表的反向比较。积分用[两枚同号标记 (5)](residuefield.md#两枚同号标记的整表保持横场配分)，该证只需将 $v$ 取为 $\mathbf1_E$，其中整函数的上界改用本页零场 $Z_E$，故在 $M+A_E$ 单位下仍成立。若该单位为零则零场上界已够。

拆开配对，
$$
     B_{ij}^t=W_{ij}^t+\tfrac12(C_{ij}^t+C_{ji}^t),\qquad
      C_{ij}^t=\iint
        \tau_i\,\tau'_j\frac{P_{p'}(t)}{P_q(t)}
                         \,d\mu^p_{f,f}\,d\mu .
$$
这里第一桥自 $U$ 到 $P$，第二桥自 $f$ 到 $f$，撇号表示第二桥及其末图。由[单轴实场 (1)](pricefield.md#任意平衡背景)对旧表 $z_U z_P\bar z_i^2/(2b)$ 只测量第二处 $j$ 的时间，有
$$
            C_{ij}^t\le A_i Q_j+
               \frac{2}{(N-1)t^2}\int\tau_i\tau_j\,d\mu_t .
$$
旧表已含第一处切口，两处相同也用实际的乘积时间。最后一项在 $E^2$ 上用 (1) 后即得 (2)。

## 同窗的一弱端误差

取 $V_q(U,F)=1$。在上式令 $P=f$，记
$$
  \beta_i=\frac{\langle z_U z_f\bar z_i^2\rangle_q}{b},\qquad
  e_{ij}=\frac{\beta_i Q_j+\beta_j Q_i}{2}-
              \frac{\langle z_U z_f^3\bar z_i^2\bar z_j^2\rangle_q}
                   {12 b^2}.
$$
则
$$
                   \boxed{\ \int_{D^2}|e_{ij}|\,d\ell^2=o(1).\ }    \tag{3}
$$
这里有三根相同的 $f$，可**先**要求 $U$ 所接的那一处二荷也接指定的第一根 $f$，最后乘三，质量完全相同。因此第二项在插场除以 $P_q(t)$ 后恰为 $C_{ij}^t+C_{ji}^t$，无须另外保留 $W^t$。第一项正是 $A_iQ_j+A_jQ_i$。$A_D$ 由[一根弱腿的时间](../frame/stay.md#结论)有界，$M\lesssim A_D$。刚才的证法得 $e_{ij}$ 负部的积分为 $o(1)$，先送格距再令 $t\to\infty$。总积分为 $o(1)$，由[一根外腿的交错](../rise/concentration.md#双臂的额外根消失)中 $Z_0,Z_1$ 的比较，不用第二根外腿的结论。这就得到 (3)，尤其可以先确定 $U$，再在看到其它端以后任选每一行所测的子网。
