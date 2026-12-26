# 有限尖端、有限楔向与一段开弧

**条件推导，待复核。** 采用[从远弧到角均值](angle.md)和[同一复返场的轴窗](../modular/recurrent.md)的三维自由 XY 磁场。把切楔的输入限制在有限的双锥与有限张楔形的比较上，给出二点及全磁词可容忍的方向误差。另有一种只向固定小弧靠近的几何，要求两根零向法向都靠近这段弧。下文没有从格点建立这些角表。

## 贴近特征面的圆

写时空内积为 $x\cdot z=x_0 z_0-\mathbf x\cdot\mathbf z$。源 $\xi$ 是支在 $O(R,R)$ 的第一分量实磁窗，$\mathcal E=\langle\xi,H\xi\rangle$。取 $Y>R$，记
$$
  L=a+Y,\qquad
  t=\frac{1+\epsilon}{2L},\qquad
  r=\frac{1-\epsilon}{2L},\qquad 0<\epsilon<1 .
$$
令 $q=(t,rn)$，$n\in S^1$，$x=(-a,0)$，$y=x+q/q^2$。双锥的两尖为 $x,y$，其边缘由逆剖面 $l_q$ 给出。再记
$$
  c_\epsilon(\theta)=\cos^2(\theta/2)+\epsilon\sin^2(\theta/2),
  \qquad b_\epsilon(\theta)=\frac{L}{c_\epsilon(\theta)}-a .
$$
因此比较的轴上双锥只需 $Y\le b\le L/\epsilon-a$。所有双锥的未来尖端的时间坐标都不超过同一上限。

设 $K(q')$ 在 $|q'_0-t|+|\mathbf q'|\le r$ 的邻域上满足[波动均值 (4)](angle.md#把均值送到切楔)。对每个 $n$ 从有限个单位向量中选 $m=m(n)$，使 $|n-m|\le\delta$。设有对应的楔形上界
$$
   K(t,rn)\le \langle\xi,(B_m+a P_{+,m}+Y_m P_{-,m})\xi\rangle ,
   \qquad Y_m=y_0-\mathbf y\cdot m.                                  \tag{1}
$$
这里 $\mathbf y\cdot m$ 为欧氏内积。用[切楔](wedge.md)中的符号，$P_{\pm,m}$ 之和为 $H$，各自非负。所需楔形为
$$
   W_m=\{z:z_0+\mathbf z\cdot m>-a,\ z_0-\mathbf z\cdot m<Y_m\}.
$$
它包含两尖为 $x,y$ 的整个双锥，不要求与其相切。允许把有限张楔的上端统一移到 $Y+\ell$，其中
$$
                  \ell=\frac{L(1-\epsilon)\delta^2}{4\epsilon}.
$$
确实 $Y_m-Y=r(1-\mathbf n\cdot m)/(t^2-r^2)\le\ell$，这里 $\mathbf n=n$。只要角网取成中心对称，并以反向配对的方式选取 $m$，则 $\int B_m\,dn=0$ 且 $\int P_{\pm,m}\,dn=H/2$。因此对任意这样的实源均有
$$
   \boxed{\qquad
      \frac1\pi\int_0^\pi K(1/(a+b_\epsilon(\theta)),0)\,d\theta
                   \le \frac{L+\ell}{2}\mathcal E .
      \qquad}                                                       \tag{2}
$$
等式 (2) 来自同一张表在半径 $r$ 的波动均值及 (1) 的上界。也允许 (1) 多一项误差，其对 $n$ 的平均加到右侧即可。

## 两种精度

取 $a\to\infty$，固定 $Y$。每个 $a$ 只用一次 (2)，令 $\delta\le\epsilon=\epsilon_a$。在轴上读数下方置入磁一次或全部磁词的双锥模形式。此时有如下结论。

* 对[同一复返样本](../modular/recurrent.md#输入与结论)中的一次窗，若 $\epsilon=o(1/a)$，允许再加 $o(1)$，则得该样本的纯幂二点。
* 二点已是 $1/2<\Delta<1$ 的无接触纯幂时，若对[单向角均值](mean.md)所用的第一分量实窗有全磁词的下界，$\epsilon=o(a^{-3/2})$，允许再加 $o(a^{-1/2})$，则得全磁共形。

证明第一项时，轴上的概率权在 $b=b_\epsilon(\theta)$。因 $1/(a+b)=c_\epsilon(\theta)/L$，
$$
       \mathbb E\frac{ab}{a+b}
             =\frac L2-\frac{Y^2}{2L}-\frac{a^2\epsilon}{2L}.
$$
损失和 $\ell$ 都是 $o(1)$。在[复时间试轨道](../modular/recurrent.md#用时轴几何比较真实模能量)中，对几乎每个固定 $\theta$，仍有两端长度趋于无穷且 $a/(a+b)\to\cos^2(\theta/2)$。故该处的一致控制和实轴换元完全不变，得到同一个无漂移核。

第二项中，[一次精确值](mean.md#两层正差)的平均仅比原角均值多出
$$
                  -\frac{\epsilon}{2L}
                           (a^2\mathcal E+2ad_0+c_0),
$$
$d_0,c_0$ 是该处的源常数。此项和 $\ell$ 都是 $o(L^{-1/2})$。现在 $v=1/(a+b)$ 在 $[\epsilon/L,1/L]$ 上服从反正弦分布，推到 $b$ 的密度为
$$
            \frac{1}{\pi(a+b)\sqrt{(c-\epsilon)(1-c)}},
                       \qquad c=\frac L{a+b}.
$$
在每个固定紧区间 $J\subset(Y,\infty)$ 上仍有下界 $C_J L^{-1/2}$。这就给出[固定区间的图投影差 (6)](mean.md#从角均值取出一个固定区间)，余下的锥极限及类时相位结论相同。

例如第二项可取 $\epsilon=a^{-3/2}/\log a$。用 $O(a^{3/2}\log a)$ 张等距楔与时间坐标不超过 $O(a^{5/2}\log a)$ 的双锥即够。这是所需上界的几何限制，推导波动均值仍要在比较圆锥的邻域内使用足够的局部角读数。

## 两根零向法向只取一段开弧

下面给 (1) 一种不同的坐标选择。允许在一张共同 Lorentz 推进后的表中证明 (1) 的比较，且轴上只同样比较被推进的双锥。具体地，取任意非空开弧 $A\subset S^1$ 和内部方向 $e$。记 $\Lambda_s$ 为沿 $e$ 的正快度 $s$ 推进，使
$$
   (z_0+z_e,z_0-z_e,\mathbf z_\perp)\longmapsto
    (e^s(z_0+z_e),e^{-s}(z_0-z_e),\mathbf z_\perp).
$$
把未来零向量 $(1,m)$ 推进后除以首坐标，空间方向记作 $m_s$。若 $m$ 与 $e$ 的夹角为 $\theta$，则新夹角满足
$$
                 \tan(\theta_s/2)=e^{-s}\tan(\theta/2).
$$
因此同时满足 $m_s,(-m)_s\in A$ 的方向 $m$ 构成中心对称集合，其补集只在 $\pm e$ 的 $O_A(e^{-s})$ 邻域内。可从中取中心对称的有限 $\delta$ 网，$\delta=C_A e^{-s}$，所需点数 $O_A(e^s)$。

对该网只比较 $\Lambda_s W_m$。此楔的两根零向法向，统一定向未来后，均在 $A$。对第一分量磁源用同一次推进的 $U(\Lambda_s)\xi$。若新的比较表以 $\Lambda_s x$ 为过去尖端，在 $\Lambda_s q'$ 上满足局部波动方程，其回拉
$$
                       K(q')=K_s(\Lambda_s q')
$$
仍满足同一方程。因为 $q'\mapsto q'/q'^2$ 与 Lorentz 作用交换，尖端也正是上面的变换。若波动方程按[角排序](angle.md#从有空隙到任意有限次排序)的外正则化读取，则回拉仍在过去类时方向有同样的单调极限，故可用半径 $r$ 的波动均值。轴上磁下界与楔形磁上界只用**磁理论**的 Lorentz 协变，回拉后恢复原下界及 (1)。这里没有要求不同 $s$ 的中间表彼此协变。

因而可取 $s\ge\log(C_A/\epsilon)$，不用同时处理法向散在整圆上的楔。代价是需要接近零方向的倾斜楔，两根法向不再在空间上互反，原轴向水平半面的实现并未直接给出这种比较。
