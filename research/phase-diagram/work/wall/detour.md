# 半侧比较的线性截长与镜面远尾的大偏差

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta=\beta_\chi$。使用[单边镜面的半侧绕行](../../../ising-to-o-n/work/xy-cft/pulserow/detour.md)与[整面远尾](../../../ising-to-o-n/work/xy-cft/density/tail.md)。下面把前者在镜面长度 $L$ 的损失显式压到概率幂 $c/L$，并将双侧问题中未受控的条件重权换成对原律下一项远尾总变差的检验。该大偏差检验仍未证明。

## 半侧

用[双侧问题](../seam/rejoin.md#只在完整镜面上用二阶)及半侧绕行的记号。按 $1/n$ 缩放，$\Gamma=\{x=0\}$，$\rho$ 为关于它的反射，原律 $P$，在有界盒 $Q_C\cap\{|x|\le a\}$ 内作关于 $\rho$ 对称的删弱 $I$ 后记 $q=b_I P$。另一批删弱 $D$ 在 $Q_C\cap\{x\ge a+c\}$，各密度乘子相对于 $P$ 分别归一。$C,c>0$，$0\le a\le C$。取任意固定 $L\ge C+1$，$0\le F\le1$ 读取 $\{0\le x\le a,\ z\le L\}$ 内的真角，允许沿 $y$ 无界。则有仅依赖 $C,c$ 及模型界的 $B<\infty,\ \kappa>0$，使
$$
 \boxed{\qquad
  \limsup_n q(F b_D)
       \le B \left(\limsup_n q(F)\right)^{\kappa/L}.
 \qquad}                                                        \tag{1}
$$
可对 $F,I,D$ 逐列更换，$L$ 先固定。大 $L$ 的损失全来自最后一次法向靠近实际位置，前两段只需在归一的固定几何内作定量解析延拓。

写 $\Delta=\limsup_n q(F)$，固定 $0<d\le1$ 上盖 $\Delta$。移动 $\rho b_D$ 得 $b_v$，$v=(u,0,w)$，定义
$$
        N(v)=E_P[b_I F\,\rho F\, b_D\,b_v].
$$
沿用[两次镜面 Cauchy](../../../ising-to-o-n/work/xy-cft/pulserow/detour.md#镜面的两次-cauchy)，$q(F b_D)^2\le N(0)$。当移动组位于正侧且与 $I,D,\Gamma$ 都有固定正距，
$$
              \limsup_n \sup_v N(v)\le B_0 d^{1/2}.
$$
所有此处及以下的有界性常数可以取为与 $L$ 无关。具体在有空带的各段，静止组平方范数用 $F,\rho F\le1$，剩余改动组和各自镜像间可留至少一个模型固定距离。每处改动本身直径有共同上界，用[分离改动费用](../../../ising-to-o-n/work/xy-cft/twoleg/pillar.md#分离改动的费用)时逐块作比较，不以总间距作为各块直径。

取整数 $M$ 在 $100(L+C+1)$ 和 $101(L+C+1)$ 之间。按物理坐标，先固定 $w\in[M,2M]$ 由 $u\in[M,2M]$ 传到 $u\in[-2M,-M]$，再固定后一段的 $u$ 把 $w$ 传到零。第一段在 $z$ 法向、第二段在 $x$ 法向均有 $c_1 M$ 空带，故按[切向移动](../../../ising-to-o-n/work/xy-cft/pulserow/detour.md#隔开后的切向移动)，以 $u/M$ 或 $w/M$ 为参数在固定宽度的复条带有一致上界。每一段的起始区间和所传范围在除以 $M$ 后都固定。若一列解析函数在固定域上模至多 $K$，且在实子段上的模至多 $\varepsilon$，取稍小的有界域，去掉实子段内一段作裂缝。$\log|f/K|$ 的次调和性给出目标紧集上上界 $K(\varepsilon/K)^\theta$，其中 $\theta>0$ 只须取裂缝调和测度在该紧集上的正下界。对格点参数先取正常族收敛子列，任一实子段都能由格点逼近，故上述论证可逐段用于 $\limsup$，平行参数族的上确界也可用同样的取反例子列办法。两次合并得到
$$
       \limsup_n\sup_{M\le r\le 2M}
                   N(-r,0,0)\le B_1 d^{\theta_0},
                      \qquad\theta_0>0 .                         \tag{2}
$$

最后令 $f(r)=N(-r,0,0)$。这次用 $x$ 法向的正转移，取 $0<\lambda<c/4$ 固定。静止组在 $x\ge-a$，移动组最右端在 $x\le-a-c-r$。两组各自在实际支撑外取反射平面留固定余量，将其间转移写成正算子的复幂。在 $\Re r>-\lambda$ 上得到一致有界的全纯延拓，原格格点处值准确。取法向零谱贡献为零，取整误差留在两端向量中。其模上盖 $K$ 仍独立于 $M$。这一段不能直接把固定小步的解析延拓按长度 $M$ 迭代。

在 $\Re r>-\lambda$ 去掉线段 $[M,2M]$。从 $r=0$ 出发，该裂缝的调和测度至少为 $c_2/M$。确实写 $\zeta=(r+\lambda)/(M+\lambda)$，右半平面内的裂缝包含 $[1,3/2]$。在右半平面去掉此固定线段时，令 $u$ 为击中线段的调和测度。以半径 $1/2$ 的右半圆盘为域，$u$ 在其半圆弧上绝对辐角不超过 $\pi/4$ 的部分有正下界。在半圆弧取支在此段的非负非零连续边值，不超过 $u$，在竖直直径取零。奇反射到整圆盘后用 Poisson 公式，在正实轴零点右侧有严格正的一阶系数。故 $u(x)\ge c_3 x$ 对 $0<x<1/4$ 成立。扩大裂缝只使击中概率增加。取 $x=\lambda/(M+\lambda)$ 即得所需下界。

按前述次调和估计及 (2)，任一正常族子列的极限都满足
$$
             f(0)\le K\min(1,B_1d^{\theta_0}/K)^{c_2/M}.
$$
可以先在有界域截断，再扩大到半平面。由 $M\asymp L$ 和最先的 Cauchy，令 $d$ 下降至 $\Delta$ 即得 (1)。无界真表可如所引原证先按每个 $n$ 用柱函数逼近，格点参数在有用的各段均有限。也可在相同半侧几何下把 $q(F b_D)$ 除以 $q(b_D)$，因为该分母有统一正常数下界。

## 双侧

令 $A,B_-$ 是 $Q_C$ 内分别在正、负开半侧的真角，正侧的法向坐标不超过 $a$。测试 $0\le H\le 1$ 可联合读取这两份角和 $\Gamma\cap Q_C$。记 $\Gamma_L=\Gamma\cap Q_L$ 或 $\Gamma\cap\{z\le L\}$，置
$$
 \begin{aligned}
  T_L(\Gamma)&=\|q(B_-\in\cdot\mid\Gamma)
                     -q(B_-\in\cdot\mid\Gamma_L)\|_{\rm TV},\\
  K(A,\Gamma)&=\int H(A,b,\Gamma\cap Q_C)\,q(db\mid\Gamma),\\
  K_L(A,\Gamma_L)&=\int H(A,b,\Gamma\cap Q_C)\,q(db\mid\Gamma_L).
 \end{aligned}
$$
变差用测试绝对值至多一的约定。由镜面条件独立，
$$
          q(K)=q(H),\qquad q(K b_D)=q(H b_D),\qquad
                          |K-K_L|\le T_L .
$$
设 $q(H)\to0$，记 $p_L(u)=\limsup_n q(T_L>u)$。对任意固定 $0<u<1/4$ 有
$$
 \boxed{\qquad
  \limsup_n q(H b_D)
     \le C_4\bigl[u+p_L(u)^{1/2}+p_L(u)^{\kappa/L}\bigr].
 \qquad}                                                         \tag{3}
$$
取 $\kappa$ 更小以保证 $\kappa/L\le1/2$。事实上令 $F_L=\mathbf1_{\{K_L>2u\}}$，则
$$
         q(F_L)\le u^{-1} q(H)+q(T_L>u),\qquad
                   K\le 3u+F_L+\mathbf1_{\{T_L>u\}} .
$$
给第一条再用 (1)，第二条中最后一项只读镜面，故可按[镜面二阶 (2)](../seam/rejoin.md#只在完整镜面上用二阶)用 Cauchy 上盖。又 $q(b_D)$ 有固定上界，得到 (3)。这里保留了 $K_L$，但只在一个有固定正高度的水平集上使用半侧绕行，不需要直接控制给定正侧角后的后验远尾。

所以若有 $q(H)\to0$ 而 $\limsup_n q(H b_D)>0$，存在 $u_0>0$、$C_5<\infty$，使
$$
            \limsup_n q(T_L>u_0)\ge e^{-C_5 L}
                 \qquad\text{对每个固定 }L\ge C+1 .              \tag{4}
$$
对任意保留正下界的原格子列，同样成立，且对固定 $L$ 可改用下极限。因而对[双侧删弱问题](../seam/rejoin.md)，仅需对每个固定 $u>0$ 在无界的 $L$ 上得到 $-\log p_L(u)/L$ 无界。现有[整面远尾 (2)](../../../ising-to-o-n/work/xy-cft/density/tail.md#结论)只直接给负幂上界，不足以排除 (4)。结论使用坐标镜面，未把整面远尾的已证范围直接推广到面对角镜面。
