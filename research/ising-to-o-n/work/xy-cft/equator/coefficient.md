# 用第三个点的对称性留下真空系数

**研究推导，待复核。** 计算[局部伸缩式 (11)](dilation.md#需要的二阶输入)在[两枚三次插入](pair.md)的共形场上给出的数。取同一份固定场 $P$ 和 $\|U\|\le1$，$d=3-h$，$\tau=1/d$，$V=2\pi^2$。这里只用连续场计算，不假设原格已经给出该二阶式。

## 球面上的有限部

在 $S^3$ 用共形换元后的第一色源 $f=T$，取[接触长度 (1)](pair.md#在局部磁单位扣一次接触)为 $L=T^{-\tau}$，记两点连通配对为 $C_T(p,z)$。取任一固定点 $p$，$r=|p-z|$ 为弦长。写
$$
           l(p,z)=\log(1-|p-z|^2/4),\qquad
           I(T)=\operatorname{FP}\int_{S^3} l(p,z) C_T(p,z)\,d\sigma(z).
$$
$\operatorname{FP}$ 表 $r>\epsilon$ 后加回 $\pi\|U\|^2/\epsilon$ 再令 $\epsilon\to0$。这是[碰撞余项 (2)](pair.md#在局部磁单位扣一次接触)所需的唯一扣除，因为 $l=-r^2/4+O(r^4)$。$I$ 在 $T>0$ 光滑，求导以后不需要这项，亦见[参数微分](pair.md#改动邻域外的源及有限微分)。

有
$$
 \boxed{\quad
    I(0+)=\frac{\pi^2}{6}\|U\|^2,\qquad
    I(T)=c_*T^\tau+o(1)\qquad (T\to\infty).
       \quad}                                                       \tag{1}
$$
对第一式，$T\log T\to0$，(1) 型接触的源项及其乘长度对数的项都趋零。在固定孔下直接取极限，(4) 型单环估计对 $0<T\le1$ 保持，因为环的常数部分只多出有界的 $T\log T$，故可在减去真空项的可积余量中取极限。余下真空核是 $r^{-6}\|U\|^2$。用极角 $2u$，单位系数下的积分为
$$
     \frac{\pi}{2}\operatorname{FP}\int_0^{\pi/2}
                   \cot^2 u\,\csc^2 u\,\log(\cos^2 u)\,du
      =-\frac{\pi}{3}\operatorname{FP}\int_0^{\pi/2}\cot^2 u\,du
      =\frac{\pi^2}6 .
$$
分部积分的端项只有一次负幂，$\epsilon=2\sin u$ 同 $2u$ 的替换无常数。

为证第二式，置 $\lambda=T^{-\tau}$，$s=\lambda^2$。取 $p$ 作立体图中心，$z$ 对应平面位置 $\lambda y$，$w_s(y)=(1+s|y|^2/4)^{-1}$。则
$$
        I(T)=\lambda^{-3}\operatorname{FP}
          \int_{\mathbb R^3}\log w_s(y)\, C_{w_s^d,\,w_s^{-1}}(0,y)\,dy .
                                                                    \tag{2}
$$
两点的共形长度倍率为 $\lambda$ 及 $\lambda w_s(y)$，球面指定的 $L=\lambda$ 恰好变成 $1,w_s(y)^{-1}$，无额外 $\log T$。第二点的三次权同体积抵消，弦长 $r=\lambda |y|\sqrt{w_s(y)}$。从 $r$ 端的有限部换成平面半径端，倍率后余下的位移为半径三次，所以不改常数。

对 $|y|\le c/\lambda$ 且 $|y|\ge1$，配对由[正场壳 (3)](pair.md#两点离开以后)给 $C e^{-c'|y|}$。球面上与 $p$ 相距固定正距的余部，另选立体图使两点都在共同有界平面图中，变换到 $\lambda$ 的单位后，两点距离至少 $c/\lambda$，附近及其间有共同正场壳，接触长度在固定紧内区间。故该处 $C_T$ 至多 $C \lambda^{-6}e^{-c'/\lambda}$。$l$ 在对跖处的对数绝对可积。

在 $|y|\le R=C_0\log(e/\lambda)$ 内，把平面源截到 $B_{8R}$。按[外源误差 (5)](pair.md#改动邻域外的源及有限微分)，有 $\max(1,|y|^{-5+\eta/2})$ 乘 $C e^{-c'R}$ 的误差。$0\le s'\le c/R^2$ 时，在这只截断内对 $s'$ 微分，各方向窗只付 $R$ 的固定次幂，故可在 $C_{w_s^d,w_s^{-1}}(0,y)$ 中改成平直恒正场，误差变成
$$
            C(e^{-c'R}+s R^C)\,\max(1,|y|^{-5+\eta/2}).
$$
常数可依赖 $P$。$C_0$ 足够大时，代入 (2)，这份误差及前述尾部均为 $o(1)$。将 $\log w_s$ 换为 $-s|y|^2/4$ 的误差绝对值至多 $C s^2|y|^4$，可积且乘 $\lambda^{-3}$ 后仍为 $o(1)$。因此
$$
      c_*=-\tfrac14\operatorname{FP}
                       \int_{\mathbb R^3}|y|^2 C_{1,1}(0,y)\,dy
$$
给出 (1)。其有限部在原点只须扣掉真空核的一次负幂。这个论证中正场下的两点连通配对无需同号。

## 特殊共形变换的对数

在 (2) 的同一平面图，另取点 $q$ 对应 $-\lambda x$。由[两点换位 (9)](dilation.md#差额只需固定插入点的特殊共形移动)的 $b$ 有 $e^{t'}b=s x/4$，从而
$$
 \begin{aligned}
     \log\ell(e^{t'}y)
        &=-\log\left(1-\tfrac{s}{2}x\cdot y
                               +\tfrac{s^2}{16}|x|^2|y|^2\right)\\
        &=l(p,q)+l(p,z)-l(q,z).
 \end{aligned}                                                       \tag{3}
$$
第二行来自
$1-|q-z|^2/4=1-s|x+y|^2/(4D_s(x)D_s(y))$。

记 $\mathscr R_T(p,z)[b]$ 为 $C_{f,L}(p,z)$ 在球面源
$$
       f=T e^{-d\lambda' b},\qquad L=T^{-\tau} e^{\lambda' b}
$$
下于 $\lambda'=0$ 的导数，$b$ 是光滑实函数。故
$$
                         \mathscr R_T(p,z)[1]=-d T I_{p,z}'(T),
                         \qquad I_{p,z}(T)=C_T(p,z).
$$
在分离的 $p,z$ 处这一定义来自[两次插入的参数版](pair.md#改动邻域外的源及有限微分)，保留两点交换及共同旋转协变。把 $\delta/\delta\omega$ 读成对整个长度剖面的变分，$b$ 的变量正是 $q$。因此 (11) 型的积分按 (10) 的体积系数变成
$$
            C_*(s)
              =s^{3/2}\int_{S^3}\mathscr R_T(p,z)
                   [l(p,\cdot)+l(p,z)-l(\cdot,z)]\,d\sigma(z),
             \qquad T=s^{-d/2}.                                    \tag{4}
$$
这里 $C_*$ 用大写，与 (1) 的小写系数不同。核的换元为，一点留在 $p$ 的三次权给 $s^{3/2}$，积分点 $z$ 的权同体积消去，变分点 $q$ 按密度代入，与 $dx$ 的变换抵消。原来的 $e^{6t'}$ 同两份 $e^{-3t'}$ 抵消。若变分与插入相碰，$q$ 的读数按上述变分的分布定义，不删掉 $f,L$ 在插入处的变化。

## 对称的读取顺序

(4) 先截 $|p-z|\ge\epsilon$，以
$l_\rho(p,z)=\log(1-|p-z|^2/4+\rho)$ 把对跖奇点光滑化。先送 $\rho\downarrow0$ 再送 $\epsilon\downarrow0$。这些截断下球面对称给出等式
$$
  \begin{aligned}
   \int_{|p-z|\ge\epsilon}
      \mathscr R_T(p,z)[l_\rho(p,\cdot)-l_\rho(\cdot,z)]\,d\sigma(z)=0 .
  \end{aligned}
$$
确实该数与 $p$ 无关，按 $p$ 再取球面均值，交换 $p,z$ 时反号。因此只余一份不含 $q$ 的常数方向。先送 $\rho$，再由 $\partial_T(C_T-r^{-6}\|U\|^2)=O_T(r^{-5+\eta/2})$ 送 $\epsilon$，得到
$$
                   C_*(s)=s^{3/2}(-d T\partial_T)I(T).
$$
故按[有限部 (3)](dilation.md#用随格长变化的磁单位开球)，
$$
 \boxed{\qquad
        \mathcal P C_*
           =\frac V2\operatorname{FP}\int_0^\infty
                    (-d T\partial_T I(T))\,\frac{ds}{s}
           = V I(0+)=\frac{\pi^4}{3}\|U\|^2 .
       \qquad}                                                      \tag{5}
$$
用 $T=s^{-d/2}$ 作代换，带上下限的原函数正好给两端的 $V I$ 之差。强源端只有 $c_* T^\tau$ 发散，由 (1) 不留下常数。这样没有直接对强场余量作微分。

(5) 确定[所需的局部二阶式](dilation.md#需要的二阶输入)在对称截断下的值。仍需原格公式在碰撞和无穷远处传递到同一读取顺序，尤其不可无条件把两个插入外的第三枚读数解释成绝对可积核。
