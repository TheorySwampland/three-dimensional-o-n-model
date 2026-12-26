# 三半覆盖把两荷增量的门槛降到三半

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率 H](../../os/vector/twist.md)。本页加强[全格读数的两荷检验](neutral.md)。在一荷纪录上让原图的完整空间足够大，直接用原图的一整段真实路。于是[平移拼接的覆盖下界](translate.md)可用于同号磁腿反向以前。

## 结论

沿用[零场两团磁矩](../aperture/charge.md#全格读数)
$$
       P_j(K)=\lim_{R\to\infty}
             \frac{C_\infty(jU_t-jV_R)}{a_t^j a_R^j},
                 \qquad t=\lfloor R/K\rfloor ,
$$
其中 $U_t,V_R$ 分别为 $Q_t(4t e_1)$ 与 $Q_{\lfloor R/16\rfloor}(\lfloor3R/4\rfloor e_1)$ 的均匀概率。取[硬接线的一致指数](../smoothing/ladder.md) $\lambda_q$。若固定剂量正场检验 U 失效，则对任意固定 $j\ge1$、$0<\sigma<\lambda_{j+2}$，有
$$
               \boxed{\qquad
                     P_j(K)\le C_{j,\sigma} K^{3/2-\sigma}
                           \qquad(K\ge64).
                     \qquad}                                       \tag{1}
$$
故只要某个固定 $j$ 沿任意大的整数 $K$ 有 $P_j(K)\ge c K^{-\nu}$，且 $\lambda_{j+2}>3/2+\nu$，便能推出 U。两项是普通全格零场磁矩和硬端接线的不同量。

## 原图完整空间可依赖倍率

任意固定 $L\ge 32$，令 $A_L(s)$ 是[一荷纪录 (3)](half.md#假定单根比较有无界损失)中改为 $Q_{Ls}$ 完整、$x\notin Q_{Ls}$ 所需的最小常数，仍取至少为一。其右侧仍是 $D_s(x)=G(x,\mathbf1_{Q_{10s}})/v_s$，$v_s=s^3 a_s$。若 $A_L$ 有界，用半径 $\lfloor s/(2L)\rfloor$ 的固定多座小盒覆盖 $Q_s$，照该文的分拆可得[普通单根判据](single.md#单根条件)，于是有 U。

因此假设 U 失效，对每个固定 $L$ 均有任意大的 $s$，$A=A_L(s)=\max_{a\le s}A_L(a)\to\infty$。在相应图上选 $Q_s$ 的有限等强纵场 $h$，使 $\mu=\mu_{xh,h}$ 的质量满足
$$
                      m\ge A D_s(x)/4>0,\qquad m_{Q_{6s}}(x)\le C m .
                                                                    \tag{2}
$$
后一式常数**与 $L$ 无关**。仍用半径 $\lfloor s/4\rfloor$ 的小盒覆盖 $Q_{6s}$，每座十倍盒在 $Q_{10s}$ 内，$L$ 倍盒在 $Q_{Ls}$ 内，故仍用同一纪录。

## 同一条路进入的大盒

取 $R=\lfloor s/8\rfloor$，$t=\lfloor R/K\rfloor$。用固定多座半径 $a=\lfloor s/128\rfloor$ 的盒覆盖 $\partial Q_{4s}$，中心在该面。在每座盒上用[平移拼接 (1)](translate.md#结论)，其 $64$ 倍盒完整，与 $x,h$ 分离。所需外根费用至多 $m_{Q_{6s}}(x)$，因可将 $Q_{6s}$ 全正，原 $h$ 在其中。取该文的 $\epsilon$ 充分小，再取 $K$ 充分大。除去至多 $m/4$ 的质量，每一条根路的支撑 $P$ 在其中一座已访问的盒的八倍内满足
$$
                      N_t(P\cap Q_{8a}(z))\ge c K^{3/2}.             \tag{3}
$$
这里 $c$ 与 $K,L$ 无关，只用了每路必过覆盖面和 (2)。

在上述各座八倍盒以半径 $\lfloor t/4\rfloor$ 的网格盒覆盖，所有候选大盒共 $O(K^3)$ 座，中心 $c'$ 到 $\partial Q_{4s}$ 至多 $s/8$。对每个大盒将 $U_t,V_R$ 同移 $c'$，记净表 $P_{c'}=jU_{c'}-jV_{c'}$。固定 $K$，若 $P_j(K)>0$，可先取 $L$ 充分大，再取充分晚的此 $L$ 纪录，使每处都有
$$
                  C_h(P_{c'})\ge
                      \tfrac12 P_j(K) a_t^j a_R^j .                \tag{4}
$$
确实可按 Ginibre 撤场，并在全格的实际配偶中只保留各明路均留在 $Q_{Ls}$ 内者。对指定的一条离开路，从两端到外壳全正各付 $C a_{\lfloor Ls/2\rfloor}$，其余按普通 Wick。故损失在 $a_t^j a_R^j$ 单位下至多 $C_{j,K}g_{\lfloor Ls/2\rfloor}/g_s$，见[全格到内盒的比较](../marked/shift.md)。用正规变化及全格读数的极限即得 (4)。该步先取 $K$，无须让收敛速度对 $K$ 一致。

按[带号配偶损失 (4)](../aperture/charge.md#前缀上所有固定比例的磁矩)及 (2)，在全部候选大盒上同时有
$$
            C_h^p(P_{c'})\ge\tfrac14 P_j(K) a_t^j a_R^j
                                                                    \tag{5}
$$
除去至多 $m/4$ 的质量。这里 $p$ 由整条根路扣时。具体地，单个大盒的矩下降对 $\mu$ 积分至多 $C_{j,K}a_s^{2j}m/A$，因为一枚 $x$ 到窗的直配按原图普通二点平均至多 $C_K a_s m/A$，其余腿按真实配偶与一臂上盖。$K$ 和 (4) 的正下界此时已固定，可以取 $s$ 充分大。

## 逐盒保留两荷

对固定 $c'$，在 $c'$ 周围用半径 $[t/2,2t]$ 的小盒分层。由[带号辅助表及命中反向](neutral.md#带号辅助表)，对任意 $0<\sigma<\lambda_{j+2}$ 有
$$
        \int_{\{P\text{ 碰到该大盒}\}}
                         C_h^p(P_{c'})\,d\mu
             \le C_{j,\sigma} K^{-\sigma} m a_t^j a_R^j .           \tag{6}
$$
说明所需的同图条件。这里始终使用原场 $h$，根在 $Q_{Ls}$ 外，全部大盒与 $h,x$ 的距离至少 $2s$，外根在 $\partial Q_{6s}$ 处分隔，付 (2) 的 $C m$。内侧共同角转动从 $Q_{6t}(c')$ 到 $\partial Q_{\lfloor R/32\rfloor}(c')$，$V_{c'}$ 在其外。每路按半径选 $K^\delta$ 个小盒，附加路同时碰到半数的质量由[多根命中 (4)](multiple.md#在余图上只计一条路的多次访问)至多 $C_{j,n}K^{-n\delta} m a_t^j a_R^j$。该证明只用各磁窗与目标群的固定间距，故可直接用此处的几何。其余小盒换序后给 $K^{2\delta} W_{j+2}(6t,\lfloor R/32\rfloor)$ 的费用。先取 $\delta>0$ 使 $\sigma+2\delta<\lambda_{j+2}$，再取 $n$ 大即可。这样写 (6) 不要求 (4) 的下界在 $K$ 上有多项式精度。

由 (3) 每条留下的路至少访问 $c K^{3/2}$ 座大盒。在 (5) 的事件上对 (6) 求和，因此
$$
          c' K^{3/2} P_j(K) m a_t^j a_R^j
                           \le C K^{3-\sigma} m a_t^j a_R^j .
$$
给出 (1)。若 $P_j(K)=0$ 结论自动成立。尚未证明所需的高荷间隙。这里使用的三半来自独立平移路的差集体积，未用真二荷指数替换该值。
