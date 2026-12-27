# 用同一大窗的亏损确定一段可变倍率

**研究推导，待复核。** 三维最近邻零场单位球面，固定任意有限 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期极限 $\pi$。写
$$
        G(x,y)=\pi[z_x\bar z_y],\qquad
        g_r=G(0,r e_1),\quad b_r^2=\pi[z_0^2\bar z_{r e_1}^2],
                           \qquad d_r=b_r/g_r .
$$
取二进 $r\le s$，同为 $3/2<\rho<2$ 的宽二荷纪录。大窗 $U$ 支在 $Q_{Cs}$，在 $Q_{4s}$ 上有正底，具体满足
$$
      V_U=G(U,U)=1,\qquad
      c\mathbf1_{Q_{4s}}\le s^3\sqrt{g_s} U
                       \le C\mathbf1_{Q_{Cs}},\qquad
       \Delta_s=1-\pi|z_U|^4/2 .
$$
可取固定形状的光滑窗归一化。条件由[普通增长](../twoplane/regular.md#结论)保证。$\Delta_s$ 是对应实轴的方差单位四阶亏损。

## 结论

不要求 W 时有
$$
    \boxed{\quad
           \frac{d_s}{d_r}\gtrsim
                 \frac{1}{1+\Delta_s g_r/g_s},
           \qquad
           \Delta_s\gtrsim g_s^2/b_s .
       \quad}                                                       \tag{1}
$$
第一式对充分大的 $r$。假设 W，令 $s,r\to\infty$。则
$$
     \boxed{\quad
         \Delta_s\,g_r/g_s\longrightarrow0
              \quad\Longrightarrow\quad d_s/d_r\longrightarrow1 .
          \quad}                                                     \tag{2}
$$
特别由[内窗传递](../blocktilt/inside.md#结论)，在 $r/s\to0$ 时 (2) 的前提也给 $m_p(s)\gtrsim_p m_p(r)$，$m_p$ 是微观纯荷在远处轴盒上的最低归一响应。不需要中间各层都是纪录。$\Delta_s$ 只用一份大磁窗，故可同时取所有满足给定趋零门槛的内尺度。

## 空间平均只损失一次大窗亏损

在 $2s e_1$ 附近边长 $s/8$ 的盒中取非负窗 $w$，令 $V_w=1,\ w\le C U$。在 $Q_{s/4}$ 内任取中心 $x$，将一份固定光滑的单位质量窗按格距 $r$ 放在 $x$，支在 $x+Q_{r/8}$，记为 $f_x$。沿用[实场定向估计](orient.md)的 $V,L,d_{f|w}$。在这里有
$$
   V_{f_x}\asymp g_r,\qquad L_{f_x}=G(f_x,w)\asymp\sqrt{g_s},
       \qquad \operatorname{av}_x d_{f_x|w}\le C\Delta_s .         \tag{3}
$$
前两项用普通增长和分离两点。末项用
$$
   L_{f_x}d_{f_x|w}
       = G(f_x,w)G(w,w)-\tfrac12\pi[z_{f_x}z_w\bar z_w^2].
$$
右侧在两枚正标签分别展开，负侧保持共同窗 $w$，逐项非负。因 $\operatorname{av}_x f_x\le C\sqrt{g_s}U$，可先换第一枚正腿，再将另一枚正腿换成 $C U$，费用只看
$G(U,w)^2-\pi[z_U^2\bar z_w^2]/2$。交换两组后再用[同号标签的非负性](../blocktilt/inside.md#内侧再取一份纪录)换掉两个 $w$ 即得。取 $f_x=\delta_x$ 同样有末两项，$V_{f_x}=2/N$。

令
$$
             J_x=\frac{\pi[z_{f_x}^2\bar z_w^2]}{2L_{f_x}^2}.
$$
由[两团上界](../onset/pin.md#结论)允许各团内任意靠近或重合，得 $J_x\lesssim d_s/d_r$，单点版则为 $J_x\lesssim d_s$。选 $d_{f_x|w}\le C\Delta_s$ 的 $x$，由[两窗比较 (1)](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)得
$$
          J_x\gtrsim \frac{1}{1+V_{f_x}d_{f_x|w}/L_{f_x}^2}
                        \gtrsim\frac{1}{1+\Delta_s g_r/g_s}.
$$
这给 (1) 的首项。对单点用同页更强的 (2)，得
$$
              b_s\Delta_s\gtrsim
                    \pi[z_x^2\bar z_w^2]\,d_{\delta_x|w}
                               \gtrsim L_{\delta_x}^4\asymp g_s^2 .
$$
以下整图结论都可在固定窗的有限周期逼近上使用再送体积。

更精确地，由[实场定向 (1)](orient.md#结论)及 (3)，任意固定正整数 $p$ 有
$$
    0\le\operatorname{av}_x
      \left(1-\frac{\pi[z_{f_x}^p\bar z_w^p]}{p!\,L_{f_x}^p}\right)
         \le C_p(\Delta_s g_r/g_s)^{1/3}.                           \tag{4}
$$
这里没有假定普通磁窗的任一 Wick 极限。

## 与双弱腿的相对系数相接

假设 W。若 $r/s$ 有正底，用[固定紧倍率](rigid.md#分离词)即得 (2)。若 $r\ll s$ 且 $r$ 的磁核有[向外正则半径](../blocktilt/horizon.md#结论)，沿进一步子列取 $\theta=\lim d_s/d_r$。由[内窗上界](../blocktilt/inside.md#结论)有 $0\le\theta\le1$。此时
$$
         J_x\longrightarrow\theta\quad\text{在所取的 }x\text{ 上一致}.
                                                                    \tag{5}
$$
将 $x$ 平移至原点，用 $G(x,a)w_a/G(x,w)$ 在外盒独立抽两点 $a,b$。距离小于 $\epsilon s$ 的概率至多 $C\epsilon^3+o(1)$，每一对对 $J_x$ 的被积式至多 $1+o(1)$，这是用到普通行的紧倍率格差和同号亏损逐项非负。其余点对以[两枚分离远端 (11)](../blocktilt/residue.md#分离的两枚外点)取限，$\theta=0$ 时只用其上界。任一反例点列平移后仍符合相同位置条件，故一致。由 (4)、(5)，这组子列上还有
$$
           (1-d_s/d_r)_+^3\le C\Delta_s g_r/g_s+o(1).
$$

若没有向外正则条件，按[内侧再取纪录](../blocktilt/inside.md#内侧再取一份纪录)取 $l\ll r$，$d_l/d_r\to1$，且 $l$ 的极限有向外正则半径。该处的最大内缩档数可以任意慢地发散。在 (2) 的前提下，令其充分慢，使 $\Delta_s g_l/g_s\to0$，这只用每个固定倍率的普通核比较。对 $l,s$ 应用刚才的结论，再用 $d_l/d_r\to1$ 即得 (2)。

(2) 要求磁亏损与两层的普通磁核比值相配。即使亏损趋零，也没有把它外推到任意两层。
