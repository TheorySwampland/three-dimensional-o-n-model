# 倾斜平面内横向谱的三维极限

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$ 和有序逆温，记 $m=m_*(\beta),\ \rho=\rho_*(\beta),\ \lambda=m/\rho,\ A=m^2/\rho$。在 $X,Y$ 平面沿第一格向给实化学势 $\mu$，同面加实场 $hX$。按[实偏移模型](biased.md)先取体极限，令
$$
         T_{\mu,h}(x)=\langle Y_0Y_x\rangle_{\mu,h},\qquad
         Q_{\mu,h}(x)=\operatorname{Cov}_{\mu,h}(X_0,X_x).
$$
作用为复，$Y$ 均值为零。若 $h\downarrow0,\ \mu/\sqrt h\to u,\ k/\sqrt h\to p\in\mathbb R^3$，则
$$
 \boxed{\qquad
    h\widehat T_{\mu,h}(k)\longrightarrow\frac{A}{|p|^2+\lambda},
          \qquad
    h\widehat Q_{\mu,h}(k)\longrightarrow0 .
        \qquad}                                                     \tag{1}
$$
与[平面外横向谱](yukawa.md#结论)合用，只有平面外 $N-2$ 根轴的分母加 $u^2$。结论对 $(u,p)$ 的紧集一致。

令 $M=\partial_h\mathcal P(\mu,h)$。同面两种荷源的同号次模与异号超模给 $T_{\mu,h}(x)\ge0$，把 $Y=(z-\bar z)/(2\mathrm i)$ 代入协方差即可。共同转角给 $h\sum_x T_{\mu,h}(x)=M$。因此还有
$$
        \frac hM\sum_x T_{\mu,h}(x)\,\delta_{\sqrt h x}
           \ \Longrightarrow\
              \lambda\,\frac{e^{-\sqrt\lambda |y|}}{4\pi |y|}\,d^3y . \tag{2}
$$
这里 $M\to m$ 用[联合增压的方向选择](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)及凸性。

## 场波的两种二阶导数

先设 $k\ne0$，取 $f_x=\cos(k\cdot x)$，$k$ 为周期格频且 $2k$ 非零格频。任意频率用固定 $h,\mu$ 的绝对可和性逼近。记 $Z_\mu(t)$ 为把原场换成
$$
       h(\cosh(t f_x)X_x+\mathrm i\sinh(t f_x)Y_x)
$$
时的配分，$Z'_\mu(t)$ 为换成 $h(1+t f_x)X_x$ 时的配分，这里撇号表示另一族。记 $P_\mu(t),P'_\mu(t)$ 为相对于零偏移零场的体增压，故两者在零点均为 $\mathcal P(\mu,h)$。在实小 $t$ 有
$$
 \begin{aligned}
        P_\mu(t)&=P_\mu(0)
             +\frac{h t^2}4\left(M-h\widehat T_{\mu,h}(k)\right)
                       +O(h|t|^3),\\
        P'_\mu(t)&=P_\mu(0)+\frac{h t^2}4\,h\widehat Q_{\mu,h}(k)
                       +O(h|t|^3).
 \end{aligned}                                                      \tag{3}
$$
确实复小圆盘内由[定向作用的正场锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)无零点。对数增量除 $hV$ 后实部有一致上界，可在平面角展开中将两类场系数的模同时放大到 $h e^{|t|}/2$，再用[齐次偏移和场下的单点界](biased.md#复偏移的延拓)。沿实小 $t$ 的体极限可分块拼接，如[换接缝的有限费](fold.md#反射时保留的量)，固定 $h>0$ 即够。由正规族得导数收敛、余量一致，二阶的读数由[局部极限和指数尾](biased.md#局部收敛与指数尾)给出。

先处理第二式。第一格向转移正自伴，故 $\widehat Q_{\mu,h}(k)\ge0$。更具体地，在有限周期取一层内中心化 $X$ 的和，分别以给定横向频率的实正弦和余弦作权，相加恢复横向 Fourier 变换，因横向反射对称。在转移本征基上每一对本征值 $\alpha,\gamma\ge0$ 的系数是矩阵元模方，与交换项相同。时间周期记 $M_1$，令 $b=\gamma/\alpha$。两项的权之和按时间频率求和给
$$
   \sum_{l=0}^{M_1-1}e^{\mathrm i k_1 l}
         (\alpha^{M_1-l}\gamma^l+\gamma^{M_1-l}\alpha^l)
      =\alpha^{M_1}\frac{(1-b^{M_1})(1-b^2)}{1-2b\cos k_1+b^2}\ge0 .
$$
相等或零本征值取连续极限即可。另一方面，对 $P'_\mu(t)$ 用[慢偏移上界 (1)](fold.md#三个边向慢变偏移的二次上界)，$r=\sqrt h$，因 $f$ 平均为零，
$$
          \limsup P'_\mu(t)/h\le m+\rho u^2/2
                                 =\lim P_\mu(0)/h .
$$
由 (3) 再送 $t\to0$ 得纵向结论。$k=0$ 时将右侧改成 $m(1+t)+\rho u^2/2$，(3) 要加入一阶项 $htM$，二阶项加倍，仍然成立。

## 在场和键之间分配虚角

对第一个场波，任取实 $b$。在角展开上按逐点守恒把 $b t f$ 的场偏移挪到格边。于是剩余场角为 $(1-b)t f$，原来只有时间方向的偏移改成
$$
               \mu\,\mathbf1_{\{i=1\}} \ \pm\
                                  b t(f_{x+e_i}-f_x).
$$
整体加减号只取决于方向约定。该表除以 $r$ 后有界且相邻差趋零。其平方和的空间平均趋于 $u^2+b^2t^2|p|^2/2$，因为交叉项望远镜消失。故[慢偏移上界 (1)](fold.md)给
$$
      \limsup\frac{P_\mu(t)-P_\mu(0)}h
                \le\frac{t^2}4\,[m(1-b)^2+\rho b^2|p|^2]+O_b(t^4).
                                                                    \tag{4}
$$
取 $b=\lambda/(\lambda+|p|^2)$，即为所需上界。

反向在**未偏移的真实场 $hX$** 下给定全部平面外坐标，使用[整数流方差下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)。把常偏移 $\mu$ 与场偏移 $tf$ 同时放入这一式，再对平面外记录用 Jensen。无偏移时条件均值逐表为零，故条件方差取平均就是真实角流方差。交叉项为零，因为先取常偏移总流后对任一场腿的协方差平移不变，$\sum f=0$。由此
$$
        P_\mu(t)\ge P_0(0)+\frac{\rho(h)\mu^2}2
                     +\frac{h t^2}4\left(M(0,h)-h\widehat T_{0,h}(k)\right).
                                                                    \tag{5}
$$
这里在周期盒取体极限，常偏移的二次系数为[正场刚度](../../../ising-to-o-n/work/continuity/warm.md)，亦见[同面比较](ramp.md)，固定正场的二阶导与体极限可交换。按 $\rho(h)\to\rho$、[无偏移横向谱](../thermal/correction.md#结论)及联合增压方向选择，(5) 右边减 $P_\mu(0)$ 后除以 $h$ 的极限是
$$
                    \frac{t^2}4\left(m-\frac A{\lambda+|p|^2}\right).
$$
这恰为 (4) 优化后二次项。由 (3) 得 (1)。$k=0$ 用共同转角即可，(2) 由 Fourier 连续性定理得到。
