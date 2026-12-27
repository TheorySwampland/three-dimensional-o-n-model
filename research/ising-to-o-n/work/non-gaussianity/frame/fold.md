# 延长一条条件链的熵与两端都是稀有事件时的插入

**研究推导，待复核。** [两侧夹一枚二荷](../flux/bridge.md)的估计用两端各自的范数。这里对非负有界的两端给出**联合概率**的任意接近一次的幂。特别是两端各有正概率、但几乎不能同时出现时也有收益。先给出与自旋分量无关的论证。

## 只来回重复一步

取标准 Borel 空间上的平稳可逆 Markov 链 $(X_i)$，转移为 $P$，边缘 $\pi$。给定 $0\le A,B\le1$，置
$$
                  \mu_n=\langle A,P^n B\rangle_\pi .
$$
对任意整数 $n\ge1,l\ge0$，
$$
             \boxed{\quad
                      \mu_{n+2l}\ge\mu_n^{\,1+2l/n}.
                         \quad}                                   \tag{1}
$$
此处尚不要求正谱。先看示性函数，假定 $\mu_n>0$。在两个端点分别命中指定事件的条件下，整条链相对原来的路径律的熵为 $H=\log(1/\mu_n)$。它仍为一条依时间变化的 Markov 链，反向亦然。记此条件律下第 $i$ 步从前向后和从后向前的转移相对原 $P$ 的条件熵平均为 $a_i,b_i$。由熵的链式法则，
$$
                \sum_{i=1}^n a_i\le H,\qquad
                \sum_{i=1}^n b_i\le H.
$$
取 $a_i+b_i\le2H/n$ 的一步。先按条件链走到 $i$，在这一步上按条件反向核、条件正向核来回 $l$ 次，然后继续按原条件链向前。每次返回 $i$ 都有相同的条件单时刻边缘，故两端仍命中各自的事件。新路径律相对普通的 $n+2l$ 步路径律，熵为 $H+l(a_i+b_i)$。它至少为 $\log(1/\mu_{n+2l})$，即得 (1)。一般 $A,B$ 可在各时刻独立加一个均匀变量，把命中改为该变量不超过相应函数值。

## 乘积的短移仍保留联合概率

现再要求 $P$ 为二阶空间上的正半定算子。取整数 $u,v\ge d\ge1$，写
$$
         f=P^u A,\quad g=P^v B,\quad n=u+v,\quad
                          \mu=\langle f,g\rangle_\pi=\mu_n .
$$
任给 $0<\lambda,\theta<1$，有 $r>1$，使得
$$
        \boxed{\qquad
             \|(I-P^s)(fg)\|_r
                    \le C_{\lambda,\theta}(s/d)^\lambda\mu^\theta
                              \qquad(1\le s\le d).
                        \qquad}                                   \tag{2}
$$
所有常数都与链及两端无关。$\mu=0$ 时直接成立。因 $0\le fg\le1$，有一次界 $2\mu$ 及无穷次界一，因此只须证明一次界且两个指数可以任意靠近一。

### 从过去外推一步

取 $0<\epsilon<1/8$ 和整数 $k>2/\epsilon$。只须考虑
$$
             1\le s\le h_0=\frac{\epsilon d}{4k}\mu^{1/k},
$$
否则 $2\mu\le C_{\epsilon,k}(s/d)\mu^{1-1/k}$ 即可。取 $h=2\lfloor h_0\rfloor$，则 $s\le h\le2h_0$。将 $P^{u+s}A$ 用时间 $u,u-h,\ldots,u-(k-1)h$ 上的 $P^t A$ 作 $k-1$ 次 Lagrange 外推。由正谱，对 $|t-u|\le kh$，
$$
            \|\partial_t^k P^t A\|_2
                 \le\sup_{E\ge0} E^k e^{-tE}\le C_k d^{-k}.
$$
插值误差的二阶范数至多 $C_k s h^{k-1} d^{-k}$，由对单位向量配对的标量公式即得。各权与在 $u$ 处的插值权之差至多 $C_k s/h$。由 (1)，
$$
         \int g P^{u-jh}A\,d\pi
                 =\mu_{n-jh}\le \mu^{1-jh/n}
                 \le\mu^{1-\epsilon}\quad(0\le j<k).
$$
这里特意取偶数 $h$。因为各节点函数都非负，得到
$$
 \int g|P^s f-f|\,d\pi +\int f|P^s g-g|\,d\pi
       \le C_k\big((s/h)\mu^{1-\epsilon}+s h^{k-1}d^{-k}\big)
       \le C_{\epsilon,k}(s/d)\mu^{1-2\epsilon}.                    \tag{3}
$$

### 两端同时变化

记 $f'=f(X_s)$，无撇号时在 $X_0$ 取值，$g$ 同理。取 $L(z)=z\log z$，按连续性补零。在 $[0,1]$ 上 $L$ 是 $1-\epsilon$ 阶 Hölder。由相对熵对平方根差的上控，
$$
 \begin{aligned}
    \mathbb E\big[g(\sqrt{f'}-\sqrt{P^s f})^2\big]
        &\le\int g\big(P^s L(f)-L(P^s f)\big)\,d\pi\\
        &=\int (P^s g-g)L(f)\,d\pi+
             \int g\big(L(f)-L(P^s f)\big)\,d\pi\\
        &\le C_{\epsilon,k}
                \big((s/d)\mu^{1-2\epsilon}\big)^{1-\epsilon}.
 \end{aligned}
$$
首行只用 $a\log(a/b)-a+b\ge(\sqrt a-\sqrt b)^2$。末行把 $|L(f)|$ 用 $C_\epsilon f^{1-\epsilon}$ 上控，再对两项各用 (3) 及 Hölder。把平方根中 $P^s f$ 改成 $f$，由 $(\sqrt a-\sqrt b)^2\le|a-b|$ 及 (3)，代价至多同阶。按可逆性还可把 $g$ 换成 $g'$。由
$$
 |f'-f|\,|g'-g|
 \le(g'+g)(\sqrt{f'}-\sqrt f)^2+
                    (f'+f)(\sqrt{g'}-\sqrt g)^2
$$
得同时变化项期望有同一上界。把 $f'g'-fg$ 拆成此项对应的有号乘积及两个一次差，给定 $X_0$ 后对后两项用 (3)，即得 (2)。

## 真面与角频率记录上的应用

取三维最近邻零场单位球面、固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的周期极限，沿 $1<\rho<2$ 的二荷纪录。不用 W。置 $q_x=s_x^\top H s_x$，$H$ 实对称无迹，Hilbert–Schmidt 范数至多一。令 $0\le F_\pm\le1$ 各只读时间 $\pm t\ge d$ 的相应半空间，$1\le d\le R$。取时间零面上的横向实权 $w$，支撑直径至多 $R$。记 $\mu=\mathbb E F_-F_+$，$\theta\in(0,1)$。则
$$
 \boxed{\quad
   \left|\mathbb E F_-\left(\sum_y w_y q_{(0,y)}\right)F_+\right|
       \le C_\theta\,R b_R (R/d)^{\rho-1}\|w\|_2\ \mu^\theta .
          \quad}                                                   \tag{4}
$$
相同结论也适用于[角频率层](circle.md#非负的层间转移)或[单轴 Walsh 层](../fock/walsh.md#只变换一根轴)上的平稳链，要求 $q$ 与基底变换交换。此时在每一格距先取柱宽上极限，$\mu$ 同步取极限。两端读数可以依赖格距和柱宽。

确实取 $A,B$ 为各端对最近一张端面的条件平均。用 (2) 的 $\lambda>\rho-1$ 代入[转移时间倍增](../flux/bridge.md#转移时间的倍增求和)，支付横向平均转移 $s$ 步后的 $r/(r-1)$ 阶矩，即得 (4)。倍增首项用 $\|fg\|_r\le\mu^{1/r}$，可再调低 $r$ 使 $1/r\ge\theta$。变换后的链用[同一物理矩递推](../fock/walsh.md#同一枚二荷作测试)，一切分层矩因乘法交换而保持。只须先固定 $R$，所有所用的层距都可以取柱宽极限。

在普通物理半空间还能去掉横向平均，
$$
         \boxed{\quad
              |\mathbb E F_- q_0 F_+|
                  \le C_\theta b_R(R/d)^\rho\mu^\theta .
                \quad}                                             \tag{5}
$$
说明从 (4) 到 (5) 的细节。取 $0<2\delta<1-\theta$，选整数 $k$ 使 $k\delta\ge1$，令 $h=\max(1,\lfloor d\mu^\delta/(4k)\rfloor)$。用 $U_h$ 表 $[0,h)^2$ 上的横移平均，有
$$
      I=\big[I-(I-U_h)^k\big]+(I-U_h)^k .
$$
前一项的权满足 $\|w\|_2\le C_k/h$，应用 (4) 中的指数 $\theta+\delta$，由 $d/h\le C_k\mu^{-\delta}$ 付清。后一项在 $h=1$ 为零。否则用[中点高阶差分](../flux/bridge.md#回到点值及高阶差)上界为 $C_k b_R(R/d)^\rho(h/d)^k$。具体地，展开为 $k$ 枚任意长度至多 $h$ 的横移差的平均，各差可沿坐标步分拆为至多 $2h$ 项单位差，各单位差移到两侧端口后用该处的同指数算子界。这给 (5)。变换层上只使用 (4)，这里不借用物理空间的点值差分。

特别在 (4) 中取支在尺度 $R$ 的均匀横向窗，插入
$1+c(d/R)\sum w_y q_{(0,y)}/b_R$，$|c|\le1$。夹在任两份上述端点之间的值至少为
$$
            \mu-C_\theta(d/R)^{2-\rho}\mu^\theta
                  \ \ge\ -C_m(d/R)^m                         \tag{6}
$$
对任一固定 $m>0$，因为可使 $(2-\rho)/(1-\theta)>m$。这只是单次插入。许多步连续使用时，输入允许变得无界且有负部，不能直接把 (6) 的误差相加。
