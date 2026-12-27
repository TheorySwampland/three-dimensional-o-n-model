# 真面入口的任意弱端换胞与有效图

**研究推导，待复核。** 在[幂次空带](clearance.md#位置和单位)的三维零场最近邻模型、任意固定 $N\ge3$ 上，$\beta_*$ 先取同温度偶周期热力学极限。旧桥按裸前缀读至入面，余下平方半径为 $q$，测量区离该面至少 $R^\eta s$。不需 W 及严格向外幂。只取 $B_s\lesssim b_s,\ 3/2<\rho<3$，记 $m_s=s^3 b_s$。

## 结论

在固定倍数 $s$ 的盒 $Q$ 内，$D,F$ 可为任意边长至少 $\gamma s$ 的格胞。$E$ 为 $Q$ 的任意格点子集。对每份入面报告，可在当前图任取非负磁端 $P$，写 $h(x)=V_q(P,x),\ h(E)=\sum_{x\in E}h(x)$。用实际时间 $T$，$\mu^q_{P,\mathbf1_F}$ 为普通桥，质量 $h(F)$。固定
$$
                  p\ge1,\qquad 0<\sigma<(3-\rho)/3 .
$$
除去任意 $O_m(R^{-m})$ 的裸质量外，以上各选择同时有
$$
 \boxed{\begin{aligned}
   h(D)&\asymp h(F),\\
   \int T_x\,d\mu^q_{P,\mathbf1_F}&\gtrsim m_s h(x)\qquad(x\in Q),\\
   \mu^q_{P,\mathbf1_F}\{c m_s\le T_D\le C m_s\}&\gtrsim h(F),\\
   \int (T_E/m_s)^p\,d\mu^q_{P,\mathbf1_F}
                   &\lesssim_{p,\sigma} (|E|/s^3)^{p\sigma}h(F),\\
             h(E)&\lesssim_\sigma (|E|/s^3)^\sigma h(F).
 \end{aligned}}                                                     \tag{1}
$$
$P,D,F,E$ 可看过入面报告再选，但须在读新桥以前选定。只用固定参数的充分大尺度。对多项式多个预定入口或 $Q$ 可同时使用。直连切口加权只需事先加大 $m$。

## 同时取每个子胞的模板

先把 $Q$ 扩大到固定倍数的二进格盒，仍记作 $Q$。按[固定倍率比较](../onset/pin.md#结论)，其边长代 $s$ 不影响所用单位。用 $M$ 进分格，$M$ 为充分大的固定二次幂，子胞 $B$ 边长 $d=s/M^j$，$r=s/d$。固定大奇数 $k$，取 $k$ 枚相距至少 $d/M$ 的真点 $x_i\in B$。以[弱端交换](../frame/stay.md#保留弱端的那一份)的记号取
$$
 I_i=\delta_{x_i}/\sqrt{a_d},\qquad
     Y=\mathbf1_B/(d^3\sqrt{a_d}),\qquad
      W=\mathbf1_Q/(s^3\sqrt{a_d}).
$$
普通分母 $C_q(\sum_{j\in J}(I_j-Y))\gtrsim_{k,M}1$ 对任意子集成立。确实在 $Y$ 中逐处留朝胞内的小八分体，原图有[小窗 (4)](../frame/multi.md#补足同一枚窗)的普通二点比较，故由[多偶极分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)下界，继以[分离角词 (1)](clearance.md#位置和单位)传至 $q$。普通窗 $Y$ 可穿过真点。低于固定 $d$ 门槛时直接结束分格。

取 $\epsilon_i=\pm1,\ \sum\epsilon_i=1,\ J=\{i:\epsilon_i=1\}$，$S=2\sum_i\epsilon_i I_i$。同一角词估计及[原图上界 (2)](dualcell.md#结论)给逐个布局
$$
 \begin{aligned}
    C_q(S-Y-W)&\lesssim c_d^k,\qquad
    C_q(S-I_j-W)\lesssim c_d^{k-1},\\
     C_q(2I_j-2Y)&\lesssim c_d,\qquad
     V_q(I_j,Y)\lesssim1
                          \qquad(j\in J).
 \end{aligned}                                                       \tag{2}
$$
这里 $S-I_j$ 是删去一枚正真腿。大窗 $W$ 的 $s$ 单位系数 $\sqrt{a_s/a_d}\lesssim1$。完整 $Q$ 上只用多项式多个位置及窗，(2) 没有 $s/d$ 损失。$q$ 的选择与 $P$ 无关。

## 用小集的体积

写 $\lambda=|E|/s^3$。令 $\mu=\mu^q_{P,\mathbf1_Q}$，$u=\int T_Q\,d\mu$，$H=h(Q)$，$U_j=\sum_B\int T_{E\cap B}^k\,d\mu$。则
$$
 \begin{aligned}
   U_j\le C_k U_{j+1}
      + C_{k,M} r^{3-(k-1)(3-\rho)}\min(1,\lambda r^3)^{k-1}
                                  (m_s^k H+m_s^{k-1}u).
 \end{aligned}                                                       \tag{3}
$$
给路径按 $E\cap B$ 内时间独立抽 $k$ 次。分离概率不足半数时，按近点对并集有一子胞承载固定比例，付第一项，$C_k$ 与 $M$ 无关。其余按[奇数枚切口](../twoplane/weak.md#分格自洽)由交替号表上控。

具体地对 $S-P-W$ 和上述普通分母，冻结每个正中心的一枚真腿，从 $-P$ 交换。按[保留弱端的那一份](../frame/stay.md#保留弱端的那一份)，或者将 $-P$ 与 $-Y$ 换位，或者带走一枚同号真腿 $+I_j$。后一种情形的第二表可从其余单枚正腿逐一按[单标签交换](../../xy-cft/endpoint/groups.md#只指定一枚时)抽出一枚负伙伴，直到只剩 $I_j$ 处的双荷。故乘回 $s^3 a_d^{k+1/2}$ 并在 $E\cap B$ 的各位置求和时，分离项至多
$$
 C_{k,M}r^3 \min(1,\lambda r^3)^{k-1}
  \left[
    (d^3 B_d)^k h(B)
   +(d^3 B_d)^{k-1}\sum_{x,y\in B} C_q(2x-P-y)
  \right].
$$
这里使用 (2)，每项只留一处锚点读 $h(x)$ 或 $C_q(2x-P-Y)$，其余 $k-1$ 处各至多 $\min(|E|,d^3)$ 种取值。大窗的 $s^3$ 恢复费用给 $r^3$。求和 $B$ 时末一双和至多 $2u$，按一次切口。用 $d^3 B_d\lesssim r^{-(3-\rho)}m_s$ 即得 (3)。

令 $k\ge p$ 足够大，使 $\sigma k<k-1$ 且 $3-(k-1)(3-\rho)+3\sigma k<-1$。用 $\min(1,\lambda r^3)^{k-1}\le(\lambda r^3)^{\sigma k}$。再取 $M>C_k+1$，底层传回至多 $C s^4H$，非空 $E$ 时由 $m_s\gtrsim s^{3-\rho},\ \lambda\ge s^{-3}$ 可被 $C\lambda^{\sigma k}m_s^k H$ 吸收。故
$$
        U_0\lesssim \lambda^{\sigma k}(m_s^k H+m_s^{k-1}u).
$$
先取 $E=Q$，由 $u\le U_0^{1/k}H^{1-1/k}$ 得 $u\lesssim m_s H$。代回后插值得 (1) 第四行以 $H$ 计费。

## 一次时间的正底

对 $x\in Q$ 在 $F$ 里取两座和 $x$ 及彼此分离的小盒。由[同号两团下界 (1)](../onset/pin.md#结论)在 $x$ 两点合一的版本，再用[角词传递 (1)](clearance.md#位置和单位)，
$$
       C_q(2x-2\mathbf1_F)\gtrsim s^6 b_s g_s,\qquad
                    V_q(x,\mathbf1_F)\lesssim s^3g_s .
$$
按[一访负型](../positive/front.md#对任一活动端的同一张余图)，
$$
  2 V_q(x,\mathbf1_F) C_q(2x-P-\mathbf1_F)
          \ge h(x) C_q(2x-2\mathbf1_F).
$$
左边角词除二为一次时间，得 (1) 第二行。对 $x\in Q$ 求和，以 $H$ 单位的二次时间界和 Cauchy 得 $H\lesssim h(F)$，故有首行和第四行。在 $D$ 内对第二行求和再截掉大、小时间得第三行，在 $E$ 内求和以第四行 $p=1$ 控制得末行。

## 所得有效性

因此对 $3/2<\rho<2$，[有效尺度](../frame/baseline.md#如何取有效尺度极限)中两类检验均可在真面入口采用。第一类由[联合位置 (2)](clearance.md#位置和单位)与[磁行平方和 (2)](entrance.md#结论)给出，第二类即本页 (1) 和逐布局 (2)。这里将倍率条件换为 $d_{\rm 面}/s\ge R^\eta$，每个这样的预给尺度都可用，不损失固定比例。后续若只用这两类检验及任意分量的有限图荷源稳定性，就可再加 W 后按原有效尺度极限使用。另需指定配对分离、两块振幅关联或异色矩的步骤须另行证明。
