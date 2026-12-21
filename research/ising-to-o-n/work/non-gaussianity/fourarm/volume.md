# 普通根闭迹在读过的步列附近不能再付很多时间

**研究推导，待复核。** 采用[普通桥的任意停止](../clock/volume.md)中的三维自由 XY、W、无纯接触及普通上纪录。$x=0$，$g_r,b_r^2$ 为普通二点和二荷二点的全格轴值，$m_R=R^3 b_R$。令
$$
                D=\{i:cR\le |i-x|_\infty\le C R\}
$$
为固定倍数的壳。$\mu_{xx}$ 是带正负普通端的根闭迹，质量一。允许在任意到达步停止，不预读本次终止与否及新的份额，允许独立随机性。$\mathcal P$ 是已读步列含停点，$T_i^+$ 是停后的实际时间。未停时下列读数为零。有限自由盒先计算，再取穷竭上极限。

## 结论

有常数 $\kappa>0$ 使
$$
       \boxed{\quad
       \frac1{b_R m_R}\int\!
            \sum_{\substack{i\in D\\\operatorname{dist}(i,\mathcal P)\le r}}
                        T_i^+\,d\mu_{xx}
                \lesssim ((1+r)/R)^\kappa\qquad(0\le r\le R).
          \quad}                                                    \tag{1}
$$
也可对任意停下时选定的 $E\subset D$ 用
$$
      \frac1{b_R m_R}\int T_E^+\,d\mu_{xx}
          \lesssim
             \left(R^{-1}+\frac{\int |E|\mathbf1_{\{T_D>0\}}
                               \,d\mu_{xx}}{R^3b_R}\right)^{\kappa/2}.
                                                                    \tag{2}
$$
$T_D$ 用全程，右边可取盒上极限。可取很小的绝对幂，例如 $\kappa=1/100$。普通端点重合时分母中的 $b_R$ 很重要。直接将给定两枚分离端点的格点界用在根闭迹上会丢掉这个量级。

## 根闭迹碰到远处小盒

若 $|z-x|\asymp R$，$8(l+1)\le |z-x|$，则对 $V=z+Q_l$，
$$
                \mu_{xx}\{\gamma\cap V\ne\varnothing\}
                    \lesssim b_R\sqrt{(1+l)/R}.                     \tag{3}
$$
事实上[条件实场比较 (5)](../../continuity/real-wick.md#反射图和二阶球谐)在取反射以前即可给出左边至多
$\mathbb E|\mathbb E[z_x^2\mid s_V]|$。这一步只用给定 $V$ 后排除所有场腿即排除碰到 $V$，$V$ 不必是一张面。有限集的条件读数过自由极限同[普通桥小盒](../transport/box.md)。对 $V$ 上任意中心化二范数一的复测试 $F$，取最大坐标方向中间整面 $\vartheta$，则反射 Cauchy 及[块最大相关](../../continuity/maximal.md)给
$$
   |\langle F z_x^2\rangle|^2
        \le \langle\bar F\,\vartheta F\rangle\, C(2x-2\vartheta x)
        \lesssim ((1+l)/R) b_R^2 .
$$
取上确界得 (3)。还用[根闭迹触面](../interior/root.md#完整的两条路)和[时间矩 (1)](../interior/root.md#同号的两枚根标签)给出的
$$
         \mu_{xx}\{T_D>0\}\lesssim b_R,\qquad
           \int T_D^p\,d\mu_{xx}\lesssim_p b_R m_R^p
                       \qquad(p\ge1).                               \tag{4}
$$

## 已读步列留有空隙时

取 $R^{-1/2}\le d\le c_0$，$c_0$ 充分小。先令 $E\subset D$ 在停下时已知，满足
$$
       \operatorname{dist}(E,\mathcal P)\ge dR,\qquad
                   |E|\le R^3 d^{1/4} .
$$
以下证明 $\int T_E^+\,d\mu_{xx}\lesssim d^{1/32} b_R m_R$。置
$$
      s=\lfloor c_1 dR\rfloor,\qquad
      l=\lfloor R d^{1/32}\rfloor,\qquad p=257 .
$$
可缩小 $c_0,c_1$ 使 $s\ll l\ll cR$，小 $R$ 由 (4) 吸收。在 $E$ 上按停后实际时间独立抽 $p$ 个标记。若互距至少 $l$ 的概率不足一半，则 $T_E^+$ 至多是全程某一边长 $O(l)$ 的格胞时间的 $C_p$ 倍。按固定网格并计入邻胞，可用 $O((R/l)^3)$ 个胞。对每一胞 $V$，
$$
                         \int T_V^p\,d\mu_{xx}\lesssim_p b_l m_l^p.
$$
用[普通根的分格](../interior/root.md#分格)从 $l$ 开始，因根始终在盒外且距离至少 $l$，使该证明中所有分离字上界仍成立。分格内部可用全区间比较的 $\rho_*<3$，先证足够高的奇数阶，再用一次矩插值。由顶层的 $b_l/b_R\lesssim(R/l)^{7/4}$，这些胞的最大时间在 $\mathbf1_{\{T_D>0\}}\,d\mu_{xx}/b_R$ 下一次矩至多
$$
       C_p m_R(l/R)^{5/4-19/(4p)}\lesssim m_R d^{1/32}.
$$

## 同时转移停点和闭迹的末端

现在只需估计分离的 $p$ 个标记。令 $u$ 为停点，$\nu$ 是从 $x$ 读到停点的前缀测度，不含真实尾端。用 $C_*(P)$ 记当前图的整数荷矩，带上各枚外腿自己的剩余半径。用[任意停时的两次切口](../clock/volume.md#有空隙时)的同一规则，此处取**奇数次**，得到的上界是固定倍的
$$
   \int\sum_{y_1,\ldots,y_p\in E}^{*}
       C_*(P)\,d\nu,\qquad
                P=2\sum_i \sigma_i y_i-u-x ,
             \quad \sigma_i=\pm1,\quad\sum_i\sigma_i=1 .
                                                                    \tag{5}
$$
须对有限种符号求和，星号要求互距至少 $l$。两枚普通负端中一枚是原起点 $x$。设 $I=\{i:\sigma_i=1\}$，$k=|I|$，对每个 $i\in I$ 置 $z_i=y_i+s e_1$，取 $Q=\sum_{i\in I}(y_i-z_i)$。每个偶极的充分大固定倍数盒都在未动区，故 $C_*(Q)\gtrsim_p g_s^k$，同[两个弱端的辅助表](pair.md#同时交换两枚弱端)。两枚弱端 $u,x$ 同时在差方向反向开迹，到达两枚不同标签 $\xi,\zeta\in\{y_i,z_i:i\in I\}$。记其中 $y_i$ 的个数为 $q$。两输出是
$$
          P'=P+u+x-\xi-\zeta,\qquad
          Q'=Q+\xi+\zeta-u-x .
$$
端点半径中 $u,x$ 各保留一次；若二者重合则保留两次。其它位置未用时间。

记 $B_j$ 是[普通桥的平滑二荷](../../large-charge/finitebridge.md#结论)，有
$B_s\gtrsim b_s,\ B_l\gtrsim b_l$，且 $B_j\lesssim b_R(R/j)^{7/4}$ 于 $j\le R$。最后一式由普通上纪录和[区间荷比](../spectrum/transfer.md#普通二点与荷二的区间比较)在指数严格小于 $7/4$ 时得到。$P'$ 有 $p-q$ 枚二荷和两枚普通端，后者互距至少 $s$。二荷中至多两枚有其它标签在 $l/2$ 内，其余最近距离至少 $l/2$。由[在最长边断开欧拉路 (4)](../../large-charge/finitebridge.md#在最长边断开欧拉路)及固定倍率比较，
$$
          C_*(P')\lesssim_p g_s\, B_l^{p-q-2}B_s^2 .                 \tag{6}
$$
若近碰撞的二荷不足两枚，使用 $B_l\lesssim B_s$。此比较直接由定义及 $b_j$ 不增。

$Q'$ 有 $q$ 枚正二荷、$k-q$ 枚普通正端和负端 $u,x$ 及剩下的 $z_i$。按[右输出的两条弱链](pair.md#右输出的两条弱链)保留与弱端相连的路径，所碰每一枚二荷的另一路也保留。若两条弱链去同一枚二荷，去掉其它路径付 $C_p b_s^{q-1}g_s^{k-1}$；否则设去到的二荷数为 $j=0,1,2$，去掉其余路径付 $C_p b_s^{q-j}g_s^{k-2}$。**不对弱端分别估计。** 在保留部分，将 $u$ 作为前缀的接续端，另一枚 $x$ 负腿直接保留。把 $d\nu$ 积回，恢复的表有一枚 $-2x$。这是[停时换端](../clock/active.md#截止到任一前缀)对另加一枚同号根腿的原式，$x$ 的剩余半径正好是第二腿的因子。放开停时及连接限制只会增加质量。两种情形所得全格上界分别为
$$
                     C b_s^2,\qquad C_p b_s^{j+1}g_s.
$$
第二式是 $j+1$ 枚二荷及两枚普通端的[分离字上界](../interiorbox/power.md#一个分离上界)，全体标签位置互距至少 $s$。特别是 $j=2$ 时两枚普通端都是辅助负端，位置仍不同。

积分恢复前至多要保留四个 $y_i$ 的坐标，因为 $z_i$ 已由 $y_i$ 决定。每个保留坐标按整个 $D$ 求和，未保留坐标先各付 $R^3d^{1/4}$ 再作上述恢复。拼合 (6) 及 $C_*(Q)$ 的下界，(5) 除以 $b_R m_R^p$ 后至多
$$
  C_p d^{(p-4)/4}
      \frac{B_l^{p-q-2} B_s^2 b_s^{q+1}}{b_R^{p+1}}
   \lesssim_p d^{(p-4)/4-7p/128-35/4}
   \le C_p d^{p/32}.
$$
以 (4) 的命中质量开 $p$ 次根，连同碰撞部分即得留有空隙时的上界。

## 去掉空隙

取 $d_0$ 为不小于 $R^{-1/2}$ 的最小二进数。在 $\operatorname{dist}(i,\mathcal P)$ 介于 $dR$ 与 $2dR$ 的每个二进层，按 (3) 有该集合的基数积分至多 $C b_R R^3\sqrt d$。故删去基数大于 $R^3d^{1/4}$ 的记录，对一次时间矩只损失 $C b_R m_R d^{1/8}$，由 (4) 及 Cauchy。剩下用前面已证的上界。最窄的 $\operatorname{dist}(i,\mathcal P)\le d_0 R$ 层先同样删去基数过大的记录，再照[最窄层截断](../clock/volume.md#最窄的一层)处理。具体地，停点离 $x$ 超过 $R^2$ 的记录由根闭迹触面及 $b_{R^2}/b_R\lesssim R^{-1}$ 去掉。停点在此范围则 $\int d\nu\lesssim R^6$，按停点最后一条入边截断即可。对留下的集合，用[任意削弱图的集合矩 (3)](../../large-charge/finitebridge.md#结论)取 $p=300$。后段高次矩除以 $b_R m_R^p$ 后至多
$$
              C_p R^8(d_0^{5/48})^p ,
$$
这里用 $b_R\gtrsim R^{-2}$、$m(l)/m_R\lesssim(l/R)^{5/4}$ 于上述平滑二荷的时间尺度，且集合的等体积半径至多 $C R d_0^{1/12}$。用 (4) 的命中质量开根后足够。二进求和得到 (1)。

对 (2) 取 $d$ 为 $d_0$ 与右侧平均体积比例中较大者，先去掉距前缀小于 $dR$ 的部分。其余部分按 $d$ 的空隙证明，过大的集合仍只在 $T_D>0$ 上使用 (4)。有界大的 $d$ 用 (4) 本身。故可取所列指数。
