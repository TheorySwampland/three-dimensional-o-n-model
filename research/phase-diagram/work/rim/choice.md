# 在环带每一侧分别事后选择隐藏的符号方向

研究推导，待复核。三维最近邻 XY，$\beta=\beta_\chi$。接[固定方向的熵迭代](../centerstep/quantile.md)及[中间空带的转角](../interface/gap.md#任一空带)。改用整张实际自旋表上的**最小**冻结接线。只在零场自由图作检验。选择方向时允许看完全部真实自旋，包括将来要隐藏的号。

## 两道分开的读数

取 $m\ge 2$，$R\ge C m$，$b=\lfloor R/(100m)\rfloor$。在 $Q_{2R}\setminus Q_R$ 排 $m$ 道径向厚 $40b$ 的互离方环 $P$，$Q_t=[-t,t]^3$，每环以中层为 $S$。只取整半径，差一格的调整均可。记 $U$ 为中间厚 $30b$ 的子环。用 $B_1,B_2$ 表在中层两侧各距 $4b$ 至 $8b$ 的子环。以 $\rho$ 表 $P$ 的零场自由律，$\pi$ 为全格自由参考态。

对 $\phi\in[0,\pi]$，写 $X^\phi=X\cos\phi+Y\sin\phi$，$Y^\phi=-X\sin\phi+Y\cos\phi$。给 $B_i$ 的全部自旋 $s$，将其诱导图按耦合 $\beta|X_x^\phi X_y^\phi|$ 作无场 Ising，在两沿分别接成一根，令 $j_i(\phi)$ 为两根关联的反双曲正切。用 $\nu$ 表任一预先给定的方向概率，令
$$
  L_i=-\log\int e^{-4j_i(\phi)}\,d\nu(\phi),
             \qquad L=L_1+L_2 .
$$
则对每个 $S$ 上非负测试 $f$，
$$
          \boxed{\qquad
                  E_\rho[f e^{-L}]\le e^{C m^2} E_\pi f .
                     \qquad}                                       \tag{1}
$$
还可分别用两份不同的 $\nu$。取均匀角时有
$$
       4\min_\phi j_i(\phi)\le L_i\le
                      4\min_\phi j_i(\phi)+C\log(2R).              \tag{2}
$$
后者只用 $j_i$ 是两份对数配分差的一半，任一普通键强变动时的 Lipschitz 常数至多一，故作为角函数的常数至多 $C R^3$。在极小处取长 $c R^{-3}$ 的邻区即可。若使用有限表，可把第二项改为该表点数的对数，极小也只在表上取。

先给出两道测量 $T=(Y^\phi_{B_1},Y^\psi_{B_2})$，$\phi,\psi$ 均固定。$\rho,\pi$ 在 $T$ 上的密度比对数绝对值至多 $C m^2$。事实上可以把全部外侧自旋作共同转动，在穿过 $S$ 的未测量空隙里支付角代价，见[空带转角 (2)](../interface/gap.md#任一空带)。空隙的两端曲率可按 $O(m^2)$ 片加总，用[全尺度柱曲率](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)。转过后两道只读同一轴，用[单轴双向比较](../../../ising-to-o-n/work/xy-cft/risk/wiring.md)于 $U$ 两侧缓冲，仍只付相同阶分片数。全格图可先用大自由盒。

给定 $T$ 后，在 $B_1$ 用隐藏的 $X^\phi$ 号，在 $B_2$ 用 $X^\psi$ 号。各自的边作用是定义 $j_i$ 的符号图，端外作用可以看作接到两沿的正核。任一侧外部自旋切换时，传到中间区域的未归一权比的对数振幅至多为该侧 $4j_i$，由[两端交比](../../../ising-to-o-n/work/xy-cft/channel/sign.md#从单色两端到接线关联)。可以先固定别侧外表，再加总，正核接长不增加交比。归一及两种外表的任意混合后，故有
$$
             E_\rho[f\mid T]\le
                    e^{4j_1(\phi)+4j_2(\psi)} E_\pi[f\mid T].
$$
中间区域不作测量，两个隐轴无须匹配。$j_1(\phi),j_2(\psi)$ 已是 $T$ 的函数，乘回负指数并用 $T$ 的密度比较，再独立积分 $\phi,\psi$，即得 (1)。此步没有对看到真实角后所选方向的条件律作 Ising 假设。

## 任意 Gibbs 态

记 $d(R)=D(\eta_{Q_R}\Vert\pi_{Q_R})$，$\eta$ 任意 Gibbs 态。则
$$
            d(R)\le D(\eta_U\Vert\rho_U)+C m^2+ E_\eta L .          \tag{3}
$$
用 $f=d\eta_S/d\pi_S$。由 DLR，$E_\eta\log f\ge d(R)$。对 $\log f-L$ 用 (1) 和熵变分即可。令
$$
   J_P=\min_{\phi} j_1(\phi)+\min_{\psi} j_2(\psi),\qquad
   M_{R,m}(s)=\max_{P}\log E_{\rho_P} e^{s J_P},
$$
$\rho_P$ 为本环的自由图。对 $0<s\le1$ 有
$$
 \boxed{\quad
    d(R)\le \frac{C}{ms}d(2R)
                +\frac{C}{s}\big(m^2+M_{R,m}(s)\big)
                +C\log(2R).
     \quad}                                                        \tag{4}
$$
确实用 (2) 将 (3) 的最后一项换为 $4 E_\eta J_P+C\log(2R)$，再以参数 $s$ 对 $\rho_P$ 作熵变分。最后用[互离环带 (5)](../centerstep/quantile.md#固定小盒尺度累加全部层)的
$\sum_P D(\eta_U\Vert\rho_U)\le d(2R)+C m^3$，除以 $m$ 即证。

因此取任意 $0<s\le1$ 和充分大的**固定** $m\ge C_0/s$ 后，若
$$
                     M_{R,m}(s)=o\big((\log R)^{5/2}\big),
$$
则所有临界 Gibbs 态相同。事实上有非参考态时，取非参考纯态。由[内窗预测的代价](orbit.md#接线不可能整体移到无穷)，$d(R)\ge c_\eta(\log R)^{5/2}$。另一方面 $d(R)\le C R^2$ 由外邻有限能量。故存在任意大的 $R$ 有 $d(2R)\le 8d(R)$。在此列上由 (4) 得
$$
                M_{R,m}(s)\ge c s\,d(R)-C m^2-C s\log(2R).
                                                                    \tag{5}
$$
取 $C_0$ 足够大使首项吸收即可，得到矛盾。

同一必要条件容许 $m$ 随 $R$ 增长。具体取上述良好尺度，$m=\lfloor c_0 d(R)^{1/3}\rfloor$，$s=C_0/m$，$c_0$ 固定充分小，(5) 右边至少为 $c_1 s d(R)$。故有一只自由环及某一侧 $B$，存在 $t\ge c_2 d(R)$ 使
$$
    \boxed{\qquad
     \rho_P\left\{\text{所有轴 }\phi\text{ 的 }j_B(\phi)>t\right\}
                               \ge e^{-C t/m}.
              \qquad}                                              \tag{6}
$$
否则对两侧都用 $e^{-4st}$ 作尾上界，按并集得到
$\rho_P(J_P>u)\le 2e^{-2su}$ 对 $u\ge 2c_2d(R)$ 成立。积分给 $E_{\rho_P}e^{sJ_P}\le e^{2c_2 s d(R)}+2$，取 $2c_2<c_1$ 矛盾。这里 $m\lesssim R^{2/3}$ 仍可排带。$B$ 的几何比例在 (6) 中随 $m$ 变化，(5) 固定 $m$ 版本则没有这一点。尚未排除全部方向同时出现大接线。
