# 硬端一致指数与真磁主幂的二阶子式

**条件原格推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设[非零全格距极限 W](../normalization.md)与[标准柱曲率上界 H](../../os/vector/twist.md)。用[内外硬端](../smoothing/ladder.md)的 $W_j(s,R),\lambda_j$ 和[同号磁窗](../multiplication/lower.md)的 $A_j,B_j,p_j$。前者在全体原格半径取最优一致幂，后者先取磁场伸缩极限。已有 $\lambda_j\le p_j$。

对任意 $j\ge1$，有
$$
 \boxed{\qquad
       \lambda_j<p_j
              \quad\Longrightarrow\quad
        \lambda_2+\lambda_{2j}\le 2(\lambda_j+p_j).
         \qquad}                                                    \tag{1}
$$
原因是若有严格差距，一对硬端与一对可见磁窗在同一荷的转移中至少撑出两个方向。最大与次大奇异值之积由[逐荷外幂 (2)](wall.md#两个删边权)控制。只用硬端本身不要求新正场前提。

## 普通内窗与任意真外端

令 $U_s$ 为 $Q_s$ 内复自旋的均匀平均，$a_s^2=G(s e_1)$，$F_s=U_s^j/a_s^j$，复共轭施于读数。对足够大的固定 $b$，
$$
      \limsup_{s\to\infty}
         E|E[F_s\mid S_{\lfloor bs\rfloor}]|
                            \le C b^{-p_j},\qquad S_l=\partial Q_l .
                                                                    \tag{2}
$$
确实内核不变，由[固定比例删边](../channel/spacing.md#只按二幂求和一次)，左端只须在四倍大的自由图上估计。按[单镜到壳 (11)](../screen/crossbox.md#任意幂的传递)，取幂 $\alpha>p_j$。起始半径 $2s$ 的预测在相应自由图中一阶有界，因磁窗的固定矩可由全格的复 Wick 上盖。所用全格镜距 $h$ 处反射范数恰是 $A_j(h,s)$。它随 $h$ 不增。将 $4s\le h\le\lfloor bs\rfloor$ 分二进段，每段左端先送 $s\to\infty$，由[同号主幂 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)有 $C(h/s)^{-p_j}$，有界小倍率直接用 Wick。固定 $b$ 只含有限段，故取最大后仍为 $C b^{-p_j}$。这不要求任意原格外部有磁分隔。

## 四个读数

固定大整数 $B$。由[逐层串联 (3)](../wire.md#两张角表的共同转角)，
$$
               \limsup_{s\to\infty} W_j(s,Bs)\ge B^{-\lambda_j}.
                                                                    \tag{3}
$$
若严格小于，选择 $\eta>\lambda_j$ 使所有充分大的 $s$ 都有 $W_j(s,Bs)\le B^{-\eta}$，按此倍率串联并放大常数处理有限的起始半径和末段余数，即违反一致指数的定义。

取 $0<\theta<1$，$R=Bs,\ h=\lfloor B^{1-\theta}s\rfloor$。使用下列读数。

* $I$ 为 $Q_s$ 全钉同一角的密度比在 $S_{2s}$ 上的第 $j$ 荷，$J$ 为 $S_R$ 全钉同一角的密度比在 $S_{\lfloor R/2\rfloor}$ 上的第 $j$ 荷。均取[硬端密度 (3)](../transmission/radius.md#一份有界的端角密度)所用的函数，故上确界一致有界，且 $E[I\bar J]\ge W_j(s,R)$。
* 内磁窗 $F=F_s$。外磁窗 $G$ 为中心 $2h e_1$、半径 $\lfloor\eta h\rfloor$ 的复磁平均的 $j$ 次幂除以 $a_h^j$，$\eta>0$ 用[中介窗](../multiplication/lower.md)的固定取值。于是 $E[F\bar G]=B_j(s,h)$。

所有读数同时使用一份全格零场律。考察
$$
                 D= E[I\bar J] E[F\bar G]
                           -E[I\bar G] E[F\bar J] .
$$
按 (3) 取 $s$ 的子列，主积下极限至少为 $c B^{-\lambda_j-(1-\theta)p_j}$。另一方面，按 (2)，$|E[F\bar J]|$ 的上极限至多 $C B^{-p_j}$。给定 $S_h$，由[轨道模界](../wire.md#两张角表的共同转角)及 $\|I\|_\infty\le C$，
$$
                     |E[I\bar G]|\le C W_j(2s,h) E|G|
                             \le C_\epsilon B^{-(1-\theta)(\lambda_j-\epsilon)} .
$$
当 $\lambda_j<p_j$，取 $\epsilon>0$ 使 $(1-\theta)\epsilon<\theta(p_j-\lambda_j)$。于是所有充分大的 $B$ 上，
$$
          \limsup_{s\to\infty}|D|\ge c' B^{-\lambda_j-(1-\theta)p_j}.
                                                                    \tag{4}
$$
将外磁窗移到外硬壁以内一个小幂次，是保证混项有严格余量的步骤。

## 窗在加权空间中的费用

取 $r=4s$。先将 $I,F$ 预测到 $S_r$，$J,G$ 预测到 $S_h$，给定两张壁后这些预测的两侧乘积保留上列全部配对。内预测各有一致的 $H_r$ 范数，外预测各有一致的 $H_h^*$ 范数。对 $I,J$ 只用上确界。对 $F$，由[删边权 (1)](wall.md#两个删边权)与条件 Jensen，
$$
        \|E[F\mid S_r]\|_{H_r}^2
                    \le C E[u_r|F|^2]\le C_j .
$$
最后取等价的删去 $4r$ 穿界边后的磁窗矩上界，因给定 $S_r$ 的内核不变。对 $G$ 用 $v_h$ 和外核同理。两处均只需原图绝对值窗的复 Wick。预测的荷保持 $j$。

于是 (2) 的[外幂上界](wall.md#两个删边权)给
$$
       |D|\le C\sqrt{W_2(r,h)W_{2j}(r,h)}
           \le C_\delta B^{-(1-\theta)(\lambda_2/2+\lambda_{2j}/2-\delta)}
$$
对任意固定 $\delta>0$ 成立。与 (4) 比较，送 $B\to\infty$，再送 $\delta,\theta\downarrow0$，得 (1)。

## 同图弱根

另记不依赖磁极限的一种直接用法。图可在环内删弱，令 $x$ 在 $S_r$ 内部。以 $M_l$ 表将 $S_l$ 全钉到正方向所得的根磁化，根自身可带读出振幅。取硬外壁 $S_R$，$R\ge2h\gg r$，用其首荷 $J$，定义同上但在 $S_{\lfloor R/2\rfloor}$ 取条件密度。实际有
$$
       E[z_x\bar J]=M_R,\qquad
                \|E[z_x\mid S_r]\|_{H_r}\le C M_r ,
$$
因给定 $S_R$ 全同方向，真磁化即为该方向乘 $M_R$，而给定 $S_r$ 的任何角型时模不超过全齐。用本图的任意首荷内外读数 $F,G$，各自支在 $S_r$ 内侧、$S_h$ 外侧，要求两端预测范数至多一。则由 (2) 的外幂在 $j=1$ 时有
$$
 \boxed{\quad
   |M_R E[F\bar G]-E[z_x\bar G]E[F\bar J]|
                              \le C M_r\,\tau_2(S_r,S_h).
       \quad}                                                       \tag{5}
$$
允许把 $F,G$ 都换为任意有限正交组，在每端各自的加权预测空间正交。这时左侧可对两组指标取平方和再开方。事实上，固定根及 $J$ 后，余下矩阵等于将二阶外幂在两侧分别复合 $f\mapsto E[z_x\mid S_r]\wedge f$ 与 $g\mapsto E[J\mid S_h]\wedge g$ 的伴随。两映射范数分别至多 $C M_r$ 与 $C$。这保留了在同图重设终场时的弱根因子。若 $M_R/M_r$ 很小，(5) 本身还不能保证主项的相对误差小。对单一正磁窗，与[同图弱根 (6)–(7)](../aperture/charge.md#另放一圈终场)在一荷时有相近的费用。

(1) 在 $j=1$ 仅重得 $\lambda_2\le\lambda_1+\Delta$。它没有证明所有 $\lambda_j=p_j$，也没有推出固定剂量检验。
