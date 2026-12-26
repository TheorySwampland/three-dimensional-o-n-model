# 两个面对角反射给出的虚频上界

**研究推导，待复核。** 三维最近邻零场 $O(N)$ 任取偶周期立方盒极限。用第一坐标作时间，记另两动量为 $p,\tau$，写
$$
   y=2-2\cos p,\qquad a(E)=4\sinh^2(E/2).
$$
取一个有界实局部读数，支撑在第一、二坐标均为零的直线上，以此读数的自配对作平移 Fourier 变换 $S(\omega,p,\tau)$。固定实 $\tau\ne0\bmod 2\pi$，谱密度在该切片光滑有界。则 $0\le a(E)< y$ 时
$$
 \boxed{\qquad
           S(\mathrm i E,p,\tau)\le S(0,0,\tau).
 \qquad}                                                         \tag{1}
$$
左端是时间转移的真实解析延拓。即使 $y$ 不小也成立。一般的轴向单调性只把实频值压到右端。这里可将时间频率移到纯虚轴上，直至格点谱锥边缘。

特别地，任意固定 $N\ge2$，取
$$
    j_i(x)=\beta(s_x^1 s_{x+e_i}^2-s_x^2 s_{x+e_i}^1),
      \qquad d_0=\frac{2\beta}{N}\langle s_0\cdot s_{e_1}\rangle .
$$
取 $j_3$ 的自配对作 $S$，则右端就是 $d_0$，故
$$
    \widehat K_{33}(\mathrm i E,p,\tau)
       := d_0-S(\mathrm i E,p,\tau)\ge0 .
$$
记 $d\mu_{p,\tau}^{(3)}$ 为 $[j_3]$ 在横向 Haar 测度下的时间条件谱，以 $t$ 表示谱能量，有
$$
     \boxed{\qquad
       \int \frac{2\sinh t}{a(t)-y}\,d\mu_{p,\tau}^{(3)}(t)
                   \le d_0 .
     \qquad}                                                       \tag{2}
$$
$t=\infty$ 时核取一。特别在 $y>0$ 的边界 $a(t)=y$ 上没有质量。这个估计与分量数无关，不用自旋二点有严格反常幂。

## 实角切片

密度光滑性、沿坐标和面对角的谱表示见[能量下界的切片证明](../erosion/cone.md#切片的解析性)。对角时间取 $x_1+x_2$，写
$$
   \omega=\alpha+\xi,\qquad p=\alpha-\xi,\qquad
                       u=\cos\alpha,\quad v=\cos\xi .
$$
令
$$
             H(s,t)=S(\alpha+\xi,\alpha-\xi,\tau),
                    \qquad u=\tanh s,\quad v=\tanh t.
$$
先在实 $s,t$ 上定义。由平面中的置换和各自反号，对 $\alpha,\xi$ 可分别取反号，$H$ 对 $s,t$ 对称。两个余弦同时反号等价于 $\alpha,\xi$ 同时加 $\pi$ 再各自反射，故 $H(-s,-t)=H(s,t)$。

读数在对角反射面上，因而固定实 $t$ 有有限正测度 $\nu_t$ 于 $[-1,1]$，使
$$
       H(s,t)=\int\frac{1-r^2}{1+r^2-2r\tanh s}\,d\nu_t(r).
                                                                    \tag{3}
$$
事实上沿 $\alpha$ 的第 $n$ 个 Fourier 系数为 $\int r^{|n|}d\nu_t$，容许负转移。横向动量 $2\xi$ 改换代表时相应将 $r$ 反号。固定横向的表示先在几乎处处成立，再用各系数的连续性及有限正测度紧性延到每处，包括 $\tau\ne0$ 的指定切片。因时间系数趋零，在两端点无质量。记 $M=\sup_{\omega,p} S(\omega,p,\tau)$。先在 $r$ 上乘小于一的 Abel 因子，再在时间角 $0,\pi$ 用 Fatou，得
$$
                \int\frac{1+|r|}{1-|r|}\,d\nu_t(r)\le2M.
$$
这也证明 (3) 的逐点收敛。与此相同，原时间轴的测度支在 $r=e^{-t}\in[0,1]$，由[格点谱锥](../erosion/cone.md)有 $a(t)\ge y$。原时间角改为 $\mathrm i E$ 时，(3) 中的核换成 $2\sinh t/(a(t)-a(E))$。在 $a(E)<y$ 内可解析延拓，随 $a(E)$ 不减。

## 双曲角与条带

(3) 在 $|\operatorname{Im}s|<\pi/2$ 全纯。在 $s=x+\mathrm i b$ 处，被积式的绝对值至多是实参数 $x$ 处的 $1/\cos b$ 倍，把分母与 $\cosh s$ 相乘即见。由对称性，在另一变量中有同样的延拓。于是 $H$ 联合全纯于
$$
                  |\operatorname{Im}s|+|\operatorname{Im}t|<\pi/2,
                                                                    \tag{4}
$$
在每个严格较小的同形闭域上一致有界。具体地，固定实中心 $c,d$，实轴上将
$H(c+x,d+y)$ 乘 $e^{-x^2-y^2}$ 后作双 Fourier 变换。对任意 $0<b<\pi/2$，系数为 $O_b(M e^{-b\max(|\lambda|,|\lambda'|)})$，只需将较大频率对应的一条线移至高度 $\pm b$。反变换后除去高斯因子即得断言，点估计取实中心恰为目标点实部。不同中心的延拓在实平面一致，故相合。

当 $c=d\to\infty$，实平面上移位后的 $H$ 逐点趋向 $S(0,0,\tau)$。由上述 Fourier 估计和支配收敛，(4) 内任一固定复偏移也有同一极限。

令 $\pi/4\le L<\pi/2$，$h=L/2$，$\epsilon=\pi/2-L$。考虑
$$
                   F(z)=H(z+\mathrm i h,z-\mathrm i h).
$$
在 $|\operatorname{Im}z|\le h$ 的邻域内，$F$ 全纯有界，界可以依赖 $L$。在实轴 $F$ 为实，又 $F$ 为偶函数。上边界 $b(x)=\operatorname{Im}F(x+\mathrm i h)$ 因而为奇函数。此处第二变量恰为实数 $x$。若 $x\ge0$，则 $\operatorname{Re}\tanh(x+\mathrm i L)\ge0$，虚部非负。故 (3) 的 $r\ge0$ 部分对 $b(x)$ 非负，$r<0$ 部分分母的模至少为一。得到
$$
 \begin{aligned}
 b(x)&\ge-C M \operatorname{Im}\tanh(x+\mathrm i L)\\
     &\ge-C M\begin{cases}
           \epsilon/(x^2+\epsilon^2),& 0\le x\le1,\\
           \epsilon e^{-2x},& x\ge1 .
                    \end{cases}                                   \tag{5}
 \end{aligned}
$$

对 $0<\operatorname{Im}z<h$ 上的有界调和函数 $\operatorname{Im}F$ 用条带 Poisson 核，下边界为零，在下边界取内法向导数。由 Cauchy–Riemann 方程及奇性，对 $x\ge0$ 有
$$
 \begin{aligned}
        F'(x)&=\int_0^\infty [P_h(x-u)-P_h(x+u)]\,b(u)\,du,\\
        P_h(w)&=\frac{\pi}{2h^2(\cosh(\pi w/h)+1)} .
 \end{aligned}                                                     \tag{6}
$$
方括号非负，且
$$
       \int_0^\infty [P_h(x-u)-P_h(x+u)]\,dx
              =\int_{-u}^u P_h(v)\,dv\lesssim\min(1,u)
$$
一致于所取 $h$。这个抵消处理 $x=0$ 附近可能接近负谱极点的部分。由 (5)、(6) 得
$$
          \int_0^\infty (-F'(x))_+\,dx
                      \le C M \epsilon\log(2/\epsilon).
$$
已经知道 $F(+\infty)=S(0,0,\tau)$。所以全实轴有
$$
             F(x)\le S(0,0,\tau)+C M\epsilon\log(2/\epsilon).       \tag{7}
$$

## 回到原时间

固定 $0<|p|\le\pi$，沿 $\omega=\mathrm i E$ 取 $E\ge0$。此时
$$
       u=\cos((\mathrm i E+p)/2),\quad v=\bar u,\qquad
       1-|u|^2=(y-a(E))/4 .
$$
因此 $a(E)<y$ 时 $s=\operatorname{artanh}u$ 与 $t=\bar s$ 都在 $|\operatorname{Im}s|<\pi/4$。由 (4)，这个延拓与原时间谱延拓沿途一致，从 $E=0$ 附近的实角恒等式作一变量延拓即可。当 $a(E)\uparrow y$，$u$ 趋到单位圆且虚部不为零，故 $L=2|\operatorname{Im}s|\uparrow\pi/2$。用 (7) 及原时间谱单调性便得 (1)。

最后对 $j_3$，[相位曲率的有界性与零散度](../../../ising-to-o-n/work/ward/density.md#任意固定分量数时的必要条件)给 $0\le S\le d_0$，以及 $\tau\ne0$ 时 $S(0,0,\tau)=d_0$。在 (1) 中送 $a(E)\uparrow y$ 即得 (2)。$y=0$ 直接用实角零频。以上只用 $\tau\ne0$，积分应用可略去零测切片。
