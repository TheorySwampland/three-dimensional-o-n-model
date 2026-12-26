# 用当前次数的宽度定位双层压强

**研究推导，待复核。** 使用[全部分量的整数极限](total.md)中三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。写 $Y$ 为单层前 $k$ 轴，$1\le k\le N$，$W=\langle Y,Y'\rangle$。记 $Y_{\rm G}$ 为与 $Y$ 有同一协方差的中心高斯，$W_{\rm G}$ 为两份同样的高斯内积。仍用
$$
        B_k(m)=\frac{\Gamma(k/2+m)}{\Gamma(k/2)m!},\qquad
        p_m=\mathbb E (M^1)^{2m}/(2m-1)!!,\qquad M=v^{\mathsf T}Y.
$$
以下 $m$ 不再要求有极点尺度的正下界。

## 结论

对每个固定 $C<\infty$，
$$
     \boxed{\quad
     \sup_{0\le m\le C/\tau}
       \frac{\big|\mathbb E W^{2m}-p_m^2\mathbb E W_{\rm G}^{2m}\big|}
                   {(2m)!\,B_k(m)}\longrightarrow0 .
        \quad}                                                      \tag{1}
$$
在 $m\to\infty$ 时，$\mathbb E W_{\rm G}^{2m}/((2m)!\,B_k(m))\to D_*^k$。这由高斯行列式去掉主因子 $(1-z)^{-k/2}$ 后余下函数在一个 $|z|\le 1+c$ 上一致有界，如[匹配平均 (3)](independent.md#打乱一份独立平面表)的证明。固定 $m$ 在 (1) 只需用[零场的任意固定阶收敛](../largefield/pressure.md#初始强场的重叠)和[重叠小指数矩](../largefield/center.md#同一图或两份独立图上的重叠)。$\tau m$ 有正下界时已由[整数定位 (1)](total.md#结论)给出。以下只考虑 $m\to\infty,\ \tau m\to0$，此时 $p_m\to1$。

## 按当前次数减弱耦合

设 $\sigma=1/(2m)$，$q=1-\sigma$，取 $x=\sqrt\sigma\,\overline M$，其中 $\overline M=(M+M')/2,\ \Delta=M-M'$。记 $U=M\cdot M',\ B=W-U,\ \mathcal C=W-|\overline M|^2$。有
$$
     \sigma^{k/2}\mathbb E e^{q W}\longrightarrow 2^{-k/2}D_*^k .
$$
在 $dQ=e^{qW}d\mathbb P^{\otimes2}/\mathbb E e^{qW}$ 下，
$$
      x\Longrightarrow \mathcal N(0,I_k/2),\qquad
             \mathbb E_Q e^{c(\sigma |W|+|x|^2+|\Delta|^2)}\lesssim1 .
                                                                    \tag{2}
$$
确实对 $e^{qW+\lambda\sigma U}$，$\lambda<1$ 固定，用[不同趋一速率 (4)](free.md#趋向临界的主特征值)。主模式矩阵只在前 $k$ 轴耦合，正特征值为 $1-(1-\lambda)\sigma$，负特征值为其相反数，余模式系数为 $q$。因 $\tau/\sigma\to0$，乘 $\sigma^{k/2}$ 后极限为
$[2(1-\lambda)]^{-k/2}D_*^k$。差模式有[共同报告的次高斯界](../duplicate/approach.md#同一场的竖边展开)，故 $\sigma U-|x|^2\to0$。Laplace 变换给出平方长度的极限，方向用旋转。对 $q\pm c\sigma$ 仍可用同一压强式，故也得 (2) 的指数矩。

在 $Q$ 下存在与阶数无关的 $c_0>0$ 使
$$
                       \|\sigma\mathcal C\|_{L^p(Q)}
                               \lesssim_p\sigma^{c_0}
                          \qquad(1\le p<\infty).                   \tag{3}
$$
在[任意阶同幂误差 (3)](slice.md#一个全耦合图上的矩界)的证明中，把所取宽度改为 $\sigma$，把 $V$ 改为 $\sigma q W$。核实三项输入。

* 高模式的 $A_*/\sigma$ 阶矩直接用[空轴估计 (1)](axis.md#参考律的高阶矩)，因为 $\sigma\ge\tau$。换律分档用 (2)。
* 各低模式所需的 $\sqrt\sigma\,Y_w^j$ 的任意固定阶界对每个确定实单位列 $w$ 成立。对 $\mathbb E e^{qW+t\sqrt\sigma Y_w^j}$ 用 Hölder，第一指数 $1+\sigma/2$，第一个因子再除以 $\mathbb E e^{qW}$ 后由上面压强式有界。第二个因子由单层 $Y_w^j$ 的次高斯上界至多 $e^{C t^2}$，先把 $w$ 换成 $|w|$ 再用 $\|K\|\le1$。
* 低模有限网的单层误差仍至多为 $C\sigma^{3/4-6\theta}$，用[有号大场 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)及 $\eta^4=\tau^2\le\sigma^2$。$V$ 的低模部分至多是两个低模平方和的一半，因 $q\le1$。胞数、截断及网孔都照所引证明使用 $\sigma$，差模式由 (2) 控制。

这就得到 (3)，同样有每个颜色的版本。

## 复带与虚边界

定义
$$
             A_\sigma(z,\xi)=\sigma^{k/2}
                         \mathbb E e^{qW-z\mathcal C+\mathrm i\xi\cdot x}.
$$
在 $0\le\Re z\le1/4$ 它一致有界且
$|\partial_z^l A_\sigma|\lesssim_l\sigma^{-(1-c_0)l}$。对 $\mathcal C\ge0$ 用 (3)。负半轴仍只须有 $\Re z=1/2$ 的上界。
此时权为 $e^{q U+(q-1/2)B+|\Delta|^2/8}$，按张量平方和可将 $B$ 的系数增至 $q$ 来估计没有差模式权的配分。差模式的小平方指数由系数 $q$ 的共同主模式支付。

取 $\sigma\le s\le1/4$。将[同参补偿图](frequency.md#实耦合的复磁带)在前 $k$ 轴的函数记为 $j_{s+\sigma}$。有
$$
 \begin{aligned}
    j^\sigma_s(u)
       &:=s^{k/2}\mathbb E
                e^{qW-s\mathcal C-s|u-x|^2/\sigma}\\
       &=\left(\frac{s}{s+\sigma}\right)^{k/2}
               e^{-s|u|^2/(s+\sigma)}
              j_{s+\sigma}\left(\frac{s}{s+\sigma}
                                    \sqrt{\tau/\sigma}\,u\right).
 \end{aligned}
$$
这直接由 $q=1-\sigma$ 完成平方。因缩放系数至多一且 $s/(s+\sigma)\ge1/2$，所得函数仍在固定复带有一致的高斯衰减。傅里叶变换为 $\pi^{k/2}e^{-\sigma|\xi|^2/(4s)}A_\sigma(s,\xi)$。由[实缝与边界外推](frequency.md#在耦合变量开一条实缝)，对任意固定 $D$ 都存在 $c_*>0$ 使
$$
         |A_\sigma(\mathrm i\sigma t,\xi)|
                    \lesssim_{p,D}(1+|\xi|)^{-p}
                   \qquad(|t|\le D|\xi|,\ |\xi|\le c_*/\sigma).
                                                                    \tag{4}
$$

## 回到原幂

用 Gamma 密度
$$
          \rho(t)=\mathbf1_{t>0}\frac q\sigma
                           \frac{(qt/\sigma)^{2m}e^{-qt/\sigma}}{(2m)!}.
$$
它在极限集中到 $t=1$。按[径向定位的傅里叶计算](total.md#远离零处的径向频率)，用 (3) 在 $|x|^2$ 靠近一处作截断，(4) 给截断后的径向频率在 $|t|\le c/\sigma$ 内任意次幂衰减。该范围外用 $(1+\sigma^2 t^2/q^2)^{-m-1/2}$ 支付。故由 (2) 得
$$
  \frac{\sigma^{k/2} q^{2m+1}}{2\sigma}
                \mathbb E\frac{W^{2m}}{(2m)!}
       =\sigma^{k/2}\mathbb E e^{qW}\rho(\sigma W)
       \longrightarrow
            2^{-k/2}D_*^k e^{-1}/\Gamma(k/2).
$$
协方差 $I_k/2$ 的中心高斯的平方长度密度在 $t=1$ 处正是 $e^{-1}/\Gamma(k/2)$。用 $q^{2m+1}\to e^{-1}$ 及 $B_k(m)\sim m^{k/2-1}/\Gamma(k/2)$ 即得 (1)。

若 $k=1,2$，分别用一张实轴表和一张平面表，按[表密度 (5)](full.md#两种颜色块中的小块)和实场鞍点，得到
$$
                \sup_{\tau m\le C}\|L_{m;0}-G_m\|_{L^2(\sigma_m)}
                                          \longrightarrow0,
$$
这里 $\sigma_m$ 为独立位置参考律。$m\to\infty$ 但 $\tau m\to0$ 时[实磁窗 (4)–(6)](saddle.md#确定幂的鞍点)只须 $\sqrt{2m}\to\infty$ 且 $\eta\sqrt{2m}$ 有界，此时磁根剖面在零点取一。固定 $m$ 的结论亦由下节的张量比较得到。

## 同次数的全部位置和颜色

全体前 $k$ 轴直接取张量，令
$$
            T_m=\mathbb E Y^{\otimes 2m},\qquad
            T_m^{\rm G}=\mathbb E Y_{\rm G}^{\otimes 2m}.
$$
则
$$
  \boxed{\quad
      \sup_{0\le m\le C/\tau}
       \frac{\|T_m-p_m T_m^{\rm G}\|_{\rm F}^2}{(2m)!\,B_k(m)}
                                        \longrightarrow0 .
          \quad}                                                   \tag{5}
$$
固定 $m$ 时，(1) 给两个范数的差趋零。投到任意有限组空间本征模式，内积按[零场模式极限](../largefield/pressure.md#初始强场的重叠)收敛到对应高斯值。高斯张量可在平方范数用这些投影逼近，由协方差的平方谱尾及 Wick 展开即知。因此得到 (5) 的固定次数情形。

设 $m\to\infty$，取子列使 $\tau m$ 有极限。对内积先在高斯层作积分，
$$
    \frac{\langle T_m,T_m^{\rm G}\rangle}{(2m)!}
      =\mathbb E\frac{(|M|^2+Q)^m}{2^m m!},\qquad
        Q=\sum_{j\ge2}\ell_{R,j}|Y_{v_j}|^2\ge0 .
$$
其中 $\ell_{R,j}$ 是单色协方差的当前特征值，$v_j$ 是对应单位列。对固定 $l\le m$，展开 $Q^l$ 所得项除以 $B_k(m)$ 为
$$
       \frac{B_k(m-l)}{B_k(m)}\,p_{m-l}\,
             \frac{\mathbb E_{m-l}Q^l}{2^l l!}.
$$
$\mathbb E_j$ 指按 $|M|^{2j}$ 倾斜。这里用均匀方向积分得到 $\mathbb E |M|^{2j}=2^j j! B_k(j)p_j$。

只保留 $Q$ 中有限多个正极限特征值。在这些模上 $Q^l$ 为非负径向多项式，可把 $|M|^{2j}$ 的倾斜换成 $(M^1)^{2j}$。由实磁窗鞍点，在后者下这批余模读数仍收敛到独立中心高斯，各轴方差为相应的 $\ell_i$。具体地限于 $M^1>0$，按 $\sqrt{2j}$ 的场先倾斜，在中心化读数上再乘一个不超过一且趋于高斯衰减的因子，见[固定幂的鞍点](saddle.md#确定幂的鞍点)。余模极限与此中心化主模独立，所以截断下界足够。

于是先对 $l$ 做有限项合计，再放开有限模式及阶数，得到
$$
       \liminf_R
       \frac{\langle T_m,T_m^{\rm G}\rangle}{(2m)!\,B_k(m)\,p_m}
          \ \ge\ \mathbb E\exp\left(\frac12\sum_{i\ge2}
                                   \ell_i^2 |g_i|^2\right)=D_*^k ,
$$
$g_i$ 为独立标准 $k$ 维高斯。用了 $p_{m-l}/p_m\to1$，由[不重号概率 (6)–(7)](../largefield/remainder.md#停在第-m-条桥)。两份张量的平方范数由 (1) 已知，故这一下界给 (5)。
