# 任意局部函数的自适应报告看不见中面角得分

取[严格矩增益](moment.md)的原格柱与全部记号。仍假设 $\beta_\chi$ 处全格自由态有非零全格距磁极限。在标准柱曲率无界的反设下，$R$ 取任意趋于无穷的纪录，$T=\mathcal T_R\to\infty$。以下为研究推导，待复核。

## 试验与结论

读数中心 $D$ 可取真中面或中段。第 $k$ 步可以看前面全部输出和独立随机数，选择任意可测实函数 $f_{k,i}$，只读 $i$ 周围半径 $r$ 的盒 $B_i$，输出
$$
    Z_k=V(f_k)+\xi_k,\qquad
     V(f)=\frac1{Ma}\sum_{i\in D} f_i(s_{B_i}),
$$
$M=|D|$，$a=a_R$，$\xi_k$ 为新的独立标准高斯。策略的随机数与所有输出合称为 $\mathcal Z$。给出同一步的一整张向量时，按各个坐标依次读出即可。用下列逐历史费用，
$$
      |f_{k,i}|\le w_{k,i},\qquad
      \lambda_k=M^{-1}\sum_i w_{k,i}^2,\qquad
      \sum_k\lambda_k\le L.                                       \tag{1}
$$
允许任意有限维数、步数与停时。与[单点取样模拟](dense.md)相比，这里允许任意局部联合函数，要求有上确界控制。

记 $P_\alpha$ 为两固定端同时转角 $\alpha$ 的真实律。给定任意 $A<\infty$，有 $\gamma,\kappa>0$ 及 $c_0>0$，使得
$$
   L\le T^\gamma,\quad r\le c_0\sqrt{\log T}
       \quad\Longrightarrow\quad
   \boxed{\qquad
      \sup_{|\alpha|\le A/\sqrt T}
          D(P_0^{\mathcal Z}\Vert P_\alpha^{\mathcal Z})
                            \le C_A T^{-\kappa}.
   \qquad}                                                         \tag{2}
$$
第一步前不能另给依赖真实自旋的资料。若 (1) 中总预算只按 $P_0$ 平均控制在 $T^{\gamma/2}$ 以内，停在第一次即将花过 $T^\gamma$ 前，仍有总变差的幂次结论。事实上两种律中原试验与停下的试验各只在越界事件上有别，此事件在停下的试验里可测。

若全部盒读数只用真中面 $J$ 上的角，记 $H=T^{-1/2}\mathbb E[F\mid J]$ 为[归一化中面角得分](angle.md)。则
$$
                \mathbb E|\mathbb E[H\mid\mathcal Z]|^2
                               \le C T^{-\kappa'}                   \tag{3}
$$
并且给定 $\mathcal Z$ 后[整条局部似然平方根](orbit.md)的路径律仍依概率弱收敛到 $h\mapsto e^{hZ-h^2}$，$Z$ 标准正态。这里 $\kappa'>0$ 可取较小。对只用中面的策略，证明中仍允许在真实三维柱上作辅助条件期望。

## 真实历史的总信息

写 $S$ 为零角原图。令 $\mathcal F_k$ 为截至第 $k$ 步的报告，含独立策略随机数。对有限步 $n$ 令
$$
    D_k=D(P_{S\mid\mathcal F_k}\Vert P_S),\qquad I=\mathbb E D_n.
$$
各步高斯密度严格正，有限步及有限预算下信息有限。$D_k$ 为非负次鞅。对每个 $0<\nu\le1$ 有
$$
      \sum_k\mathbb E \lambda_k D_{k-1}^\nu\le L I^\nu ,             \tag{4}
$$
因为 $\lambda_k$ 在上一步可测，$\nu=1$ 直接用次鞅与总预算，其余用 Hölder。

以下 $C_r\le\exp(C(1+r)^2)$ 可增大固定次。置 $\nu=1-2\eta<1$，$\eta$ 取自[局部读数式 (1)](moment.md)。对确定函数表 $f$ 和任意 $Q\ll P_S$，
$$
       \mathbb E_Q|V(f)-\mathbb E_{P_S}V(f)|^2
              \le C_r\lambda\big(T^{1-\delta}
                                +D(Q\Vert P_S)^\nu\big).           \tag{5}
$$
确实 (1) 的矩上界给出将绝对值除以 $C_r\sqrt\lambda$、减 $T^\theta$、取正部再升至 $2/\nu$ 次后的统一指数矩。应用熵不等式再用凹性，常数项收入 $T^{1-\delta}$。对各个局部函数的共同角平均恒为零的表，无须减原均值。

每步用方差一、均值 $\mathbb E_{P_S}V(f_k)$ 的高斯作参考，这里均值对已定函数另取一份独立原图。沿真实历史以 (5) 估计本步条件信息，对 $k$ 求和并用 (4)，
$$
      I\le C_r L (T^{1-\delta}+ I^\nu),\qquad
      I\le C_r \left(L T^{1-\delta}+L^{1/(1-\nu)}\right).             \tag{6}
$$
这一步不含输出坐标数。

## 局部余项只用分色后的条件信息

将各中心分色，使同一色 $C$ 内的盒两两距离至少四。取
$$
          E=S_{\left(\bigcup_{i\in C} B_i\right)^c},\qquad
          U_i=S_{B_i},\qquad U=(U_i)_{i\in C}.
$$
给定 $E$ 后各 $U_i$ 独立。于是
$$
 \begin{aligned}
        I(U;\mathcal Z\mid E)
          &\le \sum_{i\in C} I(U_i;\mathcal Z\mid E,U_{C\setminus i})\\
          &\le \frac{C_r L}{M a^2}.                                \tag{7}
 \end{aligned}
$$
第一步按序使用链式法则，再把余下各个盒送入报告，由条件独立即得。第二步给出 $B_i$ 外的一切角后，在第 $k$ 步用删掉所有与 $B_i$ 相交的读数项的高斯均值作参考。剩余均值此时已知。差平方至多
$$
       \frac{C_r}{M^2 a^2}
           \sum_{j:B_j\cap B_i\ne\varnothing}w_{k,j}^2 .
$$
每个 $j$ 被计入至多 $C_r$ 次，按真实历史求和即得 (7)。

给一确定的 $f$，设 $\bar f_i$ 为其在 $B_i$ 内按真实局部 Gibbs 条件律积分后的函数，只读紧邻的外点。记 $R_\alpha S$ 为共同旋转，令
$$
           e_{i,\alpha}(S)=
              (f_i-\bar f_i)(R_\alpha S).
$$
因盒内无外场，给定 $E$ 后这些量独立中心化，绝对值至多 $2w_i$。故对一色的和，条件 Hoeffding 界给出尺度平方 $C\lambda/(M a^2)$。和 (5) 一样用熵不等式，但此时参考是给定 $E$ 后的条件律。取 $Q=P_{U\mid E,\mathcal F_{k-1}}$，相应条件熵在含 $E$ 的历史下为非负次鞅。用 (4) 的 $\nu=1$ 证明及 (7) 得到，对任意固定 $\alpha$，
$$
   \sum_k\mathbb E\left|
          \frac1{M a}\sum_i e_{k,i,\alpha}(S)\right|^2
       \le \frac{C_r L}{M a^2}\left(1+\frac{C_r L}{M a^2}\right).     \tag{8}
$$
合并各色的 Cauchy 费用计入 $C_r$。这里 $f_{k,i}$ 仍按真实零角历史选择。用全信息 (6) 代替 (7) 会在二维面上留下未受控的幂次。

## 共同角的熵

在两次试验中使用同一先验 $S$，第二次把输入改为 $R_\alpha S$。保留 $S$ 作上界，沿第一次试验的历史求条件高斯相对熵，只须控制各步均值差平方之和。两侧的局部余项用 (8)。其余的
$$
          \bar f_{k,i}(S)-\bar f_{k,i}(R_\alpha S)
$$
只读半径 $r+1$ 的邻域，共同角平均恒为零，模至多 $C(1+r)^2|\alpha|w_{k,i}$。最后一条只要对穿盒边的 Gibbs 权及归一分母微分，不对原有界函数求导。在 (5) 的未中心化形式使用这些差，再用 (4)，得到
$$
  D(P_0^{\mathcal Z}\Vert P_\alpha^{\mathcal Z})
   \le C_r L\left[
        \alpha^2(T^{1-\delta}+I^\nu)
          +\frac1{M a^2}\left(1+\frac{L}{M a^2}\right)\right].       \tag{9}
$$
因 $M a^2=R^{d-q+o(1)}$，$T\le C R$，先令 $L=1$ 且 $r$ 固定，(6) 与 (9) 给严格负幂。再取固定充分小的 $\gamma,c_0>0$ 仍为负幂，得 (2)。步数无界可截断后用相对熵的单调极限。

若读数只在中面，(2) 经 Pinsker 后用[真实得分差商](table.md#中面得分本身)即得 (3)，因为任意这样的自适应输出仍是中面到报告的一个与共同端角无关的核。整条路径的结论同[正态路径的条件独立](orbit.md#三高斯报告不能检出这一模式)。

目前结论给出排除无界曲率的一种反向检验。若某种满足上述费用的联合局部读数能保留非零归一化角响应，就得到矛盾。尚未从低能量的[真实中面预测](amplitude.md)取得这种表示。
