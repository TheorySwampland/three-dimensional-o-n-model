# 用二元检验的增量把三四次幂提升到一次

**有限矩阵定理，研究推导待复核。** 采用[两场等权标号](binary.md)的记号。任意两个三槽矩阵态 $\rho,\sigma$ 可以有核，维数不限。记
$$
       c_0=I_\rho(A:B\mid D),\qquad c_1=I_\sigma(A:B\mid D),
       \quad t=\max(c_0,c_1).
$$
令 $J$ 是公平选择两份态之一的经典标号，
$$
        \lambda= I(J:AB\mid D),\qquad
        \gamma=\sup_{E\ge0}
           \frac{|\operatorname{Tr}(\rho-\sigma)E|}
                        {\operatorname{Tr}(\rho+\sigma)E}.
$$
零分母略去。则
$$
    \boxed{\quad
             |c_1-c_0|\le C\big[\sqrt{t\lambda}+t\gamma\big] .
          \quad}                                                     \tag{1}
$$
常数绝对。下面使用 [Péter E. Frenkel 的量子相对熵积分公式](https://arxiv.org/abs/2208.12194)的等权版本。为说明数据处理前后取差仍能作二阶外推，先给本页所需版本的直接推导。

## 由惯性指数计数

设 $m$ 是矩阵态，$v$ 自伴、迹零、$-m\le v\le m$，在 $m$ 的支撑上计算。记
$$
          H(z)=\operatorname{Tr}(v-zm)_+
                       +\operatorname{Tr}(-v-zm)_+,
                          \qquad 0\le z\le1 .
$$
$X_+$ 表正部。设 $r>0$，$Z_r=(m+r)^{-1/2}v(m+r)^{-1/2}$。任给整数 $k\ge1$，
$$
       \int_0^\infty\operatorname{Tr} Z_r^{2k}\,dr
                          =2k\int_0^1 z^{2k-2}H(z)\,dz .           \tag{2}
$$

确实 $\|Z_r\|\le1$，对 $0<z<1$，$\pm Z_r$ 大于 $z$ 的本征值数就是 $\pm v-zm$ 大于 $zr$ 的本征值数，因两张差矩阵相合同。对 $r$ 积分得到 $z^{-1}\operatorname{Tr}(\pm v-zm)_+$，再按权 $2k z^{2k-1}$ 积分即得 (2)。

令
$$
            f(s)=\tfrac12\sum_{\pm}D(m\pm s v\Vert m),
                                    \qquad 0\le s\le1 .
$$
则
$$
            \boxed{\qquad
               f(s)=\int_0^1\frac{s^2}{1-s^2 z^2}H(z)\,dz .
                    \qquad}                                        \tag{3}
$$
先取 $s<1$。由[预解积分](filter.md#补片相对熵的对称估计)，单个相对熵的二阶导为 $\int_0^\infty\operatorname{Tr} Z_r^2(1\pm sZ_r)^{-2}\,dr$。取平均后幂级数只剩偶次项，每项都非负。$f(0)=f'(0)=0$，故积分两次得到
$$
            f(s)=\sum_{k\ge1}\frac{s^{2k}}{2k}
                              \int_0^\infty\operatorname{Tr}Z_r^{2k}\,dr.
$$
由 (2) 即得 (3)。$s=1$ 可由左侧有限维连续性和右侧单调收敛通过。

## 正的增量

对任一迹保持正映射，作对应 $m,v$ 的同时变换，记输出的函数为 $H_0,f_0$。则 $H_0(z)\le H(z)$ 对每一 $z$ 成立，因为 $\operatorname{Tr}X_+=\max_{0\le E\le1}\operatorname{Tr} XE$，变换的对偶把输出效果送至输入效果。因此若 $F=f-f_0$，由 (3)，对任意 $0<q\le1$，
$$
        \boxed{\qquad
             0\le F(s)\le\frac{s^2}{1-s^2}\,\frac{F(q)}{q^2}
                            \qquad(0\le s<1).
              \qquad}                                               \tag{4}
$$
这里 $s$ 可以比 $q$ 大任意倍。所用的控制量是一次信息增量本身，无须恢复两份各自的零点二阶导。

现在设 $\gamma>0$，置 $m=(\sigma+\rho)/2,\ v=(\sigma-\rho)/(2\gamma)$，正映射取限制到条件槽 $D$。于是 $F(\gamma)=\lambda$。按[两符号的上盖 (2)](binary.md#一个偶函数)有一个 $g$，满足
$$
      |c_1-c_0|\le2\gamma|g|+2\lambda,\qquad
               s|g|\le t+\lambda+2F(s)\quad(0<s<1).
$$
当 $\lambda\ge t$ 时 (1) 直接成立。否则取
$$
                  s=\tfrac12\min(1,\gamma\sqrt{t/\lambda}),
$$
$\lambda=0$ 时取 $s=1/2$。由 (4) 有 $F(s)\le Ct$，上面两式给出 (1)。$\gamma=0$ 时两态相同。

## 每次只须重做一份二值测量

令
$$
      \varepsilon=\sup_{0\le E\le1\ {\rm on}\ T}\;
                    \inf_{0\le E_0\le1\ {\rm on}\ D}\;
              \max_{\mu=\rho,\sigma}|\mu(E)-\mu(E_0)| .
$$
这里 $T=ABD$，$E_0$ 允许随 $E$ 改变，但须在两态上共用。若 $\gamma\le1/2$，则
$$
               \lambda\le C\gamma\varepsilon,\qquad
    \boxed{\quad
      |c_1-c_0|\le C\big[\sqrt{t\gamma\varepsilon}+t\gamma\big].
             \quad}                                                 \tag{5}
$$
第二式无需 $\gamma\le1/2$，较大时直接用 $|c_1-c_0|\le t$。为证首式，在 $H(z)$ 的两项各取最优 $E$ 和相应的 $E_0$。则
$$
                0\le H(z)-H_0(z)\le2\varepsilon/\gamma ,
$$
因为 $\pm v-zm$ 作为 $\rho,\sigma$ 的实线性组合，两个系数的绝对值和为 $1/\gamma$。代回 (3) 在 $s=\gamma$ 的差即得首式。更准确地，只须重做各偏置 $z\in(0,1)$ 的两枚最优二值测量。也不必分别保证两态误差，而可直接控制这两个偏置下的最优值之差。

这使[短臂的增长判据](growth.md)中 $\kappa$ 可增至 $\min(\beta,1-\nu)$，范围改为 $0\le\nu<1$。确实把 (1) 代入该文对整级两端值的比较，把 $\log^{3/4}(e/h)$ 换成 $\log(e/h)$ 即可，四个小量的那一步不改。

最后，$\varepsilon$ 也有单参数迹范数公式，
$$
     \varepsilon
      =\frac12\max_{0\le a\le1}
          \big(\|a\rho-(1-a)\sigma\|_1
                    -\|a\rho_D-(1-a)\sigma_D\|_1\big).             \tag{6}
$$
事实上两槽可达对 $(\rho(E),\sigma(E))$ 取值在平面紧凸集内，条件端的集包含于完整端的集。按闭凸分离，最大 $\ell^\infty$ 距离正是按 $\ell^1$ 单位方向的支撑函数最大差。同号方向没有差，反号方向写成 $\pm(a,-(1-a))$，用 $\operatorname{Tr}X_+=(\operatorname{Tr}X+\|X\|_1)/2$ 即得。若 $|2a-1|\ge\gamma$，两份有号态都已有确定符号，因此只须在 $|2a-1|\le\gamma$ 的小段检验。
