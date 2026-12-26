# 无穷远初级插入的正概率实现

**研究推导，待复核。** 在[实际离开轨道](orbit.md)中，高于 $3-2\Delta$ 的可能首项是无穷远标量插入。这里把这类项连同一批更高阶项同时放到基场的**有界正倾斜**上。保留线性和不必把插入作指数化。误差在整个有限球的真场 $L^2$ 对偶范数中为任意预定高阶。用途是把下一次比较的全部费用改为扣除插入后的余差。

## 真场和报告

取一份共形磁场 $P$，每个有界径向谱带有限维。对固定有限批正能量 $b$，取实的内部与空间正交不变标量初级态 $C_b$。允许相应项为零。设 $s\to+\infty$，
$$
       \mathcal Z_s=\sum_b e^{-bs}J_{C_b},\qquad
       \mathcal P_s=P+\mathcal Z_s,\qquad
                      J_C(F)=\langle C,[F]\rangle_{\rm rad}.
$$
这是期望的记号，未假定 $\mathcal P_s$ 是概率。对支在单位球内的读数用径向配对，较大球用伸缩延拓。对独立噪声先积分。由于 $K_i C_b=0$，$J_{C_b}$ 平移不变，且
$$
     J_{C_b}(D_t F)=e^{bt}J_{C_b}(F),\qquad
           \mathcal P_s(D_t F)=\mathcal P_{s-t}(F).
$$
这些恒等式先对严格内部的互离磁词由[径向生成元](../stress/radial.md)成立，再由磁矩和二阶稠密性延拓。平移可先在包含原支撑与整段平移后的较大球内求导。

$F$ 支在以任一点为心的半径 $R\ge1$ 球内时，
$$
                      |J_{C_b}(F)|\le C R^b\|F\|_{2,P}.
                                                                    \tag{1}
$$
确实把两倍半径球换成单位球，普通二阶范数不变，径向范数不增加。由此在该球的真场上及任一有噪报告表上，$\mathcal Z_s$ 都有相对于 $P$ 的二阶密度，后者为前者的条件期望。表上写成 $p v_s$，$p$ 为真概率密度，$\int p v_s=0$。

## 有界的远端权

给定 $0<c<1$、$0<\eta<(1-c)\min b$，并指定任意 $N$。取 $1\le R\le e^{cs}$ 及球心 $x$。存在只用球外真场的 $W_{s,x}$，满足
$$
 \begin{gathered}
     E_P W_{s,x}=0,\qquad |W_{s,x}|\le e^{-\eta s},\qquad
       d\widehat P_{s,x}=(1+W_{s,x})dP,\\
     \boxed{\quad
       |\widehat E_{s,x}F-\mathcal P_s(F)|
                       \le C_N e^{-Ns}\|F\|_{2,P}
                     \quad(\operatorname{supp}F\subset B_R(x)).
           \quad}                                                  \tag{2}
 \end{gathered}
$$
所有选择可按平移等变，对球心的空间正交和内部正交不变。$W_{s,x}$ 的支撑离 $x$ 至少 $2R e^{\xi s}$，其中 $\xi>0$ 只依赖 $c,\eta$ 和所列能量。

令 $\xi>0$ 满足 $(1-c-\xi)\min b>\eta$。在半径 $2R$ 的球的反射空间中作[任意精度准备 (1)](../isolation/band.md#带任意精度的准备)，取准备宽度 $e^{-\xi s}$。对每个 $C_b$ 选普通磁多项式，低能投影精确至所需的固定高带。先在两个正交群下平均，可令制备不变。将制备移至外球，记为 $H_b$。对任给定的 $L$，有
$$
     \left| E_P H_b F-(2R)^{-b} J_{C_b}(F)\right|
                          \le C_L e^{-\xi L s}\|F\|_{2,P},\qquad
        \|H_b\|_{p,P}\le C_{L,p} e^{\xi b s}\quad (p<\infty).
$$
零能投影已为零。准备可用避开球心的光滑窗再作群平均，反演后在给定远区。取
$$
                  W^0=\sum_b(2R)^b e^{-bs} H_b.
$$
当 $\xi L>N$，未裁剪的式 (2) 已成立。对某个 $\eta'>\eta$，$W^0$ 的每个固定 $p$ 阶范数均为 $O_{N,p}(e^{-\eta's})$。因此把它裁到 $[-e^{-\eta s}/2,e^{-\eta s}/2]$ 并重新中心化，二阶误差可令至多 $C_N e^{-Ns}$，只须在裁剪上界中使用足够高的固定阶矩。这证明 (2)。

## 与另一份报告比较

设 $q$ 是另一份场在相同表上的密度，$\widehat p$ 是上述正倾斜在本表的密度。则
$$
  \left\|\frac{\widehat p-p-pv_s}{p}\right\|_{L^2(p)}
        \le C_N e^{-Ns},\qquad
              1-e^{-\eta s}\le\widehat p/p\le1+e^{-\eta s}.
$$
从而有
$$
   \boxed{\quad
       H(q,\widehat p)\ \asymp\
        \left(\int\frac{|q-p-pv_s|^2}{q+p}\right)^{1/2}
                                  \quad \text{至 }O_N(e^{-Ns}).
   \quad}                                                         \tag{3}
$$
即两个量各不超过另一个的常数倍加上述误差。证明只用三角不等式和 $(\sqrt q+\sqrt{\widehat p})^2\asymp q+p$。在同一小表上使用两个不同的实现，包括改变远端的中心，只要该表位于两者的容许球内，两份概率的 Hellinger 距离就至多 $C_N e^{-Ns}$。这是因为相应 $\mathcal P_s$ 完全相同。后文可按给定精度用这个事实让内区计算逐胞严格平移等变。

特别地，若表是支于 $B_m$ 的单位窗表，$a>\max b$，令 $q_{s,\mathcal B}$ 为任一给定场族在该表的报告密度，
$$
         U(s)=\sup_{m,\mathcal B} m^{-a}
         \left(\int\frac{|q_{s,\mathcal B}-p-pv_s|^2}
                                      {q_{s,\mathcal B}+p}\right)^{1/2}.
$$
省略表下标的 $p,v_s$ 始终取本表。由 (1)，$m$ 以上的尾至多
$$
                   C m^{-a}+\sum_b C e^{-b s}m^{b-a}.
                                                                    \tag{4}
$$
若 $q$ 侧有统一单位窗矩界，有限固定磁窗及其振幅紧集上的残差期望也由 $C U(s)$ 控制。方法同[单表去噪](moving.md#一段伸缩)，在 $p+q$ 下使用去噪测试的二阶范数。实际使用 (3) 时永远只须 $m\le e^{c s}$，剩余项可直接按 (4) 支付。
