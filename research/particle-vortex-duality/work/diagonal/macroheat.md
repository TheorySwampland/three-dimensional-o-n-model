# 任意面积阶整数荷的真实宏观热磁响应

**研究推导，待复核。** 用[局部常场和源差](cloudline.md#点表和结论)的全部条件，$U$ 为宏观荷测度的 Coulomb 场，$H$ 光滑紧支无散。每层先在固定参数下取热力学极限，再让 $L\to\infty,\ \mu\to0,\ g\to0,\ \mu\gtrsim g$，其它相对速率任意。用[真实带荷倾斜律](spread.md#协方差和高斯性) $\mathbb P=\mathbb P_{q,m;B(H)}$。以下每份允许的热倾斜都可重选充分小的固定 $\eta>0$，因为换 $\eta$ 不改给定 $\nu_x$ 下的原模型。

## 共同的压强差

令 $a=\mu/L,\ c=g^2/(4\pi^2)$，
$$
 \begin{aligned}
       T_L(p)&=\frac{\mu^2}{L^3}\sum_x p_x(\rho_x^2-2G_*),\\
       D_L(F)&=\frac1{c L^3}\big(B(F),X-v_q-B(H)\big),\\
       \mathcal P(\tau,v)&=\frac{\tau^{3/2}}{6\pi}
                             -\mathcal L_\tau(v),\qquad \tau>0 .
 \end{aligned}
$$
$\mathcal L$ 是[有质量局部磁代价 (1)](massfield.md#有质量密度)。$p_x$ 为实有界格表，支撑在 $ax$ 的一个固定紧集，胞常值延拓于 $L^1$ 趋于 $p$。例如可以取光滑测试的格点采样。要求 $V_{\rm lat}+p_{\rm lat}$ 在某个固定正紧段内，$p_{\rm lat}(ax)=p_x$。实磁测试 $F$ 先取光滑紧支无散。则
$$
 \boxed{\begin{aligned}
  &\lim\left\{\frac1{L^3}\log E_{\mathbb P}
                  e^{L^3[-T_L(p)/2+D_L(F)]}
                   -\frac{\|B(F)\|_2^2}{2cL^3}\right\}\\
  &\qquad=\int_{\mathbb R^3}
        [\mathcal P(V+p,U+H+F)-\mathcal P(V,U+H)]\,dy .
 \end{aligned}}                                                     \tag{1}
$$
扣去的是精确格 Maxwell 配方。右边作为磁源的函数可以严格凹。

事实上取 $w_x=\mu^2 p_x/2$，左边取极限前恰为
$$
     \frac{2G_*\sum w_x+\log E_{0,m} e^{-(w,\rho^2)}}{L^3}
       +\frac1{L^3}\log
          \frac{H_{m+w}(q;B(H+F))}{H_m(q;B(H))} .                  \tag{2}
$$
这是有限支撑质量改权及[实源的定义](magnitude.md#结论)。后一项由[任意点表的源差 (1)](cloudline.md#点表和结论)计算。前一项用[真空有限剂量 (1)](dose.md#比较)，将对数换为自由复标量 $\mathfrak L_{0,\sigma}(w)$，误差除以 $L^3$ 后至多 $C g^{1+\delta}/\mu\to0$。

为计算余下的自由项，按[热场闭路公式 (2)](torch.md#格点回路公式)取 $f=-p_{\rm lat}/2$，以宏观胞读站值。无步对角和为 $O(\mu L^3)$。有步时，用该页的指数时间和 $T$，补偿项中的 $F$ 在这里写成 $J=-\sum w_x L_x$，有
$\sum_{\rm 根}|J|\le C L^3\mu^{-1} T$、
$|J|\le C\mu^2 T$。
短时长与长时长分别在 $t_l=\mu^2 l/3<d$ 与 $t_l>D$ 花费至多 $C L^3(\sqrt d+D^{-1/2})$，因线段上质量保持正。固定时长时根点按胞体积 $a^3$ 读取，路径的宏观直径依概率趋零，光滑轮廓下
$J\to-tp(y)/2$、$(\sigma,L_\cdot)\to tV(y)/2$。
一般的 $V_{\rm lat},p_{\rm lat}$ 可按[局部常场的平移估计](cloudline.md#在质量尺度上看局部常场)作 $L^1$ 代换，指数时间一阶矩只多常数。根点空间尾同该处，因两份轮廓之差有紧支撑。故第一项极限为
$$
   (2\pi)^{-3/2}\int dy\int_0^\infty \frac{dt}{t^{5/2}}
     \left[e^{-t(V+p)/2}-e^{-tV/2}+tp/2\right]
      =\int \frac{(V+p)^{3/2}-V^{3/2}}{6\pi}\,dy .
$$
最后可沿 $p$ 的倍数积分一次导数，用
$\int_0^\infty t^{-3/2}(1-e^{-t\tau/2})\,dt=\sqrt{2\pi\tau}$。
这证明 (1)。

## 物理读数

有
$$
 \begin{aligned}
     z(\tau,v)&=-2\partial_\tau\mathcal P(\tau,v)
                 =-\frac{\sqrt{\tau}}{2\pi}
                                      +2\partial_\tau\mathcal L_\tau(v),\\
     \partial_\tau^2\mathcal P(\tau,v)
              &=\frac1{4(2\pi)^{3/2}}\int_0^\infty
                            t^{-1/2} e^{-t\tau/2}
                        \frac{\pi t|v|}{\sinh(\pi t|v|)}\,dt >0 .
 \end{aligned}                                                       \tag{3}
$$
由面积积分直接得到，第一式中 $|\partial_\tau\mathcal L_\tau(v)|\le C\sqrt{|v|}$。所以在宏观荷原子附近取一阶热响应也可积。将 $p$ 改记为任意实有界紧支测试 $f$ 的同类格点逼近，取其小倍数。有
$$
  \begin{aligned}
      E_{\mathbb P}T_L(f)&\longrightarrow
                                 \int f z(V,U+H),\\
      E_{\mathbb P}D_L(F)&\longrightarrow
                            -\int F\cdot\nabla\mathcal L_V(U+H).
  \end{aligned}                                                       \tag{4}
$$
热读数在第一式的极限值之外任意固定正距离的概率至多 $e^{-c' L^3}$。第一式和此浓缩由 (1) 的实线凸性和正负小剂量 Markov 界得到。第二式沿用[实方向的一侧曲率夹逼](massfield.md#原磁通的响应与涨落)，由[共同的曲率界 (3)](spread.md#从一侧限制自由能的曲率)可求一次导数。(4) 也在任意固定的许可实源变动后成立，$D_L$ 的扣项同步改变。因而 (1) 的首阶导数均可在实内部传给极限。没有用二阶导数的逐点极限。

在实际冻结 GG 中，$\mu=\epsilon\sqrt{t_N}$，$\liminf t_N\epsilon/e^2>0,\ t_N\epsilon^2\to0$ 时，原[反项的余量](counterterm.md)被 $\mu^2$ 吸收。把 $2G_*$ 换成[原热场的中心](../lattice/center.md#结论)也只改变 $O((N+1)g^2/\mu)=o(1)$。这组条件允许宏观尺度 $L/\sqrt{t_N}$ 有任意极限，未涉及固定有限的 $t_N$。

## 热体积速度的联合指数

现在允许 $F$ 是任意实光滑紧支向量场，$B(F)$ 仍为逐面通量。令
$$
           R_L(F)=\sqrt{c/\mu}\,D_L(F),\qquad
      \Pi= I-\nabla\Delta^{-1}\operatorname{div}
$$
为连续无散投影的记号。则
$$
 \boxed{\begin{aligned}
   &\lim L^{-3}\log E_{\mathbb P}
                 e^{L^3[-T_L(p)/2+R_L(F)]}\\
   &\qquad=\int [\mathcal P(V+p,U+H)-\mathcal P(V,U+H)]\,dy
                            +\tfrac12\|\Pi F\|_{L^2}^2 .
 \end{aligned}}                                                       \tag{5}
$$
这里没有再扣 Maxwell 项。事实上 $R_L$ 只读格无散投影 $P B(F)$，因配对的另一侧无散。令 $b=\sqrt{c/\mu}\,P B(F)$，于是
$$
             \frac{\|b\|_2^2}{c L^3}
                =\frac{\|P B(F)\|_2^2}{\mu L^3}
                      \longrightarrow\|\Pi F\|_{L^2}^2 .            \tag{6}
$$
把 $B(F)$ 换成 $\mu^2$ 乘面心采样只付归一二范数 $O_F(a)$。采样的 Fourier 变换重标后是连续变换的周期和，基本盒内非零别名的二范数趋零，由任意次多项式衰减。投影的格乘子在每个非零频率重标后趋于 $\Pi$ 的乘子且有共同界，得到 (6)。

写 $J(B)=-\log H_m(q;B)$，在无散实 Hilbert 空间上读。由[支配和对数界 (3)](cloudline.md#全步长的根点和)及[一侧曲率界](spread.md#从一侧限制自由能的曲率)，
$$
      \|E_{\mathbb P} X-v_q-B(H)\|_2^2
        =c^2\|J'(B(H))\|_2^2
           \le C c^2\mu^{-1}L^3\log(2/\mu)=o(c L^3).              \tag{7}
$$
确实沿任一无散单位方向有 $J''\le C/\mu$，$J\ge0$ 对所有实无散源成立，故优化一步的二次上界即得。由[双边曲率估计 (1)–(2)](spread.md#协方差和高斯性)，$\|J''\|\le C g^{3/4}/c$。于是沿 $b$ 的变动只有 $o(L^3)$ 的函数值差，(7) 在加入 $b$ 后仍成立，左边同步减 $b$。上述估计同样适用于 $m+w$。因此用 $b$ 代替 (2) 中的 $B(F)$ 得 (5)，并且在额外按 $b$ 倾斜后的概率下，相同的热读数仍指数集中于变动后的 (4) 第一行。$R_L$ 的极限均值则加上与 $F$ 的横向 $L^2$ 配对，亦有体积速度的指数集中。以上只用每个固定读数的正负实变动。

若在[较慢的磁速度](massfield.md#原磁通的响应与涨落) $s_L=cL^3/\mu\to\infty$ 处读取 $D_L$，(4) 的第二行和[共同协方差 (1)](spread.md#协方差和高斯性)仍给该页有限维二次率，在这里取无散测试。因为 $s_L=o(L^3)$，此速度下可同时加入任意固定有限组 $T_L$，偏离 (4) 第一行的联合率为无穷。
