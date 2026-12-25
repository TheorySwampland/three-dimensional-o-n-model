# 一根任意弱腿在完整内胞的平均 Harnack 比较

**研究推导，待复核。** 沿用[内胞与一根外腿](bulk.md)的模型、$\pi,\mathcal G,L,s,D$ 及二荷纪录常数。取 $N=3,4$，固定 $3/2<\rho<3$。$\mu_{w,E}$ 简记 $\mathcal G$ 上从任意非负权 $w$ 到 $\mathbf1_E$ 的普通桥，质量 $h(E)=\sum_{i\in E}F_{wi}$。所有结论均对同一张 $\mathcal G$ 上的所有 $w$ 和选胞同时成立，允许 $w$ 任意弱。只在最后一节假设 W。

## 相邻格胞

固定 $C<\infty$，令 $D,E\subset Q_{L/2}$ 为边长 $s$ 的格胞，中心互距至多 $Cs$。当 $s$ 充分大且 $s\le L^\delta$，$\delta$ 用[内胞 (2)](bulk.md#一根任意外腿的相对量)中 $p=2$ 的选择，则
$$
       \boxed{\qquad h(E)\asymp_C h(D) .\qquad}                  \tag{1}
$$
因而给 $D$ 加厚任一固定倍数后，只要仍在完整内区，总响应至多放大固定倍数。缩小任一固定倍数时也有下界。两式所需的胞可取放大胞的子胞或将其盖住的同级胞，在靠近 $Q_{L/2}$ 的边界处让覆盖胞朝内偏移。比较到更小的半径 $a\asymp s$ 时用 $B(a)\le(s/a)^\rho B(s)$ 和 $b_a\ge b_s$，故该半径也是常数可调的纪录。以上均允许有界取整误差。

先取 $E$ 为 $D$ 的平移，位移至多 $\eta s$，$\eta>0$ 充分小固定。此时还有更强的一项结论，
$$
        \mu_{w,E}\{T_D\ge c m_s\}\ge c h(D) .                      \tag{2}
$$
事实上[八分体构造](octant.md#只向一侧选盒)中选取的 $u-x,v-x$ 各自的**每个坐标**在所选半轴上的位移都至少是 $c_1s$，且不超过 $s/3$。这是因为横向两坐标同时向该侧挪了 $4dR$，每个盒半径仅 $dR$。取 $\eta<c_1/2$。对任一个 $x\in D$ 都可用朝胞内的同一批位置证明
$$
             H_{\mathbf1_E,\mathbf1_E}(x)\gtrsim X_s m_s .
$$
这里先在 $\pi$ 使用该构造，再由[局部表精度](bulk.md#局部表的精度)转到 $\mathcal G$。又 $F_{x,\mathbf1_E}\lesssim X_s$，同一[单点一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)给
$$
           \int T_D\,d\mu_{w,E}\gtrsim h(D)m_s .
$$
向上放开终窗至包含 $D,E$ 的有界倍率大胞，由[内胞二矩 (2)](bulk.md#一根任意外腿的相对量)得
$$
           \int T_D^2\,d\mu_{w,E}\lesssim h(D)m_s^2 .
$$
所以先用 Cauchy 得 $h(E)\gtrsim h(D)$，再反过来用一次得 $h(E)\lesssim h(D)$。于是截去 $T_D<c m_s$ 后还留有一次矩下界，再用 Cauchy 即得 (2)。以至多 $O_C(1/\eta)$ 个这样的小平移相接，沿两个中心之间的线段取整，即得 (1)。这里并未把不同平移的访问事件串到同一条桥上。

## 小体积终端的统一上界

对任意 $0<\zeta<1-\rho/3$，可将 $\delta>0$ 调小至只依赖固定模型、$\rho,\zeta$ 的数，使对 $A\subset D$ 有
$$
      \boxed{\qquad
                 h(A)\le C_\zeta
                     (|A|/|D|)^\zeta h(D).
           \qquad}                                                 \tag{3}
$$
若取奇数 $m$ 充分大，$3m\zeta<m(3-\rho)-3$，则有更强的实际时间界
$$
          \int T_A^m\,d\mu_{w,D}
                      \lesssim h(D)m_s^m(|A|/|D|)^{m\zeta}.         \tag{4}
$$
确实从 (4) 用 Hölder 得一次矩上界，再用[内胞 (2)](bulk.md#一根任意外腿的相对量)首行对 $A$ 求和就得 (3)。

设 $A$ 非空，$w$ 先取单点。按[分格自洽](../twoplane/weak.md#分格自洽)以大整数 $M$ 每层沿三轴各等分 $M$ 份，$E$ 为第 $j$ 层胞，边长 $d\asymp s/M^j$。令
$$
           Z_j=\sum_{E}\int T_{A\cap E}^m\,d\mu_{w,D}.
$$
在 $E$ 内只从 $A\cap E$ 的时间中抽 $m$ 枚标记，分离条件仍用 $l\asymp d/M$。若分离概率不足一半，必有一个 $O(l)$ 球承载 $T_{A\cap E}$ 的固定比例，其代价合计至多 $C_m Z_{j+1}$。若满足分离，在[外腿交换 (2)](../twoplane/weak.md#从外端交换时保留小比例)中保持 $m$ 枚时间标记只在 $A\cap E$ 取值，辅助点仍可在整个 $E$ 选。该交换已由[局部表替换](bulk.md#高矩时不近似外腿)传到当前 $\mathcal G$，在这里按 $p=m$ 选精度。付一枚标记 $x$ 时用
$$
         \sum_{x\in A\cap E} h_x\le h(E),\qquad
         \sum_{x\in A\cap E,\ y\in E}H_{wy}(x)
                                \lesssim h(E)d^3 B(d).
$$
后一式放开 $A$，用同一分格证明中已经有界的全部子胞一次矩比，故不依赖子胞是否刷新纪录。剩下 $m-1$ 枚标记的求和只需 $|A\cap E|^{m-1}$，而终点求和仍付 $s^3$。因此
$$
     Z_j\le C_m Z_{j+1}
          + C_{m,M} h(D)s^3\min(|A|,d^3)^{m-1}B(d)^m .
$$
$C_m$ 与 $M$ 无关。停在 $d$ 有界的末层 $J$，用 $T_{A\cap E}\le |E|$ 得 $Z_J\lesssim_{m,M}h(D)s^3$。

置 $\lambda=|A|/s^3$、$\theta=m(3-\rho)-3$。用 $B(d)\lesssim(s/d)^\rho b_s$，将递推展开后每一项除以 $h(D)m_s^m$，上界为
$$
       C_{m,M}(C_m M^{-\theta})^j
                               \min(1,\lambda M^{3j})^{m-1}.
$$
末层余项也满足这一界，只须用 $b_s\gtrsim s^{-\rho}$ 及 $|A|\ge1$。将最小值的幂换成 $(\lambda M^{3j})^{m\zeta}$，取 $C_m M^{3m\zeta-\theta}<1$ 即得 (4)。$h(D)=0$ 时平凡，最后对 $w$ 线性相加。

## 在 W 下读任意正体积子集

额外假设 W。任给 $0<\lambda\le1$，在 $s$ 足够大后，$E\subset D$ 且 $|E|\ge\lambda|D|$，则
$$
            \boxed{\qquad h(E)\ge c\lambda^4 h(D).\qquad}          \tag{5}
$$
其中 $c>0$ 与 $\lambda$ 无关，尺度门槛允许依赖 $\lambda$。只用 $p=2$ 的 $\delta$ 即可。

对每个 $x\in D$，从 $E^2$ 中取 $u,v$，要求 $x,u,v$ 沿第一空间轴的投影每两者相隔至少 $c_0\lambda s$。取 $c_0>0$ 充分小，因任一被排除的薄片至多含 $(2c_0\lambda s+1)s^2$ 个位置，至少还有 $c|E|^2$ 对。对这些位置在 $\pi$ 有
$$
                        H_{uv}(x)\ge c\, g_s b_s .
$$
确实，若无此下界，沿违例的宽纪录取[分离磁链 (2)](../tensor/apply.md#结论)的共同极限。对固定 $\lambda$ 三者在同一个严格时间排序室的紧集内，允许再取位置子列和固定排序。极限为固定正因子乘 $\alpha G(u-x)G(v-x)$，位置已用 $s$ 定标。这里 $\alpha\ge1/2$，$G$ 为正 Yukawa 混合，在距离至多 $\sqrt3$ 上有统一正下界。后一项由径向单调及原图 $g_{\lceil 2s\rceil}\asymp g_s$ 得到。故下界常数可与 $\lambda$ 无关，只有收敛门槛随紧集改变。

再用 (1) 所引的局部表精度，转至 $\mathcal G$，即有 $H_{\mathbf1_E,\mathbf1_E}(x)\gtrsim\lambda^2 X_s m_s$。与相邻胞的证明相同，得 $\int T_D\,d\mu_{w,E}\gtrsim\lambda^2 h(D)m_s$，二阶上界不变，Cauchy 给出 (5)。这里的 $E$ 可按 $w$ 与整张图选择。
