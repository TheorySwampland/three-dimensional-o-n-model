# 全周期二荷的行和及一列共同半径

**原格定理，研究推导待复核。** 沿用[周期盒平方和](image.md)的假设及记号，$\chi_h$ 均指当前周期盒的横向行和，$S_x=\sin(2\theta_x)$。以 $A_j=j^3[p_j(0)-p(0)]$ 记边长为 $j$ 的立方压强余项。取 $A\ge1+A_{n/1024}$、$q=Vhm\lesssim A\lesssim n^\gamma$，固定 $0<\gamma<1$，$h\ge0$。则有固定 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
       \sum_{x,y}\langle S_x S_y\rangle_h
             &\lesssim n^{-\delta}\,[V\mathcal B_n+A\chi_h^2],\\
       \sum_{x,y} B_0(x,y)&\lesssim n^{-\delta}\chi_h^2 .
 \end{aligned}}                                                       \tag{1}
$$
这里 $\mathcal B_n$ 是全格零场普通点积的平方和，$B_0(x,y)$ 是实际横向桥在原点的[一访](bridge.md)。第二行在 $h>0$ 也就是本周期盒同点二荷至多 $C n^{-\delta}m^2$，因为 $B_0(h,h)=\langle\cos(2\theta_0)\rangle_h$。第二行只要求 $0\le h\le n^{-1}$，无需 $A,q$ 上界。

存在共同的二进长度列 $n\to\infty$，在三只周期盒**同时**满足
$$
 \boxed{\begin{aligned}
      1+A_{n/1024}&\lesssim 1+A_n,\\
      \sum_{x,y}\langle S_x S_y\rangle_0
                 &\lesssim n^{-\delta'}(1+A_n)\chi_0^2
 \end{aligned}}                                                       \tag{2}
$$
其中 $\delta'>0$。在同一列允许 $q\lesssim 1+A_n$ 且 $(1+q)^2\lesssim 1+A_n$ 时，(2) 第二式可左右同时换为当前 $h$ 的量。$q$ 的限制还可以放宽右侧一个充分小的半径幂，适当缩小 $\delta'$。在 $q\asymp A_n$ 的大剂量下，[远隔两段的估计](remote.md)不需要这些附加限制。

## 小窗换位

令 $\lambda$ 同时满足[横向桥 (1)](bridge.md)和[局部最大值](image.md#局部最大值)的要求，取前者的增长纪录 $s$。用 $\operatorname{av}_{z\sim x}$ 表壳平均。由[有限图换位 (3)](remote.md#将两端同点的切口换为普通桥上的一访)，对任意非负 $f$，
$$
    B_x(f,f)\lesssim a_s^{-1}\operatorname{av}_{z\sim x}
                                      K_h(x,f) B_x(f,z).
                                                                    \tag{3}
$$
先取 $f=\mathbf1$，则 $K_h(x,f)=\chi_h$。对 $x$ 平均后由平移不变性左边就是 $B_0(\mathbf1,\mathbf1)$。右边交换 $x,z$ 及平均的次序，先对每个 $y$ 用小窗访问再求和，给出
$$
        B_0(\mathbf1,\mathbf1)
           \lesssim n^{-\delta_0}\chi_h\sum_y K_h(0,y)^{1-1/p}
           \lesssim n^{-\delta_0+3/p}\chi_h^2 .
$$
$\delta_0$ 是小窗增益，$p$ 是任意充分大的固定偶数。这里仅用 $\chi_h\gtrsim1$。因此 (1) 第二行成立。

再在 (3) 取 $f$ 为点 $y$，把 $K_h(x,y)$ 用 $(M_s k)(y-z)$ 上盖。对全体 $x,y$ 求和，先在 $x$ 上读取小窗访问：
$$
 \begin{aligned}
       \sum_{x,y} B_x(y,y)
           &\lesssim n^{-\delta_0}
                 \sum_{z,y}(M_s k)(y-z)K_h(z,y)^{1-1/p}\\
           &\lesssim n^{-\delta_0+3/p}
                         \big[V\mathcal B_n+A\chi_h^2\big].
 \end{aligned}
$$
末步用 Cauchy、至多 $V^2$ 个点对及[平方和 (1)](image.md)。按[全图开路端 (6)](remote.md#开路端的贡献)，余下至多再付 $C m^2 V B_0(\mathbf1,\mathbf1)$，已由第二行覆盖。该分解在 $x=y$ 时仍只需四个有编号的真实腿。取 $3/p<\delta_0/2$，得 (1)。

## 让普通平方和与立方压强兼容

由[普通增长纪录 (3)](../drift/record.md#全部前缀)取 $r\to\infty$，满足 $X_l/X_r\le(l/r)^{3/2+\epsilon}$ 对 $1\le l\le r$ 成立，$X_l=\sum_{Q_l}G$。则
$$
             \mathcal B_r\lesssim X_r^2/r^3,\qquad
             \chi_0(n)\gtrsim X_r\quad(n\ge C_*r)
                                                                    \tag{4}
$$
对三只周期盒成立。第一项用 $G(v)\lesssim X_l/l^3$ 于半径 $l$ 的二进壳，按 $\epsilon>0$ 求和即可。第二项仅用一个固定大盒。具体地，对于 $|v|_\infty\le r$，在全格零场用六个距原点 $L=\lfloor C_* r/4\rfloor$ 的整面，触及任一面的桥量由[混合触面界](../../embedding/association/probe-mirror.md#混合界)至多为 $C G(L e_1)$。可对每一个镜面分别取对称自由盒再送极限；为在同一图对六个面并界，下面给出共同逼近。

取边长 $4L$ 的周期立方体，以每个坐标的 $\pm L$ 为一组镜面，或取边长为 $4L$ 任意大整数倍的周期立方体，仍以过 $L$ 或 $-L$ 的面及相应对面作一组。给定 $L$，在同一只大环面对[有场触面量 (2)](image.md#保留纵场的触面量)作六次并界，避面部分至多为半径 $L-1$ 的自由盒零场二点。送大环面边长趋于无穷，涉及的有限位置普通二点收敛到临界自由值。确实条件化外面，利用[全正比较及场增量](bridge.md#小窗与真实边界)，全正和自由的差由内点到越来越远边界的磁化乘积控制，趋于零。故
$$
     G(v)\le G^{Q_{L-1}}(0,v) + C G(L e_1).
$$
按[固定半径位置比较和滑动红外](../../infrared/scale.md)，$G(L e_1)\lesssim X_L/L^3\lesssim(r/L) X_r/r^3$。选固定的 $C_*$ 足够大，对全部 $v$ 求和后自由盒保留固定比例。该盒嵌入任意 $n\ge C_*r$ 的三只环面，以 Ginibre 增边即得 (4)。

固定充分小的 $\eta>0$，取二进 $n\in[C_*r,r^{1+\eta}]$。令 $A=1+A_{n/1024}$，由[压强的严格幂](gain.md)有固定 $\gamma<1$ 使 $A\lesssim n^\gamma$。在这个区间可选到 $A\lesssim_\eta1+A_n$。事实上对相邻两候选相差 $1024$ 倍的等比列，若每次比值 $(1+A_{n/1024})/(1+A_n)$ 都超过某一充分大的常数，将它们相乘便超过初值的幂上界，因为共有 $\gtrsim\eta\log r$ 项。取每个 $r$ 的这样一个 $n$。

对 $l\ge r$ 滑动红外给 $X_l\lesssim(l/r)^2 X_r$，故
$$
      V\mathcal B_n \lesssim (n/r)^4 X_r^2
               \lesssim n^{4\eta}\chi_0(n)^2.
$$
选 $4\eta<\delta/2$，在零场代 (1) 得 (2)。有场时由[正场与零场核的比较](square.md#用场读零场)，$2K_0\le 2K_h+m^2$，所以 $\chi_0\le(1+q/2)\chi_h$。该式代回即得文首扩展。此处只选择半径，没有预设 $A_n$ 无界。
