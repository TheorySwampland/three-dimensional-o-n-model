# 两层全部自旋之间的微小转动似然

固定有限 $N\ge2$，三维有序温度，按[立方绕数](winding.md)的 $L,V,J,m,A,\rho$，时间相隔 $L/2$ 的两层自旋记为 $\omega,\eta$，层平均为 $u,v$。令 $\lambda$ 为其零场联合律。固定反对称矩阵 $T$，把第二层所有自旋左乘 $\exp(\theta T)$ 的推前律记为 $\lambda_\theta$。研究推导，待复核。

## 结论

写
$$
       S=\left.\partial_\theta
                  \log\frac{d\lambda_\theta}{d\lambda}\right|_{\theta=0},
       \qquad F=\sqrt L (Tu)\cdot v .
$$
对每个固定 $1\le p<\infty$，一致于有序紧温区间 $J$ 和固定的紧 $t$ 区间，
$$
 \boxed{\begin{aligned}
     \|S/\sqrt L-4F/A\|_p &\to0,\\
     \left\|\log\frac{d\lambda_{t/\sqrt L}}{d\lambda}
             -\frac4A\left(tF-t^2|Tu|^2/2\right)\right\|_p &\to0,\\
     \left\|\mathbb E_\lambda(e^{t F}\mid\omega)
                      -e^{t^2 A |Tu|^2/8}\right\|_p &\to0 .
 \end{aligned}}                                                       \tag{1}
$$
第二式的两个对数同时取指数或同时乘固定实系数再取指数后，差仍趋零。特别地，在这个角度尺度上，虽记录整整两层，旋转分数已能由两个层平均在相对二阶误差趋零的意义下读出。条件矩母函数式允许在第一层读取随尺寸变动的任意事件，不要求该层本身具有固定方向。没有从中推出第二层的整张条件自旋律可由层平均重建。

## 层平均差的二阶量

对 $e$ 取均匀整体方向，记 $P_e=I-ee^{\mathsf T}$。有
$$
      (u,\sqrt L (v-u))\ \Longrightarrow\
          (m e,\,\sqrt A\,P_e Z/2),                                \tag{2}
$$
包括各固定阶矩，$Z$ 为独立的标准 $N$ 维实高斯。说明有限环面的证明。

先按[穿过有限尺寸尺度](finite.md)在 $h=L^{-2-\delta}$ 加齐次场 $h e$，此时 $e$ 先固定，$\delta>0$ 足够小。取非零时间谐波 $k=(2\pi n/L,0,0)$，令
$$
         X_n=L^{-5/2}\sum_j e^{-\mathrm i k\cdot j}s_j .
$$
各固定非零谐波联合收敛到实场的复 Fourier 系数。其均值为零，$X_{-n}=\overline X_n$，不同频率对共轭的协方差为零，极限同频协方差为 $A P_e/(4\pi^2 n^2)$，由[横向谱 (3)](casimir.md#纵向响应的离散主项)及[纵向上界 (5)](finite.md#在有限图直接估谱导数)成立。高阶联合累积量对固定 $r\ge3$ 至多为
$$
               C_r V h^{1-r} L^{-5r/2}
                   =C_r L^{1-r/2+(r-1)\delta}\longrightarrow0 .
$$
这是在有界频率列的方向以 $h$ 为单位作复源微分，适用[带有频率的圆盘](shell.md#带有频率的四阶界)的同一证明。用场单位的小复盘，配分比对数扣常数后至多 $CVh$，故各固定阶都够。零频的全图平均按有限图磁化及非零向下的方向矩趋于 $m e$。于是 $u\to m e$，也可直接对层平均与全图之差用周期位移界。

而 $\sqrt L(v-u)=\sum_{-L/2<n\le L/2,\ n\ne0}((-1)^n-1) X_n$，尾部由周期非零频高斯支配在每阶范数至多付 $C_p(\sum_{|n|>D} n^{-2})^{1/2}$，$D$ 为截断。因 $\sum_{n\ {\rm 奇}}4/(4\pi^2 n^2)=1/4$，得 (2) 的定向版本。对方向平均再按[回到零场](winding.md#回到严格零场)的总变差比较撤场。两侧任意矩阶一致有界，故 (2) 成立。

## 信息的等号

先取 $T$ 为一个基本平面的单位转动生成元。在[两层亲和度 (1)](../../../ising-to-o-n/work/continuity/overlap.md#一个有限体积等式)中，绕数特征函数等于 $\int\sqrt{d\lambda\,d\lambda_\theta}$，所以
$$
                 \mathbb E_\lambda S^2=4\mathbb E W^2 .
$$
任意 $T$ 作基本生成元线性组合时，交叉项由逐轴反号消失。因此用[零场绕数二阶极限](winding.md#结论)，
$$
     \mathbb E S^2/L\to 4\rho\,\mathbb E_e|Te|^2 .
$$
另一方面，由 (2) 及一次旋转分部，
$$
       \mathbb E F^2\to m^2 A\,\mathbb E_e|Te|^2/4,\qquad
       \mathbb E(S F)/\sqrt L
              =\mathbb E[(Tu)\cdot(Tv)]\to m^2\mathbb E_e|Te|^2 .
$$
故 Cauchy 的差趋零，给 (1) 首式的二阶范数版本。

## 矩与似然

$F$ 有一致的次高斯尾，由 $|F|\le\|T\|\sqrt L|v-u|$ 及零和位移界。对分数也有同一性质。将 $\lambda_\theta$ 看成在整张图上将第 $j$ 层转过 $\theta a_j$ 的两层边缘，其中 $a_j$ 在 $0,L/2,L$ 依次取 $0,1,0$，之间线性。整图的对数密度比在 $\theta=t/\sqrt L$ 时形如
$$
                     t J_*+E_t,\qquad |E_t|\le C_T t^2 .
$$
这里 $J_*$ 是时间角流乘权求和，权为相邻 $a_j$ 之差除以 $\sqrt L$，符号按推前取值。误差逐构形成立，因为 $O(L^3)$ 条边上每个角都是 $O_T(t L^{-3/2})$。整图密度比期望恒一，故 $\mu_0 e^{t J_*}\le e^{C_Tt^2}$。而 $S/\sqrt L=\mu_0(J_*\mid\omega,\eta)$。这就给出分数的次高斯界，(1) 首式提升到每一固定阶。仍由条件 Jensen，密度比 $R_t=d\lambda_{t/\sqrt L}/d\lambda$ 的正负任意固定次幂在 $t$ 紧集上的期望有界。

按定义
$$
      \partial_t\log R_t(\omega,\eta)
             =L^{-1/2}S(\omega,e^{-t T/\sqrt L}\eta).
$$
在给定的 $\lambda$ 范数上，将右端换为相应的 $4F/A$，误差由首式及 Hölder 一致趋零，只需用 $R_{-t}$ 的二阶矩界。被转动的 $F$ 等于
$$
          F-t(Tu)\cdot(Tv)+O_T(t^2/\sqrt L).
$$
用 $v-u$ 的范数界后积分，得 (1) 第二式。正负次幂的结论由矩界和 Hölder 推出。

## 给定第一层后的等式

令 $f(t)=\mathbb E(e^{tF}\mid\omega)$。对任意第一层测试作一次第二层旋转分部，得到条件等式
$$
        \mathbb E[(S/\sqrt L)e^{tF}\mid\omega]
                   =t\,\mathbb E[(Tu)\cdot(Tv)e^{tF}\mid\omega].
$$
左边按 (1) 首式为 $4 f'(t)/A+o(1)$，右边为 $t|Tu|^2 f(t)+o(1)$，误差均在任意固定阶范数一致趋零，使用 $F$ 的指数界。解此一阶方程并用 $f(0)=1$ 即得 (1) 最后一式。
