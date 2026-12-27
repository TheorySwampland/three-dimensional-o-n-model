# 超过包络的长尾迫使真实终点余图行和比路长多一个发散因子

研究推导，待复核。用[一枚真端点](reach.md)的三、四分量实际活动路、起点均匀的归一化概率。先读完整步列 $v_0,\ldots,v_D$，还保留[真实停留时间](../turn/length.md#两个标记)。记第 $j$ 次停留结束后的物理余图为 $p^j$，$\omega_j$ 为到此的步列和停留，$0\le j\le D$。下文余图采用单实色单位
$$
       k^p_{xl}=\langle p_x X_x\,p_l X_l\rangle_p,\qquad
       S^p_x=\sum_l k^p_{xl},\qquad
       U(\omega_j)=\gamma\sum_{x\sim v_j} S^{p^j}_x .
$$
$X$ 是活动实色，$\gamma$ 是活动键强。写 $U=U(\omega_D)$，仍以 $S$ 表[一枚真端点](reach.md)中的复腿行和，原图单实色行和为 $S/2$。不对余图行和作单调假设。

## 终点真有续路时的改权

任一非负前缀读数 $F$ 有精确式
$$
      \boxed{\qquad
          \mathbf E\sum_{j=0}^{D-1} F(\omega_j)
                    =\mathbf E[U F(\omega_D)] .
       \qquad}                                                       \tag{1}
$$
实际权用[球内时间](../turn/length.md#两个标记)。对 $N$ 维把每次停留取 $dt$，总余额为 $p_i^2/2$。在 $\omega_j$ 处允许终止，前缀就是一步列终点权。若要求再走，下一步给 $\gamma$，再从 $x$ 到 $\Sigma$ 的所有步列和完整停留之和正是 $S^{p^j}_x$。初末真空比及半径幂相消，因为在一处累计 $k$ 份停留后，$\sum t$ 的 Lebesgue 单纯形因子乘 $(1-2\sum t)^{N/2-1}$ 与该页 $B_k$ 相同。即便新路重访旧点亦然。对终止权求和即为 (1)。注意 $U$ 在末次停留**之后**取邻点，直接使用终点自身的余图行和并不给这条离散恒等式。

特别有 $\mathbf E U=\mathbf E D$ 及
$$
            \mathbf E D^2=2\mathbf E[D U]+\mathbf E D .
$$
$\mathbf E[(D-t)_+]=\mathbf E[U\mathbf1_{\{D\ge t\}}]$ 对全部整数 $t\ge0$ 成立。下面缩小右边真正需要控制的样本。

## 只取具有许多近端对的前缀

记
$$
 \begin{aligned}
   M(\omega_j)&=\#\{a<b<j:\ |v_b-v_j|\le |v_a-v_b|\},\\
              G(\omega_j)&=\{M(\omega_j)\ge c_0 j^2\},\qquad
              G=G(\omega_D).
 \end{aligned}
$$
$c_0>0$ 是足够小的绝对常数。由[一枚真端点 (3)](reach.md#割口之间的距离)，
$$
      \boxed{\qquad
        \mathbf E[D^2\mathbf1_G]\lesssim (\theta S)^2 .
           \qquad}                                                  \tag{2}
$$
同时对 $s\ge16,\ p\ge1$ 固定，
$$
       \boxed{\qquad
       \mathbf E[D^p\mathbf1_{\{D\ge2s\}}]
             \le C_p\,\mathbf E[D^{p-1} U\mathbf1_{\{D\ge s\}\cap G}] .
            \qquad}                                                 \tag{3}
$$
因此路径在其自身的真终点附近有许多对时，原律的二次矩已经足够。整条路径的无权二次矩和一次尾，只需要对同一事件用 $U$ 再改权。

为证 (3)，固定一份长度 $d\ge2s$ 的步列，在
$$
  \frac d8\le a\le \frac d4,\quad
  \frac{3d}8\le b\le \frac{5d}8,\quad
  \frac{3d}4\le j\le\frac{7d}8
$$
内取三枚编号。若 $|v_b-v_j|\le |v_a-v_b|$，就在 $j$ 处的 $M$ 中计数。否则反读，在 $d-a$ 的 $M$ 中计数。总数至少 $c d^3$，每处至多 $d^2$。去掉 $G$ 不成立的前缀只损失至多 $2c_0 d^3$，故两种方向合计至少有 $c' d$ 枚满足 $G$ 的前缀，前缀步数在 $[3d/4,7d/8]$ 内。对它们乘前缀步数的 $p-1$ 次方，按反向同律和 (1) 即得 (3)。这一计数不需三个空间距离可比。

## 超过自身路长的因子

记 $m=\theta S$，在实际邻域有 $m\gtrsim1$。由 (2)–(3)，$s\ge16,\ z>0$ 时
$$
     \mathbf E[D\mathbf1_{\{D\ge2s\}}]
         \le C z m^2/s^2
                + C\mathbf E[U\mathbf1_{\{D\ge s,\ U>z\}\cap G}].
                                                                    \tag{4}
$$
因此若某列上 $s/m\to\infty$，左边至少 $c m$，则取 $z=c_1 s^2/m$，必有
$$
             \mathbf E[U\mathbf1_{\{D\ge s,\ U>c_1s^2/m\}\cap G}]
                                       \gtrsim m .
$$
还可同时要求 $U>c_1 s D/m$，因为 $D\ge s$ 时用 $U\le c_1 sD/m$ 的部分至多付
$C c_1\mathbf E[D^2\mathbf1_G]/m$。写 $\epsilon=m/s\to0$，于是
$$
  \boxed{\qquad
     \mathbf E\left[U\mathbf1_{\{D\ge s,\ U>cD/\epsilon\}\cap G}\right]
                            \gtrsim m .
     \qquad}                                                       \tag{5}
$$
此处 $\mathbf E U\asymp m$，因而整份续路质量要有固定比例来自 $U\gtrsim m/\epsilon^2$ 的前缀。这些前缀未改权的概率由 (2) 至多为 $C\epsilon^2$。在 (5) 还可以只计续路步数在 $[D/7,D/3]$ 中的部分，$U$ 的上门槛测试仍读全行和。确实 (3) 中的 $j$ 或 $d-a$ 正落在所需区间，移除小 $U$ 时再用全部续路。

对二次矩本身，(2)–(3) 也给任意常数 $B>0$ 下
$$
             \mathbf E D^2
                \lesssim (1+B)m^2+
                     \mathbf E[D U\mathbf1_{\{U>B D\}\cap G}].
$$
余图行和只读当前终点的六个邻点。不要求对所有位置的所有图统一控制。尚未排除上述必要放大。

## 首次倍增的尺度

在[平均步数宽度检验](width.md#若相界比平均步数倒数还窄)的 $\chi_{Q_L}=2\chi_0$ 处，若同一包络适用于全段，则由[一阶场路等式及弱腿界 (1)–(3)](../stream/packet.md)有
$$
           \chi_0\le C Q_L\theta\chi_0^2 .
$$
因此中间位置 $m=\theta S\asymp\theta\chi_0$ 必须满足 $Q_L m\gtrsim1$。若 $Q_L L_*\to0$，相应的 $m/L_*$ 已经发散。上述长尾检验的条件 $s/m\to\infty$ 不能由 $s\asymp1/Q_L$ 得到。若再假设 $m=O(L_*)$，仅一阶比较已排除 $Q_L L_*\to0$，不需要 (5)。
