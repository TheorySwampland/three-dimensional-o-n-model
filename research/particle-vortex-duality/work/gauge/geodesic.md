# 逐点复时间给出任意三维运输势的配分上界

**条件定理，研究推导待复核。** 使用[整数点核旋转](../radial/rotation.md#结论)、[全质量实时间域和类空交换](../lattice/fullmass.md#结论)及[短板上界](../bound/alternating.md#取根和极限)，保留这些结果的待复核输入。原 GG 齐次质量的一份连续单侧律，先取真实点核。取 $h=h_*(t)$，所以[每个整数荷的谱底](../current/width.md#结论)均满足 $m_j\ge h|j|$。

## 结论

中性表 $p=\sum_i b_i\delta_{x_i}$，$k=\sum|b_i|\ge1$，$0<|b_i|\le b_0$，三维物理点互距至少 $\delta>0$。$\mathcal L(p)$ 是正负单位逐一配对的最小距离和。给任一 $0<\eta<1$，则
$$
  \boxed{\quad
     \log S(p)\le -(1-\eta)h\,\mathcal L(p)
         +C_\eta\left(k^{3/2}+
                          \sum_{i<j}|x_i-x_j|^{-1}\right).
        \quad}                                                      \tag{1}
$$
常数还可依赖固定参数、$b_0,\delta$。若 $|p|(B(x,r))\le C(1+r^2)$，则括号为 $O(k^{3/2})$，按每点至半径 $\sqrt k$ 作二进环求和，剩下用总点数即可。因此对 $k=o(L^2)$ 的任意速度，在直径 $O(L)$ 内有
$$
        \limsup\frac{\log S(p)+h\,\mathcal L(p)}{kL}\le0 .
$$
这项只控制**无磁源**的配分。它不假定真空有隙，也未由此控制任意实倾斜。

## 复时间和一枚运输势

设 $f_i$ 取在这些点上，满足
$$
               |f_i-f_j|\le (1-\eta/2)|x_i-x_j|.
$$
选任意单位向量 $n$ 作欧氏时间方向，$t_i=n\cdot x_i$，$u_i=x_i-t_i n$，把各 $u_i$ 读成二维位置。只须使用 $t_i$ 两两互异的几乎所有 $n$，通过旋转原欧氏点表来选时间，无需在同一 Hilbert 空间中同时定义所有时间。令
$$
    z=r+iy,\quad |y|<\pi/2,\qquad
    \tau_i(z)=t_i\cosh z+f_i\sinh z,\qquad
    \sigma_i(z)=t_i\sinh z+f_i\cosh z.
$$
把欧氏点时间替换为 $\tau_i(z)$，按其实部排序，在相邻点之间用 $e^{-(\tau_{i+1}-\tau_i)H}$。在此之前，每枚空间点的实时间都先以一枚支在 $[-\epsilon,\epsilon]$ 的非负 Gevrey 概率核涂抹，阶在一与二之间。这里 $\epsilon$ 只是实时间涂抹宽度。记所得函数为 $F_n(z)$，省略 $\epsilon$。

若 $\Re\tau_i=\Re\tau_j$，则
$$
      |\Im\tau_i-\Im\tau_j|^2
              =\sin^2 y\big((f_i-f_j)^2-(t_i-t_j)^2\big)
              <|u_i-u_j|^2 .
$$
差的物理余量至少是 $c_\eta\delta$。因此 $\epsilon$ 足够小时换序的两枚真是类空分离的实时间场。由[共同域](../lattice/real.md#共同的实时间测试域)，正实时间间距内的谱和在各闭排序区连续，包括间距为零的一面。具体将各涂抹场分成单位能带，输入输出能量差有 Gevrey 快降，点场本身的增长至多为 $\exp(C\sqrt{1+E})$；对每个固定场数、固定涂抹从真空出发求和绝对收敛。故在相同实部层将该层各自的虚时间读作实时间平移，依类空交换可任意重排。有限个竖直换序面上由连续性与 Morera 定理粘合，得到整条带内的全纯函数。对固定 $n$，$F_n(0)\to S(p)$，因为各欧氏间隔严格正。这里的 $F_n(0)$ 在去涂抹前可以依赖 $n$。

记 $s_i=\Re\tau_i$，$v_i=\Im\tau_i$。若各 $s_i$ 互异，设
$$
                  d_i=\min_{j\ne i}|s_i-s_j|.
$$
以下估计还可用于其它复时间表。给每一枚场两边各留 $a_i\le\min(1,d_i/4)$，由[点板范数](../bound/alternating.md)付 $C/a_i$ 的对数。实时间涂抹不增加此界，因为只是其酉共轭的平均。所余间隔的能量至少为该处累积荷的绝对值乘 $h$。失去的间隔总长至多 $2\sum_i a_i$，累积荷至多 $k$，于是
$$
      \log |F_n|\le
        -h\left|\sum_i b_i s_i\right|
                        +2hk\sum_i a_i+C\sum_i a_i^{-1}.           \tag{2}
$$
确实累积荷的绝对值积分至少为一维有向一阶矩的模。此处没有按每个荷都支付单粒质量。

## 把过近的时间投影分开

固定 $0<\epsilon_0<1/2$。对每个满足 $\cos y\ge\epsilon_0$ 的 $z$，令
$$
       a=\frac{a_0}{\sqrt k},\qquad
       N_i=\#\{j: |s_j-s_i|\le10a\},
$$
其中 $a_0>0$ 依赖 $\eta,\delta,\epsilon_0$，取充分小。要证明
$$
    \log |F_n(z)|
        \le -h\left|\sum_i b_i s_i\right|
                +C_{\eta,\epsilon_0}
                     \left(k^{3/2}+a^{-1}\sum_i N_i\right).         \tag{3}
$$
只对最近间隔取倒数再平均一般会损失额外对数，这里先做一次辅助复位移。

凡 $|s_j-s_i|\le 6a$，有
$$
  |v_i-v_j|^2\le
          |u_i-u_j|^2-(\eta-\eta^2/4)|x_i-x_j|^2+
                                                    (6a/\epsilon_0)^2 .
$$
因此这些对在当前实时间上的类空间距余量至少 $c_\eta\delta$。选 $l_i\in[-a,a]$ 使两张表 $s_i+l_i,s_i-l_i$ **同时**满足
$$
     |s_i-s_j\pm(l_i-l_j)|
                    \ge c a\max(1/N_i,1/N_j) .                     \tag{4}
$$
逐点选择即可。对第 $i$ 点只需避开 $|s_j-s_i|\le3a$ 的前点。若此邻域共有 $d$ 点，则有关的 $N_i,N_j$ 都至少为 $d$，两种号总共排除的长度至多 $4ca$。可略留余量使 $l_i$ 互异。

再以 $w$ 为变量，用 $\tau_i+w l_i$ 作时间，写成 $F(w)$，$F(0)=F_n(z)$。在
$$
                 |\Re w|<2,\qquad |\Im w|<2T,\qquad
                     T=c_\eta'\delta/a\ge 4
$$
内，即使再次换序，也只涉及上述近对，且虚时间差只多 $4Ta$。取 $c_\eta'$ 足够小，按刚才的涂抹和粘合，得到全纯延拓。把 (2) 用在新表并加回 $h|\sum b_i s_i|$，定义次调和函数
$$
            D(w)=\big(\log|F(w)|+h|\textstyle\sum b_i s_i|\big)_+ .
$$
多付的移位至多 $2hka$。在两边 $\Re w=\pm1$，由 (4) 每点可以留 $c a/(5N_i)$，因而
$$
                D(w)\le C\left(k^2 a +a^{-1}\sum_i N_i\right).     \tag{5}
$$

还需两条水平边上不读涂抹宽度的粗界。在大矩形内 (2) 取新最近距的四分之一和 $a$ 的较小者，几乎处处有
$$
       D(w)\le C\left(k^2a+k/a+
             \sum_{i<j}\frac1{|s_i-s_j+(\Re w)(l_i-l_j)|}\right).
$$
每对在 $[-3/2,3/2]$ 上的逆平方根积分至多 $C\sqrt{k/a}$。若 $|l_i-l_j|\ge c a/(8k)$ 直接积分，否则由 (4) 分母至少为 $c a/(2k)$。故在 $\Re w\in[-1,1]$、$\Im w=\pm T$ 的每点，其半径 $1/2$ 的圆盘上 $\int \sqrt D\le C k^{5/2}/\sqrt a$。

对非负次调和函数，圆心值至多是盘上平方根平均的平方乘绝对常数。确实以 $M(r)$ 表内半径 $r$ 的上确界，平均值不等式给
$$
          M(r)\le C(R-r)^{-2} M(R)^{1/2}\int\sqrt D .
$$
在固定盘内的几何递增半径上迭代，最后上确界的指数趋零。每个涂抹宽度先固定，闭盘上确界有限，所得常数不读此上确界。由此两条水平边上有 $D\le C k^5/a$。在 $|\Re w|\le1,\ |\Im w|\le T$ 上两条水平边从零看的调和测度为 $O(e^{-cT})$。例如用 $\cos(\Re w)\cosh(\Im w)/(\cos(1)\cosh T)$ 上控边值。因 $T\gtrsim\sqrt k$，结合 (5) 即得 (3)。

## 轴平均和调和上盖

对固定 $r,y$，在单位球面均匀选 $n$。$s_i-s_j$ 的密度至多
$$
           \frac1{2|x_i-x_j|\cosh r\cos y}.
$$
故 (3) 的正误差在平均后至多
$$
       C_{\eta,\epsilon_0}
                \left(k^{3/2}+\sum_{i<j}|x_i-x_j|^{-1}\right).
                                                                    \tag{6}
$$
再注意 $U_n(z)=\Re\sum_i b_i\sigma_i(z)$ 为调和函数。直接相减得
$$
 \begin{aligned}
     U_n(z)-\left|\sum b_i s_i\right|
        &\le \cos y\,e^{-|r|}
              \left(\left|\sum b_i f_i\right|
                        +\left|\sum b_i t_i\right|\right)\\
        &\le 2\cos y\,e^{-|r|}\mathcal L(p).
 \end{aligned}
$$
第一步在 $r\ge0$ 取绝对值的正向下界，在 $r<0$ 取反向。第二步沿最短配对求和。把 $\log |F_n|+h U_n$ 的次调和不等式用于矩形 $|r|\le R$、$|y|\le\arccos\epsilon_0$，取 $e^{-R}\le\epsilon_0$。各边均只多 $2\epsilon_0 h\mathcal L(p)$。对固定 $n$ 先在左边送涂抹宽度至零；右边一直用 (3) 的显式上界。再在调和测度和 $n$ 上积分 (6)，得到
$$
      \log S(p)+h\sum_i b_i f_i\le
           2\epsilon_0 h\mathcal L(p)
                  + C_{\eta,\epsilon_0}\left(k^{3/2}
                                    +\sum_{i<j}|x_i-x_j|^{-1}\right).
$$
取 $\epsilon_0=\eta/4$，$f_i$ 为一份最优一阶运输势乘 $1-\eta/2$。有限点运输对偶给 $\sum b_i f_i=(1-\eta/2)\mathcal L(p)$，即得 (1)。
