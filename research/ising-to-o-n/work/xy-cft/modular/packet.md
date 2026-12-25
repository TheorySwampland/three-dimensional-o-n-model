# 两个伸缩平均和一条有限光线上的交换子

**研究推导，待复核。** 在[伸缩下界](dilation.md)的条件下，已知尺度律及 $1/2<\Delta<1$，可不对所有自伴词要求伸缩能量的统一下界。只用一枚固定磁窗与一个平移差，两个对角项都能先由格点磁极限的已有性质消去。

## 只测两个平均之和与差

固定实光滑 $k\ge0$，非零，紧支在 $(0,\infty)$，以及实非零 $h\in C_c^\infty(\mathbb R)$。内积第二槽线性。$P$ 为支在开放未来锥 $V$ 的任意形式自伴磁多项式。$e_0$ 表示时间方向，$U_s=e^{isD}$ 表示伸缩，$T$ 表示平移。取

$$
 \begin{aligned}
 X&=\int_0^\infty k(r)\phi^1(r,0)\Omega\,dr,
 &Y&=(T(ae_0)-1)P\Omega,\qquad a>0,\\
 X_L&=\int h(s/L)U_s X\,ds,
 &Y_L&=\int h'(s/L)U_sY\,ds.
 \end{aligned}
$$

不除以 $L$，$h'$ 是原函数的导数。$X$ 是**实时间**的轴上涂抹，由[一次空间的谱表示](cone.md#只剩一个概率测度)属于任意阶能量域，空间上以近似单位光滑化即可在这些范数内得到它。它不是欧氏随机场在直线上的迹。

以下判据推出同一极限的全部磁矩共形。对每个固定 $P,a$，只要求两个符号各自有

$$
 \boxed{\quad\liminf_{L\to\infty}
       \langle X_L\pm Y_L,D(X_L\pm Y_L)\rangle\ge0 .\quad}               \tag{1}
$$

条件可按 $P,a$ 分开，不要求任何同阶或跨阶的一致性。可只检验角荷 $\pm1$ 的 $P$。事实上，若 (1) 失败，两个符号的极限是互为相反数的非零常数。

## 对角项与交项

记 $R_{A,B}(s)=\langle A,U_s B\rangle$，$A,B$ 取 $X,Y$ 中的任一个。则

$$
                 |R_{A,B}(s)|\le C_{P,a,k}e^{-c|s|}.                  \tag{2}
$$

当 $s\ge0$ 且 $A=Y$ 时，把平移差移到右侧，得到 $T(-ae^{-s}e_0)-1$ 作用于 $B$，用 $B$ 的一次能量范数。当 $s\le0$ 且 $B=X$ 时，伸缩权直接给 $e^{s\Delta}$，其余是光滑能量向量与点场真空向量的有界配对，见[单时间轴上的界](phase.md#只用一根时间轴)。另一半由交换两槽、取共轭即得。

任意固定 $g\in C_c^\infty(\mathbb R,\mathbb R)$，写 $A_L(g)=\int g(s/L)U_s A\,ds$。分部积分给 $D A_L(g)=i A_L(g')/L$。故

$$
   \Re\langle A_L(g),D B_L(j)\rangle
       =-\int\Im R_{A,B}(u)\int g(v)j'(v+u/L)\,dv\,du .               \tag{3}
$$

右侧用 $j'(v)$ 替换 $j'(v+u/L)$ 时误差 $O(1/L)$。对角项因 $\int gg'=0$ 都是 $O(1/L)$。对交项则有

$$
 \Re\langle Y_L,D X_L\rangle
       =-\|h'\|_2^2\int_{\mathbb R}\Im R_{Y,X}(s)\,ds+O(1/L).
$$

所以 (1) 只检验一个普通绝对收敛积分为零。支在 $V$ 的词可任意长，每次只用一张固定的有限表。

## 还原类时相位

令 $F(t)=\langle P\Omega,\phi^1(t,0)\Omega\rangle$。用 $u=e^s r$，
$$
 \int_{\mathbb R}R_{Y,X}(s)\,ds
     =\left(\int r^{-\Delta}k(r)dr\right)
        \int_0^\infty u^{\Delta-1}[F(u-a)-F(u)]du.                     \tag{4}
$$
右侧末项按通常截断收敛。尾部平移变量后幂权差可积，端部 $O_a(R^{\Delta-1})$，对 $r$ 在固定正紧集中一致，故可先截断 $s$ 再换元。由 (1)–(4) 可得
$$
       \Im G(t)=0\quad(t<0),\qquad
       G(t)=\int_0^\infty u^{\Delta-1}F'(t+u)\,du .                    \tag{5}
$$
这是对 $a$ 微分。$F$ 有界给尾积分经分部后局部一致收敛，近点用 $F'$ 有界。

下述反演也适用于下一节的光线。设 $F(t)=\int_{(0,\infty)} e^{itp}\,d\mu(p)$，复测度有限且有各阶正矩。这是由光滑 $P\Omega$ 与逐能带点向量得到的。对 (5) 加 $e^{-\epsilon u}$ 再送 $\epsilon\downarrow0$，其频率乘子为 $i\Gamma(\Delta)e^{i\pi\Delta/2}p^{1-\Delta}$。因而

$$
 \frac{1}{\Gamma(\Delta)\Gamma(1-\Delta)}
 \lim_{\epsilon\downarrow0}\int_0^\infty
            e^{-\epsilon v}v^{-\Delta}G(t-v)\,dv
                       = e^{i\pi\Delta} F(t).                         \tag{6}
$$

确实，第二个积分的乘子除去 Gamma 因子为 $(\epsilon+ip)^{\Delta-1}$，与 $p^{1-\Delta}$ 乘积的模不超过一。两个极限均可用谱测度支配。$t<0$ 时 (5) 使 (6) 左侧实，故得过去类时相位。对一个给定双锥内的词和严格在其过去的点，把未来锥尖放在该点正上方很小距离，整词仍在此未来锥中。由平移协变及[类时相位判据](phase.md#一枚外腿)即得共形。

## 可以只取一条固定零向

下面的检验与 (1) 等价，不含长段，也不用在零向直线上定义一次 Hilbert 向量。取固定 $n=(1,e)$，$|e|=1$，改用
$$
                  F_n(t)=\langle P\Omega,\phi^1(t n)\Omega\rangle .
$$
只须对每个上述 $P$ 检验
$$
         \boxed{\quad
           \int_0^{R_P}u^{\Delta-1}\partial_u\Im F_n(u)\,du=0 .
                \quad}                                               \tag{7}
$$

这里 $R_P$ 可取支撑中 $x$ 的
$$
       \frac{(x^0)^2-|\mathbf x|^2}{2(x^0-e\cdot\mathbf x)}
$$
的上确界再加任意正数。此后 $un$ 与整份词的支撑类空，故 $\Im F_n(u)=0$，这一步只用 Wightman 局域性。积分的起点也可以通过
$\int_0^{R_P}u^{\Delta-1}\partial_u(F_n(u)-F_n(0))du$
的分部形式处理。量上，$\Im F_n(u)$ 正是 $P$ 与外腿的真空交换子除以 $2i$。

给 $P$ 作 $an$ 的未来平移，$a>0$，仍支在 $V$，因此 (7) 给光线版 (5) 于所有 $t<0$。光线生成元 $p=p_0-e\cdot\mathbf p$ 非负且不超过 $2p_0$，按 (3) 的[标量谱密度](cone.md#只剩一个概率测度)无零点原子。应用 (6) 并令 $t\uparrow0$，便有 $e^{i\pi\Delta}F_n(0)\in\mathbb R$。将锥尖放在指定过去点即可。

反向若已得过去相位，则对时间轴或光线 $F$ 均有 $e^{i\pi\Delta}F(t)$ 在 $t\le0$ 实。置 $\alpha=1-\Delta$，有
$$
 \frac{G(t)}{\Gamma(\Delta)}
    =\frac{\alpha}{\Gamma(1-\alpha)}
       \int_0^\infty
       \frac{e^{i\pi\Delta}(F(t)-F(t-v))}{v^{1+\alpha}}\,dv .
$$
这是左侧分数阶导数。对指数函数积分分部给乘子 $(ip)^\alpha$，乘 $e^{i\pi\Delta}$ 即是 (5) 的乘子除以 $\Gamma(\Delta)$。积分近零用一阶矩，远处用总质量。故 $G(t)$ 在 $t\le0$ 实，既给 (7)，又对平移参数积分得到 (4) 虚部为零。至此只有非平凡外腿与高阶词交换子的有号相消尚待从格点证明。
