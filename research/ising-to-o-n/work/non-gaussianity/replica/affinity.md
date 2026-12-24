# 普通桥的端点占用与二荷跨距的一个充分条件

**研究推导，待复核。** 先取任一有限零场铁磁球面图，固定有限整数 $N\ge2$，允许每点有确定的非负半径。写 $z=s^1+\mathrm i s^2$，含实际半径，
$$
        G_{ij}=\langle z_i\bar z_j\rangle,\qquad
        B_o(i,j)=\tfrac12\langle z_o^2\bar z_i\bar z_j\rangle
                                 =\int T_o\,d\mu_{ij}.
$$
最后一式用[普通链的绝对时间 (5)](../traceaxis/active.md#普通链的绝对时间)，$\mu_{ij}$ 的质量为 $G_{ij}$。对非负窗 $p,w$ 各自按端点线性延拓。对任意非负势 $v$ 置
$$
              L=\sum_o v_oT_o,\qquad M(p,w)=\int L\,d\mu_{pw}.
$$
以下只对每根桥作一次共同的时间加权，不要求窗口端点彼此分离。

## 结论

以下帽号指给定前两轴平面上各点的平方半径，$\mathbb E$ 对这些半径平均。记
$$
       A_o=\sum_{ij}p_iw_j\sqrt{\widehat G_{ij}\widehat B_o(i,j)} .
$$
在上述有限图有
$$
 \boxed{\qquad
       \left(\mathbb E\sum_o v_o A_o^2\right)^{1/2}
              \le 2\sqrt3\,\big[
                 G(p,p)M(p,p)\,G(w,w)M(w,w)
                               \big]^{1/4}.
          \qquad}                                                  \tag{1}
$$

在三维最近邻单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先送热力学极限。记
$$
          g_t=G(0,te_1),\qquad b_t^2=2B_0(te_1,te_1),\qquad
                          X_t=\sum_{x\in Q_t}G(0,x).
$$
固定 $3/2<\rho<3$ 和 $C_0,C_1<\infty$，二进半径 $r\le s$ 充分大，假设
$$
           b_l\le C_0(r/l)^\rho b_r\quad(1\le l\le r),
                           \qquad X_s\le C_1s^3 g_s .
$$
对所有固定有限 $N\ge3$，若另有下文的端点占用条件，则
$$
               \boxed{\qquad b_s\gtrsim b_r(g_s/g_r)^2.\qquad}       \tag{2}
$$
这个充分条件的作用是替代[无条件矩的逐项积](../reconnect/product.md#有限图上的结论)半正定。下文没有证明它对任意有限分量数成立。

## 两个矩阵的平方根

先列一个有限维事实。设 $F,H$ 是实对称、逐项非负的矩阵，满足
$$
                F\succeq0,\qquad H\text{ 至多有一个正特征值},
                       \qquad K=(F_{ij}H_{ij})_{ij}\succeq0 .
$$
对非负列 $p,w$，有
$$
   \left(\sum_{ij}p_iw_j\sqrt{F_{ij}H_{ij}}\right)^2
           \le4\sqrt{F(p,p)H(p,p) F(w,w)H(w,w)} .                    \tag{3}
$$
下面在全部元素严格正的情形证明，应用时可先给球面图添加小正完全图和小正半径，再取连续极限。若只给抽象矩阵，可按两个窗相应的支撑分别限制。$F(p,p)=0$ 或 $H(p,p)=0$ 使 $K$ 在该支撑上对角为零，其全部相应行都为零。剩余情形在分母的行和上临时加小正数，最后送零即可。

设 $\lambda=F(p,p)/H(p,p)$。在 $p$ 的支撑上置
$$
      t_i=(Fp)_i+\lambda(Hp)_i,\qquad P_i=p_i/t_i,\qquad
                  D=\operatorname{diag}(\sqrt{P_i}).
$$
其它位置 $P_i=0$。用正向量 $D^{-1}p$ 在该支撑上作逐行比较，
$$
           \|D F D\|_{\rm op}\le1,\qquad
                    \|D H D\|_{\rm op}\le1/\lambda .
$$
确实将矩阵乘这个向量，所得各坐标分别至多为该向量或其 $1/\lambda$ 倍，加权行和即给出谱半径上界。$D H D$ 仍至多有一个正特征值，故与正半定阵 $D F D$ 的迹内积至多付这一个正特征值。因此
$$
                K(P,P)=\operatorname{tr}(D F D\,D H D)
                                     \le H(p,p)/F(p,p).
$$
对 $w$ 同样得到 $W$，于是由两次 Cauchy，
$$
 \begin{aligned}
     \left(\sum_{ij}p_iw_j\sqrt{K_{ij}}\right)^2
        &\le K(P,W)\left(\sum_i p_i^2/P_i\right)
                           \left(\sum_j w_j^2/W_j\right)\\
        &\le\sqrt{K(P,P)K(W,W)}\cdot4 F(p,p)F(w,w).
 \end{aligned}
$$
两份和式只取各自的支撑。代入即得 (3)。这里使用了 $H$ 的正方向数，避免在窗口中以所有格点的对角费相加。

## 固定投影半径与返回原图

在上述条件圆周图上，余下轴可以有任意个数。对固定 $o$，取
$$
                 F=\widehat G,\qquad H=\widehat B_o.
$$
第一份是 Gram 矩阵，第二份由[一访的矩阵 (1)](../traceaxis/active.md#一访的矩阵)至多有一个正特征值。逐项积的正性只在该圆周图上使用，由[两个平面角的比较 (1)](../reconnect/product.md#有限图上的结论)的 $N=2$ 情形成立。故 (3) 适用。每个 $p$ 满足
$$
                  \mathbb E[\widehat G(p,p)\widehat B_o(p,p)]
                                     \le3 G(p,p) B_o(p,p).          \tag{4}
$$
为证，将窗按真点展开。在固定圆周图上用[余弦的 Ginibre 不等式](../../infrared/scale.md#自由态与两个方向的反射)于 $G$ 与 $B_o$ 的角度项，保留每枚标签的半径因子。给出两个余弦的和、差角各一半，来自 $G$ 的两个端都使用 $p$，交换二者后两项求和相等。还原原图得
$$
          \mathbb E[\widehat G(p,p)\widehat B_o(p,p)]
                    \le \tfrac12\langle z_o^2 z_p\bar z_p^3\rangle .
$$
另一方面，固定反号源 $\bar z_p$，对正标签 $z_o,z_o,z_p$ 用[同号标签逐组比较](../traceaxis/direction.md#一条可用的多标签比较)，即
$$
        \langle z_o^2 z_p e^{\bar z_p}\rangle
                \le\langle z_o^2 e^{\bar z_p}\rangle
                                \langle z_p e^{\bar z_p}\rangle .
$$
总荷筛选后左边为 $1/6$ 倍六腿矩，右边为 $B_o(p,p)G(p,p)$，即得 (4)。因此 (3) 对半径及 $o$ 求和，再作 Cauchy，得到
$$
       \mathbb E\sum_o v_o A_o^2
             \le12\sqrt{G(p,p)M(p,p)\,G(w,w)M(w,w)} .               \tag{5}
$$

## 在每条路上分配一份概率

用[同一条链的两种染色](../traceaxis/color.md#一份公共的底层测度)将 $\mu_{ij}$ 写成 $\mathbb E\widehat\mu_{ij}$，保留整条路径的实际时间。$N=2$ 时可直接用原图。记
$$
     h_o(i,j)=\frac1{\widehat G_{ij}}\int_{\{L>0\}}
                       \frac{T_o}{L}\,d\widehat\mu_{ij},
                \qquad \sum_o v_o h_o(i,j)\le1 .
$$
零分母时令 $h_o=0$。由[时间切口](../traceaxis/active.md#普通链的绝对时间)在条件圆周中的等式和 Cauchy，
$$
     \int_{\{L>0\}}\frac{T_o}{\sqrt L}\,d\widehat\mu_{ij}
             \le \sqrt{\widehat B_o(i,j)\widehat G_{ij}}\,
                                                        \sqrt{h_o(i,j)} .
$$
乘 $p_iw_j$ 求和，对每个 $o$ 再作 Cauchy，右侧至多为
$$
        \sqrt{A_o}\left(\sum_{ij}p_iw_j
                   \sqrt{\widehat B_o(i,j)\widehat G_{ij}}\,
                                               h_o(i,j)\right)^{1/2}.
$$

这不能直接以 $\big(\sum_{ij}p_iw_j h_o(i,j)\big)^{1/2}A_o$ 上控。特别地，(1) 只给先按端点平均再取平方之量的上界，尚不蕴含通常的平方根时间上界。若固定半径后各端点对只在互不相交的区域停留，则此处的平方与先取平方能相差端点对的个数倍。

## 一个精确的重叠条件

给定投影半径，置 $Z=\widehat G(p,w)$，在 $Z>0$ 时用端点概率
$$
      \pi_{ij}=p_iw_j\widehat G_{ij}/Z,\qquad
      u_o(i,j)=\widehat B_o(i,j)/\widehat G_{ij}.
$$
忽略零权端点，$Z=0$ 时相关项取零。以 $\pi$ 取两对独立端点 $e,e'$，定义
$$
       I=\mathbb E_{\pi\otimes\pi}\sum_o v_o
                                   \sqrt{u_o(e)u_o(e')},
                   \qquad
       J=\mathbb E_\pi\sum_o v_o u_o(e).
$$
$u_o$ 是在给定条件图及两端点后实际时间的条件均值。于是
$$
      I\le J,\qquad
      \mathbb E ZJ=M(p,w),\qquad
      \mathbb E Z^2 I=\mathbb E\sum_o v_o A_o^2 .
$$
中式用保留实际时间的[染色公式](../traceaxis/color.md#一份公共的底层测度)。

取 $s/r$ 大于充分大的固定数，$D$ 为以零为中心、边长 $r$ 的格胞，$v=\mathbf1_D$。$p$ 为 $D$ 的一个充分大固定倍数同心胞上的均匀概率。取 $w$ 为以 $se_1$ 为中心、半径 $\delta s$ 的小盒上的均匀概率，$\delta$ 固定充分小。对这组窗，(2) 的一个充分条件是
$$
                         \mathbb E Z I\gtrsim M(p,w).              \tag{6}
$$
只需在充分大周期中有统一的下界，或在先取热力学下极限时成立。实际上可把 (6) 放宽成仅对满足 $J\asymp r^3 b_r$ 的投影半径集合给出 $\mathbb E Z I$ 的同阶下界。

说明充分性。记 $m_r=r^3b_r$。由[单弱腿时间矩 (4)–(5)](../twoplane/weak.md#第二端放到固定倍数的大胞)，
$$
       M(p,w)\asymp g_s m_r,\qquad
        \mathbb E Z J^2\le\int L^2\,d\mu_{pw}\lesssim g_s m_r^2 .
$$
这里及以下对物理矩使用热力学极限的尺度界。$G(i,w)\asymp g_s$ 在内盒上由[外端普通比较](../reconnect/product.md#任意两尺度的二荷下界)的轴点差分给出。若 $Z\le c g_s$ 或 $J\ge C m_r$，则 $\mathbb E[Z I]$ 在这两处的贡献至多为 $C'(\sqrt c+1/C)g_s m_r$，因为 $I\le J$。在 $J\le c m_r$ 也至多付 $O(c g_s m_r)$。因此 (6) 给
$$
                  \mathbb E Z^2 I\gtrsim g_s^2 m_r .
$$
由[内端宽纪录](../twoplane/regular.md#结论)及同一时间矩上界，$G(p,p)\lesssim g_r$，$M(p,p)\lesssim g_r m_r$。外端则 $G(w,w)\lesssim g_s$，且每个 $o\in D$ 有 $B_o(w,w)\lesssim b_s g_s$。确实以距 $o$ 恰为 $s/2$ 的坐标面取反射，二荷端付 $b_s$，两枚同号窗端按跨面普通配对付 $C g_s$，镜面可随 $o$ 平移。故 (1) 给
$$
       g_s^2 m_r\lesssim r^3\sqrt{b_r b_s}\,g_r g_s ,
$$
即 (2)。有界倍率时 (2) 直接由[宽纪录的固定倍率估计](../twoplane/envelope.md#二荷纪录处的普通轴值)成立。

因此所缺的是，在同一投影半径图中以两对独立端点为条件后，两个**平均时间分布**是否仍有足量的重叠。(6) 没有要求两条实际轨迹逐格相交，也没有要求这种重叠在所有固定半径图上成立。
