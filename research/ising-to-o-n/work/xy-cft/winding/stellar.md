# 用带一条普通桥的局部白表控制硬角预测

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W、H。沿用[逐壁白报告](axial.md)的 $a_s,\chi_s,\Delta,\nu$。把 $\partial Q_R$ 的全部自旋接成一枚自由角 $z_*=e^{\mathrm i\theta_*}$，仍在零场，所得真实概率记为 $P$。盒内 $Q_s$ 有逐点双色白报告
$$
            Y_i=\sqrt{t_i/\chi_s}\,s_i+N_i,\qquad
            0\le t_i\le t,\qquad N_i\sim\mathcal N(0,I_2) .
$$
噪声互相独立。$Y$ 也可只读任一私有降级。记 $\tau_j(l,R)$ 为将 $Q_l$ 再接成一枚自由角后两角间的第 $j$ 个谐波。下文取 $R\ge C_0s$，$C_0$ 充分大。置
$$
                  \theta=\nu/(3-2\nu)<1/2 .
$$

## 结论

任意 $j\ge1$ 和 $t\ge0$，
$$
 \boxed{\quad
   E_P|E_P[z_*^j\mid Y]|^2
        \le C j\,t(1+t)^\theta\,\tau_j(2s,R)\, a_R/a_s .
       \quad}                                                        \tag{1}
$$
特别地，
$$
 \boxed{\quad
      I_P(\theta_*:Y)
        \le C t(1+t)^\theta\,\tau_1(2s,R)\, a_R/a_s .
       \quad}                                                        \tag{2}
$$
用的是原格任意倍率和全剂量。固定剂量时[白表角频尾](axial.md)直接给出 $O_t((a_R/a_s)^2)$。这里允许剂量增长，只在两份传递中的一份使用硬端本身的谐波。

## 保留一条普通桥的错配

先把各点剂量写为 $t_i=u c_i$，$0\le c_i\le1$ 固定，以 $u\in[0,t]$ 同步升高，$Y(u)$ 为对应报告。$P_y$ 是按原模型和 $Y(u)=y$ 作出的后验。记
$$
             C_{j,i}(y)=\operatorname{Cov}_{P_y}(z_*^j,s_i),
           \qquad r=\left\lfloor \frac{s}{(1+u)^{1/(3-2\nu)}}\right\rfloor\vee 1.
$$
复数向量的协方差逐个实坐标作双线性计算。由[任意同一实向量场的逐点弦长比较 (2)](../pin/window.md#一份实场表)，取星角的实、虚分量及 $s_i$ 各分量，有
$$
                  |C_{j,i}(y)|\le C j K^\circ_{*i}(y) .            \tag{3}
$$
星角处的弦长常数至多 $j$。$K^\circ$ 是带该向量场的单色普通开迹质量。它是正量且能留下任意依赖 $y$ 的非负测试 $H$。具体地，
$$
 E_P[K^\circ_{*i}(Y(u))H(Y(u))]
       =\tfrac12 G_P(*,i)\int e^{-\frac{u}{2\chi_s}
                          \sum_x c_x(1-p_x^2)}\, E_{Q_p} H\,d\pi_{*i}. \tag{4}
$$
这里 $G_P$ 是 $P$ 下的点积二点，$\pi_{*i}$ 为零场归一的普通桥，$p$ 为抽完该路的余振幅。$Q_p$ 先按余振幅的零场图抽真角，再读信号 $\sqrt{u c_x/\chi_s}\,p_xs_x$ 加相同标准白噪声。式 (4) 就是[真实消元 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，保留消元后的报告，见[未积分的端权](../marked/swap.md)。直接将有场的余图配分乘报告边缘，分母消去，剩余平方项差给出的正是显示的指数。

对每个确定的 $p$，有
$$
                E_{Q_p}|C_{j,i}(Y)|\le C \tau_j(2s,R)\,a_r .       \tag{5}
$$
这里 $C_{j,i}$ 始终按**原模型**计算。先把星角标记换成
$$
                 H_j=E_P[z_*^j\mid s_{Q_{2s}}] .
$$
在 $P_y$ 的协方差中这是恒等替换，因为报告只在更小的 $Q_s$ 内。又 $H_j$ 只读 $\partial Q_{2s}$，且 $|H_j|\le\tau_j(2s,R)$，由[两端共同转角比较](../wire.md#两张角表的共同转角)。$r$ 有界时 (5) 因而直接成立。

若 $r\ge 32$，先核实[自然半径的错配条件 (1)](../witten/mismatch.md#实际资料)。由正规变化，
$$
             (u/\chi_s)\chi_r\le C u (r/s)^{3-2\nu}\le C .
$$
故令 $b=\chi_r^{-1/2}$，实际信号和模型信号都是 $b$ 乘有界的确定矩阵再乘自旋，实际矩阵中还有 $p_x$。实际模型所用格边乘了 $p_xp_{x'}$。对任意删点和逐坐标降剂的报告，实际信号第 $x$ 枚在所有这些报告下的预测，$L^k$ 范数至多
$$
               C b a_r k^\theta,\qquad k\ge2 .
$$
这是[匹配单根 (4)](../witten/lattice.md#模型与位置)取半径 $r$。说明对削弱图仍可使用。该证明中[未读区域代理](../witten/lattice.md#只用单臂的有界代理)先给一圈真角，其内的谐波上盖先将圈上真角对齐，再按 Ginibre 加强至未削弱格边。故所得上界与原文相同，圈可放在任意 $x\in Q_s$ 周围。后续外权条件化、换根和鞅更新只用此上界及删去报告后未读区保留本图 Gibbs 核。对全部削弱图一并取原文 (6) 的上确界，原有吸收证明不变。

每个半径 $r$ 盒中这些界的平方和至多 $C k^{2\theta}\le Ck$，因 $b^2a_r^2 r^3=1$。因此能在实际 $Q_p$ 数据下，用[错配单根 (2)](../witten/mismatch.md#结论)估计未削弱模型的预测。目标盒取 $i+Q_{\lfloor r/2\rfloor}$。$H_j$ 在盒外，作为[有界外权 (5)](../witten/lattice.md#外权与高矩)放入，实虚分别处理。于是
$$
       \|E_{P_Y} s_i\|_{L^2(Q_p)}\le C a_r,\qquad
       \|E_{P_Y}[H_j s_i]\|_{L^2(Q_p)}
                                      \le C \tau_j(2s,R) a_r .
$$
配合 $|E_{P_Y}H_j|\le \tau_j(2s,R)$ 即得 (5)。这里允许整张表贴着目标。证明没有在给定全部外报告后把紧贴的内报告密度视为相对纯噪声有统一二阶界。

## 平方响应及角的全部信息

以 $H=|C_{j,i}|$ 代入 (4)，另一次用 (3)。因 $G_P(*,i)$ 是全正边界的磁化，由[全正一臂](../crown.md)至多 $C a_R$。故
$$
           E_P|C_{j,i}(Y(u))|^2
                      \le C j \,\tau_j(2s,R) a_R a_r .              \tag{6}
$$
按[真实噪声的鞅更新 (8)](../witten/lattice.md#按真实噪声分部积分)，将所有坐标同时读到时间 $u$，星角 $j$ 次幂的预测从零开始，二阶能量导数为
$$
          \chi_s^{-1}\sum_i c_i E_P |C_{j,i}(Y(u))|^2.
$$
这里的时间 $u$ 布朗报告除以 $\sqrt u$ 与 $Y(u)$ 同律。代 (6)，用 $a_r/a_s\le C(1+u)^\theta$ 及 $\chi_s=s^3 a_s^2$ 再积分得 (1)。

最后按[小接线](../smoothing/pin.md)取 $C_0$ 足够大，使 $\tau_1(2s,R)\le1/2$。由[谐波比值](../../os/terminal.md#两个方向的比较)，$\tau_j\le\tau_1^j$。星角的边缘为均匀角，其后验对均匀角的相对熵至多为二次散度。由 Parseval 及 (1) 对所有非零频率求和即得 (2)。

## 对硬端亏损扰动的后果

在[小硬端指数亏损的扰动](../witten/bias.md)中取 $j=1$，$\lambda_1<\Delta$，$R=B_n s$，扰动归一因子 $A_n=\tau_1(s,R)=B_n^{-\lambda_1+o(1)}$。任取固定 $T>0$，改在 $Q_{\lfloor Ts\rfloor}$ 内用剂量上限 $t_n/\chi_s$。只要
$$
           t_n\le B_n^\eta,\qquad
                 \eta<(\Delta-\lambda_1)
                           \frac{3-2\Delta}{3-\Delta},
$$
就有
$$
       \left\| E_P[z_*\mid Y]/A_n\right\|_2
                    \le B_n^{-c},\qquad c>0 .                      \tag{7}
$$
确实由该文[两侧纪录 (8)](../witten/bias.md#用两侧纪录确定一列)有 $\tau_1(2\lfloor Ts\rfloor,R)\le C_T A_n$。正规变化给 $a_R/a_{\lfloor Ts\rfloor}\le C_{\epsilon,T} B_n^{-\Delta+\epsilon}$，固定倍半径的精度单位可比。取 $\nu$ 足够接近 $\Delta$，代 (1) 即可。

由此归一扰动在报告上的整个有号边缘的变差质量也至多 $B_n^{-c}$，包括随格距任意选择的读数、删减及标准高斯线性降级。该扰动在一张真壁上仍有固定响应。本页没有排除它的存在，也没有把 $B_n$ 换成任意指定的小盒半径函数。
