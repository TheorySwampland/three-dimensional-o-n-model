# 每份物理荷在背景实磁源中的一侧热界

**研究推导，待复核。** 三维临界自由 XY 取任一伸缩不动磁聚点，沿用[完整球面磁迹](field.md#结论)与[各荷的路径积分](tilt.md#结论)。磁维数为 $\Delta$。记
$$
           \nu=\frac1{3-\Delta},\qquad
           p_3=\frac3{3-\Delta},\qquad p_2=\frac2{2-\Delta}.
$$
取第一色有界实窗 $0\le a\le B$，$T\ge0$，把 $X(a e_1)$ 简写为 $X(a)$。在出现的任一物理荷 $\chi$ 上置
$$
          A_T=D-T X(a),\qquad
          p_\chi(T)=-\min\operatorname{spec}(A_T|_\chi),\qquad
          H_{\chi,T}=A_T+p_\chi(T)
$$
其中 $0$ 表磁真空扇。下文不要求 $a$ 有正下界。用[固定荷的局部增场比较](../pairball/gap.md#结论)和[等距球面的配分上界](../hitting/pulse.md#各面上的正向磁化)，常数可依赖 $B$，不依赖荷、$s,T$。

## 结论

任意 $g\in L^{p_2}(S^2;\mathbb R^2)$、$0<s\le1$ 及正整数 $k$，有
$$
 \boxed{\begin{aligned}
   \log\|e^{-sH_{\chi,T}} e^{X(g)} e^{-sH_{\chi,T}}\|
          &\le C\left(T^{\Delta\nu}\|g\|_1+
                         1+s^{1-p_3}\|g\|_{p_3}^{p_3}
                                    +\|g\|_{p_2}^{p_2}\right),\\
     \|X(g)^k e^{-sH_{\chi,T}}\|^{1/k}
          &\le C\left(T^{\Delta\nu}\|g\|_1+
                 s^{-\Delta/3}k^{\Delta/3}\|g\|_{p_3}
                                  +k^{\Delta/2}\|g\|_{p_2}\right).
 \end{aligned}}                                                      \tag{1}
$$
第一行先按非负型读取，第二行包括所需的算子定义域。特别在完整物理空间用共同扣底 $H_T=A_T+p_0(T)$，有
$$
       \boxed{\qquad
           \|(1+D)e^{-sH_T}\|
                           \le C(s^{-1}+T^{p_3}) ,\qquad 0<s\le1 .
                  \qquad}                                           \tag{2}
$$
(1) 用 $H_T$ 时，每份荷上的第一行右端还可减去 $2s(p_0-p_\chi)$，第二行在取根前保留因子 $e^{-s(p_0-p_\chi)}$。这与[各荷能隙](../pairball/gap.md#结论)给出的 $p_0-p_\chi\ge d_\chi$ 相容。

## 一串瞬时实源

在时长 $2ms$ 上取背景 $q=T a e_1$，时刻 $s,3s,\ldots,(2m-1)s$ 各放一份球面窗 $g$，记这些源的和为 $\mathbf g$。记 $\mathbf b$ 为在相同时刻用 $|g|e_1$ 的源。在[底态变换 (2)](tilt.md#结论)及[正端点的路径记号](../pairball/gap.md#结论)中，有
$$
        \frac{Z_\chi(q+\mathbf g)}{Z_\chi(q)}
                    \le \frac{Z_0(q+\mathbf b)}{Z_0(q)} .           \tag{3}
$$
先取有界实窗并用小正厚度的薄层代替瞬时磁源，时间厚度可随 $m,s$ 改变，固定厚度时全部源有界。

在[两端正标记的原格表示 (3)](../pairball/gap.md#两枚正端点的欧氏实现)中，将背景保留在条件律内，给定两张壁后，对新增的指数按各处余弦的幂展开。每个实向量系数只多给非负强度及一份角度偏移。按[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，展开中的自旋单项式由全正壁的相应项上盖，偏移取零。格胞平均后向量模也至多是原模的格胞平均。两端仍是非负制备，撤去全正壁的代价按[全正端点 (4)–(5)](../pairball/gap.md#全正端点的代价趋零)在内壁趋零和外壁送远时消失。这里先固定 $m,s,T$，不在越来越长的柱上同时取极限。这就给出薄层版本的 (3)。

按[磁迹的指数界 (2)](field.md#结论)，在 $v_\chi^2dq$ 中单一时刻的磁窗有全部固定阶指数矩，因 $v_\chi$ 是本荷的 $D$ 底态。对有限个时刻及其薄层作 Hölder 和 Jensen，有共同尾界。路径二阶时间连续，故可把薄层送回指定时刻。一般 $L^{p_2}$ 窗由同一界逼近。该步可依赖单个 $\chi$，所得的 (3) 不含这份代价。

## 背景只多付线性项

在磁真空扇，令 $\mathcal P(F)=\log Z_0(F)$。有
$$
          \mathcal P(q+\mathbf b)-\mathcal P(q)
              \le C m T^{\Delta\nu}\|g\|_1+\mathcal P(\mathbf b).
                                                                    \tag{4}
$$
确实先取有界窗的薄层，对新增系数从零到一积分，由[同向正场的次可加性](../../lee/response.md#正场与分离源)，每点均值至多是仅有背景时的均值加仅有当前新增源时的均值。

背景均值在整段至多 $C T^{\Delta\nu}$。$T\ge1$ 时按[体源正向磁化](../hitting/pulse.md#各面上的正向磁化)，在当前球面半径为一的单位中取半宽 $r=c T^{-\nu}$ 的小盒。外侧用硬壁上界 $C r^{-\Delta}$，内侧至多 $C T r^{3-2\Delta}$，两项均为所求量级。即使在区间端点也只是把小盒内的源减小。$T\le1$ 时用零场磁二点与背景的卷积，整个球柱上
$$
        \int_{\mathbb R\times S^2}
                (2\cosh v-2n\cdot m)^{-\Delta}\,dv\,dm<\infty ,
$$
故得 $C T\le C T^{\Delta\nu}$。这些估计可先乘薄层窗积分，再按[等距球面 (4)](../hitting/pulse.md#各面上的正向磁化)的点和窗极限读取，因所有参数固定后才传格距。随后撤去薄层和窗上界，得 (4)。

由同一篇[等距球面上的配分估计](../hitting/pulse.md#各面上的正向磁化)，
$$
        \mathcal P(\mathbf b)
           \le C m(1+s^{1-p_3}\|g\|_{p_3}^{p_3}
                                     +\|g\|_{p_2}^{p_2}) .
$$
故 (3) 的左侧至多是 $e^{m R}$，其中 $R$ 为 (1) 首行的右端。

## 长段幂法在每一荷上使用

写 $L=e^{-s H_{\chi,T}}$，$d=d_\chi$。先用 $\min(e^{X(g)},K)$，置 $V_K=L\min(e^{X(g)},K)L$，它是有界半正定算子，亦保正。由[实磁源路径 (2)](tilt.md#结论)，

$$
  \begin{aligned}
     \langle v_\chi,V_K^m v_\chi\rangle
         &\le e^{-2ms(d+p_\chi(T))} Z_\chi(q+\mathbf g)\\
         &\le e^{mR}\langle v_\chi,e^{-2ms H_{\chi,T}}v_\chi\rangle
          \le e^{mR} .
  \end{aligned}
$$
将两端各换成 $\xi=v_\chi F$，$F$ 有界，只需多乘 $\|F\|_\infty^2$。对单位 $\xi$，按 $V_K$ 的谱概率作一次 Jensen，$\langle\xi,V_K\xi\rangle\le\langle\xi,V_K^m\xi\rangle^{1/m}$。先送 $m\to\infty$，再按稠密性和非负单调收敛撤 $K$，得第一式。

应用于 $\pm2\lambda g$，$\lambda>0$，有
$$
  \|e^{\lambda |X(g)|}L\|
    \le\exp C\left(1+\lambda a_1+
                      (\lambda a_3)^{p_3}+(\lambda a_2)^{p_2}\right),
$$
其中 $a_1=T^{\Delta\nu}\|g\|_1$、$a_3=s^{-\Delta/3}\|g\|_{p_3}$、$a_2=\|g\|_{p_2}$。对非零窗取
$\lambda^{-1}=a_1/k+a_3 k^{-1/p_3}+a_2 k^{-1/p_2}$，估计 $|X|^k\le(k/(e\lambda))^k e^{\lambda |X|}$，即得 (1) 第二行。

## 共同扣底后的能量

在完整物理空间，用 $H_T=A_T+p_0(T)$。由[各荷能隙 (1)](../pairball/gap.md#结论)，$H_T\ge0$，(1) 的附加因子确为同一个热步的标量改动。又 $0\le p_0(T)\le C T^{p_3}$，由[三维体源压强 (4)](../hitting/tilt.md#体压强给出最优系数)即可。故
$$
 \begin{aligned}
    \|D e^{-sH_T}\|
     &\le \|H_T e^{-sH_T}\|+p_0(T)
                                  +T\|X(a)e^{-sH_T}\|\\
     &\le C\left(s^{-1}+T^{p_3}+
                      T(T^{\Delta\nu}+s^{-\Delta/3}+1)\right).
 \end{aligned}
$$
由 $1+\Delta\nu=p_3$ 和 Young 不等式，得 (2)。此式及[端点带界 (6)](regular.md#在一侧的全部能层求和)还给
$$
          \|E_{\ge R}e^{-sH_T}\|\le
                    C\big(T R^{-2+\Delta}(s^{-1}+T^{p_3})
                              +R^{-2}(s^{-1}+T^{p_3})^2\big).
$$
事实上在 $D=H_T-p_0(T)+T X(a)$ 的前两项多用一次 (2)，把时间均分即可。该估计保留临界次数，不要求比 $2-\Delta$ 更高的径向正则性。
