# 在已加外层时间势后仍能支付一次定向试验

**研究推导，待复核。** 采用[远层代价](cost.md)中的三维临界自由 XY、W、无纯接触子列，以及 $g_s,b_s,m_s=s^3 b_s$。本页给出一个可条件迭代的软时间试验。可以在极小的真实终点权下进行，不需要从当前图上再作一次真首达。

设 $D$ 为边长 $s$ 的半开格点胞。用 $e$ 表任一带符号格轴，令
$$
                       Y=D+3s e,\qquad k_b=s^{-3}\mathbf1_D(b).
$$
原图 $0\le J\le\beta_\chi$ 在包住 $D,Y$ 的充分大固定倍数盒内保留原临界值，$w$ 为外端。令 $p_0=1$，按[根闭迹削弱 (1)](../interior/damping.md)依次加非负时间势 $v_1,\ldots,v_n$，半径为 $p_1,\ldots,p_n$，要求
$$
       \operatorname{dist}_\infty(\operatorname{supp}v_j,D\cup Y)
           \ge L_j,\qquad L_j\ge100s,\qquad
                        \sum_z v_j(z)\le V_j/b_{L_j}.
$$
以 $H_j(D)=\sum_{b\in D}\mathbb E F^{p_j}_{wb}$ 表相应的未归一质量。再加一份 $t\,\mathbf1_Y/m_s$，所得半径记为 $p(t)$，总质量记为 $H(t)$。等价地
$$
            H(t)=\sum_{b\in D}\int
                  e^{-\sum_{j\le n}v_j\cdot T-t T_Y/m_s}
                                                   d\mu^J_{wb}.
$$

有固定 $c,C,t_0>0$，对充分大的 $s$ 及 $0<t\le t_0$，
$$
 \boxed{\qquad
       H(t)\le(1-c t) H_n(D)
                +C t \sum_{j\le n} V_j (s/L_j) H_{j-1}(D).
 \qquad}                                                           \tag{1}
$$
可以将每个 $s/L_j$ 换成 $g_{L_j}/g_s$。前一时刻的 $H_{j-1}(D)$ 中仍然取当前胞 $D$ 的真终点，外层试验时并不要求预知 $D$ 的位置。各组势在这里给定。若另有已读的外部记录，可逐记录选 $J,w$ 与全部这些试验。

## 当前图二点和两枚近腿

只在原图上先用[完整盒的普通腿比较](../interior/trial.md#一条相反方向的平均值不等式)及[在内盒保住一次标记](../interior/trial.md#在原图的自由内盒中保住一次标记)，得到
$$
       F^1_{y b}\ge c_1 g_s\quad(y\in Y,\ b\in D),\qquad
       \#Y_0\ge c_1 s^3,\quad
       Y_0=\{y\in Y: U_y^1(k,k)\ge c_1 b_s g_s\}.
                                                                    \tag{2}
$$
确实可在 $D$ 内取两个相隔固定比例的小盒，在 $Y$ 内另取一个，三处相隔固定比例而直径至多 $5s$，所引证明给出三点和下界。该证明只需[相对矩 (2)](../interiorbox/power.md)的二次情形，故可用这里的 $\rho<3$。也可直接在两枚近端的共同窗用[普通桥分格](../branch/erasure.md#时间矩的界)，在全格上用六面截断。由[近腿上界](../clock/dipole.md#格点输入)有 $U_y^1(k,k)\lesssim b_s g_s$，故能取到所说数目的好点。所有常数只用临界模型和区间比较。

现在对**任意**当前半径 $p$，写
$$
 \begin{gathered}
       h_b=F^p_{wb},\qquad M=\sum_{b\in D}h_b,\\
       A_y=\sum_{b\in D}h_b (F^1_{yb}-F^p_{yb})/g_s,\qquad
       B_y=(U_y^1(k,k)-U_y^p(k,k))/(b_s g_s).
 \end{gathered}
$$
若 $M>0,\ y\in Y_0,\ A_y\le c_1 M/2,\ B_y\le c_1/2$，则
$$
             \sum_{b\in D} U_y^p(w,b)\ge c_2 b_s M .                \tag{3}
$$
事实上 $\sum_{b\in D}F^p_{yb}h_b\ge c_1 M g_s/2$。由[窗口二访 (3)](../../switch/window.md)在图 $pJp$ 上使用权 $\mathbf1_D(b)p_b^2$，乘回 $w,y$ 的半径，
$$
       \left(\sum_{b\in D} F^p_{yb} h_b\right)^2
           \le4 h_y\sum_{b,z\in D} F^p_{yb} F^p_{bz}h_z
           \le C h_y g_s X_s M .
$$
其中 $F^p_{yb}\lesssim g_s$，列和用全格。故 $h_y\gtrsim M/s^3$。再由[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
          h_y U_y^p(k,k)\le 2 F^p_{yk} U_y^p(w,k)
                                  \lesssim g_s U_y^p(w,k).
$$
这就给 (3)。在其余点用零下界，故逐样本总有
$$
       \frac1{2m_s}\sum_{y\in Y,b\in D} U_y^p(w,b)
              \ge c_3 M-\frac C{s^3}\sum_{y\in Y}(A_y+M B_y).
                                                                    \tag{4}
$$
这里用的是按 $h_b$ 加权的探针下降，不是先以均匀计数选好点再要求同一个点的远端响应足够大。

## 给本轮自身留一小段时间

前 $n$ 轮对 (4) 中两个误差的贡献，逐项使用[外端保留的 (6)](cost.md#可以保留一枚任意弱外端)，至多为
$$
                   C\sum_{j\le n} V_j(g_{L_j}/g_s) H_{j-1}(D).
$$
(2)、(3) 型局部估计在包住 $D,Y$ 的同阶盒中使用，距离常数略缩即可。最后一段时间 $t$ 内的下降，先把 $h_b$、$M$ 放大到 $p_n$ 时刻，再给定 $p_n$。对任意起始半径 $p$ 有
$$
 \begin{aligned}
  \sum_{y\in Y}\int T_Y\,d\Pi^p_{by}
          &\lesssim s^3 g_s m_s\qquad (b\in D),\\
         \int T_Y^2\,d\Pi^p_{kk}&\lesssim g_s m_s^2 .
 \end{aligned}                                                      \tag{5}
$$
首式由单标记 $U_z^p(b,y)/2$，对 $z,y\in Y$ 求和。$z$ 到 $b$ 至少 $2s$，按 $|z-y|$ 分壳用近腿界和 $\sum_{l\le 5s}l^3 b_l\lesssim m_s$，同点项用普通二点。第二式由[分格时间矩](../branch/erasure.md#时间矩的界)得到。具体对 $k$ 用 $\sqrt{g_s}$ 归一，取足够大的奇数阶 $q$，使 $(3-\rho)q>3$，将各分离时间标记用带二荷余弦和实第一色两端的正矩上控，再按 Ginibre 恢复全格。$D,Y$ 可用中间面分开，全格反射和二荷行和给分离估计，其余求和即所引分格递推。低阶由 Hölder 及 $\Pi^p_{kk}(1)\lesssim g_s$。不要求任意当前图本身有反射正性。

因此按[平均时间衰减](../interior/damping.md#二点和一访)及 $1-e^{-t T_Y/m_s}\le t T_Y/m_s$，本轮的两项期望代价共至多为 $C t H_n(D)$。应用 (4) 于 $p(t)$，有
$$
        -H'(t)\ge c_3 H(t)-C t H_n(D)
                   -C\sum_{j\le n} V_j(g_{L_j}/g_s)H_{j-1}(D).
$$
左端仍由同一衰减式给出。用积分因子并取 $t_0$ 充分小，得到 (1)。
