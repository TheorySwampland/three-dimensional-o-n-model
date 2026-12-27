# 近团里有两枚相隔二荷时的四腿跨距下界

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限。设 W，$r\le s$ 均为二进宽二荷纪录，即存在统一的 $3/2<\rho<2$ 和 $C$ 使
$$
        b_l\le C(t/l)^\rho b_t\quad(1\le l\le t,\ t=r,s).
$$
用 $z_i=s_i^1+\mathrm i s_i^2$，$g_t=\langle z_0\bar z_{t e_1}\rangle$，
$b_t^2=\langle z_0^2\bar z_{t e_1}^2\rangle$。设 $x=0,\ |y|_\infty\asymp r$，$W_s$ 是一边长与 $s$ 可比的实心格盒上的均匀概率，盒内每点到两处 $x,y$ 的距离都与 $s$ 可比。写
$$
        z_w=\sum_i w_i z_i,\qquad M_s=z_{W_s}/\sqrt{g_s}.
$$
则当 $r$ 充分大时
$$
     \boxed{\quad
        \frac{b_s^4}{b_r^2}\ \lesssim                \langle z_x^2 z_y^2\,\bar M_s^4\rangle
                                  \ \lesssim\ b_s^2 .
               \quad}                                               \tag{1}
$$
外窗也可为上述几何内密度 $O(s^{-3})$ 且在一个这样的盒内至少为 $c s^{-3}$ 的非负窗。上界和跨距传递均无需 W，W 只用于起初在 $r$ 上读到两枚二荷接四枚普通端的质量。两尺度之间不作纪录或磁振幅假设。

证明中要保证四枚普通端不会在加权后全部挤向同一个小胞。外端通过选取令单腿边缘均匀的正窗处理。选出的外窗可以有很大的单点值，故不把它代入要求有界密度的普通磁矩界。

## 带固定正标签的逐项积

有限铁磁零场单位球面图，$2\le N\le4$。取一份固定的 $2m$ 枚正标签的积 $U$，每枚可用任意非负磁窗。对两张各有 $m$ 个位置的有序表 $I,J$ 记 $z_I=\prod_{i\in I}z_i$，允许重复。则
$$
     \boxed{\quad
      L_U(I,J)=\langle U\bar z_I\bar z_J\rangle
                         \langle z_I\bar z_J\rangle,
                         \qquad L_U\succeq0 .
               \quad}                                               \tag{2}
$$
这是[单点根与一对活动标签](../reconnect/product.md#有限图上的结论)的多标签版。具体先展开 $U$ 固定各位置。取两份图，活动平面上两角为 $\phi-\psi,\phi+\psi$，两长度为 $a_i,a_i'$。逐点固定无序对后，$a_i=u_i+\epsilon_i v_i,\ a_i'=u_i-\epsilon_i v_i$，$u_i\ge v_i\ge0$。对任意实系数 $w_I$，标签在两份里的乘积求和后给
$$
     \left(\prod_{u\in U}a_u\right)
                        F(\phi)\overline{F(\psi)},\qquad
     F(\phi)=\sum_J w_J\prod_{j\in J}(a_j a_j')
          \exp\!\left\{\mathrm i\left(
                 \sum_{u\in U}\phi_u-2\sum_{j\in J}\phi_j\right)\right\}.
$$
$F$ 不读排序号。第一因子对排序号的多项式系数非负。所引页中的真边展开给实角函数同一乘积的模方，余块交换两份后只再乘排序号的非负系数多项式。平均排序号即得 (2)。特别，$m=2$ 时只需余块至多二维。固定有限个位置可传到周期极限。

## 四枚普通端的分布

以下取 $m=2$。写
$$
   A(w_1,w_2,w_3,w_4)
        =\Big\langle U\prod_{j=1}^4\bar z_{w_j}\Big\rangle,
     \qquad A(p)=A(p,p,p,p).
$$
从 $U$ 选两枚构成 $U_2$，令 $B(p)=\langle U_2\bar z_p^2\rangle$。正窗 $p,q$ 不要求归一。以两枚 $U_2$ 为共同背景，对 $A(p)B(q)$ 用[共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)，指定第二份中两枚 $q$ 腿，四枚候选都是第一份的 $p$ 腿，故
$$
             A(p,p,q,q)\ge c A(p) B(q)/B(p).                       \tag{3}
$$
下文只在分母正时使用。

按 $A(p)$ 中四个实际位置的贡献归一成概率，单标签边缘记为
$$
            \pi_p(i)=p_i A(i,p,p,p)/A(p).
$$
下标 $i$ 作窗时表示该点的单位质量。类似地按 $A(p,p,q,q)$ 归一成混合的四位置律。它被
$$
                     C\,\pi_p\otimes\pi_p\otimes\pi_q\otimes\pi_q  \tag{4}
$$
逐项支配。确实在 $A(i,w_2,w_3,w_4)A(p)$ 中冻结共同的 $U$，用同一交换式指定第一份的 $i$ 腿，候选都是 $p$，得到
$$
   A(i,w_2,w_3,w_4) A(p)
             \le C A(p,w_2,w_3,w_4) A(i,p,p,p).
$$
乘 $p_i$ 后，相当于在其它标签给定时对这枚 $p$ 腿用 $C\pi_p$ 支配。四枚依次使用即得 (4)。也可取 $p=q$。全部常数为数值常数。

在非空有限位置集 $E$ 上取均匀概率 $W$。设 $A(i,i,i,i)>0$ 于 $i\in E$。存在严格正的权 $q$，支在 $E$，使得
$$
     \pi_q=W,\qquad
     \left(\prod_{i\in E}q_i\right)^{1/|E|}=|E|^{-1},\qquad
                              A(W)\ge A(q).                         \tag{5}
$$
在中间条件下极小化 $A(q)$ 即可。次水平集由四枚重合的严格正系数给每个 $q_i$ 的上界，再由乘积固定给下界。对 $\log q_i$ 的导数为 $4 A(q)\pi_q(i)$，在总和固定的平面上取极小遂得首式。在所用连通铁磁图上，固定有限标签的中性矩严格正，由角展开及有限路径得到；全格上亦可先给出平面半径，用角单调性只留有限连通图，并以有限能量让这批半径都有正下界。

## 从内盒传到外盒

取 $U=z_x^2 z_y^2,\ U_2=z_x^2$。记 $P_r$ 为一个内盒上的均匀概率，边长与 $r$ 可比，到 $x,y$ 的距离均与 $r$ 可比。令 $p,q$ 分别满足 $\pi_p=P_r,\ \pi_q=W_s$，可分别按 (5) 选取。以下也允许 $\pi_p\le C P_r$ 而保持 $\pi_q=W_s$。先假定 $s/r$ 大于足够大的固定数。

令 $L(p,p)$ 表 (2) 以权 $p^{\otimes2}$ 在两侧求和，$L(p,q),L(q,q)$ 同理。则
$$
  \begin{aligned}
       L(p,p)&\lesssim A(p)g_r^2,\
       L(q,q)&\lesssim A(q)g_s^2,\
       L(p,q)&\gtrsim A(p,p,q,q)\, b_s g_s g_r/b_r .
  \end{aligned}                                                     \tag{6}
$$
前两式用 (4) 及普通两对正负腿的乘积上界。具体在第二因子把四腿按[指定标签交换](../../xy-cft/endpoint/groups.md#共同交换)抽为两枚普通二点，$P_r$ 或 $W_s$ 下每对的均值至多 $C g_r$ 或 $C g_s$，由[纪录普通增长](../twoplane/regular.md#结论)即得。第三式同样用 (4)，去掉内端相距小于 $\delta r$ 或外端相距小于 $\delta s$ 的部分，损失的 $A(p,p,q,q)$ 比例至多 $C(\delta+r^{-1})^3$。取 $\delta$ 充分小并令 $r$ 充分大。所余每个点表的第二因子由[两团下界 (1)](../onset/pin.md#结论)至少是
$$
                   c b_s^2/(d_r d_s)\asymp b_s g_s g_r/b_r ,
                  \qquad d_t\asymp b_t/g_t .
$$
这里内外团间距与外团宽度同阶，正是所引界容许的情形。

(2)、(3)、(6) 合并给出
$$
      \boxed{\quad
        \frac{A(q)}{B(q)^2}
                 \gtrsim \frac{A(p)}{B(p)^2}
                                   \left(\frac{b_s}{b_r}\right)^2 .
             \quad}                                                 \tag{7}
$$
这一比较允许 $U$ 改为任意四枚固定正标签，只须所选 $U_2$ 和 $B$ 保持正值。式 (7) 尚未使用 W。

## 回到普通外窗

用 (5) 选定的 $q$ 仍有
$$
                              B(q)\gtrsim b_s g_s .                 \tag{8}
$$
确实外盒为实心格盒。视它为有限坐标环面的代表元，取第一方向环位移在该边长的 $[1/4,1/2]$ 内，其余坐标任意，得到至少 $c|E|$ 个平移置换 $\sigma$。每个置换中 $i,\sigma(i)$ 的真实格距与 $s$ 可比，故 $\langle z_x^2\bar z_i\bar z_{\sigma(i)}\rangle\gtrsim b_s g_s$，仍由[两团下界](../onset/pin.md#结论)。另一方面由算术几何平均及 (5)，$\sum_i q_i q_{\sigma(i)}\ge |E|^{-1}$。这些有序位置对互不重复，故有 (8)。

现在在内端取 $p=P_r$。由同一两团估计，对任意内盒点对（可重合）有
$\langle z_x^2\bar z_i\bar z_j\rangle\lesssim b_r g_r$，$y$ 同样。故 $B(p)\lesssim b_r g_r$。对 $A$ 先一起抽出 $x$ 处两枚正腿，分给两份二荷，得到
$$
          A(i,j,k,l)\lesssim b_r^2 g_r^2
$$
在整内盒成立。外盒同理，立即给出 (1) 的上界。在 $r$ 处另由 W 及[分离 Wick 公式 (1)](../frame/rigid.md#分离词)，
$$
                         A(P_r)\gtrsim b_r^2 g_r^2 .
$$
只须保留四枚普通腿相互分离固定正距的部分。归一后四荷中的每根正腿各接一枚普通负腿，极限的每一种接法都严格正。若一致下界失败，沿坏表取分离几何的聚点及共同磁链子列，便违反该公式。这两个界给 $\pi_p\le C P_r$，正可以用于 (6)。将 (8) 与这些界代入 (7)，再以 (5) 换回 $W_s$，得到
$$
                        A(W_s)\gtrsim b_s^4 g_s^2/b_r^2 .
$$
这证明了 (1)。当 $s/r$ 有界时，直接在 $s$ 处用同一分离 Wick 公式，固定倍率轴值可比即可。

该推导将同一正团的四腿传过任意大的尺度间隔。若 $r/s\to0$，(1) 两端上界和下界仍可能相差无界的量，未从中得到与磁四阶亏损相矛盾的固定常数。
