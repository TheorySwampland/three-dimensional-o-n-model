# 空环两侧的对数逆密度有平方根尾

**固定共形聚点上的推导，待复核。** 加强[空环逆密度 (1)](../operator/radialtail.md)。仍只用[径向 Markov 转移](../oddgain/fixed.md#有限带在真球上的矩)、[整张物理热迹 (1)](../copy/purity.md#结论)和非真空能量的正下界。以下既给对数尾，也给短时间进入尾估计所需的起始值。

## 定量结论

以 $\pi$ 为真球面芽概率，$P_t=e^{-tD}$ 为径向保常数的自伴 Markov 半群。设
$$
       \operatorname{Tr}P_t\le e^{C(1+t^{-2})},\qquad
                \|P_t-\mathbf 1\pi\|_{2\to2}\le e^{-\Delta t},
                          \qquad \Delta>0.
$$
记 $K_t\ge0$ 为相对 $\pi$ 的转移核。给定 $t>0$，设一份读数用一只球内的磁记录，另一份用半径大 $e^t$ 倍的同心球外记录，允许每侧私有处理。写 $\mu$ 为两边边缘的乘积，$\nu$ 为实联合律。令 $\tau=\min(1,t)$。对任意可测 $0\le a\le1$，设 $b=\mu a>0$，有
$$
 \boxed{\qquad
        \log\frac1{\nu a}
               \le C\left(\tau^{-2}
                      +\frac{(1+\log(1/b))^2}{\tau}\right).
       \qquad}                                                     \tag{1}
$$
特别地，$k=d\nu/d\mu$ 满足
$$
       \boxed{\quad
        \mu\{k<e^{-u}\}\le C e^{-c\sqrt{\tau u}},
                  \qquad u\ge C_0\tau^{-2}.
              \quad}                                               \tag{2}
$$

由球面分隔，可把 $a$ 按两侧各自的条件律积分成 $f(x,y)$，其中 $x,y$ 是两枚球面芽同归到单位球后的状态。于是 $0\le f\le1$，
$$
           b=\int f\,d\pi^2,\qquad
           \nu a=p(t),\quad
              p(s)=\int f(x,y)K_s(x,y)\,d\pi^2 .
$$
这也给 $k$ 的存在及原有的正向二阶界。$t>1$ 时把 $f(x,\cdot)$ 换成 $P_{t-1} f(x,\cdot)$，保持 $b$，只需在 $t=1$ 用 (1)。以下设 $t\le1$。

## 从一次实时间控制前面一段

对 $0<s<t$ 取 $f_x=f(x,\cdot)$，以及 $0<\eta\le1$。令
$$
             L_x=\{y:P_{t-s}f_x(y)<\eta\}.
$$
因为 $P_{t-s}$ 保正且在二阶上非负自伴、保常数，有
$$
 \begin{aligned}
      \pi(f_x\mathbf1_{L_x})^2
       &\le\langle f_x\mathbf1_{L_x},
                          P_{t-s}(f_x\mathbf1_{L_x})\rangle\\
       &\le\langle f_x\mathbf1_{L_x},P_{t-s} f_x\rangle
                             \le\eta\,\pi(f_x\mathbf1_{L_x}) .
 \end{aligned}
$$
所以在 $L_x$ 上对 $p(s)$ 的贡献至多是
$\eta^{1/2}\|K_s\|_{L^2(\pi^2)}$。在其补集上 $f_x\le\eta^{-1}P_{t-s} f_x$，故
$$
        p(s)\le\eta^{-1}p(t)
                      +\eta^{1/2}\exp(C(1+s^{-2})).
$$
取 $\eta=p(t)^{2/3}$，若 $p(t)=0$ 则送 $\eta\downarrow0$。函数 $p$ 在右半平面全纯，因为当 $\Re s>0$ 时热核在 Hilbert–Schmidt 范数下全纯。又 $p(r)\to b$ 于实轴正无穷，故 $p(t)>0$。记 $U=\log(1/p(t))$，则
$$
              \sup_{1/4\le v\le1/2}
                        \log|p(tv)|\le C t^{-2}-U/3 .             \tag{3}
$$
上面只在 $p$ 的自变量上使用半群，允许 $f$ 是两端的任意联合测试。

## 右半平面的比较函数

在 $\Re w>0$ 上令
$$
               u(w)=\log |p(tw)|
                         \le C\big(1+(t\Re w)^{-2}\big).             \tag{4}
$$
取充分小的固定 $\varepsilon>0$。先在紧弧
$$
             |w|=1,\qquad \Re w\ge\varepsilon
$$
上有 $u(w)\le C_\varepsilon t^{-2}-c_\varepsilon U$。确实在
$\{\varepsilon/2<\Re w<2,\ |\Im w|<2\}$ 挖去实线段 $[1/4,1/2]$，该段在上述紧弧各点的谐测有共同正下界。对次调和函数用 (3) 及 (4) 即得。取 $\varepsilon<1/10$。

为使大实数处的系数只损一次距离，向外取区域
$$
        |w|>1,\qquad \Re w>\varepsilon |w|^{3/4}.
$$
用右半平面的主支，令
$$
       H(w)=\Re(w^{-1}+w^{-5/4}),\qquad
                     h(w)=\Re(w^{-1}).
$$
在两条侧边，设 $r=|w|$，则
$$
            h(w)=\varepsilon r^{-5/4},\qquad
            H(w)=r^{-5/4}\big(\varepsilon+
                       \cos(\tfrac54\arccos(\varepsilon r^{-1/4}))\big)
                           \le0 .
$$
最后一步用 $\cos(5\pi/8)<0$。另一方面 $(\Re w)^{-2}=\varepsilon^{-2}r^{-3/2}\le C_\varepsilon h(w)$。于是可选固定的 $C_1,C_2,c_1>0$，使
$$
                    u(w)\le C_1+C_2 t^{-2} h(w)-c_1 U H(w)         \tag{5}
$$
在两侧边及内弧都成立。内弧只需 $h\ge\varepsilon,\ H\le2$。因 $\Re w$ 在该域中随 $|w|$ 一致趋于无穷，且 $h,H$ 趋零，(4) 足以在远处截圆再用最大值原理，得到整个区域的 (5)。把侧边固定成严格小于 $\pi/2$ 的角度时，一般会在大实数到内弧的谐测中损失额外幂。

现在取 $T=C_3(1+\log(1/b))$，$C_3$ 充分大。由热迹及谱隙，$p(T)\ge b/2$。在 (5) 代 $w=T/t$，用 $H(w)\ge h(w)=t/T$，有
$$
        c_1 U\,t/T
              \le C_1+\log(2/b)+C_2 t^{-2}\,t/T .
$$
得 (1)。最后对 $\{k<e^{-u}\}$ 的指示使用 (1)，有 $u\le \log(1/\nu a)$，只要 $\mu a>0$。将 $\tau^{-2}$ 项吸收到左边即得 (2)。


## 多道空环及已有叶

取 $l+1$ 组观测，在同心排列的相邻组间各有宽度至少 $\tau\le1$ 的对数空环。每组内部可同时读整段带和私有报告。记 $\mu$ 为各组边缘的积，$\nu$ 为真实联合律，则 $k=d\nu/d\mu$ 满足
$$
 \begin{aligned}
      \int k^{1+1/l}\,d\mu&\le \exp(C\tau^{-2}),\\
      \mu(k<e^{-u})&\le C l\,\exp(-c\sqrt{\tau u/l}),
                       \qquad u\ge C_0 l\tau^{-2},\quad l\ge1 .
 \end{aligned}                                                       \tag{6}
$$
给每组增读两旁空环的近侧球面芽。以扩充后的边缘积 $\widehat\mu$ 为参考，由[两道空隙的计算](../operator/ring.md#最多两道空隙)逐次用 Markov 性，真实联合律 $\widehat\nu$ 的密度恰为 $l$ 枚 $K_{t_i}$ 的积。每枚的两端分别在自己的组内。于是
$$
    \int\left(\frac{d\widehat\nu}{d\widehat\mu}\right)^{1/l}\!
                                 d\widehat\nu
         \le\prod_{i=1}^l\left(\int K_{t_i}\,d\widehat\nu\right)^{1/l}
         =\prod_{i=1}^l\left(\operatorname{Tr} P_{2t_i}\right)^{1/l}.
$$
这给第一行。逆尾先在增读后用 (2) 求并，再按条件平均收回。确实在 $k<e^{-u}$ 处，按 $\widehat\mu$ 的相应条件律至少一半有增读密度小于 $2 e^{-u}$。增大 $C_0$ 即得第二行。

现将其中一些完整组的记录合为候选字 $Y$，其余完整组合为 $X$。记
$$
          q_X=\nu_X,\qquad q_Y=\nu_Y,\qquad
                    Q=q_X\otimes q_Y.
$$
这两组之间可有任意次数的交替。由 (6) 及条件 Jensen，
$\|dQ/d\mu\|_{1+1/l}\le e^{C\tau^{-2}}$。令 $a=dQ/d\mu$。故对 $u\ge 2 C_0 l \tau^{-2}$，
$$
 \boxed{\quad
 Q\{k<e^{-u}a\}
       \le \exp(C\tau^{-2}-u/(2l))
              +e^{C\tau^{-2}}
                    \left(C l e^{-c\sqrt{\tau u/l}}\right)^{1/(l+1)}.
       \quad}                                                       \tag{7}
$$
这是把 $a>e^{u/2}$ 单独用正矩处理，余下部分用 Hölder。若一方含任意已读记录，另一方为有空档的候选整字，(7) 就是以 $q_Y$ 为共同参考核时的[一次取锥下尾](../rayleigh/atomic.md#单步和整段的假设)所需平均值。尤其 $l,\tau^{-1}$ 只按 $N^{o(1)}$ 增长时，$u=N^\epsilon$ 对每个固定 $\epsilon>0$ 都可得到 $e^{-N^{\epsilon/3}}$ 的上盖。这里只在组间有上述空环时使用。
