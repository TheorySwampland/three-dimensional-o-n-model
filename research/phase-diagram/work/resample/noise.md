# 四轴条件响应的高斯观测尺度

研究推导，待复核。沿用[两块圆周](divergence.md)，$N\ge4$。最初给定的四轴外分量记为 $\mathcal H_0$，在此资料之外再独立逐处观测平方长度。时刻 $s>0$ 的资料为
$$
       \mathcal H_s=\mathcal H_0\vee
                \sigma(r a+W_r:\ 0\le r\le s),
$$
其中 $W$ 是独立标准布朗运动。写后验期望为 $\mu_s$，后验协方差为 $\operatorname{Cov}_s$，置
$$
        U_i(s)=H\operatorname{Cov}_s(f,a_i),\qquad
        V_i(s)=H\operatorname{Cov}_s(-g,a_i).
$$
与[自适应观察](observe.md)不同，所有位置的精度都随时间等速增加。

## 可截去的两端

对任意 $0<r<t$ 有
$$
 \boxed{\begin{aligned}
   \frac{h}4(M-hM')
       &\le \frac1V\int_r^t\mathbb E[U(s)\cdot V(s)]\,ds
                   +C(r M^{8/3}+1/t),\\
   \frac1V\int_0^r\mathbb E[U(s)\cdot V(s)]\,ds
       &\le C r M^{8/3}.
 \end{aligned}}                                                       \tag{1}
$$
特别可取 $r=M^{2/3},\ t=M^{-10/3}$ 使两端代价都是 $O(M^{10/3})$。若原来 $h(M-hM')\gtrsim M^{16/5}$，则至少在一个中间的二进时间段 $[s,2s]$ 上
$$
       \frac1V\int_s^{2s}\mathbb E[U(u)\cdot V(u)]\,du
                 \gtrsim M^{16/5}/\log(2/M)
$$
对充分小的 $M$ 成立。单独的两张表则对所有固定 $s$ 都有
$$
                0\le\mathbb E U_i(s),\ \mathbb E V_i(s)\le C M^2.
                                                                         \tag{2}
$$

## 证明

后验只需 $s a+W_s$，因为从过去各次观测减去终值的线性插值得到独立布朗桥。于是给定 $s>0$，可用等价的一次观测 $Y=\sqrt s\,a+\zeta$，$\zeta$ 为独立标准实高斯表。后验密度相对原半径律为逐处因子之积，故保有格条件，$U_i,V_i$ 都非负。在整个连续观察中，后验均值的鞅微分同[式 (5)](observe.md#连续观察)，只须以恒等投影替代其中的 $P_s$。具体地，从 $s a+W_s$ 的增量中减去 $\mu_s(a)\,ds$ 后是观察滤过下的连续鞅，二次变差为 $I\,ds$，对归一后验用 Itô 公式即可。

故 $H\mu_s(f)$ 与 $-H\mu_s(g)$ 的协方差从零时资料到时刻 $t$ 的增量为 $\int_0^t\mathbb E(U\cdot V)\,ds$。初始时两项对应的未变号均值相同，由给定 $\mathcal H_0$ 时的块交换对称性即得，故初始协方差非正。由全协方差公式，只需控制时刻 $t$ 的剩余条件协方差和初段贡献。对任意 $i$，$\mathbb E U_i(s)$ 的微分是
$-\sum_j\mathbb E[U_j(s)\operatorname{Cov}_s(a_j,a_i)]\,ds$，非正，另一项同理。在零时由[散度式 (1)](divergence.md#实散度的二次型)
$$
           \mathbb E[U_i(0)+V_i(0)]=\mathbb E p_i=c_2\le M^2 ,
$$
得 (2)。

初段用 $(A-B)^2\ge0$，将两项鞅增量的协方差上估为和的方差的四分之一。对初段终点的保留资料取 $Y=\sqrt r\,a+\zeta$。对散度 $D(\mathbf1)=H F$ 在高斯似然上分部，得
$$
     H\mu_r(F)=\sqrt r\,\mathbb E[p\cdot\zeta\mid \mathcal H_0,Y].
$$
这里 $\mu_0(F)=0$。故初段积分至多为 $r\mathbb E\sum_i p_i^2/4$。用角模型四次幂比较及半径不超过一，$x_i^4\le\langle z_i^2\rangle_a$，另一块同理。于是
$$
 \mathbb E (x_i y_i)^2
        \le (\mathbb E x_i y_i)^{2/3}
             \big(\mathbb E[\langle z_i^2\rangle_a
                               \langle w_i^2\rangle_a]\big)^{1/3}
        \le C M^{8/3},
$$
其中用了[两块同号积分 (5)](divergence.md#主项可达的幂次)。

末段的后验中，$H f,-H g$ 均递增且逐坐标导数不超过常数，由[两块局部导数](divergence.md#主项可达的幂次)。因此 $C\sum_i a_i-H f$ 及 $C\sum_i a_i+H g$ 都递增，两次用格条件得
$$
  H^2\mathbb E\operatorname{Cov}_t(f,-g)
        \le C^2\mathbb E\operatorname{Var}_t\left(\sum_i a_i\right)
        \le C^2 V/t .
$$
最后一步用 $\sum_i Y_i/\sqrt t$ 作估计，其均方误差为 $V/t$。这证明了 (1)。

两张响应的平均有 (2) 的控制。上述截断未控制其在同一组后验资料上的乘积，尤其不能按 (2) 直接把 (1) 的中段被积式上估为 $C M^4$。
