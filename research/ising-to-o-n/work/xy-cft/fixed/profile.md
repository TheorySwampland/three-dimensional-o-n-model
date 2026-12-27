# 在伸缩后的物理角上截取倒数矩

**研究推导，待复核。** 接[临界真壁的端值](terminal.md)，假定该处 $c<\infty$。由[整荷的实际分档](../pairball/reverse.md#传到真实平面的整荷)，[单盒检验](test.md)的 $\lambda_x$ 没有零点原子。用 $W$ 表 $\beta$ 荷的[保球权](weight.md)，$v$ 为正单位底态，$\mu=v^2 q$。正空间伸缩酉为 $L_a$，把物理长度乘 $a$。令
$$
           Y_0=W\int_{(0,1]}r^{-1}d\lambda_x(r),\qquad
           y_a=\frac{L_a^*Y_0}{(2a)^3 v} .
$$
$Y_0$ 先允许正无穷，正酉对非负函数的作用按递增极限。原格单点标记的归一为 $\psi_a=(2a)^{-3} L_a v$，距观察面 $a$，空间位移取零。

## 共同截幅的上盖

$Y_0$ 几乎处处有限。对每个 $K<\infty$，
$$
              \boxed{\qquad
            \limsup_{a\to\infty}\int(y_a\wedge K)\,d\mu
                                   \le c .
                      \qquad}                                       \tag{1}
$$
特别当 $c=0$，$y_a\to0$ 依 $\mu$ 概率成立，亦即对每个 $\epsilon>0$，$\mu(y_a>\epsilon)\to0$。这与[未截的调和判据 (6)](../pulse/posterior.md#一个足以排除无界时段的倒数条件)相差一致可积性。本页还给出哪一部分可能妨碍撤掉截幅。

## 将远壁测试留在源侧

对 $\ell>c$ 固定取
$$
          Z_R=Z\mathbf1_{\{R^3G_R\ge t/\ell\}},\qquad
          w_{a,R}=[E[Z_R\mid\Pi_a]]\quad (a>R).
$$
$\Pi_a$ 表在源的观察侧、距源 $a$ 的真面。先用 $a\ge B R$，$B$ 足够大且固定。由[子事件的同荷性](../pairball/mix.md#在任一子事件上只留同一物理荷)，
$$
          w_{a,R}\in\mathcal K_\beta,\qquad
                      0\le w_{a,R}\le\psi_a .
$$
确实给定 $S_R$ 可先将 $Z$ 换为 $R^{-3}F_R$。对任意非负代表 $b'$，$[b']=b\in\mathcal K_\beta$，有
$$
              \lim t E b'\ \ge\ \int b Y_0\,dq .
$$
为此先在 $a_A/t>\delta$ 上读取，$a_A$ 是一份单盒 $W_A$ 的非负代表，$a_A\le t$。这时 $t\mathbf1_{\{a_A/t>\delta\}}$ 二阶有界，在[附加参数图](../pairball/excess.md#附加一个角参数)中恰为
$(W/r)\mathbf1_{\{r d_A>\delta\}}$，阈值取连续点即可。取配对后送 $\delta\downarrow0$，得到所称下界。于是
$$
             \langle w_{a,R},Y_0\rangle
                    \le \lim t E Z_R=:c_R,\qquad c_R\to c           \tag{2}
$$
由[真律端值 (3)](terminal.md#按普通真律读取端值)成立。

令 $p_R$ 表测试 $\{R^3G_R\ge t/\ell\}$ 在 $\mu_R$ 下的极限质量，则 $p_R\to1$。由[底层上的系数 (5)](../pairball/mix.md#在任一子事件上只留同一物理荷)及其缩放，取常数 $\eta>0$，
$$
        \|(2a)^3L_a^*w_{a,R}-p_R v\|_2\le C(R/a)^\eta .             \tag{3}
$$
这里仅在每一对固定 $a,R$ 读原格极限，再改变这两个数。注意 $Z_R$ 用的是原点插入 $Z$，故相应壁函数是 $R^{-3}F_R$ 乘指标。固定 $p_R>0$ 的一个 $R$，再取足够大的 $a$，得 $w_{a,R}\ne0$。再加正时间的热步使它在该荷严格正，见[正热的支撑](fusion.md#正热步填满支撑)，仍满足 (2)。故 $Y_0$ 几乎处处有限。

取任意随 $a\to\infty$ 而趋无穷但 $R/a\to0$ 的有理 $R=R(a)$。定义
$$
                  h_a=(2a)^3 L_a^*w_{a,R}/v .
$$
于是 $0\le h_a\le1$，且 $\int |h_a-1|^2 d\mu\to0$。把 (2) 改写为 $\int h_a y_a\,d\mu\le c_R$，即得
$$
             \int(y_a\wedge K)\,d\mu
                   \le c_R+K\int(1-h_a)\,d\mu .
$$
这证明 (1)。亦可令 $K=K_a$ 趋无穷，只须 $K_a(1-p_R+(R/a)^\eta)\to0$。

## 可能的损失仅由调和部分造成

令 $Y_\infty$ 是[无穷占据的调和余量 (1)](../pairball/lifetime.md#结论) $U_\infty$ 在物理角 $x$ 上的条件平均，置
$$
                         z_a=\frac{L_a^*Y_\infty}{(2a)^3 v}.
$$
$0\le Y_\infty\le Y_0$，且
$$
                    S_sY_0\downarrow Y_\infty
                                         \qquad (s\to\infty),
$$
因为扩大空间中的 $W/r=W+U$，$S_sW\downarrow0$，对 $x$ 的条件平均与热步交换。在非负无界情形先用递增逼近，再在降极限时用几乎处处有限的条件平均上盖 $Y_0$。$Y_\infty$ 热调和且平移不变。

若对某个 $a_0>0$ 有 $\langle\psi_{a_0},Y_0\rangle<\infty$，则
$$
 \boxed{\begin{aligned}
          \int z_a\,d\mu&=c_0=\langle\psi_{a_0},Y_\infty\rangle
                                      &&(a>0),\\
          \lim_{a\to\infty}\int |y_a-z_a|\,d\mu&=0 .
 \end{aligned}}                                                      \tag{4}
$$
第一式用正热步和调和性移到任意 $a$，第二式用 $a>a_0$ 时
$$
       \int(y_a-z_a)d\mu=
             \left\langle\psi_{a_0},
                         S_{a-a_0}Y_0-Y_\infty\right\rangle
$$
及支配收敛。

在此条件下若 $c_0>c$，则存在角事件 $E_a$ 满足
$$
          \mu(E_a)\to0,\qquad
          \liminf_{a\to\infty}\int_{E_a}z_a\,d\mu\ge c_0-c .        \tag{5}
$$
可以取 $E_a=\{h_a<1-\delta_a\}$，令 $\delta_a\downarrow0$ 充分慢。确实在补集上由 (2) 给上界 $c_R/(1-\delta_a)$。若 $c=0$，这说明一旦有非零调和余量，它在放大后给出的固定正质量**全部**集中到 $\mu$ 概率趋零的事件上。只要沿任意一列 $a\to\infty$，归一化调和密度与 $\mu$ 存在正的重叠下界，即可排除。等价的重叠读数是 $\int(z_a\wedge1)\,d\mu$。

即使未给出 $a_0$ 处的可积性，也有 (1) 以及 (2)–(3)。特别，若 $c=0$ 且一份非零 $Y_\infty$ 还有
$L_{a_j}^*Y_\infty=a_j^3Y_\infty$ 于某列 $a_j\to\infty$，则 (1) 直接矛盾。本文没有从热调和性推出这种伸缩律。真面振幅可能在趋零概率的事件上增长，仍然需要对那部分作估计。
