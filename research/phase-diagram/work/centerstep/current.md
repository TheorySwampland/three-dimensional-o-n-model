# 自由盒中心异常要求几乎每一层尺度上的无质量电流谱

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge5$，$\beta>0$，$m_*(\beta)=0$。所有谱都取**零场偶周期盒的热力学极限** $\pi$，不把自由盒中心极限当作 $\pi$。用[二荷频带](../../../ising-to-o-n/work/non-gaussianity/nullcone/band.md)的记号，
$$
    z=s^1+\mathrm i s^2,\quad
    j_i(x)=\beta\operatorname{Im}(\bar z_x z_{x+e_i}),\qquad
    b_R^2=\pi(z_0^2\bar z_{R e_1}^2).
$$
$K$ 为对应整数流的协方差，即接触对角项减去 $j$ 的协方差。用边中点 Fourier 约定，$F(k)=\widehat K_{11}(0,k,k)$，$F_R=F(1/R)$。记 $L_R=K_{11}(R e_1)=-\pi(j_1(0)j_1(R e_1))$，$R\ge1$。下面给出一个单半径估计和一个有常数的极限。用到精确的格点谱锥，不用磁场四点的 Wick 假设。

## 结论

有常数 $C$，使整数 $R\ge2$、实数 $H\ge2$ 满足
$$
    \boxed{\quad F_{HR}\le C H^{-2}F_R+C H^3 R^3 L_R,
               \qquad 0\le L_R\le C b_R^2 .\quad}                  \tag{1}
$$
若一列整数尺度 $R\to\infty$ 满足
$$
     R F_R\longrightarrow\infty,\qquad
     F_{aR}/F_R\longrightarrow1\quad\text{对每个固定 }a>0,
                                                                    \tag{2}
$$
则有
$$
 \boxed{\quad
   \frac{\widehat K(k/R)}{F_R}
            \longrightarrow I-\frac{k k^{\mathsf T}}{|k|^2}
                  \quad(k_1k_2k_3\ne0),\qquad
             \frac{R^3 L_R}{F_R}\longrightarrow\frac1{2\pi}.
        \quad}                                                       \tag{3}
$$
第一个极限也在 $\mathbb R^3$ 的分布意义下成立，取谱在放大的基本区域外为零。这里是两点结论，不断言电流的高阶联合律是高斯的。

若普通自由盒中心不收敛到 $\pi$，可取异常半径子列 $L\to\infty$，有固定 $a_0,c>0$ 满足
$$
   \boxed{\begin{aligned}
      R^3 b_R^2&\ge c R^3 L_R\ge c' (\log L)^{-5/2}
                                   &&(2\le R\le L^{a_0}),\\
      R^3 b_R^2&\ge c R^3 L_R\ge c' (\log L)^{-1}
                                   &&(2\le R\le L^{a_0},\ R=2^i),
   \end{aligned}}                                                    \tag{4}
$$
其中第二行允许至多 $C\log\log L$ 个例外尺度。并且在同一范围的二进尺度中略去 $o(\log L)$ 个后，余下任意选列都满足 (2)–(3)。特别是 $N=5,6,7$ 的定心问题中，若在 $[2,L^{a_0}]$ 内任一半径上 $R^3 b_R^2=o((\log L)^{-5/2})$，则对相应的盒长列已足以保证定心。这里的极限指随盒长选取一处这样的半径。下文的量纲条件是必要条件，尚未排除 (3) 出现。

## 法向边的谱表示

记 $v_i(k)=2\sin(k_i/2)$。由[时间系数及横频单调性](../../../ising-to-o-n/work/infrared/decay.md#一条直线足够)、[对一般分量的应用](../../../ising-to-o-n/work/uniform-phase-diagram/center/frequency.md#二内盒的曲率)及[全联合谱锥 (1)](../erosion/cone.md)，在原点外可用光滑代表，
$$
       0\preceq\widehat K\preceq\beta I,\qquad
       \widehat K v=0,\qquad
       0\le\widehat K_{ii}(k)\le F(\|k\|_\infty).
$$
$F$ 不减。更具体地，对角元在各个横向频率的绝对值上分别不减，作为每个单独的 $2-2\cos k_j$ 的函数是非负、非降、凹的。确实，横向作时间时，实角流协方差谱是 Poisson 核的非负混合，每一项是该变量的非负常数除以非负仿射函数。减去这份谱，再加回接触项即得。故在 $0<h\le k\le\pi$，
$$
                  F(k)\le C(k/h)^4 F(h).                           \tag{5}
$$
逐次放大两个横动量即可。反射的联合谱表示在横动量非零时可逐点使用，或先在几乎处处作再用[切片的连续性](../erosion/cone.md#切片的解析性)。

写 $k=(w,u)$，$u$ 为非零二维横动量，$c_n(u)$ 为 $\widehat K_{11}(w,u)$ 在 $w$ 上的第 $n$ 个 Fourier 系数。时间反射给
$$
     c_n(u)=\int\lambda^{n-1}\,d\nu_u(\lambda)\qquad(n\ge1)
$$
其中 $\nu_u$ 非负。这里 $j_1$ 是从层零出发的边，在时间零层反射后其负号和 $K$ 中的负号相消，最近的自配对正好为 $c_1$。支撑在 $0\le\lambda\le e^{-c|u|}$，且按上述谱锥的精确系数，
$$
        D(\lambda)=\frac{(1-\lambda)^2}\lambda
                      \ge |u|^2-O(|u|^4)\quad(u\to0),
$$
在 $\lambda=0$ 置 $D=\infty$。记 $d\tau_u=4(1-\lambda^2)^{-1}d\nu_u$，$A_u=\widehat K_{11}(\pi,u)\ge0$。与 $w=\pi$ 相减，求和几何级数得到
$$
   \widehat K_{11}(w,u)
      =A_u+\cos^2(w/2)\int\frac{D(\lambda)}
                {D(\lambda)+4\sin^2(w/2)}\,d\tau_u .
                                                                    \tag{6}
$$
特别 $A_u+\|\tau_u\|=\widehat K_{11}(0,u)$。

## 取一张分离的真格平面

固定 $R,H$，取 $w=1/R$，$u$ 两个坐标各在 $[1/(HR),2/(HR)]$。由无散度及半正定性，
$$
       \widehat K_{11}(w,u)
        =\frac{v_\perp^{\mathsf T}\widehat K_{\perp\perp}
                                         v_\perp}{v_1^2}
                  \le C H^{-2} F_R .
$$
在 (6) 中，$A_u$ 和 $1-\lambda\ge1/R$ 的质量总和至多 $C H^{-2}F_R$。其余部分有 $1-\lambda\ge c/(HR)$，$\lambda^{R-1}\ge c$，故质量至多 $C HR\, c_R(u)$。由横频单调性有
$$
                F_{HR}\le C H^{-2}F_R+C HR\,c_R(u).
$$
取上述小方上的平均，用 $c_R\ge0$ 及 $\int c_R(u)\,du/(2\pi)^2=L_R$，证明 (1) 第一式。第二式由[有界荷换位及配对式 (3)](../../../ising-to-o-n/work/non-gaussianity/nullcone/band.md#四腿移到两个点)直接给出。与该文对 $r\le R$ 的求和不同，此处只检验一对法向边，间距恰为 $R$。

## 混合谱在大法向频率处

给出一个用于确定极限常数的估计。在 $k=(q,w,r)$ 满足 $0<q\le1$ 且 $|w|,|r|\le q$ 时，
$$
       |\widehat K_{23}(q,w,r)|
                   \le C |w|+C\frac{|w|}{q}F(q).
                                                                    \tag{7}
$$
现在取第二轴为时间，横动量为 $(q,r)$。一份是真实法向边 $j_2$，另一份是层零切向边 $j_3$。它们在时间零层上的反射内积给半正定的二阶矩阵谱测度，记对角元为 $\nu,\omega$，交叉元为 $\zeta$。法向元是 (6) 使用的 $\nu$，切向元给实角流的时间系数 $\int\lambda^n d\omega$，$n\ge0$。故 $\int d\nu\le C F(q)$，$\int d\omega\le\beta$。后者由实流协方差的算子上界，取时间频率的平均即得。支撑仍满足 $1-\lambda\ge c q$。

法向边中心在半整数，切向边中心在整数。交叉项按时间反射为奇，正负半整数相加给
$$
 |\widehat K_{23}(q,w,r)|\le
     2\int \frac{(1+\lambda)|\sin(w/2)|}
            {(1-\lambda)^2+4\lambda\sin^2(w/2)}\,d|\zeta|.
$$
因为 $\sum_{n\ge0}\lambda^n\sin((n+1/2)w)$ 恰是右边的分式去掉绝对值。在 $\lambda\le1/2$ 部分用 Cauchy 得 $C|w|$。其余部分使用 $\int d\nu/(1-\lambda)\le C F(q)$，再用
$$
  \int_{\lambda>1/2}(1-\lambda)^{-3}\,d\omega
      \le C q^{-2}\left[\widehat K_{33}(q,q,r)
                              -\widehat K_{33}(q,0,r)\right]
      \le C q^{-2} F(q).
$$
确实以 $h=4\sin^2(q/2)$ 表示时间频率，Poisson 核在零与 $q$ 处之差为
$(1+\lambda)\lambda h/[(1-\lambda)((1-\lambda)^2+\lambda h)]$，再用支撑下界即可。对交叉项作矩阵测度的 Cauchy 给出 (7)。

## 极限集中在无质量壳

沿 (2) 的一列 $R$，固定 $u$ 的两个分量都非零。取 (6) 中的横动量为 $u/R$，以 $F_R$ 归一，将 $\tau_{u/R}$ 推到变量 $d=R^2 D(\lambda)$，并把 $A_{u/R}$ 归入无穷远。所得非负测度总量趋一，由横频单调性及 (2)。在紧化半直线上取任一弱极限 $\gamma$，支撑在 $[|u|^2,\infty]$。对任意固定 $W>0$，由 (6)，
$$
     \lim\frac{\widehat K_{11}(W/R,u/R)}{F_R}
                         =\int\frac{d}{d+W^2}\,d\gamma.
$$
这里积分变量为 $d$，在无穷点被积函数取一。取 $W\ge1+|u|$。由无散度，右边乘 $W^2$ 后至多
$$
               |u|^2+C |u|^3/W .
$$
确实两个切向对角元至多 $F(W/R)/F_R\to1$，归一化的切向交叉元由 (7) 至多 $C|u|/W+o(1)$，其中第一项 $O(|u|/R)$ 用 $R F_R\to\infty$ 消去。令 $W\to\infty$ 用单调收敛得 $\int d\,d\gamma\le |u|^2$。故极限只能是 $|u|^2$ 处的单位原子。三个方向轮换便得 (3) 的对角元。谱矩阵在中点约定下为实对称，由格反演及协方差对称性即知。无散度在三个坐标非零时唯一确定三个交叉元。由 (5) 有统一的 $C(1+|k|^4)$ 上界，亦给分布收敛。

对时间系数，$R c_R(u/R)/F_R$ 对应于上述测度的积分，被积函数为 $R(1-\lambda^2)\lambda^{R-1}/4$，无穷取零。它在 $d$ 的紧集上一致趋于 $\sqrt d\exp(-\sqrt d)/2$，余尾一致小，因为 $d$ 大时 $R(1-\lambda)$ 至少为 $c\min(\sqrt d,R)$。对 $u$ 的支配函数可取 $C(1+|u|^4)e^{-c|u|}$，由 (5) 和谱支撑上界。因此
$$
      \lim\frac{R^3 L_R}{F_R}
         =\int_{\mathbb R^2}\frac{|u|e^{-|u|}}2\frac{du}{(2\pi)^2}
         =\frac1{2\pi}.
$$
这证明 (3) 第二式。

## 代入自由盒异常

若不收敛，按[自由柱端的异常下界 (3)](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)，沿一列盒长有 $2g(L^{-1/4})L^{1/2}\gtrsim1/\log L$。这里 $g$ 是一张平面的体化学势增压。由[化学势的有限频率上界 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/center/frequency.md#结论)，有常数 $a_1>0$ 使
$$
           F_R\ge c/\log L \qquad(2\le R\le L^{a_1}).
                                                                    \tag{8}
$$
两式都只用 $m_*=0$，未假设一般 Gibbs 态平移不变。取 $a_0=a_1/2$，将 $H=C_0\sqrt{\log L}$ 代入 (1)。因 $F_R\le\beta$，$C_0$ 足够大时可吸收首项，即得 (4) 第一行。再取固定二次幂 $H$ 使 $2C H^{-2}\le1/2$。只要 $F_R\le 2F_{HR}$，同一吸收给第二行。由单调性及 (8)，在二进尺度上各相邻的 $\log F$ 降幅相加至多 $O(\log\log L)$，这就估计了例外数。

最后略去 $R\le(\log L)^2$，并取 $m=\lfloor(\log L)^{1/4}\rfloor$。再去掉 $R<2^{m+1}$ 或 $\log(F_{2^{-m}R}/F_{2^m R})>1/m$ 的尺度。后者至多 $O(m^2\log\log L)$ 个。余下的任意选列都有 (2)，从而得到 (3)。特别，异常不仅要求[二荷频带](../../../ising-to-o-n/work/non-gaussianity/nullcone/band.md)中二荷盒和的上指数至少为 $3/2$，还要求在几乎所有这些尺度上，法向边的长距离关联与同尺度曲率之比趋于指定常数。
