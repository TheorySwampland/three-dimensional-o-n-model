# 不假设全格距极限的齐次压强

**研究推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$ 零场自由态。采用[二荷纪录的有场界](envelope.md)及[一次近档比较](record.md)的记号。令
$$
 s=2^j,\qquad a_s^2=g_s=\langle z_0\bar z_{s e_1}\rangle_0,
 \quad b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_0,\qquad
 d_s=b_s/g_s,\quad H_s=(s^3 a_s)^{-1}.
$$
齐次纵场下记 $M(h)=\langle\cos\theta_0\rangle_h$、$U(h)=\langle\cos2\theta_0\rangle_h$，单位体积压强增量 $P(h)=\int_0^h M(v)\,dv$。以下 $\bar d,\underline d$ 分别指二进指标的上、下自然密度。

## 结论

取[磁场和真二荷的联合列](../companion.md#一列半径和两套单位)的纪录集
$$
       \mathcal E=\{j:2^{-\epsilon j}Y_{2^j}
                       =\max_{0\le i\le j}2^{-\epsilon i}Y_{2^i}\},
       \qquad Y_s=\sum_{x\in Q_s}\langle z_0^2\bar z_x^2\rangle_0 .
$$
固定 $0<\epsilon<\min(1,\nu)$，$\nu$ 为[真二荷盒和的正下幂](../endpoint/power.md)。则 $\underline d(\mathcal E)>0$。有
$$
 \boxed{\quad
    \lim_{A\to\infty}
          \bar d\{j\in\mathcal E:M(H_s)>A a_s\}=0 .
 \quad}                                                            \tag{1}
$$
给任意 $\delta>0$，可保留 $\mathcal F\subset\mathcal E$，$\bar d(\mathcal E\setminus\mathcal F)<\delta$，使对任意紧区间 $I\subset(0,\infty)$，在同一组 $j\in\mathcal F$ 上，$t\in I,\ h=tH_s$ 时
$$
 \boxed{\begin{aligned}
 s^3 P(h)&\asymp_I 1,\\
       M(h)&\asymp_I h M'(h)\asymp_I a_s,\\
       U(h)&\asymp_I h U'(h)\asymp_I b_s,\\
   \sum_y\langle\sin2\theta_0\sin2\theta_y\rangle_h
        &\asymp_I s^3 b_s^2 .
 \end{aligned}}                                                    \tag{2}
$$
常数还可依赖 $\epsilon,\delta$ 及模型。特别 $(s^3P(tH_s))_{t>0}$ 在这些指标上局部一致紧，任意极限有正的一阶和二阶导数。可在保留联合磁场和真二荷的非高斯复返列上取此极限。这里没有把极限认作零场连续律的热力学压强。也没有要求小场磁化、二荷或盒和在所有尺度已有正规变化。

## 向内一次固定的二荷比损失

在 $\mathcal E$ 上有[纪录的历史比较 (1)](../companion.md#一列半径和两套单位)，特别[有场磁矩的历史输入](envelope.md)成立，可取 $\rho_0=(3-\epsilon)/2$。固定任意 $\eta>0$ 及整数 $k_0\ge2$，定义
$$
  \mathcal D_J=\{j\in\mathcal E:\,
     d_{2^j}/d_{2^{j-k}}\ge\eta\,
     \text{ 对每个 } k_0\le k\le J,\ j-k\in\mathcal E\}.
$$
则
$$
                     \lim_{J\to\infty}\bar d(\mathcal D_J)=0.         \tag{3}
$$
这里不需要在整段上已有相对幂降。

若不成立，用[双向表的取法](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)，记录磁场律、盒和对数增量、$\mathcal E$ 指示、[两历史量](../drift/ratio.md)和全部 $\mathcal D_J$ 指示。两历史量的指数可取二。沿一列前缀取平移经验极限，使所有 $\mathcal D_J$ 同时为一的零号项有正概率。具体只需在第 $n$ 个前缀令 $\mathcal D_n$ 比例有固定下界，取弱极限后先固定 $J$ 再让 $J$ 增大。

在这一正概率部分，取有双向复返及各可数次返回性质的典型表。$\mathcal E$ 给两历史量有界，普通盒和的后向增长率至少 $(3+\epsilon)/2$，又给[统一非高斯四点](../winding/record.md#同一列的两个性质)。盒和双向增长率 $\lambda_*$ 至多为二，等于二的典型场为高斯，见[复返场的严格性](../../non-gaussianity/recurrence/strict.md)。故 $1<\lambda_*<2$。

对任意固定的向内返回 $k\ge k_0$，要求 $-k$ 处仍有 $\mathcal E$ 标记。回到逼近表的实际母半径 $s$，令 $r=2^{-k}s$，有
$$
       b_r/(X_r/r^3)\lesssim_\eta b_s/(X_s/s^3)
$$
且两处的 $b$ 历史上界都可用同一常数。因为 $\mathcal D_k$ 和两处纪录都由离散坐标保留，而 $X_r/r^3\asymp g_r$、$X_s/s^3\asymp g_s$。所以[远标后的多次近访问 (1)–(2)](../drift/visits.md#同号两腿下界)在该对半径上给归一同号磁两腿的反射平方一致正下界。其常数与返回偏移无关。先固定每次返回取连续极限，然后依次令这些偏移趋于无穷。按[同号点裂及正下界](../drift/recurrence.md#同号点裂及正下界)即得连续场的二次同号点裂不为零。

这与[严格幂降证明中的复返场矛盾](../drift/power.md#要用的复返场矛盾)相同。具体是[有限同号次数](../drift/recurrence.md)此时至少二，[两个互离重叠](../drift/high.md)使最高次试验在真空上消失但在两枚互离窗上不消失，违反[返回半径的带号比较](../endpoint/recurrent.md)。该处关于历史比的假定只为取得二次点裂正下界，此处已直接取得。用于返回的任意附加可测坐标仍可按该文在经验极限上添加。故正概率部分不存在，得 (3)。

## 在磁化的固定倍率上收取对数长度

为小的正 $\epsilon_*$，令 $h_s^+$ 满足 $M(h_s^+)=\epsilon_* a_s$。磁化从零连续严格增，零处用[小场幂上界](../../large-charge/pinnedcharge.md#两个直接推论与限制)，正场下用[纵向协方差非负](../../lee/partner.md)及单点方差严格正。由零场在 $Q_s$ 内的磁窗方差下界、反号对称和 Ginibre，
$$
    0<c\le\log\Big\langle\exp\Big(H_s\sum_{x\in Q_s}
                  \cos\theta_x\Big)\Big\rangle_0
                              \le |Q_s| H_s M(H_s)
                    \qquad(j\in\mathcal E).
$$
取 $\epsilon_*$ 小于该磁化下界常数及[有场磁矩](envelope.md)的 $\epsilon_0$，并使 $\epsilon_*<1$。于是 $h_s^+\le H_s$。再取充分小的固定 $\epsilon_->0$，定义 $h_s^-$ 为 $M(h_s^-)=\epsilon_- a_s$。由该文双向定标，
$$
                     U(h_s^-)\le U(h_s^+)/2 .                        \tag{4}
$$
确实上端至少 $c_{\epsilon_*} b_s$，下端至多 $C\epsilon_-^2 b_s$，常数 $C$ 与 $\epsilon_-$ 无关。

写 $\omega_s=h_s^+/H_s$。有
$$
        \lim_{\tau\downarrow0}
            \bar d\{ j\in\mathcal E:\omega_s<\tau\}=0 .              \tag{5}
$$
先在 (3) 取 $\eta$ 小到能用[一次近档比较 (1)](record.md#一次近档比较给二荷响应)，并固定 $J$。若 $j\in\mathcal E\setminus\mathcal D_J$，则 $h_s^-\le h\le h_s^+$ 的整段都有 $q\le\epsilon_* \omega_s$，且存在相同的近档 $2^{-J}s\le r\le s$。因此沿任何这样的 $\omega_s\to0$ 列，$h\,\partial_h\log U(h)\to0$ 在整段一致成立。否则选出违反的一列 $h$ 就违反所引文 (2)。按 (4) 必有
$$
                   \log(h_s^+/h_s^-)\longrightarrow\infty .
$$

这些对数长度之和在每个前缀 $1\le j\le N$ 内至多 $C(N+1)$。事实上 $a_l$ 的轴值下降给 $a_{2^k s}\le C 2^{-k/2} a_s$，故上述磁化区间的覆盖重数有固定上界，反读 $h$ 后仍如此。又 $M(h)\le C h^\zeta$，$\zeta>0$，而 $a_s\gtrsim1/s$ 由[临界二点下界](../../infrared/scale.md)，故前缀最小的 $h_s^-$ 至少为 $c2^{-N/\zeta}$，最大的 $h_s^+$ 有界。这证明长度预算。给定任意大 $B$，固定 $J$ 后，取 $\tau$ 足够小，除了有限多项以外，$\mathcal E\setminus\mathcal D_J$ 中 $\omega_s<\tau$ 的项各占长度至少 $B$。上密度至多 $C/B$。结合 (3) 先令 $B$、再令 $J$ 趋于无穷即得 (5)。由 $M(h)/h$ 不增，$M(H_s)\le\epsilon_* a_s/\omega_s$，得 (1)。

## 固定剂量及各导数

先在 (5) 删去上密度小于 $\delta/2$ 的项，保留 $\omega_s\ge\tau>0$。由 (4) 上端的定标及 $M(h)/h,U(h)/h^2$ 不增，对任意紧区间 $I\subset(0,\infty)$，有
$$
             M(t H_s)\asymp_I a_s,\qquad U(tH_s)\asymp_I b_s .
$$
$U(h)/h^2$ 的单调性由[真实双桥 (4)](../amplitude/face.md#通过一个中间端换位)逐路撤去增加的场得到。两种磁化都随场不减。故 $h M(h)/2\le P(h)\le h M(h)$，也有 $h M'(h)\le M(h)$ 和 $h U'(h)\le2 U(h)$。

需要较小的两个纪录半径。对于固定 $I$ 和任意预先指定的损失上密度 $\delta_I>0$，可再舍弃这些项，令所有保留的 $s$ 均有
$$
       u<r<s,\qquad
       \log_2(s/u)\le J_I,\qquad
       r,u\text{ 均在 }\mathcal E\text{ 中},\qquad d_r/d_u<\eta .
                                                                    \tag{6}
$$
这里 $\log_2(s/r)$ 的下界可预指定得任意大。具体地，先用 (3) 取固定 $J$ 使不具备一次向内比较的 $\mathcal E$ 指标上密度小于 $\delta_I/2$。在其余指标集中，缺少距自己 $[k_0',K]$ 内的前一指标的位置，上密度至多 $k_0'/K$。每个长度 $K$ 的段中这样的指标只能在首个此类指标后不足 $k_0'$ 的范围内出现。先定 $k_0'$ 再增大 $K$ 即可，取 $J_I=J+K$。

由于 $g_r/g_s\gtrsim s/r$，$b_r/b_s\gtrsim\sqrt{s/r}$，取 $k_0'$ 足够大，$m=M(h)$ 同时满足 $m\le\epsilon_0 a_r$、$h m r^3\le1$，且 $b_r/b_s$ 可超过任意按 $I$ 预定的常数。二荷的轴值下降用[六面反射预测](../../continuity/prediction.md#逐点的尺度比较)，施于 $\cos 2\theta$。因 $r/s$ 有固定下界，另有 $m\gtrsim_I a_r$。于是[一次近档比较 (2)](record.md)在 $r$、$u$ 两档给
$$
                        \sum_y L_{0y}\lesssim_I U(h)^2/(hm).
$$
反向用横色 Ward 行和 $h\sum_y P_0(y)=2U(h)$ 和同步平移和的 Cauchy 下界，$\sum_y L_{0y}\ge4U(h)^2/(hm)$。

取 $|y|\asymp r$。由 $2K(0,y)\ge G_0(0,y)-m^2$，以及 $0\le K-\operatorname{Cov}(X_0,X_y)\le m^2$，上述 $k_0'$ 充分大时，纵向协方差至少 $c g_r$，其中 $X_i=\cos\theta_i$。求和得 $h M'(h)\gtrsim_I a_s$。又[局部比较 (4) 的辅助位置](../amplitude/split.md#一个局部比较)给至少 $c r^3$ 个 $y$ 满足 $\langle z_0^2\bar z_y\rangle_h\ge c m b_r$，常数只依赖纪录参数和 $\epsilon_0$。因此这些位置上
$$
   \operatorname{Cov}_h(\cos2\theta_0,X_y)
       \ge \tfrac12\langle z_0^2\bar z_y\rangle_h-m U
       \gtrsim m b_r .
$$
末步仍只需 $k_0'$ 充分大。其余位置协方差非负，故 $hU'(h)\gtrsim_I b_s$。这些导数及求和均可先在有限盒作。最后一种协方差由同汇点次乘至多为 $P_0(y)$，后者至多为 $2K(0,y)$，故可用[正场统一尾界](../../lee/screen.md#正场统一衰减)。

最后对区间 $[1/n,n]$ 分配可和且总和小于 $\delta/2$ 的损失上密度。各自删集可先去掉有限前缀，使每个前缀的比例都低于分配额，有限项的比较常数可单独扩大。取并集即得 (2) 的同一组 $\mathcal F$。归一化磁化的复延拓在 $\Re t>0$ 有非负实部，按[右半平面估计](../../lee/slit.md)及实轴一点有界可取正规族，故压强及其任意阶导数在正实紧段可同时取极限。零点由 $0\le s^3 P(tH_s)\lesssim t$ 于 $0\le t\le1$ 补入。取 $\delta<\underline d(\mathcal E)$，可将保留指标加入[联合复返选择](../companion.md)的二值坐标，固定半径处的所有结论仍成立。

(1) 控制的是二进指标的上自然密度。没有排除稀少的坏半径，亦未给出任意长后移区间上的一致比例。
