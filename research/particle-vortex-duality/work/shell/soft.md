# 一张平面上的弱磁窗与稀疏磁窗

**条件定理，研究推导待复核。** 三维最近邻零场 XY，取 $\beta_\chi$ 的全格自由态。由[首击公式](../../../ising-to-o-n/work/lee/phase/stop.md)、[一臂严格幂界](../../../ising-to-o-n/work/xy-cft/intersect/stiff.md#两个方向的转换)与[近反射衰减](../../../ising-to-o-n/work/continuity/prediction.md#结论)，可以把[一荷平面判据](second.md)的全接线改成一份实磁窗。另可只在独立稀疏抽出的部分格点上施加固定强度磁场。这一判据不需要自由流上界 $Y_R$。

## 检验

令 $W(r)$ 表半径 $r$ 立方盒全正外角的中心磁化。取任一已知满足 $W(r)\le C r^{-\kappa}$ 的 $0<\kappa<1$。例如[前引一臂界](../../../ising-to-o-n/work/xy-cft/intersect/stiff.md#两个方向的转换)中取 $\kappa=\eta/2$，只用磁二点的严格幂上界和裸梯度估计。

在半径 $s$ 上任意预定整数 $0\le w\le s$。令
$$
 \begin{gathered}
    D_{s,w}=\{x\in Q_s:\min_i |x_i|\le w\},\qquad
    h_s=\frac{s^{-\kappa}}{2w+1},\qquad M_s=\{x_3=8s\}.
 \end{gathered}
$$
$w=0$ 时只用三个坐标中面的并，$w=s$ 时取整盒。对支在 $Q_s$ 的非负表 $\lambda$，用一份磁窗 $V=\sum_x\lambda_x\exp(\mathrm i\theta_x)$ 定义
$$
  F_\lambda=
     \frac{\int e^{\mathrm i\phi}
         e^{\operatorname{Re}(e^{-\mathrm i\phi} V)}\,d\phi/(2\pi)}
          {\mathbb E\,\mathrm I_0(|V|)}
      =\frac{V}{|V|}\frac{\mathrm I_1(|V|)}{\mathbb E\,\mathrm I_0(|V|)},
       \qquad
  \mathcal B_s(F)=\big\|\mathbb E[F\mid s|_{M_s}]\big\|_2^2.                   \tag{1}
$$
$\mathrm I_j$ 是修正 Bessel 函数，$V=0$ 时取零。条件期望和二阶范数都在原全格自由律中计算。$\lambda$ 的两种取法如下。

* **弱窗。** 取 $\lambda=h_s\mathbf1_{D_{s,w}}$。
* **稀疏窗。** 按全部带符号的坐标置换在 $D_{s,w}$ 上分轨道。每个轨道独立以概率 $p_s=48e^2 h_s$ 抽取，以下只用 $p_s\le1$ 的大 $s$。入选点取 $\lambda_x=1/48$，其余取零。设计记作 $\omega$，相应函数记作 $F_\omega$。入选点的期望总数至多 $C s^{2-\kappa}$。

**结论。** 下面三项中的任一项都足够，$L<\infty$、$\rho>0$ 固定。

1. 弱窗有 $\mathcal B_s(F_\lambda)\le L$。
2. 稀疏窗以至少 $\rho$ 的概率有 $\mathcal B_s(F_\omega)\le L$。
3. 在设计空间有概率至少 $\rho$ 的事件 $\mathcal A$，满足 $\mathcal B_s(E_\omega[F_\omega\mid\mathcal A])\le L$。可取整个设计空间。

在满足检验的任一充分大 $s$ 上，对整数 $R\ge C(1+L)s$ 都有
$$
                    \boxed{\qquad
                    \mathcal T_R\le C \rho^{-2}(R/s)^4 .
                    \qquad}                                               \tag{2}
$$
第一项取 $\rho=1$。第二项由 Jensen 推出第三项。若 $\mathcal T_s$ 有上界，反过来 (1) 对上述两种表的每个设计都有一致上界。因而在全尺度上，三种检验各自等价于标准柱曲率有界，接[单键整壳二阶预测](edge.md)即可用。只检验一列尺度时，保留[固定步数平移](second.md#同一组尺度的保留)下的好尺度比例。尚未在实际模型证明这些检验。

## 两端移到弱场

在有限图上，非负纵场 $u,v$ 的相对角曲率写作
$$
                  T(u,v)=u^{\mathsf T} K_{u+v}v,\qquad
                  K_g(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_g .
$$
标准自由侧壁柱取内层 $z=-R,\ldots,R$，两固定端分别诱导 $z=-R,R$ 的正场 $u,v$，强度为 $\beta_\chi$。在以 $z=\lfloor R/2\rfloor$ 为中的连续 $2w+1$ 层放强度 $h_s$ 的场 $b$。下文 $R\ge 16s$。由增加第二端场的[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md)，
$$
        T(u,v)\le T(u,v+b)
                  =u^{\mathsf T}K_g v+u^{\mathsf T}K_g b,\qquad g=u+v+b.
$$
对带内某一层 $P$ 记 $b_P=b\mathbf1_P$。从 $u$ 向 $P$ 首击，在每条削弱历史和到达点 $x$ 上读[两种剩余响应](../../../ising-to-o-n/work/lee/phase/stop.md#首击公式)。起点和所有来边的权在两种读法中相同。到 $v$ 的响应至多为单独保留 $v$ 时的磁化，再把削弱去掉，得到
$$
                U_v(p,x)\le W(\lfloor R/4\rfloor)\le C R^{-\kappa}.
$$
这里先用横向核对非负场递减及 Ward，再用磁化的增边比较，$v$ 与 $x$ 之间有固定比例空隙。到 $b_P$ 的响应只取 $x$ 当场停止即至少 $c h_s$，因为首击点仍未削弱，度数和该处总场一致有界。于是
$$
          u^{\mathsf T}K_g v
               \le C R^{-\kappa}h_s^{-1}\,u^{\mathsf T}K_g b_P .
$$
对整带的 $2w+1$ 个可分隔层取平均，得到
$$
       T(u,v)\le\big(1+C(s/R)^\kappa\big)u^{\mathsf T}K_g b
              \le\big(1+C(s/R)^\kappa\big)T(u,b).                       \tag{3}
$$
最后只撤去 $v$。另一端在以 $-\lfloor R/2\rfloor$ 为中的相同宽度带放场 $b'$，从 $b$ 出发对 $u$ 作同一操作，即得 $\mathcal T_R\le C T(b',b)$。这是直接比较两端曲率。每一侧只用一次首击后的就地终止下界，无需任何非齐次正场下的自由面磁幂下界。

把每带按横向切成 $O((R/s)^2)$ 片，按[两端分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)对所有片对求和上界。对一对片补回全格，将各片扩到以对应带中层格点为心的 $D_{s,w}$，施相同的 $h_s$。这只增大该项角曲率。两片中心距至少 $R-1$。只须证明对任一这样的弱窗对，分别加一枚共同自由角作为各自场方向时，两个角的点积均值 $\tau$ 至多 $1-c\rho^2$。届时由[相对角比较 (4)](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)，曲率至多 $C/\rho^2$，即得 (2)。

## 只需稀疏激活

在任一有限铁磁 XY 图上，含两枚待测的普通角 $a,b$。令 $\tau(r)=\langle\cos(\theta_a-\theta_b)\rangle_r$，仅给至多 $48$ 条边同时加上耦合 $r$，其余非负耦合任意固定。记相应配分函数为 $Z(r)$。有
$$
                 Z(r)^2\tau'(r)=\sum_{n\ge0} c_n r^n,\qquad c_n\ge0 .      \tag{4}
$$
确实，微分是待测余弦与所加各余弦协方差之和。按[双角平方展开](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，在两份变量 $\phi+\psi,\phi-\psi$ 上展开联合指数，两个余弦差给出的积分是同一实积分的平方乘非负常数。将新增的 $r$ 项单独展开，其每个次数亦然。

令 $\lambda_*=1/48$。在 $0\le r\le\lambda_*$ 上有 $Z(0)\le Z(r)\le e Z(0)$。将 (4) 分别在 $[0,h_s]$ 和 $[0,\lambda_*]$ 积分，用非负系数得
$$
    \tau(h_s)-\tau(0)
       \le e^2(h_s/\lambda_*)\,\big[\tau(\lambda_*)-\tau(0)\big].
$$
在两个场方向都作真实自由角的图中，每条新增边连接本组的一个格点与该组自由角。逐轨道使用此式，已处理的各组取任一实现都适用。因此两个弱窗的 $\tau$ 不超过两个独立稀疏设计下 $\tau$ 的平均。这里平均的是分别归一化的点积均值，设计的概率没有乘上相应配分。

## 一荷平面预测

先固定两份设计。写 $F,G$ 为按 (1) 取的源函数，$F^{(0)},G^{(0)}$ 为把分子中的 $e^{\mathrm i\phi}$ 换成一的中性版本。新角积分给
$$
        \tau=\frac{\mathbb E[F\,\overline{\tau_y G}]}
                       {\mathbb E[F^{(0)}\,\tau_y G^{(0)}]}
                   \le \mathbb E[F\,\overline{\tau_y G}],
$$
其中 $\tau_y$ 是两中心间的平移。分母至少一，因为在加入两个独立自由角的图上两份增权满足 Ginibre。若两份设计都落在 $\mathcal A$，独立平均右边即以 $F_*=E_\omega[F_\omega\mid\mathcal A]$ 作两份端点。若不同时落在其中，直接用 $\tau\le1$。

$F_*$ 有一荷，且绕中心保持立方对称。用[单平面的两块比较 (2)](second.md#证明)得
$$
                   \mathbb E[F_*\,\overline{\tau_y F_*}]
                                \le C (s/R)\mathcal B_s(F_*)\le C s L/R .
$$
取 (2) 的前置常数充分大，条件平均至多 $1/2$。于是两个弱窗的 $\tau$ 至多 $1-\rho^2/2$。直接检验弱窗时用同式跳过稀疏步骤即可。

反向，给定 $M_s$ 的一荷预测模长至多为中性预测。中性预测是将一个共同自由角按 $\lambda$ 连接到 $Q_s$ 后，该整面边缘对原律的密度。其上确界在全对齐处取得。继续把 $Q_s$ 锁到这个角只会增大上界，由[自由角接线](../../../ising-to-o-n/work/xy-cft/stress/hole.md#自由角的接线)该上界至多 $\exp(C\mathcal T_s^2)$。这对每一设计分别成立。
