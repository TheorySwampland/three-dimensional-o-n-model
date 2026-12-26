# 正平方根似然的高斯亲和度刚性

**研究推导，待复核。** 设 $L$ 是实轴上的严格正连续随机函数，$L(0)=1$。记平移并重新定标
$$
           (T_sL)(t)=L(t+s)/L(s).
$$
假定对每个实 $s$ 和非负 Borel 函数 $F$ 有
$$
              \mathbb E[L(s)^2 F(T_sL)]=\mathbb E F(L).             \tag{1}
$$
这是平移平方根似然的换元恒等式。再假定 $\log L(t)+Ct^2$ 凸，其中 $C$ 为确定常数。若存在 $\sigma>0$ 使
$$
                       \mathbb E L(t)=e^{-\sigma^2 t^2/2}
                               \qquad(t\in\mathbb R),
$$
则几乎必然
$$
       \boxed{\quad
          L(t)=e^{tZ-\sigma^2 t^2}\quad(t\in\mathbb R),
                \qquad Z\sim N(0,\sigma^2).
            \quad}                                                  \tag{2}
$$
因此这个平方根过程的一阶平均已经决定整条似然轨道。证明用等号指数处的 Hardy 不确定性和高斯和分解，下面包括所需的一维论证。

## 平均自相关

由 Tonelli，$\int L(t)dt<\infty$ 几乎必然。凸性给
$$
           L(x+y)+L(x-y)\ge 2e^{-Cy^2} L(x).
$$
在 $0<y<1$ 积分知 $L$ 有界，因此 $D(L)=\int L(x)^2dx$ 有限且正。定义
$$
            C_L(t)=D(L)^{-1}\int L(x)L(x+t)\,dx.
$$
在 (1) 中取 $F(L)=L(t)L(-s)^2/D(L)$，由 $D(T_sL)=D(L)/L(s)^2$ 得
$$
    \mathbb E\frac{L(s)L(s+t)}{D(L)}
          =\mathbb E\frac{L(t)L(-s)^2}{D(L)} .
$$
对 $s$ 积分便有
$$
                   \mathbb E C_L(t)=e^{-\sigma^2 t^2/2}.             \tag{3}
$$

## 正函数与正 Fourier 变换

任意事件 $E$ 给出 $g(t)=\mathbb E[\mathbf1_E C_L(t)]$，满足
$$
  0\le g(t)\le e^{-\sigma^2 t^2/2},\qquad
  0\le \widehat g(\xi)\le
            \frac{\sqrt{2\pi}}{\sigma}e^{-\xi^2/(2\sigma^2)} .
$$
后一式因用 $e^{-\mathrm i\xi t}$ 作 Fourier 核时，$\widehat C_L=|\widehat L|^2/D(L)$，且 (3) 给绝对可积性。

说明这两个界迫使 $g$ 为同一个高斯函数的常数倍。$H(z)=e^{z^2/(2\sigma^2)}\widehat g(z)$ 是整函数，在实轴上一致有界，在全平面有 $|H(x+\mathrm i y)|\le C_0 e^{x^2/(2\sigma^2)}$。在第一象限取任意 $\epsilon>0$，考虑 $H(z)e^{\mathrm i\epsilon z^2}$。在 $\tan\arg z\ge 1/(4\epsilon\sigma^2)$ 处已被 $C_0$ 控制。剩余扇区角为 $\beta<\pi/2$，两边有同一上界，内部增长至多二次指数。取 $2<p<\pi/\beta$，再乘
$\exp[-\delta(e^{-\mathrm i\beta/2}z)^p]$，该幂在扇区内实部至少为 $c|z|^p$。在截断扇区上用最大模原理，送半径至无穷，再送 $\delta\downarrow0$，得到同一上界。最后令 $\epsilon\downarrow0$。其它象限按坐标符号选择二次指数的符号即可。故 $H$ 为常数。

因为 $g(0)=\Pr(E)$，对每个有理 $t$ 利用 $E$ 任意便有 $C_L(t)=e^{-\sigma^2t^2/2}$ 几乎必然。取共同的满测集，再由 $L^2$ 平移连续性推广到全部实数。

## 单条轨道

固定这样一条轨道，用 $L/\int L$ 为概率密度。两个独立样本的差具有正比于 $C_L$ 的密度，是方差 $1/\sigma^2$ 的中心高斯。因此这份密度有全部实指数矩，矩母函数 $M$ 整且
$$
                    M(z)M(-z)=e^{z^2/(2\sigma^2)}.
$$
由无零性取值在原点为零的整对数。若这份密度的均值为 $m$，则 Jensen 给 $M(-s)\ge e^{-ms}$，所以 $\Re\log M(z)\le (\Re z)^2/(2\sigma^2)+m\Re z$。在半径 $r$ 的圆上取上界减实部后读 Fourier 系数，$k$ 次 Taylor 系数的模至多为 $C(r^2+|m|r)r^{-k}$。令 $r\to\infty$ 知对数至多二次。从乘积恒等式得 $M(z)=\exp(mz+z^2/(4\sigma^2))$。于是 $L(t)=\exp(tZ-\sigma^2t^2)$，其中 $Z=2m\sigma^2$，常数项用 $L(0)=1$。再取轨道平均，$\mathbb E e^{t Z}=e^{\sigma^2t^2/2}$，即为 (2)。

## 多参数

若 $L$ 定义在 $\mathbb R^k$，有平移公式和逐线相同的凸性，且 $\mathbb E L(u)=e^{-u^{\mathsf T}V u/2}$，$V\succeq0$，则在 $L$ 于原点可微的条件下
$$
              L(u)=e^{u\cdot Z-u^{\mathsf T}V u},\qquad
                         Z\sim N(0,V).
$$
事实上对每条有理方向用一维结论，方差为零时 $\mathbb E L=\mathbb E L^2=1$ 直接说明 $L=1$。线性系数统一由原点梯度给出，连续性和一维投影即可结束。
