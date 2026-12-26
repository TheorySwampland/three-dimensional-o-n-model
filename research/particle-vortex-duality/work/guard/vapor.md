# 不用柱曲率的正场净流长波压强

**研究推导，待复核。** 三维临界最近邻自由 XY。$h\downarrow0$ 为齐次第一轴正场，先取全格自由极限。写
$$
     \chi=M(h)/h,\qquad m=m_T(h),\qquad
     \rho=\frac{h^2}2\sum_x x_1^2K_h(0,x)>0 ,
$$
分别为横色磁化率、真实横色指数质量和普通边净流零频刚度。沿给定的 $L\to\infty$ 要求
$$
           Lm\sqrt\rho\longrightarrow\infty,\qquad
     \frac{\chi\log(2+L)}{\sqrt{\rho L^3}}\longrightarrow0.          \tag{1}
$$
这两项可同时由 $L\ge h^{-1+\sigma}$ 保证，某个 $\sigma>0$ 无条件存在，见末节。

对任一固定实光滑紧支向量窗 $F$，在第一轴场下考虑所有普通边的 Fourier 整数流 $I$，置
$$
                A_i(x)=\frac{1}{\sqrt{\rho L^3}}
                             F_i((x+e_i/2)/L).
$$
则对任意有限张固定窗和对应的边表，在每个复参数紧集一致，
$$
       \boxed{\quad
       E_h\exp\Big(\sum_j z_j(A_j\cdot I)\Big)
            \longrightarrow
          \exp\left(\frac12\int\Big(\sum_j z_j F_j\Big)^2\right).
        \quad}                                                      \tag{2}
$$
这给任意极化的白噪声、真实相位和化学势增压在原点附近的同一归一，含全部接触项。这里只要求 (1)，不假设磁指数、磁场极限或柱界。与[有柱界的结果](mist.md)相比，下面直接截短单条开闭路，没有使用偶部最大相关或高阶反射重构。所需观测尺度可以更长。

## 低频方差

记 $\widehat{\mathcal K}_h(k)$ 为普通边协方差，按边中点差取 Fourier 变换。固定 $h$ 时它连续且
$$
             0\preceq\widehat{\mathcal K}_h\preceq\beta_\chi I,
        \qquad \widehat{\mathcal K}_h(0)=\rho I .
$$
上界由同边接触减去真角流协方差。零频值见[正场刚度](../../../ising-to-o-n/work/infrared/stiffness.md#与正场的对接)，也可将梯度相位移到端点，在各轴除以 $4\sin^2(k_i/2)$ 后送零。这里固定正场时真角流两点绝对可和，因为反号奇空间沿每根坐标轴都有隙 $m$。

说明在 $m\le1$ 时有统一上界
$$
             \|\widehat{\mathcal K}_h(k)-\rho I\|
                            \le C |k|^2/m^2 .                      \tag{3}
$$
先取沿第 $j$ 轴的一步平移作时间。在远离同边层的配对中，普通边净流的一次插入是角表示的奇量乘虚数，[正场全格奇转移](../../../ising-to-o-n/work/large-charge/smoothfield.md#齐次场的全格转移)的范数至多 $e^{-m}$。为处理切向动量，先取有限切向权 $a_i(z)$，放在第零层附近各相应起点的 $i$ 向边，写 $X$ 为读数。设 $X$ 在整层零的反射下连同流变号后是偶或奇。对这样一份中心化实读数，半正反射及正一步转移把其沿轴的协方差写为
$$
              c_n=\epsilon\int_0^{e^{-m}} t^{n-2}\,d\nu(t)
                      \quad (n\ge2),\qquad
                   \epsilon\in\{1,-1\}.
$$
这里允许 $X$ 的边在 $[-1,1]$，用距中心一步的反射面制备。两份表无共用边时，其配对通过角导数等于相应角流配对，反射范数有限。欲完全避免边碰反射面，也可两侧各留两步，把 $n\ge2,n-2$ 同时换为 $n\ge4,n-4$，下文均按此后一版本。

零、一、二、三层系数绝对值及完整的一维 Fourier 乘子上界均为 $C\|a\|_2^2$。这是把裸的协方差算子界作用于 $X$ 的任意多个时间平移，格层重叠至多三。由 $c_n$ 在 $n\ge4$ 同号及零频值，$\sum_{n\ge4}|c_n|\le C\|a\|_2^2$，所以
$$
         \int\frac{d\nu(t)}{1-t}\le C\|a\|_2^2,\qquad
               \sum_{n\ge4} n^2 |c_n|\le C m^{-2}\|a\|_2^2.
$$
对于任意两份不具固定反射奇偶的线性读数，先分成各自的偶奇部分，再对转移矩阵元作 Cauchy，得到相同的绝对二阶矩上界，右端换成两个切向权范数的积。确实 $P^{n-4}$ 为正，每一项都能以两份自反射的绝对矩阵元几何平均上盖，再对 $n$ 用 Cauchy。复权可分实虚。用大方片归一切向平面波并放开边长，Fatou 给出各个切向频率上的同一绝对二阶矩界。边中点校正只把 $n$ 改动至多一格。因而每个矩阵元在每根坐标上的纯二阶导数至多为 $C/m^2$。

混合二阶也有同样的量级。上面的几何矩证明给 $\sum_{n\ge4}e^{mn/2}|c_n|\le C\|a\|_2^2$，因为 $(1-te^{m/2})^{-1}\le2/(1-t)$。同样地传到切向频率上。因此只沿任一根轴的虚部取 $m/2$ 以内，每个乘子仍有统一上界。固定 $h$ 时，实空间核本身受 $C e^{-m|x|_\infty}$ 控制，由两侧的局部角流有界和奇转移即得。所以乘子先已全纯于 $\sum_j|\Im k_j|<m$，在其中更小的闭管上有依赖 $h$ 的界。沿任意两个虚位移间的直线作三线比较并取实频率上确界，得在 $\sum_j|\Im k_j|\le m/2$ 上的统一界。边中点的约定只会使实周期加倍。由 Cauchy 得所有二阶导数的 $C/m^2$ 界。中心反演给每个矩阵元的一阶导数在原点为零，证得 (3)。

因此
$$
 E_h(A\cdot I)^2
           =\rho\sum_e |A_e|^2
               +O_F\!\left(\frac1{\rho m^2 L^2}\right)
           =\|F\|_2^2+o(1).
$$
误差用 Parseval 将 $|k|^2$ 换成各一阶格差的平方和。
## 一条开闭路的长度

先在有限自由体积中展开，正场端不配对，记全部内部闭路和两磁端之间的开路为 $\gamma$。取任一方向的代数线积分 $A_\gamma$，$n_\gamma$ 为普通边步数。对实 $A$ 有
$$
    \frac12 E_h(A\cdot I)^2
       \le \log E_h e^{A\cdot I}
       \le E_h\sum_\gamma(\cosh A_\gamma-1),
       \qquad
     E_h\sum_\gamma A_\gamma^2=E_h(A\cdot I)^2 .                    \tag{4}
$$
左端由[双定向二次下界](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)。右端和末式用[单圈删路](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)的推导，场端保留[开路删减](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)。具体地，沿闭圈的矩阵迹是 $2\cosh A_\gamma$，沿开路两端收缩为 $\cosh A_\gamma$。用 $tA$ 对 $t$ 微分，标出受导数作用的一条路。余图把步列消耗的振幅从各点删去，所有普通边和场边都变弱，故在 $A$ 上相对无偏移的配分比只降。在 $t\ge0$ 时，标记权 $A_\gamma\sinh(t A_\gamma)$ 非负，积分得右端。二阶时直接取等。

以 $\mu_{xy}$ 记第一轴齐次正场中两枚横色标签在 $x,y$ 的实路测度。对某个绝对 $c_0>0$ 有
$$
         \sum_y\int e^{c_0 n/\chi}\,d\mu_{xy}\le C\chi
                          \qquad(x\text{ 任意}).                    \tag{5}
$$
事实上[吸收过程 (1)](../../../ising-to-o-n/work/large-charge/absorption.md#结论)保留的是实际步数，每次继续的概率至多 $6\beta_\chi\chi/(1+6\beta_\chi\chi)$。这里 $\chi$ 为全格值，有限图的磁化不超过全格值，且 $h$ 小时 $\chi$ 有正常数下界。

取含 $A$ 支撑的边长 $O_F(L)$ 盒 $D$。由 (5) 得某个 $c>0$ 使
$$
 E_h\sum_{\gamma:\gamma\cap D\ne\varnothing,\ n_\gamma\ge1}
          e^{c n_\gamma/\chi}
                 \le C_F\left[L^3\chi+h^2\chi(L+\chi)^3\right].     \tag{6}
$$
对闭路，标记路上至少一次接触 $D$ 的边副本，切开一枚给定边 $xy$ 后得 $x\to y$ 开路，少一步。切边选择消去指数展开的阶乘，闭圈颜色二给至多 $2\beta_\chi$ 的额外系数。求和只需 $O_F(L^3)$ 枚边，用 (5) 即够。对开路，起点 $x$ 取全图时按有向端的强度为 $h^2d\mu_{xy}$。若触盒，则 $n_\gamma$ 至少为 $x$ 到盒的距离，用一半指数求和得到 $O_F((L+\chi)^3)$。故 (6) 一致于自由体积。

取截断长度 $N=C_1\chi\log(2+L)$，$C_1$ 充分大。按 (1) 第二项，右侧 (6) 只以固定多项式增长，因为 $\rho\le\beta_\chi$。又 $\chi\|A\|_\infty=o(1/\log(2+L))$。故 $n_\gamma>N$ 的路对 (4) 右端合计为 $o(1)$。其余路的 $|A_\gamma|\le N\|A\|_\infty=o(1)$，于是
$$
             \log E_h e^{A\cdot I}
                  \le \tfrac12(1+o(1))E_h(A\cdot I)^2+o(1).
$$
两项误差先统一于体积，仅在送全格后才用上一节的方差结论。结合 (4) 得实参数的 (2)。实参数每个紧集上的上界还控制了相应复多圆盘的模，因实部受同一组实测试控制。正规族给 (2)。

## 直接用场强

[严格磁二点幂](../../../ising-to-o-n/work/large-charge/magneticpower.md#结论)给 $X_r\le C r^{2-\eta}$，某个 $0<\eta<1/2$。令 $\xi^2=\rho/(hM)$。因 $\chi\to\infty$、正场横色核有界，$\xi\to\infty$。在半径 $\lceil4\xi\rceil$ 内保留至少一半行和，再撤场，有 $\chi\le C X_{\lceil4\xi\rceil}\le C'\xi^{2-\eta}$。又[临界正场的磁化下界 (2)](../../../ising-to-o-n/work/lee/transverse.md#结果)给 $\chi\ge c h^{-2/3}$，且 $m\ge c/\chi$ 由吸收过程直接得到。于是
$$
          m\sqrt\rho\ge c h\frac{\xi}{\sqrt\chi}
                 \ge c h\,\chi^{\eta/(4-2\eta)}
                 \ge c h^{1-\eta/[3(2-\eta)]},
           \qquad \frac{\chi}{\sqrt\rho}\le C/h .
$$
所以 $0<\sigma<\eta/[3(2-\eta)]$ 时，$L\ge h^{-1+\sigma}$ 即给 (1)。该充分长度只使用了临界的严格幂界，未证明它达到真实指数长度。

## 连同纵横磁窗

在 (1) 下，[混合压强公式](haze.md)同样适用，无须柱界。保留该文磁窗系数 $d=(\chi L^3)^{-1/2}$ 和 $b(h)$，普通边改用本页的 $A$，结论是
$$
       \mathcal Z_L(f,g,F)
           =\exp\left\{\frac12\int [b(h)f^2+g^2+F\cdot F]\right\}+o(1)
$$
于任意固定复参数紧集。下面核对所需的尺度。

* 正谱给 $\xi\le1/m$，故 $L/\xi\to\infty$。由 $L^3hM=L^3\rho/\xi^2\ge L(Lm\sqrt\rho)^2\to\infty$ 可知 $d/h\to0$。因此[磁窗的圆盘估计](haze.md#先看磁窗)和位移二阶矩判别原样成立。
* 实磁场移角产生的相位梯度，其本页单位下的振幅和任意固定阶缩放差分为 $O(\sqrt\rho\,d\sqrt{L^3}/(hL))=O(\xi/L)$。比较所用的 $h_\pm=h(1\pm C d/h)$ 都有 $\chi(h_\pm)/\chi(h),\rho(h_\pm)/\rho(h),m_T(h_\pm)/m_T(h)\to1$，由磁化及其除以场的相反单调性、刚度及其除以场平方的相反单调性、[横色质量的场强比](../../../ising-to-o-n/work/large-charge/clock.md)可见。因此两场下仍有 (1)。本页 (2) 及其证明对尺度归一后在 $C^1$ 趋零的紧支表一样给指数矩趋一。对实际非齐次磁化模长，用两份齐次场夹住同一实偏移，即可代替[实源移角](haze.md#实源移角)中的局部矩比较。
* [复参数取模](haze.md#复参数)仍只用上面的两场上界和 $L^3Md^2/h=1$，故得到全部复参数结论。
