# 在传播距离与小角方差乘积有界时积分质量响应

**研究推导，待复核。** 在[整层旋度平方](bridge.md)中，一阶插入先在严格冻结端计算。现在让方差矩阵在实际有限盒中移动。所有估计保留到距离与改动量互为倒数的尺度。这一步用于[固定电荷的原单极质量](rate.md)。

## 所用的有限盒

取 $I\Subset(0,c_\chi)$。以下常数可依赖 $I$，必要时扩大为另一个无序紧段。$\Pi_j$ 为时间 $j$ 层，$H_j(a)$ 表参数 $a$ 的全格冻结磁二点层和。对整数 $r\ge1$ 令
$$
 \begin{gathered}
      \Lambda=Q_{Kr},\qquad Y=\Pi_r\cap Q_{4r},\qquad
       T=T_\Lambda,\qquad C=aI_{\rm edge}+sTT^\mathsf T ,\\
      H(a,s)=\sum_{y\in Y} z^{\rm V,\Lambda}_C(0-y).
 \end{gathered}
$$
$K$ 是充分大的固定整数，$T$ 取[盒内全部基本方圈](lower.md#结论)。$H$ 使用给定盒的自由图，$I_{\rm edge}$ 表边空间的单位矩阵。以下在 $a\in I$ 取值。存在 $d,\epsilon,b>0$，使所有充分大 $r$ 及 $0\le rs\le\epsilon$ 有
$$
             \boxed{\quad
            H(a,s)\ge H_r(a)\exp(drs-b^{-1}e^{-br}).
                     \quad}                                       \tag{1}
$$
虽然 $TT^\mathsf T$ 没有严格正的谱下界，(1) 仍给整层带荷传播一阶严格的长度增益。证明把量值比较与导数比较分开，只沿一条斜线积分。

## 只有冻结端用到温度上导数

以后未写模型下标的 $[q;F]$ 是 $\Lambda$ 上矩阵 $C$ 的整数高斯，按无荷配分归一。下标 $-$ 指同盒 $aI_{\rm edge}$。用 $+$ 指全格冻结参数 $a_+=a+12s$，用 $a$ 作下标指全格冻结参数 $a$。由[冻结矩阵的序](bracket.md#冻结矩阵的序)及自由角角色 Ginibre，
$$
                    z_-(q)\le z(q)\le z_+(q).                      \tag{2}
$$
$\|T\|^2\le12$ 可从全格 $TT^\mathsf T$ 的 Fourier 乘子读出。对各 $j\ge0$，[逐边温导之和](slope.md#先积分再取轴向率)给
$$
                 0\le\partial_a H_j(a)\le C_I(1+j) H_j(a)          \tag{3}
$$
在紧段上按绝对连续函数理解。确实 $H_n\in[e^{-M|n|},H_0 e^{-M|n|}]$，$M$ 有正下界，$H_0$ 有统一上界。于是 $j\le2r$ 时
$$
        H_j(a_+)\le e^{C_I(1+j)s}H_j(a).
$$
在 $Q_{5r}$ 内，任何固定数目的端点、至多二次的固定个单键流插入，$-$ 与全格 $a$ 的绝对误差均可取到 $e^{-B r}$。预先指定充分大的 $B$ 再选 $K$ 即可，由[正外权下的局部整数窗](threshold.md#正外权与完整整数窗)及冻结高斯支配。下文取 $B>10+10\sup_I M$，并可在所需稍大紧段上同取。

对 $Y$ 以外的全格层尾有
$$
       \sum_{y\in\Pi_r\setminus Y}G_a(y)
            \le C(1+r)^2 e^{-4M(a)r}.
$$
故
$$
    (1-C e^{-br})H_r(a)\le H(a,0)\le H(a,s)
                        \le e^{C_I(1+r)s}H_r(a).                   \tag{4}
$$

## 一次流配对在小方差下稳定

取 $x\in Q_{4r}$，$z$ 遍历同一时间面上任意一组 $Q_{4r}$ 内的点，记 $j=|z_2-x_2|\in[r/4,r]$。设 $e$ 是接触 $x$ 的一根键。可以对 $q_z=x-z$ 或反号使用下式，
$$
 \begin{aligned}
   &\sum_z |z(q_z)-z_a(q_z)|
                  \le C(rs+e^{-br})H_j(a),\\
   &\sum_z |[q_z;N_e]-[q_z;N_e]_a|
                  \le C(\sqrt{rs}+e^{-br})H_j(a),\\
   &\sum_z \big([q_z;N_e^2]+|[q_z;N_e]|\big)
                                      \le C H_j(a).
 \end{aligned}                                                     \tag{5}
$$
第一项用 (2)–(3) 及有限盒误差。为证第三项，先以 $C(e^{N_e/a_+}+e^{-N_e/a_+})$ 控制 $N_e^2$。用[实母函数序](bracket.md#冻结矩阵的序)把矩阵改成同盒 $a_+ I_{\rm edge}$，再把面整数平移一单位。得到
$$
    [q_z;N_e^2]\le C\big(z_+(q_z+\partial\mathbf1_e)
                             +z_+(q_z-\partial\mathbf1_e)\big).
$$
一个表移动端点，另一个表最多有两正两负腿。对全格 $+$ 用 Wick 及相邻层和可比，求和后为 $O(H_j(a))$。再用带荷质量和 Cauchy–Schwarz 控制一次流。

第二项用矩阵 $C$ 与 $aI_{\rm edge}$ 的[和差正核](bracket.md#由两份不同的键权比较)。三枚向量
$$
               (q_z,N_e),\qquad (q_z,1),\qquad(-q_z,1)
$$
中第一个与后两个之差的配对，恰为 $[q_z;N_e]-[q_z;N_e]_- $。后两者之差的范数平方是 $2(z(q_z)-z_-(q_z))$，第一枚的范数平方至多 $[q_z;N_e^2]$。对各 $z$ 用 Cauchy–Schwarz 及刚证的第一、三项即可。有限盒 $-$ 到全格 $a$ 的误差吸收进 $e^{-br}$。

## 横向平均而不预设温度导数界

对每个 $y\in Y$，在同一矩阵 $C$ 的两个副本上用[和差 Gram 空间](bridge.md#在两份荷表之间取-gram-配对)。对任一实表 $f$ 写
$$
   J^y(f)=(0-y,(f,\cdot)),\qquad
   D_y(f)=\|J^y(f)\|^2=[0-y;(f,N)^2]-z(0-y)[0;(f,N)^2].
$$
$D_y$ 同时表示相应半正定矩阵。对 $r/3\le t\le2r/3$，$u\in\Pi_t$，取
$$
   J_u^y=J^y(b_u),\qquad P_u^y=(2u-0-y,1)
           \quad\text{在 } |u_\perp|_\infty\le2r,
$$
其中 $b_u$ 是穿过 $u$ 的前后两根向上键之和。在横向更远处令 $P_u^y=0$，$J_u^y$ 仍按原式取到半径 $3r$，再以零延拓。对 $u,y$ 的二维数组取直和范数及内积，记成 $J,P$。置 $H_t^*=H_t(a)H_{r-t}(a)$。有
$$
          (J,P)\ge a_1 H_t^*,\qquad \|P\|^2\le C H_t^*,
       \qquad \|\mathcal B_L P\|^2\le C L^{-2} H_t^* .             \tag{6}
$$
$\mathcal B_L$ 是 $u$ 在本层上以半径 $L$ 正方形作的对称平均。

第一式中每个分量为
$$
   [u-y;(b_u,N)] z(0-u)+[0-u;(b_u,N)]z(u-y).
$$
先固定 $u$ 对 $y$ 用 (5)，再对 $u$ 用 (5)，把它换成全格冻结 $a$ 只付 $C(\sqrt{rs}+e^{-br})H_t^*$。例如第二项先按 $y$ 把质量和换为冻结值，借一次流绝对和控制误差，然后对 $[0-u;(b_u,N)]$ 作第二行替换。冻结时去掉两面位置截断只付 $C e^{-br} H_t^*$，因为单边读数绝对值由上述移位及 Cauchy–Schwarz 至多是 $C$ 倍的两端二点。若 $|u_\perp|_\infty>2r$ 或 $|y_\perp|_\infty>4r$，则 $|u_\perp|_\infty$ 与 $|(y-u)_\perp|_\infty$ 至少一个超过 $2r$。现在[冻结过点流 (2)](bridge.md#正向过点流的一次插入)的两层求和给 $a_2 M(a)H_t^*$，故 $rs\le\epsilon$ 足够小成立。

对另两式，在 $P$ 的支持上有
$$
   (P_u^y,P_w^y)=z(u+w-0-y)z(u-w)
    \le \big(G_{a_+}(u)G_{a_+}(w-y)
           +G_{a_+}(w)G_{a_+}(u-y)\big)G_{a_+}(u-w).
$$
仅使用 (2) 后的全格冻结 Wick。取 $w=u$ 再对 $u,y$ 求和得第二式。固定横向差 $w-u$ 先求和，得到 $C H_t^* G_{a_+}(u-w)$。最后按平均核的自卷积求和，每个系数至多 $C/L^2$，而整层磁和有统一上界，得第三式。

重要的是尚未给 $\|J\|^2$ 任何冻结式上界。记
$$
 \begin{aligned}
   R_t&=\sum_{y\in Y,\ u\in\Pi_t,\ |u_\perp|_\infty\le3r}\|J_u^y\|^2,\\
   E_t&=\sum_{y\in Y,\ u\in\Pi_t,\ |u_\perp|_\infty\le3r-1}
              \sum_{i=0,1}\|J^y_{u+e_i}-J^y_u\|^2 .
 \end{aligned}
$$
取 $1\le L\le r/4$。在 $(J,P)$ 中减去 $\mathcal B_L J$，差项只读 $P$ 支撑及其 $L$ 邻域。沿两个横坐标逐步作差，用 $\ell^2$ 三角不等式，差项至多 $C L \sqrt{E_t H_t^*}$。另一项 $(J,\mathcal B_L P)$ 至多 $C L^{-1}\sqrt{R_t H_t^*}$。因此
$$
              E_t+C L^{-4}R_t\ge a_3 L^{-2} H_t^*.                \tag{7}
$$

## 将横向误差并入第二个参数

令 $\mathcal D=\sum_{y\in Y}D_y$。把每份 $J^y(\mathbf1_e)$ 作边向量场，在时间 $[r/3,2r/3]$ 及其相邻两层、横向半径 $3r+2$ 取截断一，在时间 $[r/4,3r/4]$ 或横向半径 $4r$ 外取零，各步差 $O(1/r)$。按[中间段的离散散度与旋度](bridge.md#全长求和与中间截断)，
$$
    \sum_t E_t\le C\operatorname{tr}(TT^\mathsf T\mathcal D)
                   + C r^{-2}\operatorname{tr}\mathcal D,
       \qquad \sum_t R_t\le C\operatorname{tr}\mathcal D.
$$
这里 $t$ 只取 (7) 中的中间段。原散度只在 $0,y$，均在截断外。由于截断远离盒壁，全部方圈都在 $T$ 中。对真实有限图配分求导，恰有
$$
  2\partial_s H=\operatorname{tr}(TT^\mathsf T C^{-1}\mathcal D C^{-1}),
    \qquad 2\partial_a H=\operatorname{tr}(C^{-1}\mathcal D C^{-1}).
$$
$C$ 与 $TT^\mathsf T$ 交换且有共同正上下界。由 (4) 和 $H_t^*\ge H_r(a)$，(7) 求和遂得
$$
     \partial_s H+C_1(L^{-4}+r^{-2})\partial_a H
               \ge a_4 L^{-2} r H.                               \tag{8}
$$

给定足够大的固定 $L$，$r\ge L^2$ 时取 $\nu=2C_1 L^{-4}$。因为 $\partial_a H\ge0$，沿 $\sigma\mapsto(a-\nu(s-\sigma),\sigma)$ 从零积到 $s$，得到
$$
     H(a,s)\ge e^{a_4 L^{-2}rs}H(a-\nu s,0)
      \ge e^{a_4 L^{-2}rs-C_2\nu r s}
                          (1-Ce^{-br})H_r(a).
$$
最后一步才用 (3) 的冻结上导数。先固定 $L$ 使 $C_2\nu\le a_4/(2L^2)$，而后取 $r$ 足够大，即得 (1)。整个论证没有对矩阵扰动后的图假设 Wick 界、亚临界解析性或整层谱原子的连续性。
