# 单点端因子未有统一矩时的加权斜率检验

研究推导，待复核。取[收缩势段的齐次场](loft.md)，$h^{-1}\in\mathcal R_1$。$m,U,s,\lambda=hm,\tau=\lambda s^3$ 如[实际检验](keel.md)，$a^0\le a^+$ 是零场与真场的有序耦合，$l_i=L_i,\ j_i=J_i$ 是低表端因子，均值均为一。以 $E$ 同时平均表及所需路径。$\Lambda$ 为边长 $\lceil h^{-10}\rceil$ 的格盒，$V=|\Lambda|$，在高表上只截断活动角图，仍用场 $h$。各个磁词都带实际半径。用 $m_i,U_i$ 表该角图的纵向磁化与二荷，$L_{ik}$ 表 $\langle\Im P_i^2\Im P_k^2\rangle$，$P_{ik}$ 表混合横向核。为与普通端因子区分，$L_{ik}$ 总是双下标。

## 只须一个加权平方和

若沿每个 $\tau\to0$ 的序列能在深处 $\operatorname{dist}(i,\Lambda^c)\ge h^{-2}$ 取点集 $A$，使
$$
    \begin{gathered}
       E\sum_{i\in A} l_i\ge c_0 V,\qquad
       l_i+j_i+l_i^{-1}+j_i^{-1}\le s^{o(1)},\\
       m_i\ge c m l_i,\qquad U_i\le C U j_i,\\
       \frac{\lambda}{VU^4}E\!\!
           \sum_{\substack{i,k\in A\\|i-k|_\infty>s}}
                    l_i l_k \left(\frac{L_{ik}}{j_i j_k}\right)^2
                                                 =o(1),             \tag{R}
    \end{gathered}
$$

其中 $c_0,c,C$ 固定，则有
$$
                \tau\asymp1,\qquad
          m(h_r)\asymp a_r,\quad U(h_r)\asymp b_r
                          \quad(r\in\mathcal R_1).                  \tag{1}
$$
$A$ 允许依两份表选取。$s^{o(1)}$ 指某个确定的上盖，对所有保留点同时成立。核心权为
$$
           v_i=\mathbf1_A(i)\frac{l_i}{j_i^2},\qquad
           w_i=r_i^4 v_i .
$$
普通端因子只用一次。重复二荷乘积在该点恰被分母抵消。同时 $v_i U_i^2/m_i\le C U^2/m$ 无残余端因子，这正是长距离 Ward 积分所需。

## 近对

在[有限图局部检验 (1)](../../../ising-to-o-n/work/xy-cft/surplus/local.md#任意一组场端与一组观测点)取所有场腿。$w_i$ 在给定两表及 $h$ 后为固定非负数，不要求小于一。以 $\mathcal S_i$ 表已乘 $r_i^4$ 的交点量。先证
$$
       V^{-1}E(Q_{\rm 近}+D_{\rm 近})\lesssim s^3 U^4 .              \tag{2}
$$
这里近对为 $|i-k|_\infty\le s$。取 $1<p<3/2$ 为[相对幂](turn.md#结论)的共同上指数，$\xi=3-2p>0$，故 $s^3 U^2\gtrsim s^\xi$。选 $0<\alpha<\xi/10$，$Y(d)=d^3 b_d^2$。

对边长 $s$ 的任意格盒 $F$，有
$$
             E\left(\sum_{i\in F}v_i\mathcal S_i\right)^2
                                       \lesssim Y(s)^2.
$$

确实按[近对选取](keel.md#近对上盖)用 $v_i\mathcal S_i$ 的权独立抽 $k$ 枚，$k$ 为充分大固定整数，分格倍率 $L$ 随后取大。对边长 $d\ge s^\alpha$ 的每个递推盒，若标记位置互距至少 $d/(2L)$，交替赋号上盖中每组给定位置所用的是
$$
           E\Big[\prod_{i\text{ 标记}} v_i\,
                    C_{a^+}(2\textstyle\sum_i \sigma_i i)^2\Big]
                                         \lesssim_{k,L} b_d^{2k}.
$$
右侧角词补满全格。用[有场端点 (2)](loft.md#有场分离标签)后，误差在该单位下为严格幂小，因 $v_i$、所有因子的固定阶矩均至多次幂。主项为真词平方乘至多 $E\prod l_i$，所标位置互离至少 $s^\alpha/(2L)$，故由[各读一次的普通端](hoist.md#一个公共远端)有固定上盖。真词用合点二荷上盖。这样分格递推不变。底层 $d\lesssim_L s^\alpha$ 直接用 $\sum v_i\mathcal S_i\le s^{3\alpha+o(1)}$。所有底层对顶层的累计第 $k$ 阶贡献至多
$$
     C_{k,L}\,s^{(1-\alpha)(3+\log_L C_k)+3k\alpha+o(1)}
                                    =o(Y(s)^k),
$$
取 $k$ 再选 $L$ 使左侧幂小于 $\xi k$。其余层在各自 $Y(d)^k$ 单位下已可用 $C_k L^{3-k\xi}$ 吸收。降阶得上述二阶。求和相邻 $s$ 盒即得 (2) 的 $Q$ 项。

$D$ 的对角项至多 $V U^2 s^{o(1)}$。对于 $s^\alpha\le d=|i-k|_\infty\le s$，由 $2L_{ik}\le C_{a^+}(2i-2k)$ 及同一端点抵消，
$$
    E[v_i v_k U_i U_k L_{ik}]
        \lesssim U^2 E\left[
          \mathbf1_{\{i,k\in A\}}l_i l_k\frac{L_{ik}}{j_i j_k}
                            \right]\lesssim U^2 b_d^2 .
$$
对 $d<s^\alpha$ 直接用 $U^2s^{o(1)}$，合计额外的 $s^{3\alpha+o(1)}$ 仍小于 $s^3 U^2$。求和得 (2)。

## 远对和导数

在远对上仿照[原检验](keel.md#在有下界的端上只需控制远处平方和)作 Cauchy，得到
$$
     D_{\rm 远}\le Q_{\rm 远}^{1/2}
       \left(2\sum_{i,k}v_i v_k\, U_k^2 U_i P_{ik}/m_k\right)^{1/2}.
$$
实际只取 $v_i v_k>0$。第二个括号按 $v_kU_k^2/m_k\lesssim U^2/m$、$h\sum_k P_{ik}=2U_i$，至多 $C U^4\sum_i l_i/\lambda$。期望 $\lesssim VU^4/\lambda$，由 (R) 得 $E D_{\rm 远}=o(VU^4/\lambda)$。近对按 (2) 归一后为 $O(\tau)$。

场腿的 $\mathcal A$ 期望至多 $V\lambda$，对表取 Cauchy 后，有限图检验给
$$
               E\sum_i v_i\dot U_i^2=o(VU^2).
$$

由[同一端的导数 (3)](loft.md#导数也使用同一二荷端)及 $v_i\le s^{o(1)}$，可将 $\dot U_i$ 换成 $j_i\dot U$。故 (R) 首项给
$$
                   h\partial_h\log U(h)\longrightarrow0
                   \qquad(\tau\to0).
$$
末步按[场的选择](keel.md#只在截断角图上验证的充分条件)。若 $\tau(h_0)\to0$，固定充分小的 $u\in(0,1)$，取 $h=h_0 u^k$ 首次有 $m(uh)\le u^{1/10}m(h)$。在 $h\ge u h_0^{20}$ 以前必已发生，否则 $m(h)\gtrsim h_0(h/h_0)^{1/10}$ 与 $m(h)\lesssim h^{1/6}$ 冲突。故所有场始终在允许尺度，其 $s$ 也在允许范围。用[相对幂](turn.md#结论)，
$$
    s(v)/s(h_0)\lesssim(m(h_0)/m(v))^2,\qquad
           U(uh)/U(h)\lesssim(m(uh)/m(h))^2\le 1/2 .
$$
因 $m(uh)\ge u m(h)$，在 $[uh,h]$ 有 $\tau(v)\lesssim_u\tau(h_0)(h/h_0)^{1/2}$，对 $\log U$ 取中值矛盾。得到 (1)。本页先列出条件 (R)，未从零场矩直接假定它已成立。
