# 任意固定同号表的逐层传递

**研究推导，待复核。** 三维零场最近邻单位球面，$N=3,4$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限。用 $z=s^1+\mathrm i s^2$，$C(P-Q)=\langle z_P\bar z_Q\rangle$，其中 $P,Q$ 是同样长的正标签表，可用非负窗或单点，允许重合。设 W，即磁场按自身方差归一后的全部极限满足四点 Wick 式。本页不需要二荷张量链。写
$$
        G(i,j)=C(i-j),\quad g_t=G(0,te_1),\quad
        X_t=\sum_{i\in[-t,t]^3}G(0,i),\qquad a_t=X_t/t^3 .
$$

## 结论

固定 $k\ge1$ 及一个数 $C_0$。设 $r\le s$ 是二进半径，在两端和中间的每个二进半径 $t$ 均有
$$
                           a_t\le C_0g_t .                          \tag{1}
$$
在每个 $t$ 任取一座边长与 $t$ 可比、中心离零至多 $O(t)$ 的实心格盒 $E_t$，固定可比常数，均匀概率记 $W_t$。对任意长 $k$ 的正表 $P$，可在每个 $E_t$ 选出一张概率窗 $p_t\le2W_t$，只依赖该盒和 $P$，使每个 $\epsilon>0$ 都有
$$
 \boxed{\qquad
      \frac{C(P-k W_s)}{g_s^k}
        \ge 2^{-k}\frac{C(P-k p_s)}{g_s^k}
        \gtrsim_\epsilon (r/s)^\epsilon
                       \frac{C(P-k p_r)}{g_r^k}.
      \qquad}                                                      \tag{2}
$$
$k p$ 表 $k$ 枚各自用磁窗 $p$ 的标签。常数不依赖 $P$。首先对充分大的 $r\ge r_\epsilon$ 使用 (2)。若 $r$ 更小且 $P$ 是固定有限区域内的格点表，也有相同结论，常数可依赖该区域。

特别地，若 (1) 在全部充分大的尺度成立，对任意固定整数 $k\ge1$，
$$
        \boxed{\qquad
         g_s^k s^{-\epsilon}\lesssim_{k,\epsilon}
               \langle z_0^k\bar z_{s e_1}^k\rangle
                                  \lesssim_k g_s^k .
                  \qquad}                                         \tag{3}
$$
这里 $s$ 也可取非二进整数。$k=2$ 时，二荷振幅比 $b_s/g_s$ 至多按任意小幂下降。$k=4$ 给出单点四荷的同类结论。若只知道一段 (1)，(2) 右侧一般保留实际起步量。

## 两种同时有界的边缘

在有限位置集 $E$ 上令 $n=|E|$。固定 $P$，对正概率 $p$ 定义
$$
       A(p)=C(P-kp),\qquad
       \pi_p(i)=p_i C(P-i-(k-1)p)/A(p).
$$
可只处理所有参与的中性矩严格正的情形。全格上这是由[有限连接路径](fourspread.md#四枚普通端的分布)给出的。考虑附加项后的极小值
$$
       \min_{p>0,\ \sum p_i=1}
             \left(\log A(p)-\frac{2k}{n}\sum_{i\in E}\log(n p_i)\right).
$$
$A$ 在闭单纯形上有正下界，故极小点存在。用 $\log p_i$ 作变量，驻点给 $k\pi_p(i)-2k/n+\lambda p_i=0$，求和得 $\lambda=k$。这样选出的 $p$ 满足
$$
                p_i+\pi_p(i)=2/n .                                 \tag{4}
$$
这就是各层的选择。按 $A(p)$ 的实际终点归一所得 $k$ 个位置的联合律 $\sigma_p$ 满足
$$
                    \sigma_p\le C_k \pi_p^{\otimes k}.              \tag{5}
$$
同[四枚普通端 (4)](fourspread.md#四枚普通端的分布)，将一处指定位置 $i$ 与另一份 $A(p)$ 交换，背景同为 $P$，所有可换回的都是 $p$。由[单标签交换 (3)](../../xy-cft/endpoint/groups.md#只指定一枚时)，其余位置可同时固定。逐个使用即得。

## 一步只需普通磁腿

固定任意大 $L$，设 $t\le u\le Lt$，$u$ 满足 (1)。记 $p=p_t,q=p_u$。这一步将证
$$
                  A(q)\ge c A(p) (g_u/a_t)^k ,                     \tag{6}
$$
其中 $c>0$ 与 $L$ 无关，所需起点 $t\ge t_L$ 可依赖 $L$。在这一小节内不要求 $t$ 本身满足 (1)。

对两张 $k$ 点表 $T,S$ 作记号 $p^T=\prod_{i\in T}p_i$。用[实际角内积 (5)](../../xy-cft/endpoint/angle.md#不损失外腿的真矩版)在每张实际 $Q$ 上取中介 $\sum_T p^T v_T$，再以 $q^Q$ 在 $Q$ 上将整个 Gram 矩阵求和。得
$$
 \begin{aligned}
     \left(\sum_T p^T C(P-T) C(kq-T)\right)^2
            &\le A(q)\,D ,\\
     D&=\sum_{T,S}p^T p^S C(T-S) C(P+kq-T-S).
 \end{aligned}                                                      \tag{7}
$$
这里每个 $Q$ 都只付一次 $q^Q$，中介位置在两份中同址。对取定的实际 $P$ 可直接使用该内积，窗标签则再按其非负权对矩阵求和。

对 $i\in E_t$，$G(q,i)\asymp g_u$。下界由 (1)、轴向对数凸和一范数下界，具体见[普通磁条件的固定倍率](../newton/directed.md#用有向反平均值约分)。上界用 $q\le 2W_u$、盒和及 (1)。由固定反号源 $\bar z_q$ 的[同号导数比](../reconnect/pin.md#钉点后的同号源)，
$$
               0\le C(kq-T)\le k!\prod_{i\in T}G(q,i).
$$
确实用未钉点的零场源 $\langle e^{z_v+\bar z_q}\rangle$，连续取 $T$ 中的导数，各次对数导数由未取其余导数的对应值上控。正负总荷匹配使左端相应导数为 $C(kq-T)/k!$。

两边之差对 $T$ 按 $W_t^{\otimes k}$ 平均为 $o_L(g_u^k)$，并对满足 $q\le2W_u$ 的任意选法一致。取 $u$ 级固定光滑正窗覆盖两盒，按方差归一，用[指定配对 (1)](../arrival/linear.md#结论)，$W_t,q$ 均至多为该窗乘 $C_L\sqrt{g_u}$，大窗亏损在 W 下趋零。所有 $k!$ 个复配对均为普通配对质量，故有该误差。结合 (4)、(5) 与差值非负，
$$
                \sum_T p^T C(P-T) C(kq-T)
                              \gtrsim A(p)g_u^k .                    \tag{8}
$$
这里先由每个 $G(q,i)$ 的统一下界确定常数，再按 $L$ 令亏损足够小。

为估计 $D$，用[共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)一次抽取全部 $P$，则
$$
        C(P+kq-T-S)\lesssim_k
          \sum_{I\sqcup J=T\sqcup S,\ |I|=k} C(P-I)C(kq-J).
$$
按标签身份分割。第二因子逐项至多 $C_k g_u^k$。第一因子乘 $p^I$ 后由 (4)、(5) 被 $C_k A(p)W_t^{\otimes k}$ 支配。余下 $p^J$ 也可由均匀概率积支配，这正是 (4) 同时控制两种边缘的用途。于是对 $C(T-S)$ 只须按全部 $2k$ 枚独立均匀位置求平均。结果至多 $C_k a_t^k$，由同号导数比及盒和即可。故
$$
                               D\lesssim_k A(p)g_u^k a_t^k.
$$
代入 (7)、(8) 得 (6)。

## 迭代与反射

在 (1) 下，(6) 使 $A(p_t)/g_t^k$ 每步只损失一个固定常数。选 $L=2^m$ 充分大，将整个区间分为至多 $1+m^{-1}\log_2(s/r)$ 步，每步倍率至多 $L$。即可把常数损失放入 $(r/s)^\epsilon$。较小的固定起点和固定区域内的格点表，可在 $t_L$ 以上第一个二进点起用，有限种表及有限多盒的中性矩皆严格正，吸收初段常数即可。由 $p_s\le2W_s$ 得 (2)。

对 (3)，令 $P=k\cdot0$，将终盒置于 $2s e_1$ 附近，边长取 $s/4$，以第一坐标为 $s/2$ 的面作反射，记反射为 $\theta$。则
$$
           C(P-kW_s)^2
              \le C(P-\theta P) C(kW_s-k\theta W_s)
              \lesssim_k C(P-\theta P)g_s^k .
$$
末项只用普通磁腿上界。由任意一个固定起点用 (2)，并把 $\epsilon$ 减半，即得 (3) 下界。上界同样是普通磁腿上界。非二进 $s$ 可将终盒改取在不小于 $s$ 的最近二进尺度，只将反射面放在 $s/2$，普通轴向固定倍率可比。

例如在 (1) 的一段 $r\le t\le s$ 上，若 $r$ 为[宽二荷纪录](../frame/rigid.md#分离词)，$P=2x+2y$，$|x|+|y|=O(r),\ |x-y|\asymp r$，可使 $E_r$ 中每点到 $x,y$ 都与 $r$ 同阶。则
$$
          \frac{\langle z_x^2 z_y^2\bar z_{W_s}^4\rangle}{g_s^2}
                   \gtrsim_\epsilon
                     (r/s)^\epsilon b_r^2 (g_s/g_r)^2 .
$$
因为 $p_r\le2W_r$，保留四枚普通端相互分离固定小比例的部分，所引分离 Wick 式给 $A(p_r)\gtrsim b_r^2 g_r^2$。若 $s$ 也是宽纪录，右侧至少为 $c_\epsilon (r/s)^\epsilon b_s^2$，见[单向荷比](../twoplane/regular.md#结论)。与[实场的双二荷下界](charged.md)相比，此处没有亏损乘尺度比的限制，但需要中间的 (1)，并损失任意小幂。

(6) 对给定任意固定倍率只要求终端有普通磁条件，且以 $a_t$ 作起点的单位。这里只在可按有界倍率选出全程满足 (1) 的结点时完成迭代。两端各自为宽二荷纪录尚不足以保证这项前提。
