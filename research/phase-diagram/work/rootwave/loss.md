# 固定角根的正修正与总和的严格负修正

研究推导，待复核。任意固定有限 $N\ge2$，三维最近邻有序紧区间，二次幂边长 $L$。取**物理齐次场首根** $r_*$，用[接缝乘积 (2)](parity.md#余弦根和独立差)的参数 $\lambda_{a,L}$。单球面第一分量的特征函数为 $\phi$，正根依次为 $j_a$，$j=j_1$。置
$$
             \lambda_a^\circ=j^2/(2j_a^2),\qquad C=1/(48\rho).
$$

## 结论

对每个固定 $a$ 和全体参数之和，分别有
$$
 \boxed{\begin{aligned}
        L(\lambda_{a,L}-\lambda_a^\circ)
                   &\longrightarrow C\lambda_a^\circ(1-2\lambda_a^\circ),\\
        L\sum_a(\lambda_{a,L}-\lambda_a^\circ)
                   &\longrightarrow C\left[
                         \sum_a\lambda_a^\circ(1-2\lambda_a^\circ)
                                      -\frac{j^2}4\right]<0 .
 \end{aligned}}                                                       \tag{1}
$$
首位总为 $1/2$，其余每个固定序号的系数都严格正。第二行也就是[真实接缝荷](parity.md#接缝的正概率) $\mathbb E Q^2=\sum_a\lambda_{a,L}$ 的修正，因为每个独立差的方差是相应的 $\lambda$。该式表明只用有限多个最大角权求和会错判符号。其余的负项来自序号逃向无穷，下面还求出[序号与边长同阶的极限密度](angles.md#结论)所给的相同常数。

## 半盒差的二阶项

记 $M=(S_++S_-)/V,\ U=(S_+-S_-)/V,\ n=M/|M|$。则
$$
     L\,\mathbb E|U|^2\longrightarrow (N-1)m^2 C,\qquad
                      L\,\mathbb E(n\cdot U)^2\longrightarrow0 .
                                                                    \tag{2}
$$
这里 $m=m_*(\beta)$。直接在[中介场](direction.md#有序点的方向读数) $h_-=L^{-2-\theta}$ 作计算，选 $\theta$ 充分小。半盒符号的 Fourier 系数只有奇数时间频率，模长至多 $C_0/|k|$，固定奇整数 $k$ 时趋于 $2/(\pi|k|)$。对每根横轴，有限尺寸谱给
$$
       L\,\mathbb E_{h_-}(U^Y)^2
          \longrightarrow\frac{m^2}\rho
            \sum_{k\ {\rm 奇}}\frac{4}{\pi^2 k^2}\frac1{4\pi^2k^2}
                        =\frac{m^2}{48\rho} .
$$
遍历正负奇数，先用[周期非零模](orbit.md#最低一段格频)的低频值，再用非零频高斯支配取尾。纵向由[有限盒纵谱界 (5)](../thermal/finite.md#在有限图直接估谱导数)给出 $L\,\mathbb E_{h_-}(U^X)^2=O(L^{-1+2\theta})$。由方向集中 $n-e_X\to0$ 以及 $\sqrt L\,U$ 的一致四阶矩，纵向可换成 $n$。最后两项均已是不变量，用[整盒模长改权](../thermal/flat.md#从小场降回零场)给出 (2)，一致四阶矩所需的高阶界仍来自 $U$ 的零和及高斯支配。

令 $u^2=(1+c)/2,\ v^2=(1-c)/2$。把两半外场取为 $u e_X\pm v e_Y$，并置 $F^\circ(c)=\phi(ju)$。则在 $c$ 的复紧集上一致有
$$
 \begin{aligned}
      F_{r_*}(c)
        &=F^\circ(c)-\frac{j^2 C}{2L}v^2
                      \left[\phi(ju)+\frac{\phi'(ju)}{ju}\right]
                                                   +o(L^{-1}),\\
      F_{r_*}(-1)
        &=1-\frac{j^2 C}{2L}(1-1/N)+o(L^{-1}) .
 \end{aligned}                                                       \tag{3}
$$
取任一平方根，单球面函数按偶整函数读。事实上
$F_{r_*}(c)=\mathbb E\exp[\mathrm i V r_*(u M^X+v U^Y)]$。半盒对换令 $U$ 反号，故关于 $U$ 只须取二阶项，四阶余量 $O(L^{-2})$。零阶是 $\mathbb E\phi(V r_* |M|u)$，由[整盒模长矩](shape.md#结论)有 $\operatorname{Var}|M|=O(L^{-2})$，再将零阶在 $u=1$ 处用 $F_{r_*}(1)=0$，首根简单，得到 $V r_*\mathbb E|M|=j+O(L^{-2})$。故对一般 $u$，零阶为 $\phi(ju)+O(L^{-2})$。

二阶项中把 $Vr_* |M|$ 换为 $j$ 的误差是 $O(L^{-2})$，由四阶矩及 Cauchy。不变量 $|U|^2,(n\cdot U)^2$ 与 $n$ 独立。条件于这两个量及 $n$，$U$ 沿 $n^\perp$ 的部分二阶矩阵是
$(|U|^2-(n\cdot U)^2)(I-nn^{\mathsf T})/(N-1)$，与纵向的交叉项为零。用 (2) 及
$\mathbb E[(n^Y)^2 e^{\mathrm i t n^X}]=-\phi'(t)/t$ 即得 (3)。

## 取根和求和

将 (3) 的首式改写为
$$
     F_{r_*}(c)=F^\circ(c)
        -\frac C L\left[
             \frac{j^2}4(1-c)F^\circ(c)+(1-c)(F^\circ)'(c)
                   \right]+o(L^{-1}).
$$
因此根 $c_a^\circ=1/\lambda_a^\circ-1$ 的位移为
$C(1-c_a^\circ)/L+o(L^{-1})$，即 (1) 首行。取 $c=-1$ 的负对数导数，利用单球面乘积
$$
      (F^\circ)'/F^\circ=-\sum_a\frac{\lambda_a^\circ}
                                          {1-\lambda_a^\circ(1+c)}
$$
即得第二行。所有固定阶的 $c$ 导数都由复紧一致误差允许。符号由 $\sum_a\lambda_a^\circ=j^2/(2N)\le j^2/4$ 及平方和严格正得到。这里没有对余项断言温度导数。

## 同阶密度中的差

取[同阶角谱](angles.md)的密度 $w$，其中 $d=j$。设 $0<\delta<B$。在 $v_{a,L}/L\in[\delta,B]$ 这一段，$L\sum_a\lambda_{a,L}$ 的极限为
$\int_\delta^B w(u)/(2u^2)\,du$。将 $\lambda_a^\circ$ 与其对应坐标单独作同样截断，极限是将 $w$ 换成常数 $j/\pi$，因为 $j_a/a\to\pi$。两者之差在送 $\delta\downarrow0,B\to\infty$ 后为
$$
       \int_0^\infty\frac{w(u)-j/\pi}{2u^2}\,du
                      =-\frac{j^2}{192\rho}
                      =-\frac{C j^2}4 .                             \tag{4}
$$
事实上 $w(u)=j/\pi+O(u^2)$ 在零处成立，因 $P_\rho'$ 在零处实解析，取纯虚变量的实部消去一次项。由[变换 (1)](angles.md#结论)，以 $2t^2$ 除 $P_\rho(jt)-jt$ 再送 $t\downarrow0$，支配收敛给出该积分，系数用[显式解的小参数展开](liouville.md#半盒内的显式方程)。因此可见的两类尺度按各自极限加总给出 (1) 第二行的全部系数，但未由此断言两种截断之间的误差按绝对值趋零。
