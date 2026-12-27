# 大荷点对的流涨落与三条切向量

**条件推导，待复核。** 在[横向点向量](coherent.md#向量及共同极限)的两种真实连续实验中，取固定 $b\ne0$、轴上间隔 $d$，$s=k^{3/2}$。对任意正时间的流窗，从真实反射协方差中读出两份精确匹配的横向贡献。第三个方向在 XY 逐点得到，在 GG 先对间隔积分。这里的涨落比[确定场读数](matrix.md#反射范数的结论)放大 $\sqrt s$，即对 XY 原净流 $X$ 乘 $k^{-1/4}$ 并中心化。

## 结论

令 $a=(d/2,0),\ c=(-d/2,0)$。$F$ 为任意光滑紧支的复一形式，支在严格正时区，可穿过 $a$。$R$ 是时间反射，$\Theta F=-R^*\overline F$。用[真实点对期望](matrix.md#坐标和正核)，写
$$
     f_s(d,F)=\mathbb E_{s;d}Y(F),\quad
     B_s(d;F,G)=s\big[
           \mathbb E_{s;d}Y(\Theta F)Y(G)
                       -\overline{f_s(d,F)}f_s(d,G)\big].
$$
这是半正定的反射协方差。定义三个连续线性泛函
$$
 \begin{aligned}
      b_j(d,F)&=v_d(\mathcal L_{X_j^-}F),\qquad j=1,2,\\
      b_0(d,F)&=-\frac d{dd}v_d(F)
                                 +\frac12v_d(\partial_t F),
 \end{aligned}                                                       \tag{1}
$$
$X_j^-$ 取[一阶公式 (3)](angular.md#第一角数)。等价地，它们都是[两端场 (2)](matrix.md#坐标和正核)按**负侧端点**移动的三个偏导，保持正侧端和窗不动。$v_d(F)$ 可以用球面缩放或将两个局部图的原点移至各自端点后求导，故对穿过端点的窗同样光滑。

有
$$
 \boxed{\quad
          \liminf B_s(d;F,F)\ge
                   \frac{d^2}{\alpha}\big(|b_1(d,F)|^2+|b_2(d,F)|^2\big),
       \qquad \alpha=2a_*|b|^{3/2}/\sqrt{4\pi}.
       \quad}                                                      \tag{2}
$$
对 XY 可把右边改为三个分量之和。对两边，每一非负实 $\chi\in C_c^\infty((0,\infty))$ 都有
$$
 \boxed{\quad
         \liminf\int \chi(d)B_s(d;F,F)\,dd
                    \ge \int\chi(d)\frac{d^2}{\alpha}
                                    \sum_{j=0}^2 |b_j(d,F)|^2\,dd .
        \quad}                                                     \tag{3}
$$
这些下界对普通带荷概率的 $s\operatorname{Var}(Y(F))$ 亦成立。更具体地，(2) 的右边恰是相应中心化向量在两条横向一阶导数向量张成的空间内的投影范数平方的极限。对任意有限窗，可将 (2)–(3) 按任意复线性组合理解。

## 反射内积中微分一端

原正点向量 $\psi=\psi_s(0)$ 以 $S_n(Dd)^{-1/2}$ 归一。右槽取
$$
            \zeta_F=\sqrt s\,
                   \big([Y(F)\psi]- f_s(d,F)\psi\big).
$$
反射正性给 $\langle\zeta_F,\zeta_G\rangle=B_s(d;F,G)$，且 $\langle\psi,\zeta_F\rangle=0$。左槽只移动产生负侧镜像的点，在宏观坐标中移动该镜像 $h e_j$，记左槽单位向量为 $\psi^{(j)}(h)$。$j=0$ 时原正点向量相对于反射面实际向下移动 $D h$，按其新距离 $d-2h$ 归一。置
$$
             \eta_j=s^{-1/2}\partial_h\psi^{(j)}(0).
$$
这些导数在反射范数中存在，因为固定正距离处正时间能量的任意多项式矩有限，且横向动量受能量控制。三向量两两正交，且与 $\psi$ 正交。两横向使用 $\eta_j=i(\Pi_s)_j\psi$，纵向为 $(D/\sqrt s)(H-\langle H\rangle)\psi$。由旋转对称与[横向谱极限](spectrum.md#结论)，写
$$
 \begin{aligned}
        \|\eta_1\|^2=\|\eta_2\|^2
                    &= -d^{-1}\partial_d\big(s^{-1}\log S_n(Dd)\big)
                           \longrightarrow \alpha/d^2,\\
                   \|\eta_0\|^2
                    &=\partial_d^2\big(s^{-1}\log S_n(Dd)\big).
 \end{aligned}                                                       \tag{4}
$$
第一行的等式也可对横向位移后的径向二点取二阶导数。正时间导数只用总时间谱，未减去质量。对 XY，第二行恰为 $2L_{|n|}/(s d^2)$。对 GG 只由[距离割线 (5)](spectrum.md#正谱和实横向指数)和凸性得到局部测度收敛
$$
                    \|\eta_0\|^2\,dd
                            \ \rightharpoonup\ (\alpha/d^2)\,dd .
                                                                    \tag{5}
$$
确实先从对数中减去固定间隔的值，所得凸函数局部一致趋于常数减 $\alpha\log d$，对光滑窗作两次分部积分即可。正性再给测度收敛。

由 (1) 的轴上换图，直接对负侧端作导数可得
$$
 \begin{aligned}
       \langle\eta_j,\zeta_F\rangle
                    &= f_s(d,\mathcal L_{X_j^-}F),\qquad j=1,2,\\
       \langle\eta_0,\zeta_F\rangle
                    &= -\partial_d f_s(d,F)+\tfrac12 f_s(d,\partial_t F).
 \end{aligned}                                                       \tag{6}
$$
第一行中两端距离的一阶变化为零，第二行中距离变为 $d-h$，中点向正时间移动 $h/2$。左槽重新归一引入的导数乘以 $\langle\psi,\zeta_F\rangle=0$。对每个固定 $s$，位置导数与流窗共存由[真谐波位置差商](../current/harmonic.md#结论)和[单极位置差商](../current/puncture.md#结论)保证，因两个磁点仍互离。也可直接对左点作正时间转移微分。

## 投影与三向下界

由[主项 (3)](matrix.md#主项与换图)，(6) 第一行趋于 $b_j(d,F)$。故正交投影到 $\eta_1,\eta_2$ 的范数平方由 (4) 确实趋于 (2) 右边。对 XY，按[真实二点一流 (3)](../current/harmonic.md#结论)，$f_s(d,F)$ 恰为 $(n/(k b))v_d(F)$，导数也精确相同，故把第三向加上得点态三向界。

对 GG，在任一正间隔紧段上 $f_s(d,F)\to v_d(F)$ 局部一致。若否，沿违例间隔列再取收敛子列，[移动点表的临界律](critical.md#共同结论)及其矩收敛即给矛盾。因此 (6) 第二行按分布趋于 $b_0(d,F)$。取任意三个光滑系数 $a_j(d)$，由 $\|\zeta_F-\sum a_j\eta_j\|^2\ge0$，
$$
     B_s(d;F,F)\ge
          \sum_{j=0}^2\left[2\operatorname{Re}
                     \big(\overline{a_j}\langle\eta_j,\zeta_F\rangle\big)
                                   -|a_j|^2\|\eta_j\|^2\right].
$$
乘 $\chi$ 积分，以 (4)–(6) 取极限，再在 $\chi$ 支撑上取 $a_j=d^2b_j(d,F)/\alpha$，得到 (3)。若预先另有 (5) 及 (6) 第二行的点态导数极限，则在该点同样给三向投影；这里不假设这种加强。由反射协变，$Y(\Theta F)$ 与 $\overline{Y(F)}$ 同分布，Cauchy 把反射协方差上估为普通方差，即得后者的下界。

## 任意小开球内的严格性

取正侧任意避开磁点的小球，用实光滑向量测试。令
$$
               q(u)=\nabla\log\frac{|u-a|}{|u-c|},\qquad
               r=u-c .
$$
在该球上按 $c$ 求 (2) 所指两端场的导数，三列组成矩阵
$$
         \frac b{4\pi}
            \left(|q|\mathbf1+\frac{q\otimes q}{|q|}\right)
            \left(\frac{\mathbf1}{|r|^2}
                           -\frac{2 r\otimes r}{|r|^4}\right).
$$
第一因子可逆，因为 $|q|=d/(|u-a||u-c|)>0$，第二因子为非零倍反射，故三列在每点线性无关。选一个非负光滑小切口，用各列乘切口作三份窗，所得 $b_j$ 矩阵是正定积分 Gram 矩阵。故 (2) 的两向投影和 (3) 的三向项都能由任意小正时开球中的真流检出。纯梯度测试在该球内给零，非零读数必用到旋度。
