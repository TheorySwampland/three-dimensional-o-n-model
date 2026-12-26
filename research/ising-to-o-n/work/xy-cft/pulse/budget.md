# 在全格补均匀场提高二荷响应的总量阈值

**原格推导，待复核。** 三维最近邻临界自由 XY 假设[非零全格距磁极限 W](../normalization.md)。取全格自由盒穷竭，正场时亦从该穷竷取极限。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$J=R/s\ge1000$，$s$ 充分大，$g_s=a_s^2,b_s^2$ 为零场全格一、二荷轴值，$H_s=(s^3 a_s)^{-1}$。沿用[内区响应](../surplus/window.md)中全正边界的 $W_R$、非负纵场 $h$ 的一、二荷磁化 $m_i(h),U_i(h)$，假定
$$
                  W_R\le C_0 a_s,\qquad
                  h_i\le C_0 H_s\quad(i\in Q_{10R}).
$$
其余位置场强任意，允许固定支撑上的硬场极限。给非负场 $0\le d\le h$，记
$$
  \mathcal A=\sum_x d_x m_x(h),\qquad
  \mathcal B=\sum_x d_x[m_x(h)+a_s],\qquad
  \mathcal D=\left(
       \operatorname{Av}_{i\in Q_R}
          \frac{|U_i(h)-U_i(h-d)|^2}{b_s^2}
             \right)^{1/2}.
$$

## 结论

任意固定 $\epsilon>0$，有
$$
       \boxed{\begin{aligned}
            \mathcal D&\le C_\epsilon J^\epsilon
                       (\mathcal B/J^3)^{1/10},\\
            \mathcal D&\le C_{\epsilon,C_1} J^\epsilon
                       (\mathcal A/J^3)^{1/16}
                &&(\operatorname{supp}d\subset Q_{C_1 R}).
       \end{aligned}}                                               \tag{1}
$$
第二式的支撑也可换为至多 $C_1J^3$ 座边长 $s$ 的立方体的并。特别只改动这些盒中的场时，若 $\mathcal A=O(J^{3-\delta})$、$J\to\infty$，任意 $\delta>0$ 均有 $\mathcal D\to0$。这里依赖[有限图的斜率判据](../surplus/local.md#任意一组场端与一组观测点)、[体窗远距比较](../surplus/distance.md)、[真路的二荷倾斜](tilt.md)及[齐次二荷行和](bound.md)。相比只用零场二点幂次的[内区响应](../surplus/window.md)，此处提高了可用总量的幂次，但要求全格图。没有处理一般的 $o(J^3)$。

## 补入的场

取 $0<u\le1$，$b=uH_s$，把 $b$ 作为全格齐次纵场。暂写 $v$ 为不超过 $h$ 的任一非负场。单独的齐次场有
$$
       M(b)\lesssim a_s u^{1/5},\qquad
       \sum_j \langle S_i S_j\rangle_b\lesssim s^3 b_s^2 u^{-1/2},
                       \qquad S_i=\sin2\theta_i .                  \tag{2}
$$
确实选 $t\gtrsim s$ 使 $H_t\asymp b$，由[状态方程](../surplus/selection.md)及正场单调性有 $M(b)\asymp a_t$。取充分小固定倍数的 $t$ 用[齐次行和 (1)](bound.md)，行和至多 $C t^3 b_t^2$。正规变化下，$a_t/a_s$ 与 $t^3 b_t^2/(s^3 b_s^2)$ 关于 $u$ 的幂次分别为 $\Delta/(3-\Delta)>1/5$ 和 $-(3-2D_2)/(3-\Delta)>-1/2$，均有严格余量。这里及下文使用 $1/2<\Delta,\ 2\Delta<D_2<3/2$，见[二荷端点](../endpoint/coincidence.md)。

柱内观测点有
$$
            0\le U_i(v+b)-U_i(v)
                             \lesssim b_s u^{1/5}\quad(i\in Q_R).   \tag{3}
$$
先在足够大自由盒工作。用 $B_i^w$ 表背景场 $w$ 下的[指定两条普通横腿](../arm/pairing.md#一枚访问点)。因 $U_i(w)=B_i^w(w,w)$，对于已指定的配偶可逐路撤场，故差至多
$$
                         2B_i^{v+b}(v+b,b).
$$
取距 $i$ 为小固定倍数 $s$ 的普通点 $z$ 使 $K_{v+b}(i,z)\gtrsim g_s$，见[留盒估计](local.md#同号两腿及实际场臂)。由[中间腿 (3)](../amplitude/face.md#通过一个中间端换位)，右边至多
$$
   \frac C{g_s}
       [a_s B_i^{b}(z,b)+M(b)B_i^{v+b}(z,v+b)].
$$
第二个 $B$ 由[内区场腿 (2)](local.md#局部磁矩的上盖)至多为 $C a_s b_s$。第一个在有限盒先以同图的 $C_b(2i-z)/4$ 上盖，再增边增场到齐次全格，得 $C M(b)b_s$，由[整层的真实场腿 (1)](../amplitude/planar.md#从一枚真实场腿消去二荷上界的对数)。代回得 (3)。

## 两条直配在纯齐次场中的上盖

对 $|i-j|_\infty\asymp r\ge s$，背景 $v+b$ 有
$$
   B_i^{v+b}(j,j)
      \ \lesssim\ b_s^2 E_r,\qquad
           E_r=\min\{1,u^{-1/2}(s/r)^3\}.                           \tag{4}
$$
这里及其后使用有限盒的 $B$ 时，先固定所有尺度，再取充分大自由盒，常数可放大。第一项由逐路撤至零场、Ginibre 补回全格及二荷二点得到。第二项先只撤去 $v$，用[横向二荷路径分解](path.md#与横向二荷的关系)将 $4B_i^b(j,j)$ 上盖为同图 $L_b(i,j)=\langle S_i S_j\rangle_b$。固定 $s,R,b$ 后只有有限多个所需位置，随穷竭这个上盖有全格极限。

说明全格 $L_b$ 的点态上界。取最大位移坐标为时间，令 $n=|i-j|_\infty$，$\ell_n(p)$ 为 $L_b(0,(n,\cdot))$ 的二维横向 Fourier 变换。由[齐次正场的反射谱及谱锥](../antibubble/remote.md#两个远端)，$\ell_n$ 非负，且 $k\le n/2$ 时
$$
             \ell_n(p)\le e^{-c n|p|_\infty}\ell_k(p).
$$
这是[联合谱锥](../../ward/flux/cone.md#联合谱的下界)给出 $e^{-(n-k)E}$ 的衰减，先作正测度比较，再用 (2) 的可和性取密度。将 $0\le k\le n/2$ 求和平均，右边至多 $C e^{-c n|p|_\infty}n^{-1}\sum_x L_b(0,x)$，用逐项 $L_b\ge0$ 即可。积分得 $L_b(i,j)\lesssim n^{-3}\sum_x L_b(0,x)$。结合 (2) 得 (4)。此处全格补场既确保可用 Ward，也避免把一般删弱图的横向核逐点上盖到齐次全格。

## 在远处比较中保留一枚实际普通端

写 $Y_i=\sin\theta_i$，用 $L_{ij},P_j(i)$ 表 $v+b$ 背景下的 $\langle S_i S_j\rangle,\langle S_jY_i\rangle$。记
$$
              p_j(i)=P_j(i)/(a_s b_s).
$$
在 $Q_R$ 用有界重叠的边长 $s$ 盒覆盖，两盒 $I,J'$ 相距 $r\ge100s$。在 $I$ 作固定倍细分，使每片都可选一枚距本片为 $c s$ 量级的点 $z$，有 $K(i,z)\gtrsim g_s$ 于全片。其可选位置布满一座边长 $\asymp s$ 的小盒，由同一留盒估计。以下仍用 $I$ 表细分片，取 $0<\xi<1/20$。有
$$
 \begin{split}
   \operatorname{Av}_{I,J'} L_{ij}^2/b_s^4
       \lesssim_\xi
       \big[
         \operatorname{Av}_{I,J'}p_j(i)^{2-2\xi}
           +\operatorname{Av}_{j\in J'}p_j(z)^{2-2\xi}
           + E_r^{1-\xi}\big]^{1-\xi}.
 \end{split}                                                       \tag{5}
$$
这是[远方体窗](../surplus/distance.md#在第二座盒加入负纵向平方)中保留真实远腿的形式，说明所需各项。

取 $J'$ 上的负纵向平方倾斜 $\epsilon_j=\delta/\Gamma_s$，$\delta>0$ 仅需依赖固定的 $\xi$ 和局部常数，记 $k,D_i$ 为[横场二次式](../surplus/quadratic.md#一个单中心的二次式)的倾斜读数。按[真实配偶指数矩](tilt.md#真路上的偶数枚切口)，所引体窗比较 (4) 中涉及远端的三项分别可取
$$
 \begin{aligned}
      k(S_j)&\lesssim_\xi a_s b_s\,p_j(i)^{1-\xi},\\
      D_i(Y_j,Y_j)&\lesssim_\xi b_s^2 E_r^{1-\xi},\\
      (\operatorname{Av}_{i\in I}D_i(Y_z,S_j)^2)^{1/2}
               &\lesssim_\xi a_s b_s^2 p_j(z)^{1-\xi}.
 \end{aligned}                                                     \tag{6}
$$
首项未倾斜的质量是 $P_j(i)$，第二项用 (4)。末项用[带一枚远标记的全部矩 (2)](../surplus/distance.md#保留一次远处标记的全部矩)及同处的指数插值，Hölder 中未倾斜的一访质量正是 $P_j(z)$。故三项的上界均不需在插值前换成零场的距离幂。

以 $w_{ij}\ge0$ 且 $\operatorname{Av}_{I,J'}w_{ij}^2\le1$ 取对偶。对每个 $i$ 取 $c_j=w_{ij}/|J'|$，$v_i'=(\operatorname{Av}_{J'}w_{ij}^2)^{1/2}$。在[普通端作中介 (2)](../surplus/quadratic.md#一枚普通端作中介)和[旋转的接触项 (3)](../surplus/quadratic.md#旋转的接触项)中，以 (6) 代入，倾斜图上
$$
 \begin{aligned}
  \operatorname{Av}_{I,J'}w_{ij}\langle S_i S_j\rangle_\epsilon/b_s^2
   \lesssim_\xi
        &(\operatorname{Av}_{I,J'}p_j(i)^{2-2\xi})^{1/2}\\
        &+(\operatorname{Av}_{J'}p_j(z)^{2-2\xi})^{1/2}
         + E_r^{(1-\xi)/2}.
 \end{aligned}
$$
第一项由全体 $w$ 的 Cauchy，第二项先在 $I$ 上用 (6) 再对 $j$ 用 Cauchy，第三项用 $\sum c_j^2/\epsilon_j\lesssim b_s (v_i')^2$。如[撤去倾斜](../surplus/distance.md#撤去倾斜)，对绝对值条件下非负的观测用 Hölder，原图二阶矩和逆密度矩仍有统一上界，故右侧只须再取 $1-\xi$ 次幂。用对偶并平方，即得 (5)。

## 求和及场端费用

置 $V=|Q_R|$。每个 $j\in Q_R$，
$$
    b\sum_i P_j(i)\le 2U_j(v+b),\qquad
                     \sum_i p_j(i)\lesssim s^3/u.                  \tag{7}
$$
在所用 $Q_{2R}$ 内，$|i-j|_\infty\ge s$ 时还有 $p_j(i)\lesssim g_{|i-j|_\infty}/g_s\lesssim s/|i-j|_\infty$，见[远腿 (4)](local.md#同号两腿及实际场臂)。在距离 $s$ 至 $s u^{-1/4}$ 时只按常数，在更远处保留一次幂给 (7)，得
$$
        \sum_{i\in Q_{2R}:\,|i-j|_\infty\ge s} p_j(i)^{2-2\xi}
               \lesssim_\xi s^3 u^{-3/4-\xi/2}.                   \tag{8}
$$

对 (5) 所有盒对求和，每片的 $z$ 在其可选盒上平均。这些可选盒同样有界重叠，每点密度 $O(s^{-3})$。括号内的前两项乘回盒对体积后，求和至多 $C_\xi V s^3 u^{-3/4-\xi/2}$。最后一项按二进距离求和至多
$$
       C V s^3 u^{-(1-\xi)/2}
              \sum_{1\le 2^k\le C J}(2^k)^{3\xi}
            \lesssim_\xi V s^3 u^{-1/2} J^{3\xi}.
$$
再对括号外的 $1-\xi$ 次幂用 Hölder，总对数至多 $C V^2$。因 $\xi<1/20$，得
$$
       \sum_{\substack{i,j\in Q_R\\ |i-j|_\infty>200s}}L_{ij}^2
           \lesssim_\xi V s^3 b_s^4\, J^{6\xi} u^{-5/6}.           \tag{9}
$$

在[有限图斜率式 (1)](../surplus/local.md#观测端的方差)中取权 $\mathbf1_{Q_R}$ 和近对 $|i-j|_\infty\le200s$。近对的 $Q+D\lesssim V s^3 b_s^4$，同[近对与远对](../surplus/window.md#近对与远对)。远对的 $Q$ 用 (9)，$D$ 用同文 (3) 给 $U_j/m_j\lesssim b_s/a_s$，于是被加项至多 $C b_s^2 p_j(i) L_{ij}$，以 Cauchy 及 (8)–(9) 即得同样上界。因此若
$$
             A_b=\sum_x d_x m_x(h+b),
$$
将 $v$ 沿 $h-d+td$ 积分，实际求导方向用 $t d$，预算至多 $t A_b$。在均方根上积分 $t^{-3/4}$，按所引[积分](../surplus/window.md#积分)有
$$
   \left(\operatorname{Av}_{i\in Q_R}
       |U_i(h+b)-U_i(h-d+b)|^2/b_s^2\right)^{1/2}
      \lesssim_\xi J^{2\xi}(A_b/J^3)^{1/4}u^{-5/24}.
$$
有限图证明中 (4) 的上盖只需纯齐次场 $b$，因此所选足够大的自由盒对整段 $t$ 同时可用。实际的 $A_b$ 按全格上盖，任意非负场取有限盒限制后由 Ginibre 送极限。加回 (3) 得
$$
          \mathcal D\lesssim_\xi
             u^{1/5}+J^{2\xi}(A_b/J^3)^{1/4}u^{-5/24}.              \tag{10}
$$

由正场次可加，$A_b\le\mathcal A+C u^{1/5} a_s\sum_x d_x$。第一式直接用 $A_b\lesssim\mathcal B$，取 $u=(\mathcal B/J^3)^{1/2}$。若支撑由 $C_1J^3$ 座边长 $s$ 的盒覆盖，把各点任意分给一座覆盖盒，记该盒分得的场为 $d'$，$D'=a_s\sum d'_x$。在全格零场，
$$
    \sum_x d'_x m_x(h)\ \ge
       \log\left\langle \exp\Big(\sum_x d'_x X_x\Big)\right\rangle_0
                    \gtrsim \min\{(D')^2,D'\}.
$$
前一步由 Ginibre 和凸性，后一步在 $D'\le1$ 时保留二阶项，因盒内任意两点的零场核至少 $c g_s$。$D'>1$ 时先将场系数缩至 $D'=1$，再用凸性。故
$$
         a_s\sum_x d_x\lesssim_{C_1}
                \mathcal A+J^{3/2}\sqrt{\mathcal A}.
$$
取 $u=(\mathcal A/J^3)^{1/3}$，(10) 右侧至多 $C_\xi J^{2\xi}(\mathcal A/J^3)^{1/16}$。以上两种预算为零可直接取极限，大于 $J^3$ 时由局部二荷上界即可。最后取 $2\xi\le\epsilon$ 得 (1)。
