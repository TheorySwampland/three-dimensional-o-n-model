# 单个活动传到整壁后只留一项非磁三次主部

**原格研究推导，待复核。** 使用[实际反例列](../activation/velocity.md)，写 $d\downarrow0,\ L=\log(\mathrm e/d),\ \gamma=\rho/2\ge1$。物理单位先取提出活动的那层实际字母格宽，$t(s)$ 是半宽 $s$ 对应的原格对数时刻。$W_h(t)$ 为[实际定标的同一列](../extended/moving.md#结论)，$P_{\rm m},P_{\rm x}$ 为磁和非磁投影。壁范数 $m_s$ 均按四倍自由盒的一阶，保留真实条件预测。整段工作在任意预给的固定倍数 $L$ 内，必要时先把这份倍数取得充分大。

## 结论

给定 $0<\alpha<1/200$，取 $R\asymp d^{-\alpha}$。存在 $\kappa>0$，可预先取充分小的 $\xi>0$。设 $Z$ 为模至多二、支在半宽 $d^{-\xi}$ 的实函数，允许局部私有处理。假设在下文的 $\ell\asymp d^{-\beta/2}$ 处
$$
                              m_\ell(Z)\le C d^{1/8}.
$$
例如取[分量活动](../gas/component.md#各位置的权)的一项 $Z=z_0$，或 $|z_0|$，以及 $Z=\mathbf1_{\{1+z_0\le d^J\}}$，$J>0$ 固定。确实大于 $2d^{1/2}$ 的活动由一只半宽对数幂的 $D_0$ 上盖，$q(D_0)\le d^{1/4}$，按[真实二阶起步 (4)](../equator/remainder.md#一枚外部乘子)即可。常数二在末层分量上逐值成立，含同一分量的随机选位。

可取有限 $h_0>3$ 及实际系数 $b_h\in P_{\rm m} V_h,\ f\in P_{\rm x}V_3$，使对任一固定 $c>0$，
$$
 \boxed{\begin{aligned}
  m_{cR}\left(Z-\sum_{h\le h_0}W_h(t(R))b_h-
                          R^{-3}W_3(t(R)) f\right)
                           &\le C_c R^{-3}d^{\gamma+\kappa},\\
   \sum_h |b_h|&\le d^{1/9},\qquad |f|\le d^{\gamma-\kappa/4}.
 \end{aligned}}                                                     \tag{1}
$$
同一份 $b_h$ 也能换成支在 $cR$ 壁以内的实际读数 $Y_c$，使
$$
       \|Y_c\|_\infty\le d^{1/10},\qquad
        m_{cR}\left(Y_c-\sum_h W_h(t(R))b_h\right)
                               \le R^{-3} d^{\gamma+2\kappa} .       \tag{2}
$$
本次先定 $\alpha$，再定空间幂、能带和所有比较精度。$c$ 可预定任一有限名单。$f$ 是完整非磁三次层，未对单个不许出现的轨道先作定量截断。若 $|f|\ge d^{\gamma+\kappa/2}$，则 $f/|f|$ 的任一极限只含允许的非磁三次正底，详见下文。

## 三只计费壁和同一份高带

令 $\Delta\in(0,1]$ 不大于三与其它能量的最小正间隙，取
$$
  \kappa=\alpha\Delta/100,\quad
  h_0>4+4(\gamma+2)/\alpha,\quad
  \epsilon<\kappa/100,\qquad
             0<\beta<\epsilon/(10(h_0+4)),\qquad \xi<\beta/10.
$$
先定这些常数。取 $\ell\asymp d^{-\beta/2},\ r\asymp d^{-\beta},\
R'\asymp d^{-2\alpha}$。各壁可取到固定整步，或最后的 $R,R'$ 只补一个有界倍率。在[小一阶的完整能带 (2)](../extended/small.md#一组真一阶很小的初端制备)取足够高的固定截止 $D$，以共同的末壁读数确定 $Z$ 在初端的系数。给每个 $s\in\{r,R,R'\}$ 记换算到该处的系数为 $a_h(s)$。有
$$
 \begin{aligned}
   m_{s}\left(Z-\sum_{h\le D}W_h(t(s))a_h(s)\right)
                                    &\le d^{2\gamma+2},\\
   a_h(s)&=(s/r)^{-h}T_h(t(r),\log(s/r))a_h(r),\\
                   \sum_{h\le D}|a_h(r)|&\le C d^{1/8-o(1)} .
 \end{aligned}                                                      \tag{3}
$$
这里 $T_h$ 是能级换算矩阵。第一式只须在 $r$ 获得，再以相同的初端行传下去，亦可用于 $cR,cR'$，常数改变。理由是留给高带消去的 $\log(r/\ell)$ 有固定正比例 $L$。取 $D$ 使最后保留能量 $d_*$ 满足 $\beta d_*/2>2\gamma+4$，用[扣尽低层后的衰减](../extended/terminal.md#扣尽全带后的衰减)的高截止形式即可。在其余壁上 $W_h$ 按同一份实际读数准确换算，因此固定末壁行不重新拟合。最后一式由初端行有界和 $T_h^{\pm1}$ 在整段至多 $d^{-o(1)}$。所有带在固定后可同时再用[实际分块](../activation/block.md#对真实列和换算的结论)，其证明内部所需更高的辅助截止可另选，目标至少取到本次 $D$。定标的左逆同时按该文要求取。若另加辅助能级，原有低能列和检验保持原选择。

在 $r$ 处用[外测的两组 (1)–(2)](../activation/split.md#外测给一份有界投影)测到 $D$。非磁行直接配 $Z$ 由模界乘真一阶，绝对值至多 $d^{\gamma-\epsilon}$。代入 (3)，用共同有界逆及[分块 (4)](../activation/block.md#对真实列和换算的结论)，得到
$$
         \sum_{h\le D}|P_{\rm x}a_h(r)|\le C d^{\gamma-2\epsilon}.
$$
若该投影在更高辅助带上取，也可直接使用它给出的非磁外行。具体地，配实际 $W_h(t(r))P_{\rm m}$ 时，先在 $r$ 壁按分块 (4) 换成模至多 $d^{-\epsilon}$ 的测试，原误差付 $C d^{\gamma-\epsilon}$，余下乘外行真一阶。配至 $D$ 的非磁列时，直接用本组外行在非磁子矩阵上的有界左逆。因此不要求 (3) 把更高的辅助带也恢复。

将[单步交叉块 (4)](../activation/block.md#对真实列和换算的结论)沿 $O(L)$ 个有界步望远镜，以整段及任意子段的两向范数 $d^{-o(1)}$ 作上盖，有
$$
     \|[P_{\rm m},T_h(t(r),\log(s/r))]\|
                                         \le d^{\gamma-2\epsilon}.
$$
故对 $s=R,R'$，
$$
  |P_{\rm x} a_h(s)|\le (s/r)^{-h}d^{\gamma-3\epsilon},\qquad
  |a_h(s)|\le (s/r)^{-h}d^{1/8-o(1)} .                               \tag{4}
$$
所有 $h>h_0$ 按第二项，总费用至多 $s^{-3}d^{\gamma+10\kappa}$。$3<h\le h_0$ 的非磁部分按第一项，多出 $(s/r)^{-\Delta}$，抵消 $r^3$ 后仍有同一上盖。$h\le h_0$ 的磁部分按第二项与分块 (4) 的实际模界、自由一阶误差相乘，得到
$$
 \begin{aligned}
   \|Y_{s,c}\|_\infty&\le d^{1/10},\\
     m_{cs}\left(
       Z-Y_{s,c}-\sum_{h\le3} W_h(t(s))P_{\rm x}a_h(s)\right)
                                   &\le s^{-3}d^{\gamma+5\kappa}.
 \end{aligned}                                                      \tag{5}
$$
可将 $Y_{s,c}$ 取在 $cs$ 的足够小固定倍壁上，先在那里作 (2) 型近似，再向外真预测。这里 $s^3\le C d^{-6\alpha}$，且 $6\alpha+10\kappa+\epsilon<1/9$。将 $Y_{s,c}$ 还原为 $W_h P_{\rm m}a_h(s)$，(5) 的误差仍成立。对三次非磁列本身，(4) 给
$$
                           s^3 |P_{\rm x}a_3(s)|
                                          \le d^{\gamma-\kappa/4}.
$$

## 再向外一次排除低带

若 $R^3 \sum_{h<3}|P_{\rm x} a_h(R)|>d^{\gamma+2\kappa}$，在子列取一枚最大的 $h<3$。由同一份换算到 $R'$，有
$$
  (R')^3 |P_{\rm x}a_h(R')|
    \ge (R'/R)^{3-h}
       \left(d^{o(1)}R^3|P_{\rm x}a_h(R)|
                        -C R^3 d^{\gamma-2\epsilon}
                                                  |P_{\rm m}a_h(R)|\right)
    \ge d^{\gamma-10\kappa}.
$$
第一行先对纯非磁输入用整段逆范数的下界，再以交叉块上盖扣掉落到磁端的部分。有 $R^3|P_{\rm m}a_h(R)|\le d^{1/9-3\alpha}$，故后一误差可吸收。第二行只用 $3-h\ge\Delta$。

以 $D'=\sum_{h<3}|P_{\rm x}a_h(R')|$ 归一，在 $R'$ 单位看 $(Z-Y_{R',c})/D'$。由 (5) 其 $m$ 有界，非磁三次和余项均消失。其真上确界至多 $C(R')^3d^{-\gamma+10\kappa}$。按实际列定义，在固定更大球的物理向量就是一组不全为零的纯非磁低带点的和。这也可只在固定远热面读，用[有限能带热化的单射](../fixed/board.md#结论)和同时切盒估计 (5) 的误差。由于访问右端余量除以 $L$ 趋向无穷，这一读数违反[有限高度消去 (1)](../extended/admissible.md#结论)。所以
$$
                 R^3\sum_{h<3}|P_{\rm x} a_h(R)|
                                                  \le d^{\gamma+2\kappa}.
$$
取 $b_h=P_{\rm m}a_h(R)$，$f=R^3 P_{\rm x}a_3(R)$，在 (5) 取 $s=R$ 即得 (1)–(2)。若 $|f|\ge d^{\gamma+\kappa/2}$，用 $(Z-Y_{R,c})R^3/|f|$ 代替上述归一，极限只留非磁三次层。同一有限高度定理消去一切底能低于三或单轨道能生成此种荷的分量。其余三次层便只含单重正底。

若没有 $m_\ell(Z)$ 的小量，磁列扣除误差未必压到主项以下。后续[平移与真截幅](activity.md)另用活动在整表上的分离。
